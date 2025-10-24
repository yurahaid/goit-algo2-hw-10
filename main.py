from dataclasses import dataclass


@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set[str]
    assigned_subjects: set[str] = None

    def __post_init__(self):
        if self.assigned_subjects is None:
            self.assigned_subjects = set()

def create_schedule(subjects, teachers: list[Teacher]) -> list[Teacher]:
    result = []
    remaining_subjects = subjects.copy()
    available_teachers = teachers.copy()

    while remaining_subjects and available_teachers:
        selected_teacher: Teacher|None = None
        selected_coverage = 0
        for teacher in available_teachers:
            coverage = len(teacher.can_teach_subjects.intersection(remaining_subjects))

            if coverage == 0:
                continue

            if selected_teacher is None or \
                coverage > selected_coverage or \
                (coverage == selected_coverage and teacher.age < selected_teacher.age):
                selected_teacher = teacher
                selected_coverage = coverage

                continue

        if selected_teacher is not None:
            selected_teacher.assigned_subjects = selected_teacher.can_teach_subjects.intersection(remaining_subjects)
            remaining_subjects = remaining_subjects.difference(selected_teacher.assigned_subjects)
            result.append(selected_teacher)
            available_teachers.remove(selected_teacher)

        if selected_teacher is None:
            break

    return result

if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    # Створення списку викладачів
    teachers = [
            Teacher('Олександр', 'Іваненко', 40, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
            Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
            Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
            Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
            Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
        ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
