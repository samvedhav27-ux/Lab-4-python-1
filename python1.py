import numpy as np

n = int(input("Enter number of elements: "))

numbers = list(map(int, input("Enter the numbers separated by spaces: ").split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

print("Elements at odd indices:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)