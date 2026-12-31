# how to use the library of 'NumPy'
import numpy as np

print("-- No.1 --")
a1 = np.arange(6).reshape(2, 3)
print(a1)
# output: '[[0 1 2]
#           [3 4 5]]'
print()

print("-- No.2 --")
a2 = np.array([[1, 2], [3, 4], [5, 6]])
print(a2.shape)
# output: '(3, 2)'
print()

print("-- No.3 --")
a3_1 = np.array([[1, 2], [3, 4]])
a3_2 = np.array([10, 20])
print(a3_1 + a3_2)
# a3_2 -> ([[10, 20], [10, 20]]) -> 自動で補われる
# [1 + 10, 2 + 20] -> [11, 22]
# [3 + 10, 4 + 20] -> [13, 24]
# output: '[[11 22]
#           [13 24]]'
print()

print("-- No.4 --")
a4 = np.array([10, 20, 30, 40, 50])
print(a4[-2:])
# 負のインデックス、一番後ろから'-1'
# -> '-2'から始まり、終了位置が省略されている為、配列の最後まで含めて出力
# output: '[40 50]'
print(a4[1:2])
# インデックス1以上2未満までの要素を出力する
# output: '[20]'
print()

print("-- No.5 --")
a5 = np.array([[1, 5, 2], [8, 3, 4]])
# print(a5)
print(a5.max(axis=1))
# -> 横方向([]の配列ごと)の最大値
# output: '[5 8]'
print(a5.max(axis=0))
# -> 縦方向の最大値
# output: '[8 5 4]'
print()