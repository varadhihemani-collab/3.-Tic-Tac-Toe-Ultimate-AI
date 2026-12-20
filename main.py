
import tkinter as tk
from tkinter import messagebox
import random
import winsound
BG = "#08111F"
CARD = "#172A43"
CELL = "#174B80"
BLUE = "#00D5FF"
ORANGE = "#FFAA55"
GREEN = "#00E676"
WHITE = "#FFFFFF"
MUTED = "#C3D2E5"
root = tk.Tk()
root.title("Tic Tac Toe - Ultimate Edition")
root.state("zoomed")
root.configure(bg=BG)
root.minsize(750, 600)
board = [["" for _ in range(3)] for _ in range(3)]
buttons = []
current_player = "X"
game_over = False
mode = "Two Player"
difficulty = "Easy"
player_x = "Player X"
player_o = "Player O"
x_score = 0
o_score = 0
draw_score = 0
ai_job = None
mode_var = None
difficulty_var = None
def play_sound(kind):
    try:
        if kind == "click":
            winsound.Beep(750, 70)
        elif kind == "win":
            winsound.Beep(900, 150)
            winsound.Beep(1200, 200)
        elif kind == "draw":
            winsound.Beep(400, 250)
    except:
        pass
def check_winner(b):
    for i in range(3):
        if b[i][0] == b[i][1] == b[i][2] != "":
            return b[i][0]
        
        if b[0][i] == b[1][i] == b[2][i] != "":
            return b[0][i]

    if b[0][0] == b[1][1] == b[2][2] != "":
        return b[0][0]

    if b[0][2] == b[1][1] == b[2][0] != "":
        return b[0][2]

    return None
def empty_cells(b):
    return [
        (r, c)
        for r in range(3)
        for c in range(3)
        if b[r][c] == ""
    ]
def get_name(player):
    if player == "X":
        return player_x
    if mode == "Computer":
        return "Computer"
    return player_o
def update_score():
    x_score_label.config(
        text=f"{player_x}: {x_score}"
    )

    name = "Computer" if mode == "Computer" else player_o
    o_score_label.config(
        text=f"{name}: {o_score}"
    )
    draw_score_label.config(
        text=f"Draws: {draw_score}"
    )
def update_turn():
    name = get_name(current_player)
    color = BLUE if current_player == "X" else ORANGE
    turn_label.config(
        text=f"{name}'s Turn",
        fg=color
    )
def minimax(b, maximizing):
    winner = check_winner(b)
    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if not empty_cells(b):
        return 0
    if maximizing:
        best = -100
        for r, c in empty_cells(b):
            b[r][c] = "O"
            score = minimax(b, False)
            b[r][c] = ""
            best = max(best, score)
        return best
    else:
        best = 100
        for r, c in empty_cells(b):
            b[r][c] = "X"
            score = minimax(b, True)
            b[r][c] = ""
            best = min(best, score)

        return best
def best_move():
    best = -100
    move = None
    for r, c in empty_cells(board):
        board[r][c] = "O"
        score = minimax(board, False)
        board[r][c] = ""
        if score > best:
            best = score
            move = (r, c)

    return move
def finish_check():
    global game_over
    global x_score, o_score, draw_score
    winner = check_winner(board)
    if winner:
        game_over = True
        name = get_name(winner)
        if winner == "X":
            x_score += 1
        else:
            o_score += 1
        update_score()
        turn_label.config(
            text=f"{name} Wins!",
            fg=GREEN
        )
        play_sound("win")
        messagebox.showinfo(
            "Congratulations!",
            f"{name} Wins!"
        )
        return True
    if not empty_cells(board):
        game_over = True
        draw_score += 1
        update_score()
        turn_label.config(
            text="Match Draw!",
            fg=ORANGE
        )
        play_sound("draw")
        messagebox.showinfo(
            "Game Over",
            "It's a Draw!"
        )
        return True
    return False
def computer_move():
    global current_player, ai_job
    ai_job = None
    if game_over or mode != "Computer":
        return
    if difficulty == "Easy":
        move = random.choice(empty_cells(board))
    else:
        move = best_move()
    r, c = move
    board[r][c] = "O"
    buttons[r][c].config(
        text="O",
        fg=ORANGE,
        state="disabled"
    )
    play_sound("click")
    if finish_check():
        return
    current_player = "X"
    update_turn()
def make_move(r, c):
    global current_player, ai_job
    if game_over or board[r][c] != "":
        return
    if mode == "Computer" and current_player == "O":
        return
    board[r][c] = current_player
    color = BLUE if current_player == "X" else ORANGE
    buttons[r][c].config(
        text=current_player,
        fg=color,
        state="disabled"
    )
    play_sound("click")
    if finish_check():
        return
    current_player = "O" if current_player == "X" else "X"
    update_turn()
    if mode == "Computer" and current_player == "O":
        ai_job = root.after(400, computer_move)
def cancel_ai():
    global ai_job
    if ai_job is not None:
        root.after_cancel(ai_job)
        ai_job = None
def new_game():
    global board, current_player, game_over
    cancel_ai()
    board = [["" for _ in range(3)] for _ in range(3)]
    current_player = "X"
    game_over = False
    for r in range(3):
        for c in range(3):
            buttons[r][c].config(
                text="",
                bg=CELL,
                fg=WHITE,
                state="normal"
            )
    update_turn()
def reset_scores():
    global x_score, o_score, draw_score
    x_score = 0
    o_score = 0
    draw_score = 0
    update_score()
    new_game()
def change_mode(value):
    global mode, player_o
    mode = value
    if mode == "Computer":
        player_o = "Computer"
        o_entry.config(state="disabled")
        difficulty_menu.config(state="normal")
    else:
        player_o = o_entry.get().strip() or "Player O"
        o_entry.config(state="normal")
        difficulty_menu.config(state="disabled")
    update_score()
    new_game()
def change_difficulty(value):
    global difficulty
    difficulty = value
    new_game()
def apply_names():
    global player_x, player_o
    player_x = x_entry.get().strip() or "Player X"
    if mode == "Two Player":
        player_o = o_entry.get().strip() or "Player O"
    update_score()
    new_game()
def show_start_screen():
    cancel_ai()
    for widget in root.winfo_children():
        widget.destroy()
    frame = tk.Frame(root, bg=BG)
    frame.pack(expand=True)
    tk.Label(
        frame,
        text="🎮",
        font=("Arial", 55, "bold"),
        bg=BG,
        fg=BLUE
    ).pack(pady=5)
    tk.Label(
        frame,
        text="TIC TAC TOE",
        font=("Arial", 38, "bold"),
        bg=BG,
        fg=WHITE
    ).pack()
    tk.Label(
        frame,
        text="ULTIMATE AI EDITION",
        font=("Arial", 17, "bold"),
        bg=BG,
        fg=BLUE
    ).pack(pady=5)
    tk.Label(
        frame,
        text="Challenge your friends or play against AI!",
        font=("Arial", 14, "bold"),
        bg=BG,
        fg=MUTED
    ).pack(pady=12)
    tk.Button(
        frame,
        text="▶  PLAY GAME",
        font=("Arial", 17, "bold"),
        bg=BLUE,
        fg=BG,
        width=20,
        height=2,
        bd=0,
        cursor="hand2",
        command=show_game_screen
    ).pack(pady=18)
    tk.Label(
        frame,
        text="Two Player  •  Computer AI  •  Easy & Hard",
        font=("Arial", 12, "bold"),
        bg=BG,
        fg=MUTED
    ).pack(pady=5)
    tk.Label(
        root,
        text="Created with Python and Tkinter",
        font=("Arial", 10),
        bg=BG,
        fg=MUTED
    ).pack(side="bottom", pady=5)
def show_game_screen():
    global buttons, turn_label
    global x_score_label, o_score_label, draw_score_label
    global difficulty_menu, o_entry, x_entry
    global mode_var, difficulty_var
    cancel_ai()
    for widget in root.winfo_children():
        widget.destroy()
    buttons = []
    header = tk.Frame(root, bg=BG)
    header.pack(fill="x", pady=(3, 1))
    tk.Button(
        header,
        text="← HOME",
        font=("Arial", 11, "bold"),
        bg=CARD,
        fg=WHITE,
        width=10,
        bd=0,
        command=show_start_screen
    ).pack(side="left", padx=12)
    tk.Label(
        header,
        text="TIC TAC TOE",
        font=("Arial", 26, "bold"),
        bg=BG,
        fg=BLUE
    ).pack()
    settings = tk.Frame(
        root,
        bg=CARD,
        padx=10,
        pady=5
    )
    settings.pack(pady=3)
    tk.Label(
        settings,
        text="GAME MODE",
        bg=CARD,
        fg=WHITE,
        font=("Arial", 11, "bold")
    ).grid(row=0, column=0, padx=5)
    mode_var = tk.StringVar(value=mode)
    mode_menu = tk.OptionMenu(
        settings,
        mode_var,
        "Two Player",
        "Computer",
        command=change_mode
    )
    mode_menu.config(
        bg=BLUE,
        fg=BG,
        font=("Arial", 11, "bold"),
        width=10
    )
    mode_menu.grid(row=0, column=1, padx=5)
    tk.Label(
        settings,
        text="DIFFICULTY",
        bg=CARD,
        fg=WHITE,
        font=("Arial", 11, "bold")
    ).grid(row=0, column=2, padx=5)
    difficulty_var = tk.StringVar(value=difficulty)
    difficulty_menu = tk.OptionMenu(
        settings,
        difficulty_var,
        "Easy",
        "Hard",
        command=change_difficulty
    )
    difficulty_menu.config(
        bg=ORANGE,
        fg=BG,
        font=("Arial", 11, "bold"),
        width=8
    )
    difficulty_menu.grid(row=0, column=3, padx=5)
    tk.Label(
        settings,
        text="PLAYER X",
        bg=CARD,
        fg=WHITE,
        font=("Arial", 11, "bold")
    ).grid(row=1, column=0, padx=5, pady=5)
    x_entry = tk.Entry(
        settings,
        width=12,
        font=("Arial", 12, "bold"),
        justify="center"
    )
    x_entry.insert(0, player_x)
    x_entry.grid(row=1, column=1, padx=5)
    tk.Label(
        settings,
        text="PLAYER O",
        bg=CARD,
        fg=WHITE,
        font=("Arial", 11, "bold")
    ).grid(row=1, column=2, padx=5)
    o_entry = tk.Entry(
        settings,
        width=12,
        font=("Arial", 12, "bold"),
        justify="center"
    )
    o_entry.insert(
        0,
        player_o if mode == "Two Player" else "Computer"
    )
    o_entry.grid(row=1, column=3, padx=5)
    tk.Button(
        settings,
        text="APPLY NAMES",
        bg=GREEN,
        fg=BG,
        font=("Arial", 10, "bold"),
        width=12,
        bd=0,
        command=apply_names
    ).grid(row=1, column=4, padx=5)

    if mode == "Computer":
        o_entry.config(state="disabled")
        difficulty_menu.config(state="normal")
    else:
        difficulty_menu.config(state="disabled")
    score_card = tk.Frame(
        root,
        bg=CARD,
        padx=12,
        pady=6
    )
    score_card.pack(pady=4)
    x_score_label = tk.Label(
        score_card,
        text="",
        font=("Arial", 14, "bold"),
        bg=CARD,
        fg=BLUE
    )
    x_score_label.grid(row=0, column=0, padx=15)
    o_score_label = tk.Label(
        score_card,
        text="",
        font=("Arial", 14, "bold"),
        bg=CARD,
        fg=ORANGE
    )
    o_score_label.grid(row=0, column=1, padx=15)
    draw_score_label = tk.Label(
        score_card,
        text="",
        font=("Arial", 14, "bold"),
        bg=CARD,
        fg=GREEN
    )
    draw_score_label.grid(row=0, column=2, padx=15)
    update_score()
    turn_label = tk.Label(
        root,
        text="",
        font=("Arial", 19, "bold"),
        bg=BG
    )
    turn_label.pack(pady=4)
    board_frame = tk.Frame(root, bg=BG)
    board_frame.pack(pady=2)
    for r in range(3):
        row_buttons = []
        for c in range(3):
            btn = tk.Button(
                board_frame,
                text="",
                font=("Arial", 36, "bold"),
                bg=CELL,
                fg=WHITE,
                activebackground=BLUE,
                activeforeground=WHITE,
                width=4,
                height=1,
                bd=0,
                cursor="hand2",
                command=lambda r=r, c=c: make_move(r, c)
            )
            btn.grid(
                row=r,
                column=c,
                padx=4,
                pady=4
            )
            row_buttons.append(btn)
        buttons.append(row_buttons)
    action_frame = tk.Frame(root, bg=BG)
    action_frame.pack(pady=5)
    tk.Button(
        action_frame,
        text="NEW GAME",
        font=("Arial", 12, "bold"),
        bg=BLUE,
        fg=BG,
        width=13,
        height=1,
        bd=0,
        cursor="hand2",
        command=new_game
    ).grid(row=0, column=0, padx=6)
    tk.Button(
        action_frame,
        text="RESET SCORES",
        font=("Arial", 12, "bold"),
        bg=ORANGE,
        fg=BG,
        width=13,
        height=1,
        bd=0,
        cursor="hand2",
        command=reset_scores
    ).grid(row=0, column=1, padx=6)
    tk.Button(
        action_frame,
        text="BACK HOME",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=WHITE,
        width=13,
        height=1,
        bd=0,
        cursor="hand2",
        command=show_start_screen
    ).grid(row=0, column=2, padx=6)
    update_turn()
show_start_screen()
root.mainloop()
