# 1
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
numbers = [n for n in numbers if n % 2 != 0]
print(numbers)


# 2
my_list = [10, 20, 30, 40]
if my_list:
    del my_list[0]
print(my_list)


# 3
my_list = ['a', 'b', 'c', 'd']
if my_list:
    last = my_list.pop()
    print(last)


# 4
letters = ['A', 'B', 'C', 'D']
if len(letters) > 1:
    removed = letters.pop(1)
    print(removed)


# 5
my_list = [100, 200, 300, 400, 500]
index = int(input("Indeks kiriting: "))
if my_list and 0 <= index < len(my_list):
    removed = my_list.pop(index)
    print(removed)
