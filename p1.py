from functools import reduce

# Employee Data
employees = [
    {"name": "Aman", "salary": 30000, "rating": 85},
    {"name": "Rahul", "salary": 45000, "rating": 75},
    {"name": "Priya", "salary": 50000, "rating": 90},
    {"name": "Neha", "salary": 40000, "rating": 82},
    {"name": "Rohit", "salary": 35000, "rating": 65}
]

# 1. Increase salary by 10% using map()
updated_salary = list(map(
    lambda emp: {
        "name": emp["name"],
        "salary": emp["salary"] * 1.10,
        "rating": emp["rating"]
    },
    employees
))

print("Updated Salaries:")
for emp in updated_salary:
    print(emp)

# 2. Filter employees having rating >= 80
high_performance = list(filter(lambda emp: emp["rating"] >= 80, employees))

print("\nHigh Performance Employees:")
for emp in high_performance:
    print(emp)

# 3. Count of high-performance employees
count = len(high_performance)
print("\nCount =", count)

# 4. Total extra salary (10% increment only) using reduce()
total_extra = reduce(
    lambda total, emp: total + (emp["salary"] * 0.10),
    high_performance,
    0
)

print("Total Extra Salary =", total_extra)

# 5. Average extra salary
average_extra = total_extra / count if count > 0 else 0
print("Average Extra Salary =", average_extra)