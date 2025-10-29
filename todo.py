import os
from datetime import datetime

class TodoList:
    def __init__(self, filename="tasks.txt"):
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from file when program starts."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, "r") as file:
                    tasks = [line.strip() for line in file.readlines()]
                return tasks
            else:
                return []
        except Exception as e:
            print(f"❌ Error loading tasks: {e}")
            return []
    
    def save_tasks(self):
        """Save tasks to file."""
        try:
            with open(self.filename, "w") as file:
                for task in self.tasks:
                    file.write(task + "\n")
        except Exception as e:
            print(f"❌ Error saving tasks: {e}")
    
    def display_tasks(self):
        """Displays all tasks with beautiful formatting."""
        if not self.tasks:
            print("\n" + "="*50)
            print("📭 NO TASKS AVAILABLE")
            print("="*50)
            print("🌟 Start by adding some tasks to get organized!")
            print("="*50)
            return
        
        print("\n" + "="*60)
        print(f"{'📝 YOUR TO-DO LIST':^60}")
        print("="*60)
        
        completed_count = 0
        for index, task in enumerate(self.tasks, start=1):
            if task.startswith("[✓] "):
                status = "✅"
                completed_count += 1
                task_display = task[4:]  # Remove "[✓] " prefix
            else:
                status = "⏳"
                task_display = task
            
            print(f"{index:2d}. [{status}] {task_display}")
        
        print("="*60)
        total_tasks = len(self.tasks)
        pending_count = total_tasks - completed_count
        print(f"📊 Progress: {completed_count}/{total_tasks} completed "
              f"({completed_count/total_tasks*100:.1f}%)")
        
        if pending_count > 0:
            print(f"🎯 Pending: {pending_count} task(s) remaining")
        else:
            print("🎉 All tasks completed! Excellent work! 🏆")
    
    def add_task(self):
        """Adds a new task to the list."""
        print("\n" + "="*40)
        print("➕ ADD NEW TASK")
        print("="*40)
        
        task = input("✏️  Enter a new task: ").strip()
        
        if not task:
            print("❌ Task cannot be empty! Please enter a valid task.")
            return
        
        # Add timestamp for new tasks
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        task_with_time = f"{task} (Added: {timestamp})"
        
        self.tasks.append(task_with_time)
        self.save_tasks()
        
        print(f"✅ Task '{task}' added successfully!")
    
    def remove_task(self):
        """Removes a task from the list."""
        if not self.tasks:
            print("📭 No tasks available to remove.")
            return
        
        self.display_tasks()
        
        try:
            task_num = int(input("\n🗑️  Enter the task number to remove: "))
            if 1 <= task_num <= len(self.tasks):
                removed_task = self.tasks[task_num - 1]
                # Clean the task name for display (remove timestamp)
                clean_task = removed_task.split(" (Added:")[0]
                
                del self.tasks[task_num - 1]
                self.save_tasks()
                
                print(f"✅ Task '{clean_task}' removed successfully!")
            else:
                print("❌ Invalid task number! Please enter a valid number.")
        except ValueError:
            print("❌ Please enter a valid number!")
    
    def mark_task_complete(self):
        """Mark a task as completed."""
        if not self.tasks:
            print("📭 No tasks available to mark as complete.")
            return
        
        self.display_tasks()
        
        try:
            task_num = int(input("\n✅ Enter the task number to mark as complete: "))
            if 1 <= task_num <= len(self.tasks):
                task = self.tasks[task_num - 1]
                
                if task.startswith("[✓] "):
                    print("ℹ️  This task is already completed!")
                    return
                
                # Add completion timestamp
                completion_time = datetime.now().strftime("%Y-%m-%d %H:%M")
                completed_task = f"[✓] {task} (Completed: {completion_time})"
                self.tasks[task_num - 1] = completed_task
                self.save_tasks()
                
                clean_task = task.split(" (Added:")[0]
                print(f"✅ Task '{clean_task}' marked as completed! 🎉")
            else:
                print("❌ Invalid task number!")
        except ValueError:
            print("❌ Please enter a valid number!")
    
    def mark_task_incomplete(self):
        """Mark a completed task as incomplete."""
        if not self.tasks:
            print("📭 No tasks available.")
            return
        
        # Show only completed tasks
        completed_tasks = [i for i, task in enumerate(self.tasks) if task.startswith("[✓] ")]
        
        if not completed_tasks:
            print("📭 No completed tasks found.")
            return
        
        print("\n✅ COMPLETED TASKS:")
        for idx, task_index in enumerate(completed_tasks, 1):
            task = self.tasks[task_index]
            clean_task = task[4:].split(" (Added:")[0]  # Remove "[✓] " and get original task
            print(f"   {idx}. {clean_task}")
        
        try:
            task_num = int(input("\n🔄 Enter the task number to mark as incomplete: "))
            if 1 <= task_num <= len(completed_tasks):
                actual_index = completed_tasks[task_num - 1]
                original_task = self.tasks[actual_index][4:]  # Remove "[✓] "
                # Remove completion timestamp but keep addition timestamp
                if " (Completed:" in original_task:
                    original_task = original_task.split(" (Completed:")[0]
                
                self.tasks[actual_index] = original_task
                self.save_tasks()
                
                clean_task = original_task.split(" (Added:")[0]
                print(f"🔄 Task '{clean_task}' marked as incomplete.")
            else:
                print("❌ Invalid task number!")
        except ValueError:
            print("❌ Please enter a valid number!")
    
    def clear_all_tasks(self):
        """Clear all tasks from the list."""
        if not self.tasks:
            print("📭 No tasks to clear.")
            return
        
        self.display_tasks()
        confirm = input("\n❌ Are you sure you want to clear ALL tasks? (y/n): ").lower()
        
        if confirm == 'y':
            self.tasks.clear()
            self.save_tasks()
            print("✅ All tasks cleared! Fresh start! 🌟")
        else:
            print("✅ Operation cancelled.")
    
    def search_tasks(self):
        """Search for tasks containing specific keywords."""
        if not self.tasks:
            print("📭 No tasks available to search.")
            return
        
        keyword = input("\n🔍 Enter keyword to search: ").strip().lower()
        
        if not keyword:
            print("❌ Please enter a keyword to search.")
            return
        
        matching_tasks = []
        for index, task in enumerate(self.tasks):
            clean_task = task.replace("[✓] ", "")  # Remove completion marker for search
            if keyword in clean_task.lower():
                matching_tasks.append((index, task))
        
        if not matching_tasks:
            print(f"🔍 No tasks found containing '{keyword}'")
            return
        
        print(f"\n📋 Tasks containing '{keyword}':")
        print("="*50)
        for idx, (original_index, task) in enumerate(matching_tasks, 1):
            if task.startswith("[✓] "):
                status = "✅"
                task_display = task[4:]
            else:
                status = "⏳"
                task_display = task
            
            print(f"{idx}. [{status}] {task_display}")
    
    def show_statistics(self):
        """Show statistics about tasks."""
        if not self.tasks:
            print("📭 No tasks available for statistics.")
            return
        
        total_tasks = len(self.tasks)
        completed_tasks = sum(1 for task in self.tasks if task.startswith("[✓] "))
        pending_tasks = total_tasks - completed_tasks
        completion_rate = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
        
        print("\n" + "="*50)
        print("📈 TASK STATISTICS")
        print("="*50)
        print(f"📊 Total Tasks: {total_tasks}")
        print(f"✅ Completed: {completed_tasks}")
        print(f"⏳ Pending: {pending_tasks}")
        print(f"📈 Completion Rate: {completion_rate:.1f}%")
        
        # Progress bar
        bar_length = 30
        filled_length = int(bar_length * completed_tasks // total_tasks)
        bar = "█" * filled_length + "░" * (bar_length - filled_length)
        print(f"📊 Progress: [{bar}] {completion_rate:.1f}%")
        
        if completion_rate == 100:
            print("🎉 Outstanding! All tasks completed! 🏆")
        elif completion_rate >= 75:
            print("👍 Great progress! Keep going!")
        elif completion_rate >= 50:
            print("💪 Good work! You're halfway there!")
        else:
            print("🚀 Let's get started! You can do it!")
        print("="*50)

def main():
    """Main function to run the To-Do List application."""
    todo = TodoList()
    
    print("\n" + "="*60)
    print(f"{'🎯 WELCOME TO SMART TO-DO LIST':^60}")
    print("="*60)
    print("🌟 Stay organized and productive! 🌟")
    
    while True:
        print("\n" + "="*50)
        print("📋 MAIN MENU")
        print("="*50)
        print("1. 📝 View All Tasks")
        print("2. ➕ Add New Task")
        print("3. ✅ Mark Task as Complete")
        print("4. 🔄 Mark Task as Incomplete")
        print("5. 🗑️  Remove Task")
        print("6. 🔍 Search Tasks")
        print("7. 📈 View Statistics")
        print("8. 🧹 Clear All Tasks")
        print("9. 🚪 Exit")
        print("-"*50)
        
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == "1":
            todo.display_tasks()
        elif choice == "2":
            todo.add_task()
        elif choice == "3":
            todo.mark_task_complete()
        elif choice == "4":
            todo.mark_task_incomplete()
        elif choice == "5":
            todo.remove_task()
        elif choice == "6":
            todo.search_tasks()
        elif choice == "7":
            todo.show_statistics()
        elif choice == "8":
            todo.clear_all_tasks()
        elif choice == "9":
            print("\n" + "="*50)
            print("🙏 Thank you for using Smart To-Do List!")
            print("👋 Stay productive! Goodbye! 😊")
            print("="*50)
            break
        else:
            print("❌ Invalid choice! Please enter a number between 1-9.")

# Demo function to show sample usage
def demo_todo_list():
    """Demonstrate the To-Do List with sample data."""
    print("\n" + "="*60)
    print(f"{'🧪 TO-DO LIST DEMONSTRATION':^60}")
    print("="*60)
    
    todo = TodoList("demo_tasks.txt")
    
    # Add some sample tasks
    sample_tasks = [
        "Complete Python project",
        "Buy groceries",
        "Study for exams",
        "Call dentist for appointment",
        "Read programming book"
    ]
    
    print("📥 Adding sample tasks...")
    for task in sample_tasks:
        todo.tasks.append(task)
    
    # Mark one task as complete
    todo.tasks[1] = "[✓] " + todo.tasks[1]
    
    todo.display_tasks()
    todo.show_statistics()
    
    # Clean up demo file
    if os.path.exists("demo_tasks.txt"):
        os.remove("demo_tasks.txt")

if __name__ == "__main__":
    print("Choose mode:")
    print("1. 🚀 Run Main Application")
    print("2. 🧪 See Demo")
    
    try:
        mode = input("Enter choice (1-2): ").strip()
        
        if mode == "1":
            main()
        elif mode == "2":
            demo_todo_list()
            print("\n🎯 Demo completed! Would you like to run the main application?")
            run_main = input("Run main application? (y/n): ").lower()
            if run_main == 'y':
                main()
        else:
            print("Invalid choice! Running main application...")
            main()
            
    except KeyboardInterrupt:
        print("\n\n👋 Program terminated by user. Goodbye!")