import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime
import random

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# --- In-memory database (slop tier) ---

users = {
    '0xmax': {
        'username': '0xmax',
        'name': 'Max Degen',
        'headline': 'DeFi degens | Solidity noob | GM enthusiast',
        'location': 'Metaverse, TX',
        'about': 'Full-time crypto degen. Part-time shitposter. Believer in the orange coin. Ask me about my portfolio (it\'s down 90%).',
        'profile_pic': 'https://api.dicebear.com/7.x/avataaars/svg?seed=0xmax',
        'banner': 'https://placehold.co/800x200/1a1a2e/e94560?text=WAGMI',
        'skills': {
            'Smart Contract Auditing': 42,
            'Discord Moderating': 99,
            'HODLing': 88,
            'Copying Trades': 15,
        },
        'experience': [
            {'title': 'Lead Degen', 'company': 'MoonFarm DAO', 'dates': '2023 - Present'},
            {'title': 'Junior Shitcoiner', 'company': 'RugPull Inc.', 'dates': '2021 - 2023'},
        ],
        'education': [{'school': 'University of YouTube', 'degree': "B.S. in 'Trust Me Bro'", 'year': '2021'}],
        'connections': 1337,
        'profile_completeness': 85,
    },
    'vitalik_fanboy': {
        'username': 'vitalik_fanboy',
        'name': 'Vitalik Stan',
        'headline': 'Ethereum maximalist | Layer 2 shill | ENS domain collector',
        'location': 'Zug, Switzerland',
        'about': 'I was at Devcon 3. I own an Ethereum hoodie. I think about blockchain while sleeping. My favorite number is 69420.',
        'profile_pic': 'https://api.dicebear.com/7.x/avataaars/svg?seed=vitalik',
        'banner': 'https://placehold.co/800x200/6272a4/50fa7b?text=ETH2.0+Soon',
        'skills': {
            'Solidity': 76,
            'Gas Optimization': 34,
            'Writing Medium Articles': 95,
            'Crypto Twitter': 100,
        },
        'experience': [{'title': 'Community Manager', 'company': 'ETHGlobal', 'dates': '2022 - Present'}],
        'education': [{'school': 'CryptoZombies', 'degree': "Certificate in 'Solidity for Beginners'", 'year': '2020'}],
        'connections': 420,
        'profile_completeness': 70,
    },
    'nft_queen': {
        'username': 'nft_queen',
        'name': 'NFT Queen',
        'headline': 'NFT collector | Pixel art connoisseur | Floor price watcher',
        'location': 'Decentraland, Plot 42',
        'about': 'I minted a Bored Ape in 2021 and still haven\'t sold. My PFP is my identity. I spend more on gas than on rent.',
        'profile_pic': 'https://api.dicebear.com/7.x/avataaars/svg?seed=nftqueen',
        'banner': 'https://placehold.co/800x200/ff79c6/44475a?text=Wen+Floor%3F',
        'skills': {
            'NFT Flipping': 82,
            'Discord Raiding': 60,
            'Alpha Leaks': 99,
            'Gas Warring': 45,
        },
        'experience': [{'title': 'NFT Advisor', 'company': 'PixelPunks DAO', 'dates': '2022 - Present'}],
        'education': [{'school': 'Rarible University', 'degree': "PhD in 'Right-Click Saving'", 'year': '2021'}],
        'connections': 888,
        'profile_completeness': 90,
    },
    'solana_boi': {
        'username': 'solana_boi',
        'name': 'Solana Bro',
        'headline': 'Solana maxi | Subsecond finality believer | To the moon!',
        'location': 'Miami, FL',
        'about': 'Ethereum is slow. Bitcoin is boomer. Solana is the future. I stake all my SOL and never sell. I also own a Solana phone (it\'s a brick).',
        'profile_pic': 'https://api.dicebear.com/7.x/avataaars/svg?seed=solanaboi',
        'banner': 'https://placehold.co/800x200/9945FF/14F195?text=Solana+Summer',
        'skills': {
            'Rust': 30,
            'Anchor Framework': 10,
            'FOMO': 100,
            'Bridge Hacking': 5,
        },
        'experience': [{'title': 'Solana Validator', 'company': 'Solana Foundation', 'dates': '2024 - Present'}],
        'education': [{'school': 'Solana Docs', 'degree': "Reading 'Getting Started' for 6 months", 'year': '2023'}],
        'connections': 250,
        'profile_completeness': 60,
    },
    'crypto_grandpa': {
        'username': 'crypto_grandpa',
        'name': 'Crypto Grandpa',
        'headline': 'Bitcoin OG | HODL since 2013 | I remember when BTC was $100',
        'location': 'Arizona, USA',
        'about': 'Back in my day, we mined Bitcoin on laptops. We didn\'t have these fancy DeFi protocols. We had Mt. Gox and we liked it. Get off my blockchain!',
        'profile_pic': 'https://api.dicebear.com/7.x/avataaars/svg?seed=grandpa',
        'banner': 'https://placehold.co/800x200/f1c40f/2c3e50?text=Bitcoin+Not+Banks',
        'skills': {
            'Bitcoin Mining (CPU)': 100,
            'Paper Wallet Creation': 80,
            'Complaining About Gas Fees': 99,
            'HODLing (10+ years)': 100,
        },
        'experience': [
            {'title': 'Bitcoin Maximalist', 'company': 'Self-Employed', 'dates': '2013 - Present'},
            {'title': 'Early Adopter', 'company': 'Silk Road (just browsing)', 'dates': '2011 - 2013'},
        ],
        'education': [{'school': 'BitcoinTalk Forums', 'degree': "PhD in 'To the Moon'", 'year': '2013'}],
        'connections': 500,
        'profile_completeness': 95,
    },
}

# Seed endorsements (list of dicts with skill, from_user, to_user)
endorsements = [
    {'skill': 'Smart Contract Auditing', 'from_user': 'vitalik_fanboy', 'to_user': '0xmax', 'timestamp': '2025-01-15T10:00:00Z'},
    {'skill': 'Discord Moderating', 'from_user': 'nft_queen', 'to_user': '0xmax', 'timestamp': '2025-01-16T12:30:00Z'},
    {'skill': 'HODLing', 'from_user': 'crypto_grandpa', 'to_user': '0xmax', 'timestamp': '2025-01-17T08:15:00Z'},
    {'skill': 'Solidity', 'from_user': '0xmax', 'to_user': 'vitalik_fanboy', 'timestamp': '2025-01-18T14:00:00Z'},
    {'skill': 'Writing Medium Articles', 'from_user': 'nft_queen', 'to_user': 'vitalik_fanboy', 'timestamp': '2025-01-19T09:45:00Z'},
    {'skill': 'Crypto Twitter', 'from_user': 'crypto_grandpa', 'to_user': 'vitalik_fanboy', 'timestamp': '2025-01-20T11:30:00Z'},
    {'skill': 'NFT Flipping', 'from_user': '0xmax', 'to_user': 'nft_queen', 'timestamp': '2025-01-21T16:00:00Z'},
    {'skill': 'Alpha Leaks', 'from_user': 'vitalik_fanboy', 'to_user': 'nft_queen', 'timestamp': '2025-01-22T07:00:00Z'},
    {'skill': 'FOMO', 'from_user': 'nft_queen', 'to_user': 'solana_boi', 'timestamp': '2025-01-23T18:30:00Z'},
    {'skill': 'Bitcoin Mining (CPU)', 'from_user': '0xmax', 'to_user': 'crypto_grandpa', 'timestamp': '2025-01-24T05:00:00Z'},
    {'skill': 'HODLing (10+ years)', 'from_user': 'solana_boi', 'to_user': 'crypto_grandpa', 'timestamp': '2025-01-25T20:00:00Z'},
]

# Seed jobs
jobs = [
    {'id': 1, 'title': 'Solidity Developer', 'company': 'MoonFarm DAO', 'chain': 'Ethereum', 'role': 'Developer', 'location': 'Remote', 'salary': '$150k - $200k (paid in ETH)', 'description': 'Write smart contracts that definitely won\'t get hacked. Experience with reentrancy attacks preferred.', 'posted_by': '0xmax', 'timestamp': '2025-01-10T09:00:00Z'},
    {'id': 2, 'title': 'Discord Moderator', 'company': 'PixelPunks DAO', 'chain': 'Solana', 'role': 'Community', 'location': 'Remote', 'salary': '$60k - $80k (paid in $PIXEL)', 'description': 'Ban scammers, post memes, keep the vibes high. Must be willing to work 24/7 because crypto never sleeps.', 'posted_by': 'nft_queen', 'timestamp': '2025-01-11T14:30:00Z'},
    {'id': 3, 'title': 'Community Manager', 'company': 'ETHGlobal', 'chain': 'Ethereum', 'role': 'Community', 'location': 'Remote', 'salary': '$90k - $120k (paid in USDC)', 'description': 'Manage our Discord, Twitter, and Telegram. Must know the difference between a rug pull and a legit project.', 'posted_by': 'vitalik_fanboy', 'timestamp': '2025-01-12T11:00:00Z'},
    {'id': 4, 'title': 'Rust Developer', 'company': 'Solana Foundation', 'chain': 'Solana', 'role': 'Developer', 'location': 'Remote', 'salary': '$180k - $250k (paid in SOL)', 'description': 'Build high-performance Solana programs. Must be okay with your code being forked every week.', 'posted_by': 'solana_boi', 'timestamp': '2025-01-13T08:45:00Z'},
    {'id': 5, 'title': 'Bitcoin Evangelist', 'company': 'Bitcoin Maxi Corp', 'chain': 'Bitcoin', 'role': 'Marketing', 'location': 'Remote', 'salary': '$70k - $90k (paid in BTC)', 'description': 'Convince people that Bitcoin is the only true crypto. Must hate Ethereum and everything else.', 'posted_by': 'crypto_grandpa', 'timestamp': '2025-01-14T16:20:00Z'},
]

# Seed posts (feed)
posts = [
    {'id': 1, 'author': '0xmax', 'content': 'Just deployed my first smart contract! It\'s a simple storage contract. I hope I didn\'t accidentally make it a honeypot. #Solidity #DeFi', 'likes': 12, 'comments': 3, 'timestamp': '2025-01-14T10:30:00Z'},
    {'id': 2, 'author': 'nft_queen', 'content': 'gm frens! New floor alert on PixelPunks. I\'m buying the dip. Who\'s with me? #NFT #WAGMI', 'likes': 45, 'comments': 8, 'timestamp': '2025-01-15T09:00:00Z'},
    {'id': 3, 'author': 'crypto_grandpa', 'content': 'Back in my day, we didn\'t have gas wars. We just sent 0.0001 BTC and it arrived in an hour. Kids these days with their instant transactions.', 'likes': 88, 'comments': 15, 'timestamp': '2025-01-16T07:00:00Z'},
    {'id': 4, 'author': 'vitalik_fanboy', 'content': 'I just wrote a 10,000 word Medium article about why Ethereum is the future of money. Please clap. #ETH #Layer2', 'likes': 23, 'comments': 4, 'timestamp': '2025-01-17T12:00:00Z'},
    {'id': 5, 'author': 'solana_boi', 'content': 'Solana is faster than your internet connection. Just saying. #Solana #Speed', 'likes': 34, 'comments': 6, 'timestamp': '2025-01-18T15:45:00Z'},
]

# In-memory next IDs
next_job_id = 6
next_post_id = 6

# Current logged-in user (simulated)
def get_current_user():
    return session.get('username', '0xmax')

# --- Routes ---

@app.route('/')
def index():
    current = get_current_user()
    user = users.get(current, users['0xmax'])
    feed_posts = sorted(posts, key=lambda p: p['timestamp'], reverse=True)
    # Recommendations
    recommendations = [
        "People in your network are learning Solidity",
        "3 people endorsed you for 'HODLing' last week",
        "Your profile is 85% complete — add a banner image!",
        "GM! You have 5 new connection requests",
        "Trending skill in your network: 'Discord Moderating'",
    ]
    return render_template('index.html', user=user, posts=feed_posts, recommendations=recommendations, users=users)

@app.route('/profile/<username>')
def profile(username):
    current = get_current_user()
    user = users.get(username)
    if not user:
        flash('User not found', 'error')
        return redirect(url_for('index'))
    # Compute endorsement counts for each skill
    skill_endorsements = {skill: 0 for skill in user['skills']}
    for e in endorsements:
        if e['to_user'] == username:
            if e['skill'] in skill_endorsements:
                skill_endorsements[e['skill']] += 1
    # Also add the base skill count
    for skill in user['skills']:
        skill_endorsements[skill] += user['skills'][skill]
    return render_template('profile.html', user=user, current_user=current, skill_endorsements=skill_endorsements, endorsements=endorsements, users=users)

@app.route('/endorse', methods=['POST'])
def endorse():
    current = get_current_user()
    target_username = request.form.get('username')
    skill = request.form.get('skill')
    if target_username and skill and target_username in users and skill in users[target_username]['skills']:
        # Prevent self-endorsement (for realism)
        if current == target_username:
            flash("You can't endorse yourself. That's not how LinkedIn works, bro.", 'warning')
            return redirect(url_for('profile', username=target_username))
        endorsements.append({
            'skill': skill,
            'from_user': current,
            'to_user': target_username,
            'timestamp': datetime.utcnow().isoformat() + 'Z'
        })
        flash(f"You endorsed {users[target_username]['name']} for '{skill}'!", 'success')
    else:
        flash('Invalid endorsement', 'error')
    return redirect(url_for('profile', username=target_username))

@app.route('/jobs')
def jobs_page():
    current = get_current_user()
    chain_filter = request.args.get('chain', 'All')
    role_filter = request.args.get('role', 'All')
    filtered = jobs
    if chain_filter != 'All':
        filtered = [j for j in filtered if j['chain'] == chain_filter]
    if role_filter != 'All':
        filtered = [j for j in filtered if j['role'] == role_filter]
    chains = list(set(j['chain'] for j in jobs))
    roles = list(set(j['role'] for j in jobs))
    return render_template('jobs.html', jobs=filtered, chains=chains, roles=roles, current_chain=chain_filter, current_role=role_filter, users=users)

@app.route('/post_job', methods=['POST'])
def post_job():
    global next_job_id
    current = get_current_user()
    title = request.form.get('title')
    company = request.form.get('company')
    chain = request.form.get('chain')
    role = request.form.get('role')
    location = request.form.get('location')
    salary = request.form.get('salary')
    description = request.form.get('description')
    if title and company and chain and role:
        jobs.append({
            'id': next_job_id,
            'title': title,
            'company': company,
            'chain': chain,
            'role': role,
            'location': location or 'Remote',
            'salary': salary or 'Unpaid (paid in exposure)',
            'description': description or 'No description provided.',
            'posted_by': current,
            'timestamp': datetime.utcnow().isoformat() + 'Z'
        })
        next_job_id += 1
        flash('Job posted! May the crypto gods bless your hiring.', 'success')
    else:
        flash('Title, company, chain, and role are required.', 'error')
    return redirect(url_for('jobs_page'))

@app.route('/post', methods=['POST'])
def create_post():
    global next_post_id
    current = get_current_user()
    content = request.form.get('content')
    if content:
        posts.append({
            'id': next_post_id,
            'author': current,
            'content': content,
            'likes': 0,
            'comments': 0,
            'timestamp': datetime.utcnow().isoformat() + 'Z'
        })
        next_post_id += 1
        flash('Post shared! Your network will see it in 5... 4... 3...', 'success')
    else:
        flash('Post content cannot be empty.', 'error')
    return redirect(url_for('index'))

@app.route('/like/<int:post_id>', methods=['POST'])
def like_post(post_id):
    for post in posts:
        if post['id'] == post_id:
            post['likes'] += 1
            flash('Liked! (You can only like once in this parody, but who\'s counting?)', 'success')
            break
    return redirect(url_for('index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        if username in users:
            session['username'] = username
            flash(f'Welcome back, {users[username]["name"]}! GM!', 'success')
            return redirect(url_for('index'))
        else:
            flash('User not found. Try: 0xmax, vitalik_fanboy, nft_queen, solana_boi, or crypto_grandpa', 'error')
    return render_template('login.html', users=list(users.keys()))

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('You have logged out. Your crypto portfolio is still down.', 'info')
    return redirect(url_for('login'))

@app.route('/inbox')
def inbox():
    current = get_current_user()
    # Fake recruiter messages
    messages = [
        {'from': 'Recruiter Bot 9000', 'subject': 'GM! Amazing opportunity!', 'body': 'Hey! Saw your profile. We\'re looking for a 
# tweak
