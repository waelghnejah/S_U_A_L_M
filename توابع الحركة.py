import tkinter as tk
import matplotlib.pyplot as plt

def calculate():
    try:
        selected = selected_equation.get()

        if selected == equations[0]:  # v = v₀ + a·t
            v0 = float(entry_v0.get())
            a = float(entry_a.get())
            t = float(entry_t.get())
            v = v0 + a * t
            result_label.config(text=f"Final velocity v = {v:.2f} m/s")

        elif selected == equations[1]:  # x = x₀ + v₀·t + ½·a·t²
            x0 = float(entry_x0.get())
            v0 = float(entry_v0.get())
            a = float(entry_a.get())
            t = float(entry_t.get())
            x = x0 + v0 * t + 0.5 * a * t**2
            result_label.config(text=f"Final position x = {x:.2f} m")
        elif selected == equations[2]:  # v² = v₀² + 2aΔx
            v0 = float(entry_v0.get())
            a = float(entry_a.get())
            dx = float(entry_dx.get())
            v_squared = v0**2 + 2 * a * dx
            if v_squared < 0:
                result_label.config(text="⚠️ No real solution (v² < 0)")
            else:
                v = v_squared**0.5
                result_label.config(text=f"Final velocity v = {v:.2f} m/s")

    except ValueError:
        result_label.config(text="⚠️ Please enter valid numbers.")

def frange(start, stop, step):
    values = []
    while start <= stop:
        values.append(start)
        start += step
    return values

def show_graph():
    try:
        selected = selected_equation.get()

        if selected == equations[0]:  # v = v₀ + a·t
            v0 = float(entry_v0.get())
            a = float(entry_a.get())

            t_start = float(entry_t_start.get())
            t_end = float(entry_t_end.get())
            t_step = float(entry_t_step.get())
            t_values = frange(t_start, t_end, t_step)
            v_values = [v0 + a * t for t in t_values]

            plt.plot(t_values, v_values, label="v(t)", color="blue")
            plt.xlabel("Time (s)")
            plt.ylabel("Velocity (m/s)")
            plt.title("Velocity vs Time")
            plt.grid(True)
            plt.legend()
            plt.show()

        elif selected == equations[1]:  # x = x₀ + v₀·t + ½·a·t²
            x0 = float(entry_x0.get())
            v0 = float(entry_v0.get())
            a = float(entry_a.get())

            t_values = [i for i in range(0, 11)]
            x_values = [x0 + v0 * t + 0.5 * a * t**2 for t in t_values]

            plt.plot(t_values, x_values, label="x(t)", color="green")
            plt.xlabel("Time (s)")
            plt.ylabel("Position (m)")
            plt.title("Position vs Time")
            plt.grid(True)
            plt.legend()
            plt.show()

        elif selected == equations[2]:  # v² = v₀² + 2aΔx
            result_label.config(text="⚠️ This equation is not time-based, no graph to show.")

    except ValueError:
        result_label.config(text="⚠️ Please enter valid numbers for plotting.")

def animate_car():
    try:
        x0 = float(entry_x0.get()) if selected_equation.get() == equations[1] else 0
        v0 = float(entry_v0.get())
        a = float(entry_a.get())
        t_total = float(entry_t.get())

        t_step = 0.05
        t = 0
        pixels_per_meter = 10

        def move():
            nonlocal t
            if t > t_total:
                return
            x = x0 + v0 * t + 0.5 * a * t**2
            canvas.coords(car, 10 + x * pixels_per_meter, 40, 60 + x * pixels_per_meter, 70)
            t += t_step
            canvas.after(int(t_step * 1000), move)

        move()

    except ValueError:
        result_label.config(text="⚠️ Please enter valid numbers for animation.")
        
def update_fields(*args):
    # Clear previous widgets
    for widget in input_frame.winfo_children():
        widget.destroy()

    selected = selected_equation.get()
    row = 0

    if selected == equations[1]:  # x = x₀ + v₀·t + ½·a·t²
        tk.Label(input_frame, text="Initial position x₀:", font=font).grid(row=row, column=0, sticky="e")
        global entry_x0
        entry_x0 = tk.Entry(input_frame, font=font)
        entry_x0.grid(row=row, column=1)
        row += 1

    if selected in [equations[0], equations[1], equations[2]]:
        tk.Label(input_frame, text="Initial velocity v₀:", font=font).grid(row=row, column=0, sticky="e")
        global entry_v0
        entry_v0 = tk.Entry(input_frame, font=font)
        entry_v0.grid(row=row, column=1)
        row += 1

    if selected in [equations[0], equations[1], equations[2]]:
        tk.Label(input_frame, text="Acceleration a:", font=font).grid(row=row, column=0, sticky="e")
        global entry_a
        entry_a = tk.Entry(input_frame, font=font)
        entry_a.grid(row=row, column=1)
        row += 1

    if selected in [equations[0], equations[1]]:  # فقط المعادلات اللي فيها زمن
        tk.Label(input_frame, text="Time t:", font=font).grid(row=row, column=0, sticky="e")
        global entry_t
        entry_t = tk.Entry(input_frame, font=font)
        entry_t.grid(row=row, column=1)
        row += 1

    if selected == equations[2]:  # فقط المعادلة الثالثة
        tk.Label(input_frame, text="Displacement Δx:", font=font).grid(row=row, column=0, sticky="e")
        global entry_dx
        entry_dx = tk.Entry(input_frame, font=font)
        entry_dx.grid(row=row, column=1)
        row += 1
    
# Main window
root = tk.Tk()
root.title("Uniformly Accelerated Motion")

font = ("Consolas", 14)

# Equation selection
equations = ["v = v₀ + a·t", "x = x₀ + v₀·t + ½·a·t²","v² = v₀² + 2·a·Δx"]
selected_equation = tk.StringVar()
selected_equation.set(equations[0])
tk.OptionMenu(root, selected_equation, *equations, command=update_fields).pack(pady=10)

canvas = tk.Canvas(root, width=600, height=100, bg="white")
canvas.pack(pady=10)
car = canvas.create_rectangle(10, 40, 60, 70, fill="blue")

tk.Label(root, text="Start time:", font=font).pack()
entry_t_start = tk.Entry(root, font=font)
entry_t_start.insert(0, "0")
entry_t_start.pack()

tk.Label(root, text="End time:", font=font).pack()
entry_t_end = tk.Entry(root, font=font)
entry_t_end.insert(0, "10")
entry_t_end.pack()

tk.Label(root, text="Step size:", font=font).pack()
entry_t_step = tk.Entry(root, font=font)
entry_t_step.insert(0, "1")
entry_t_step.pack()

# Input fields frame
input_frame = tk.Frame(root)
input_frame.pack(pady=5)

# Result label
result_label = tk.Label(root, text="", font=font, fg="blue")
result_label.pack(pady=10)

# Buttons
tk.Button(root, text="Calculate", font=font, command=calculate).pack(pady=5)
tk.Button(root, text="Show Graph", font=font, command=show_graph).pack(pady=5)
tk.Button(root, text="Start Animation", font=font, command=animate_car).pack(pady=5)
tk.Button(root, text="Exit", font=font, command=root.destroy).pack(pady=5)

# Initialize first set of fields
update_fields()

root.mainloop()