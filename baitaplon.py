import tkinter as tk
import random

root = tk.Tk()
root.title("Flappy Bird")
root.resizable(False, False)

W, H = 400, 550
c = tk.Canvas(root, width=W, height=H,
              bg="#87CEEB", highlightthickness=0)
c.pack()

# Đọc điểm cao nhất
try:
    with open("highscore.txt", "r") as f:
        highscore = int(f.read())
except (OSError, ValueError):
    highscore = 0

running = False
score = 0
y, v = 250, 0
pipes = []

# Vẽ chim
def bird(y):
    c.create_oval(80, y-15, 110, y+15,
                  fill="#facc15", outline="#ca8a04")
    c.create_oval(80, y, 97, y+10, fill="#fde68a")
    c.create_oval(95, y-10, 107, y+2, fill="white")
    c.create_oval(101, y-7, 106, y-2, fill="black")
    c.create_polygon(110, y-3, 122, y+3, 110, y+8,
                     fill="orange")

# Vẽ nền
def background():
    c.delete("all")
    for x in [20, 160, 300]:
        c.create_oval(x, 60, x+70, 95,
                      fill="white", outline="")
    c.create_rectangle(0, 520, W, H, fill="#d6b77a")
    c.create_rectangle(0, 520, W, 528, fill="#65a30d")

# Màn hình bắt đầu
def menu():
    background()

    c.create_text(200, 100, text="FLAPPY BIRD",
                  font=("Arial", 32, "bold"), fill="white")

    bird(180)

    c.create_text(200, 240,
                  text=f"HIGH SCORE: {highscore}",
                  font=("Arial", 20, "bold"), fill="#334155")

    c.create_window(200, 320, window=start_btn)

    c.create_text(200, 390,
                  text="Nhấn SPACE hoặc click để bay",
                  font=("Arial", 13), fill="#334155")

# Bắt đầu hoặc chơi lại
def start():
    global y, v, pipes, score, running

    y, v = 250, 0
    pipes = [[400, 150, False]]
    score = 0
    running = True
    root.focus_set()

# Điều khiển chim
def jump(event=None):
    global v
    if running:
        v = -7

# Kết thúc trò chơi
def game_over():
    global running, highscore
    running = False

    if score > highscore:
        highscore = score

        try:
            with open("highscore.txt", "w") as f:
                f.write(str(highscore))
        except OSError:
            pass

    c.create_rectangle(35, 145, 365, 410,
                       fill="#0f172a", outline="")

    c.create_text(200, 190, text="GAME OVER",
                  font=("Arial", 28, "bold"), fill="#f87171")

    c.create_text(200, 240, text=f"SCORE: {score}",
                  font=("Arial", 20), fill="white")

    c.create_text(200, 280,
                  text=f"HIGH SCORE: {highscore}",
                  font=("Arial", 18, "bold"), fill="#facc15")

    c.create_window(200, 350, window=restart_btn)

# Vòng lặp trò chơi
def game():
    global y, v, score

    if running:
        v += 0.4
        y += v
        background()

        collision = False

        for p in pipes:
            p[0] -= 3
            x, h, passed = p

            # Vẽ ống nước
            c.create_rectangle(x, 0, x+60, h,
                               fill="#22c55e", outline="#15803d")

            c.create_rectangle(x, h+170, x+60, 520,
                               fill="#22c55e", outline="#15803d")

            # Kiểm tra va chạm
            if x < 122 and x+60 > 80:
                if y-15 < h or y+15 > h+170:
                    collision = True

            # Cộng điểm
            if x+60 < 80 and not passed:
                score += 1
                p[2] = True

        # Tạo ống mới
        if pipes[-1][0] < 190:
            pipes.append([
                400, random.randint(80, 280), False
            ])

        pipes[:] = [p for p in pipes if p[0] > -60]

        bird(y)

        # Hiển thị điểm
        c.create_text(200, 35, text=str(score),
                      font=("Arial", 32, "bold"), fill="white")

        c.create_text(200, 70,
                      text=f"BEST: {max(score, highscore)}",
                      font=("Arial", 14, "bold"), fill="#334155")

        if collision or y < 15 or y > 505:
            game_over()

    root.after(20, game)

# Nút bắt đầu
start_btn = tk.Button(
    c, text="START GAME",
    font=("Arial", 20, "bold"),
    bg="#16a34a", fg="white",
    width=15, height=2,
    relief="flat", cursor="hand2",
    command=start
)

# Nút chơi lại
restart_btn = tk.Button(
    c, text="RESTART",
    font=("Arial", 20, "bold"),
    bg="#16a34a", fg="white",
    width=15, height=2,
    relief="flat", cursor="hand2",
    command=start
)

root.bind("<space>", jump)
c.bind("<Button-1>", jump)

menu()
game()
root.mainloop()