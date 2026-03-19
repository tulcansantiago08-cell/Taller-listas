
import tkinter as tk
from tkinter import messagebox
from datetime import datetime


# ══════════════════════════════════════════════
#  MODEL - Linked List
# ══════════════════════════════════════════════

class Task:
    """Represents a task stored in a linked list node."""
    def __init__(self, title, description=""):
        self.title       = title
        self.description = description
        self.completed   = False
        self.date        = datetime.now().strftime("%m/%d/%Y")

    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.title}"


class Node:
    """
    Node of the Simple Linked List.
    Stores a Task and a reference to the next Node.

        +--------+----------+
        |  task  |  next  --+--->  next Node (or None)
        +--------+----------+
    """
    def __init__(self, task):
        self.task = task      # data stored in this node
        self.next = None      # reference to the next node


class LinkedList:


    def __init__(self):
        self.head = None    # first node of the list
        self.size = 0

    def append(self, task):
        """Insert a new node at the end of the list."""
        new_node = Node(task)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1

    def remove(self, title):
        """Remove the first node whose task title matches."""
        if self.head is None:
            return False
        if self.head.task.title == title:
            self.head = self.head.next
            self.size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.task.title == title:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next
        return False

    def search(self, title):
        """Search a node by title. Returns the node or None."""
        current = self.head
        while current is not None:
            if current.task.title == title:
                return current
            current = current.next
        return None

    def get_all(self):
        """Return all tasks as a Python list."""
        tasks = []
        current = self.head
        while current is not None:
            tasks.append(current.task)
            current = current.next
        return tasks

    def clear(self):
        """Remove all nodes from the list."""
        self.head = None
        self.size = 0

    def structure(self):
        """Return a visual string representation of the linked list."""
        if self.head is None:
            return "HEAD -> None"
        nodes = []
        current = self.head
        while current is not None:
            nodes.append(current.task.title[:12])
            current = current.next
        return "HEAD -> " + " -> ".join(nodes) + " -> None"

    def __len__(self):
        return self.size


# ══════════════════════════════════════════════
#  VIEW - Graphical Interface
# ══════════════════════════════════════════════

class App(tk.Tk):
    """
    Main application window. Inherits from tk.Tk (OOP).
    Manages both the LinkedList model and the Tkinter GUI.
    """

    # color palette
    BG     = "#F0F4F8"
    PANEL  = "#FFFFFF"
    BLUE   = "#2563EB"
    GREEN  = "#16A34A"
    RED    = "#DC2626"
    GRAY   = "#6B7280"
    BORDER = "#E5E7EB"
    YELLOW = "#D97706"
    TXT    = "#111827"
    TXT2   = "#6B7280"

    def __init__(self):
        super().__init__()
        self.list = LinkedList()
        self._setup_window()
        self._build_ui()
        self._load_demo()
        self._refresh()

    # ── window setup ──────────────────────────────────────────────
    def _setup_window(self):
        self.title("Simple Linked List Workshop")
        self.geometry("700x580")
        self.configure(bg=self.BG)
        self.resizable(True, True)
        self.minsize(580, 460)
        self.update_idletasks()
        x = (self.winfo_screenwidth()  - 700) // 2
        y = (self.winfo_screenheight() - 580) // 2
        self.geometry(f"700x580+{x}+{y}")

    # ── build interface ───────────────────────────────────────────
    def _build_ui(self):

        # ── Title ──
        tk.Label(self,
                text="📋  Pending Task Manager",
                font=("Segoe UI", 16, "bold"),
                bg=self.BG, fg=self.TXT
                ).pack(pady=(18, 2))

        tk.Label(self,
                text="Data Structure: Simple Linked List  |  OOP + Tkinter",
                font=("Segoe UI", 9),
                bg=self.BG, fg=self.TXT2
                ).pack(pady=(0, 10))

        # ── Input form ──
        form = tk.Frame(self, bg=self.PANEL,
                        highlightthickness=1,
                        highlightbackground=self.BORDER)
        form.pack(fill="x", padx=24, pady=(0, 12))

        tk.Label(form, text="New task:",
                font=("Segoe UI", 10, "bold"),
                bg=self.PANEL, fg=self.TXT
                ).pack(anchor="w", padx=16, pady=(12, 4))

        row = tk.Frame(form, bg=self.PANEL)
        row.pack(fill="x", padx=16, pady=(0, 12))

        self.entry = tk.Entry(row,
                            font=("Segoe UI", 11),
                            relief="solid", bd=1,
                            fg=self.TXT)
        self.entry.pack(side="left", fill="x", expand=True,
                        ipady=6, padx=(0, 8))
        self.entry.bind("<Return>", lambda _: self._add())

        tk.Button(row, text="Add",
                font=("Segoe UI", 10, "bold"),
                bg=self.BLUE, fg="white",
                relief="flat", cursor="hand2",
                padx=20, pady=6,
                activebackground="#1D4ED8",
                command=self._add
                ).pack(side="left")

        # ── Task list ──
        tk.Label(self, text="Tasks in the list:",
                font=("Segoe UI", 10, "bold"),
                bg=self.BG, fg=self.TXT
                ).pack(anchor="w", padx=24, pady=(0, 4))

        list_frame = tk.Frame(self, bg=self.PANEL,
                            highlightthickness=1,
                            highlightbackground=self.BORDER)
        list_frame.pack(fill="both", expand=True, padx=24)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(list_frame,
                                font=("Segoe UI", 11),
                                bg=self.PANEL,
                                fg=self.TXT,
                                selectbackground=self.BLUE,
                                selectforeground="white",
                                relief="flat", bd=0,
                                activestyle="none",
                                yscrollcommand=scrollbar.set,
                                cursor="hand2")
        self.listbox.pack(fill="both", expand=True, padx=4, pady=4)
        scrollbar.config(command=self.listbox.yview)
        self.listbox.bind("<Double-Button-1>", lambda _: self._toggle())

        # ── Action buttons ──
        btn_frame = tk.Frame(self, bg=self.BG)
        btn_frame.pack(fill="x", padx=24, pady=10)

        tk.Button(btn_frame, text="✓  Complete",
                font=("Segoe UI", 10),
                bg=self.GREEN, fg="white",
                relief="flat", cursor="hand2",
                padx=14, pady=6,
                activebackground="#15803D",
                command=self._toggle
                ).pack(side="left", padx=(0, 6))

        tk.Button(btn_frame, text="✕  Delete",
                font=("Segoe UI", 10),
                bg=self.RED, fg="white",
                relief="flat", cursor="hand2",
                padx=14, pady=6,
                activebackground="#B91C1C",
                command=self._delete
                ).pack(side="left", padx=(0, 6))

        tk.Button(btn_frame, text="🗑  Clear all",
                font=("Segoe UI", 10),
                bg=self.GRAY, fg="white",
                relief="flat", cursor="hand2",
                padx=14, pady=6,
                activebackground="#4B5563",
                command=self._clear
                ).pack(side="left")

        # ── Counter ──
        self.lbl_count = tk.Label(self,
                                font=("Segoe UI", 9),
                                bg=self.BG, fg=self.TXT2)
        self.lbl_count.pack(anchor="w", padx=24)

        # ── Linked list structure ──
        self.lbl_structure = tk.Label(self,
                                    font=("Courier New", 8),
                                    bg=self.BG, fg=self.YELLOW,
                                    wraplength=660, anchor="w",
                                    
                                    justify="left")
        self.lbl_structure.pack(anchor="w", padx=24, pady=(2, 14))

    # ── actions ───────────────────────────────────────────────────
    def _add(self):
        title = self.entry.get().strip()
        if not title:
            messagebox.showwarning("Warning", "Please enter a task title.")
            return
        if self.list.search(title):
            messagebox.showwarning("Warning", "A task with that title already exists.")
            return
        self.list.append(Task(title))
        self.entry.delete(0, "end")
        self._refresh()

    def _toggle(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Select", "Click on a task first.")
            return
        tasks = self.list.get_all()
        task  = tasks[selection[0]]
        task.completed = not task.completed
        self._refresh()

    def _delete(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Select", "Click on a task first.")
            return
        tasks = self.list.get_all()
        task  = tasks[selection[0]]
        if messagebox.askyesno("Confirm", f"Delete '{task.title}'?"):
            self.list.remove(task.title)
            self._refresh()

    def _clear(self):
        if len(self.list) == 0:
            return
        if messagebox.askyesno("Confirm", "Delete ALL tasks?"):
            self.list.clear()
            self._refresh()

    # ── refresh view ──────────────────────────────────────────────
    def _refresh(self):
        self.listbox.delete(0, "end")
        tasks = self.list.get_all()

        for task in tasks:
            status = "✓" if task.completed else "○"
            text   = f"  {status}  {task.title}   ({task.date})"
            self.listbox.insert("end", text)
            if task.completed:
                idx = self.listbox.size() - 1
                self.listbox.itemconfig(idx, fg=self.GRAY)

        total     = len(self.list)
        done      = sum(1 for t in tasks if t.completed)
        pending   = total - done
        self.lbl_count.config(
            text=f"Total: {total}   Completed: {done}   Pending: {pending}"
        )
        self.lbl_structure.config(text=f"🔗  {self.list.structure()}")

    # ── demo data ─────────────────────────────────────────────────
    def _load_demo(self):
        demos = [
            "Design the database schema",
            "Implement the REST API",
            "Write unit tests",
            "Document the code",
            "Review pull requests",
        ]
        for title in demos:
            self.list.append(Task(title))
        # mark the first task as completed
        self.list.head.task.completed = True


# ══════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════

if __name__ == "__main__":
    app = App()
    app.mainloop()
