import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import json
import os

TASKS_FILE = "tasks.json"

# ----------------------------
# Загрузка задач и истории
# ----------------------------
if os.path.exists(TASKS_FILE):
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        tasks = data.get("tasks", [])
        history = data.get("history", [])
else:
    tasks = [
        {"task": "Прочитать статью", "type": "Учёба"},
        {"task": "Сделать зарядку", "type": "Спорт"},
        {"task": "Убрать рабочее место", "type": "Работа"},
        {"task": "Написать код", "type": "Учёба"},
        {"task": "Прогулка на улице", "type": "Спорт"}
    ]
    history = []

# ----------------------------
# Сохранение данных
# ----------------------------
def save_data():
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump({"tasks": tasks, "history": history}, f, ensure_ascii=False, indent=4)

# ----------------------------
# Генерация случайной задачи
# ----------------------------
def generate_task():
    task_type = filter_var.get()
    filtered_tasks = [t for t in tasks if t["type"] == task_type] if task_type != "Все" else tasks
    if not filtered_tasks:
        messagebox.showinfo("Информация", f"Нет задач для типа '{task_type}'")
        return
    task = random.choice(filtered_tasks)
    history.append(task)
    save_data()
    update_history()
    current_task_var.set(task["task"])

# ----------------------------
# Обновление истории
# ----------------------------
def update_history():
    history_list.delete(0, tk.END)
    for idx, task in enumerate(history, 1):
        history_list.insert(tk.END, f"{idx}. [{task['type']}] {task['task']}")

# ----------------------------
# Добавление новой задачи
# ----------------------------
def add_task():
    task_text = simpledialog.askstring("Новая задача", "Введите текст задачи:")
    if not task_text or task_text.strip() == "":
        messagebox.showwarning("Ошибка", "Задача не может быть пустой")
        return
    task_type = simpledialog.askstring("Тип задачи", "Введите тип задачи (Учёба/Спорт/Работа):")
    if not task_type or task_type.strip() == "":
        messagebox.showwarning("Ошибка", "Тип задачи не может быть пустым")
        return
    task_type = task_type.capitalize()
    tasks.append({"task": task_text.strip(), "type": task_type})
    save_data()
    messagebox.showinfo("Успех", f"Задача '{task_text}' добавлена!")

# ----------------------------
# GUI
# ----------------------------
root = tk.Tk()
root.title("Random Task Generator")
root.geometry("500x400")

current_task_var = tk.StringVar()
current_task_label = tk.Label(root, textvariable=current_task_var, font=("Arial", 14), fg="blue")
current_task_label.pack(pady=10)

filter_var = tk.StringVar(value="Все")
filter_frame = tk.Frame(root)
filter_frame.pack()
tk.Label(filter_frame, text="Фильтр по типу:").pack(side=tk.LEFT)
filter_options = ["Все", "Учёба", "Спорт", "Работа"]
filter_menu = tk.OptionMenu(filter_frame, filter_var, *filter_options)
filter_menu.pack(side=tk.LEFT, padx=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="Сгенерировать задачу", command=generate_task).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Добавить задачу", command=add_task).pack(side=tk.LEFT, padx=5)

tk.Label(root, text="История:").pack()
history_list = tk.Listbox(root, width=60)
history_list.pack(pady=5)
update_history()

root.mainloop()