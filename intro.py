import random
import tkinter as tk

BG_DARK = "#0D0B1E"
PANEL_BG = "#171333"
NEON_CYAN = "#00F5D4"
NEON_PINK = "#FF2A85"
NEON_YELLOW = "#FFD166"
NEON_PURPLE = "#9B5DE5"
NEON_GREEN = "#06D6A0"
WHITE = "#F8F9FA"

PALETTE = [NEON_CYAN, NEON_PINK, NEON_YELLOW, NEON_PURPLE, NEON_GREEN]
#ooooooooooooooooooooooooooooooooooooooooooooooooooooooo
class GameIntroWindow:

  def __init__(self, root: tk.Tk):
    self.root = root
    self.root.title("IndieDev-Pipeline — Intro del Juego")
    self.root.geometry("760x480")
    self.root.resizable(False, False)
    self.root.configure(bg=BG_DARK)

    self.progress = 0
    self.color_idx = 0
    self.stars = []

    self.canvas = tk.Canvas(
        root,
        width=760,
        height=480,
        bg=BG_DARK,
        highlightthickness=0,
    )
    self.canvas.pack(fill="both", expand=True)

    self._create_stars()
    self._draw_static_ui()
    self._animate_loading()

  def _create_stars(self):
    for _ in range(36):
      x = random.randint(20, 740)
      y = random.randint(20, 460)
      size = random.randint(2, 5)
      color = random.choice(PALETTE)
      star = self.canvas.create_oval(
          x, y, x + size, y + size, fill=color, outline=""
      )
      self.stars.append((star, random.choice([-2, -1, 1, 2])))

  def _draw_static_ui(self):
    self.canvas.create_rectangle(
        45,
        35,
        715,
        445,
        fill=PANEL_BG,
        outline=NEON_CYAN,
        width=2,
    )

    self.badge = self.canvas.create_text(
        380,
        72,
        text="★  INDIE PIPELINE EDITION  ★",
        fill=NEON_YELLOW,
        font=("Segoe UI", 12, "bold"),
    )

    self.title_shadow = self.canvas.create_text(
        383,
        133,
        text="QUEST OF PIXELS",
        fill=NEON_PURPLE,
        font=("Segoe UI Black", 38, "bold"),
    )
    self.title_main = self.canvas.create_text(
        380,
        130,
        text="QUEST OF PIXELS",
        fill=NEON_PINK,
        font=("Segoe UI Black", 38, "bold"),
    )

    self.subtitle = self.canvas.create_text(
        380,
        180,
        text="Aventura multicolor • Motor listo para la demo",
        fill=NEON_CYAN,
        font=("Segoe UI", 13, "bold"),
    )

    # Barra de progreso
    self.bar_x1, self.bar_y1 = 150, 235
    self.bar_x2, self.bar_y2 = 610, 265
    self.canvas.create_rectangle(
        self.bar_x1,
        self.bar_y1,
        self.bar_x2,
        self.bar_y2,
        fill=BG_DARK,
        outline=NEON_YELLOW,
        width=2,
    )
    self.bar_fill = self.canvas.create_rectangle(
        self.bar_x1 + 3,
        self.bar_y1 + 3,
        self.bar_x1 + 3,
        self.bar_y2 - 3,
        fill=NEON_GREEN,
        outline="",
    )
    self.loading_label = self.canvas.create_text(
        380,
        292,
        text="Cargando shaders y recursos... 0%",
        fill=WHITE,
        font=("Consolas", 11, "bold"),
    )

    # Contenedor de botones (oculto hasta completar la carga)
    self.btn_frame = tk.Frame(self.root, bg=PANEL_BG)

    self.btn_play = tk.Button(
        self.btn_frame,
        text="▶ NUEVA PARTIDA",
        font=("Segoe UI", 12, "bold"),
        bg=NEON_GREEN,
        fg=BG_DARK,
        activebackground=NEON_YELLOW,
        activeforeground=BG_DARK,
        relief="flat",
        padx=18,
        pady=10,
        cursor="hand2",
        command=self._start_game,
    )
    self.btn_play.grid(row=0, column=0, padx=10)

    self.btn_controls = tk.Button(
        self.btn_frame,
        text="🎮 CONTROLES",
        font=("Segoe UI", 12, "bold"),
        bg=NEON_CYAN,
        fg=BG_DARK,
        activebackground=NEON_PINK,
        activeforeground=WHITE,
        relief="flat",
        padx=18,
        pady=10,
        cursor="hand2",
        command=self._show_controls,
    )
    self.btn_controls.grid(row=0, column=1, padx=10)

    self.btn_exit = tk.Button(
        self.btn_frame,
        text="✖ SALIR",
        font=("Segoe UI", 12, "bold"),
        bg=NEON_PINK,
        fg=WHITE,
        activebackground=NEON_PURPLE,
        activeforeground=WHITE,
        relief="flat",
        padx=18,
        pady=10,
        cursor="hand2",
        command=self.root.destroy,
    )
    self.btn_exit.grid(row=0, column=2, padx=10)

    self.status_msg = self.canvas.create_text(
        380,
        405,
        text="",
        fill=NEON_YELLOW,
        font=("Segoe UI", 12, "bold"),
    )

  def _animate_stars_and_title(self):
    self.color_idx = (self.color_idx + 1) % len(PALETTE)
    current_color = PALETTE[self.color_idx]
    next_color = PALETTE[(self.color_idx + 1) % len(PALETTE)]

    self.canvas.itemconfig(self.title_main, fill=current_color)
    self.canvas.itemconfig(self.title_shadow, fill=next_color)

    for star, dx in self.stars:
      self.canvas.move(star, dx, 0)
      x1, _, x2, _ = self.canvas.coords(star)
      if x2 < 50:
        self.canvas.move(star, 660, 0)
      elif x1 > 710:
        self.canvas.move(star, -660, 0)

  def _animate_loading(self):
    self._animate_stars_and_title()

    if self.progress < 100:
      self.progress += 4
      pct = min(self.progress, 100)
      total_width = (self.bar_x2 - self.bar_x1) - 6
      new_x2 = (self.bar_x1 + 3) + int((pct / 100) * total_width)
      bar_color = PALETTE[(pct // 20) % len(PALETTE)]
      self.canvas.coords(
          self.bar_fill, self.bar_x1 + 3, self.bar_y1 + 3, new_x2, self.bar_y2 - 3
      )
      self.canvas.itemconfig(
          self.bar_fill,
          fill=bar_color,
      )
      self.canvas.itemconfig(
          self.loading_label,
          text=f"Cargando shaders y recursos... {pct}%",
      )
      self.root.after(45, self._animate_loading)
    else:
      self.canvas.itemconfig(
          self.loading_label,
          text="¡Todo listo! Selecciona una opción:",
          fill=NEON_GREEN,
      )
      self.btn_frame_window = self.canvas.create_window(
          380, 345, window=self.btn_frame
      )
      self._keep_animating()

  def _keep_animating(self):
    self._animate_stars_and_title()
    self.root.after(140, self._keep_animating)

  def _start_game(self):
    self.canvas.itemconfig(
        self.status_msg,
        text="¡Iniciando nueva partida en Quest of Pixels!",
        fill=NEON_GREEN,
    )

  def _show_controls(self):
    self.canvas.itemconfig(
        self.status_msg,
        text="WASD / Flechas: Mover   •   ESPACIO: Saltar / Acción",
        fill=NEON_CYAN,
    )


if __name__ == "__main__":
  root = tk.Tk()
  app = GameIntroWindow(root)
  root.mainloop()