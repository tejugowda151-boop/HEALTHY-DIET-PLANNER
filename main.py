import tkinter as tk
from tkinter import ttk

# Diet plan data
diet_plan = {
    "Monday": {"Breakfast": "Banana, Oats and Almonds", "Lunch": "Brown Rice, Spinach Curry and Chickpea Salad", "Snack": "Apple and Sprouts Salad", "Dinner": "Chapati with Mixed Vegetable Curry"},
    "Tuesday": {"Breakfast": "Papaya and Boiled Green Gram", "Lunch": "Vegetable Khichdi with Carrot Salad", "Snack": "Orange and Roasted Peanuts", "Dinner": "Roti with Spinach Dal"},
    "Wednesday": {"Breakfast": "Apple, Oats and Sprouts", "Lunch": "Lemon Rice with Vegetable Salad", "Snack": "Banana and Coconut Water", "Dinner": "Chapati with Green Gram Curry"},
    "Thursday": {"Breakfast": "Fruit Bowl and Sprouted Chickpeas", "Lunch": "Brown Rice with Drumstick Sambar and Greens", "Snack": "Guava and Nuts", "Dinner": "Vegetable Soup and Chapati"},
    "Friday": {"Breakfast": "Fruit Salad with Yogurt", "Lunch": "Vegetable Biryani with Cucumber Salad", "Snack": "Apple and Roasted Chickpeas", "Dinner": "Roti with Spinach Dal"},
    "Saturday": {"Breakfast": "Banana Smoothie and Oats", "Lunch": "Rice with Mixed Vegetable Curry and Greens", "Snack": "Papaya and Sprouts", "Dinner": "Chapati with Carrot and Beans Curry"},
    "Sunday": {"Breakfast": "Fruit Bowl (Apple, Banana, Papaya)", "Lunch": "Brown Rice with Vegetable Dal and Salad", "Snack": "Orange Juice and Peanuts", "Dinner": "Light Vegetable Soup and Roti"}
}

def show_diet():
    day = day_var.get()
    meal = meal_var.get()
    if day and meal:
        result = diet_plan[day][meal]
        result_label.config(text=f"✨ {meal} Plan ✨\n\n{result}", fg="#1B5E20")
    else:
        result_label.config(text="⚠️ Please select both options!", fg="#E74C3C")

def clear_fields():
    day_var.set("")
    meal_var.set("")
    result_label.config(text="Your plan will appear here...", fg="#7F8C8D")

# --- UI Setup ---
window = tk.Tk()
window.title("Healthy Diet Planner Pro")
window.attributes('-fullscreen', True) 
window.configure(bg="#FDF5E6") 

# --- Header ---
header = tk.Frame(window, bg="#1B5E20", pady=40) 
header.pack(fill="x")
tk.Label(header, text="🥗 HEALTHY DIET PLANNER", font=("Verdana", 45, "bold"), 
         bg="#1B5E20", fg="white").pack()

# --- Main Card ---
card_bg = "#FFF8DC"
main_container = tk.Frame(window, bg=card_bg, padx=50, pady=40, 
                          highlightthickness=2, highlightbackground="#D2B48C")
main_container.place(relx=0.5, rely=0.6, anchor="center")

tk.Label(main_container, text="PLAN YOUR MEAL", font=("Verdana", 24, "bold"), 
         bg=card_bg, fg="#1B5E20").grid(row=0, column=0, columnspan=2, pady=(0, 25))

# Style for Dropdowns
style = ttk.Style()
style.theme_use('clam')
style.configure("TCombobox", font=("Verdana", 16))

# Dropdowns
tk.Label(main_container, text="Choose Day:", font=("Verdana", 14, "bold"), 
         bg=card_bg, fg="#5D4037").grid(row=1, column=0, sticky="e", pady=10)
day_var = tk.StringVar()
day_menu = ttk.Combobox(main_container, textvariable=day_var, font=("Verdana", 16), width=20, state="readonly")
day_menu['values'] = list(diet_plan.keys())
day_menu.grid(row=1, column=1, padx=(15, 0), pady=10, sticky="w")

tk.Label(main_container, text="Choose Meal:", font=("Verdana", 14, "bold"), 
         bg=card_bg, fg="#5D4037").grid(row=2, column=0, sticky="e", pady=10)
meal_var = tk.StringVar()
meal_menu = ttk.Combobox(main_container, textvariable=meal_var, font=("Verdana", 16), width=20, state="readonly")
meal_menu['values'] = ("Breakfast", "Lunch", "Snack", "Dinner")
meal_menu.grid(row=2, column=1, padx=(15, 0), pady=10, sticky="w")

# Buttons
btn_frame = tk.Frame(main_container, bg=card_bg)
btn_frame.grid(row=3, column=0, columnspan=2, pady=25)

tk.Button(btn_frame, text="GENERATE PLAN", command=show_diet, font=("Verdana", 14, "bold"), 
          bg="#27AE60", fg="white", activebackground="#219150", cursor="hand2", 
          bd=0, padx=25, pady=10).pack(side="left", padx=10)

tk.Button(btn_frame, text="CLEAR", command=clear_fields, font=("Verdana", 14, "bold"), 
          bg="#7F8C8D", fg="white", activebackground="#707B7C", cursor="hand2", 
          bd=0, padx=25, pady=10).pack(side="left", padx=10)

# Result Area
result_label = tk.Label(main_container, text="Your plan will appear here...", 
                        font=("Verdana", 16, "italic bold"), 
                        bg="#E8F5E9", 
                        fg="#7F8C8D",
                        wraplength=550, justify="center", relief="flat", 
                        padx=20, pady=30, highlightthickness=2, highlightbackground="#A5D6A7")
result_label.grid(row=4, column=0, columnspan=2, sticky="ew")

# Footer
tk.Label(window, text="Fresh Food • Healthy Mind • Happy Life", font=("Verdana", 12), 
         bg="#FDF5E6", fg="#27AE60").pack(side="bottom", pady=20)

# --- FINAL EXIT BUTTON (Placed at the end to ensure visibility) ---
exit_btn = tk.Button(window, text=" EXIT ", command=window.destroy, 
                     font=("Verdana", 14, "bold"), 
                     bg="#AC0F0F", fg="white",          
                     activebackground="#C90606",        
                     activeforeground="white",
                     bd=2, relief="raised", 
                     padx=20, pady=10, cursor="hand2")
# Positioned exactly in the bottom right corner
exit_btn.place(relx=0.98, rely=0.95, anchor="se")

window.mainloop()