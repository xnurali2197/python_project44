class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display_details(self):
        print(f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}")


class EmployeeManagement:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee_name):
        for employee in self.employees:
            if employee.name == employee_name:
                self.employees.remove(employee)
                print(f"Employee {employee_name} removed successfully")
                return
        print(f"Employee {employee_name} not found")

    def update_employee(self, employee_name, new_name=None, new_age=None, new_salary=None):
        for employee in self.employees:
            if employee.name == employee_name:
                if new_name:
                    employee.name = new_name
                if new_age:
                    employee.age = new_age
                if new_salary:
                    employee.salary = new_salary
                print(f"Employee {employee_name} updated successfully")
                return
        print(f"Employee {employee_name} not found")

    def display_all_employees(self):
        for employee in self.employees:
            employee.display_details()

    def search_employee(self, employee_name):
        for employee in self.employees:
            if employee.name == employee_name:
                employee.display_details()
                return
        print(f"Employee {employee_name} not found")


def main():
    emp_mgmt = EmployeeManagement()
    while True:
        print("1. Add Employee")
        print("2. Remove Employee")
        print("3. Update Employee")
        print("4. Display All Employees")
        print("5. Search Employee")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter employee name: ")
            age = int(input("Enter employee age: "))
            salary = float(input("Enter employee salary: "))
            employee = Employee(name, age, salary)
            emp_mgmt.add_employee(employee)
        elif choice == "2":
            employee_name = input("Enter employee name: ")
            emp_mgmt.remove_employee(employee_name)
        elif choice == "3":
            employee_name = input("Enter employee name: ")
            new_name = input("Enter new name (optional): ")
            new_age = input("Enter new age (optional): ")
            new_salary = input("Enter new salary (optional): ")
            new_name = new_name if new_name else None
            new_age = int(new_age) if new_age else None
            new_salary = float(new_salary) if new_salary else None
            emp_mgmt.update_employee(employee_name, new_name, new_age, new_salary)
        elif choice == "4":
            emp_mgmt.display_all_employees()
        elif choice == "5":
            employee_name = input("Enter employee name: ")
            emp_mgmt.search_employee(employee_name)
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()