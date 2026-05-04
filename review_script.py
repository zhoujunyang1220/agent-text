import subprocess
from github import Github
import os

# 使用Pylint审查代码
def run_pylint(file_path):
    result = subprocess.run(['pylint', file_path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.decode('utf-8')

# 获取GitHub仓库和PR信息
def get_github_repo():
    g = Github("YOUR_GITHUB_TOKEN")  # 使用GitHub Token进行身份验证
    repo = g.get_repo("yourusername/yourrepository")
    return repo

# 获取PR中修改的文件
def get_changed_files(pr):
    files = pr.get_files()
    changed_files = [file.filename for file in files]
    return changed_files

# 自动审查PR中的所有修改文件
def review_pr(pr):
    repo = get_github_repo()
    changed_files = get_changed_files(pr)
    report = ""

    # 逐个文件进行审查
    for file in changed_files:
        if file.endswith('.py'):  # 仅审查Python文件
            report += f"审查文件: {file}\n"
            report += run_pylint(file)  # 获取Pylint审查结果
            report += "\n" + "="*50 + "\n"

    return report

# 提交审查结果到PR
def submit_review(pr, report):
    pr.create_review(body=report, event='COMMENT')

if __name__ == "__main__":
    repo = get_github_repo()
    pr = repo.get_pull(1)  # 获取PR编号为1的PR
    report = review_pr(pr)  # 获取审查报告
    submit_review(pr, report)  # 将审查报告提交到PR中
