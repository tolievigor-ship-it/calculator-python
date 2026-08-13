def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка! Введите число.")

def calculate(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b
    else:
        return "Неизвестное действие"

def main():
    print("=== КАЛЬКУЛЯТОР ===")
    while True:
        print("\n1 - Вычислить")
        print("2 - Выйти")
        choice = input("Выберите пункт: ")
        
        if choice == "2":
            print("До свидания!")
            break
        elif choice != "1":
            print("Неверный пункт. Попробуйте снова.")
            continue
        
        a = get_number("Первое число: ")
        op = input("Действие (+, -, *, /): ")
        b = get_number("Второе число: ")
        
        result = calculate(a, op, b)
        print("Результат:", result)

if __name__ == "__main__":
    main()
