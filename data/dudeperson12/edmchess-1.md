# DudePerson12/EDMChess-1

## Resumen

EBM-Chess1 es un modelo experimental de política de ajedrez basado en energía condicional, desarrollado por el usuario DudePerson12. Con apenas 313.703 parámetros, una CNN residual puntúa cada movimiento legal y la inferencia selecciona el de menor energía (mayor puntuación). No ejecuta Stockfish ni realiza búsqueda anticipada durante la inferencia; la legalidad de movimientos se comprueba con python-chess.

El modelo se entrenó mediante imitación supervisada sobre posiciones de Lichess y se afinó con actualizaciones de política por gradiente basadas en rankings de Stockfish 17.1. Su relevancia es principalmente académica y experimental: demuestra que una red minúscula puede predecir movimientos legales razonables en ajedrez, aunque con limitaciones claras frente a motores de búsqueda.

Se distribuye en formato safetensors con dos checkpoints: uno de imitación escalada (recomendado) y otro con ranking energético adicional. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual condicional (energy-based model) |
| Parametros totales | 313.703 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin pérdida) |
| Idiomas soportados | no disponible (dominio ajedrez) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y `scaled-energy.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual pequeña que recibe una posición de ajedrez y asigna una puntuación (energía negativa) a cada movimiento legal. La inferencia elige el movimiento de menor energía sin búsqueda ni lookahead. La comprobación de legalidad se delega en python-chess.

El entrenamiento partió de una ejecución previa de imitación de 2.200 actualizaciones. La fase de escalado usó 663.762 posiciones supervisadas y un conjunto de 63.932 posiciones clasificadas por motor (55.000 entradas de Lichess Cloud Evaluation y 8.932 posiciones frescas de Stockfish 17.1 a Skill Level 20 con 24.000 nodos por búsqueda). Las actualizaciones de política por gradiente usan recompensas pre-puntuadas de candidatos, no auto-juego completo. El escalado se ejecutó en dos GPU Kaggle Tesla T4 con gradientes sincronizados y duró aproximadamente 4 minutos y 30 segundos tras la preparación de datos.

## Capacidades

- Predicción de movimientos legales de ajedrez a partir de una posición dada.
- Puntuación de candidatos mediante energía condicional (selección del movimiento de menor energía).
- Integración con python-chess para validación de legalidad.
- Dos checkpoints disponibles: imitación escalada (recomendado) y ranking energético adicional.
- No incluye búsqueda, lookahead ni motor de ajedrez embebido.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Experimentación académica en modelos basados en energía: sirve como banco de pruebas para estudiar cómo una red de 313.703 parámetros puntúa movimientos legales sin búsqueda, útil en cursos o papers sobre policy learning.
- Generación de movimientos en prototipos de ajedrez: puede integrarse en un tablero propio mediante python-chess para obtener movimientos legales en partidas casuales o demos interactivas.
- Evaluación comparativa de checkpoints: los dos ficheros de índice permiten comparar imitación supervisada frente a ranking energético con gradiente de política en el mismo conjunto de posiciones reservadas.
- Análisis de errores tácticos: al priorizar la predicción de un solo movimiento, es útil para estudiar qué tipos de posiciones (tácticas, finales, aperturas) provocan más fallos materiales o repeticiones.
- Docencia sobre pipelines de entrenamiento distribuido: el repositorio incluye scripts (`train_ebm.py`, `scale.py`) para reproducir el entrenamiento con dos GPU y gradientes sincronizados.
- Investigación sobre recompensas pre-puntuadas: el esquema de actualizaciones de política con recompensas de Stockfish precalculadas (sin auto-juego completo) es un caso práctico para estudiar alternativas al RL clásico.
- Referencia de bajo coste computacional: con 313.703 parámetros y ejecución en CPU, puede servir como baseline en experimentos donde el presupuesto de cómputo es mínimo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre posiciones reservadas (mismos tableros para los tres checkpoints). En las tres primeras columnas, mayor es mejor; en la pérdida de puntuación, menor es mejor.

| Checkpoint | Coincidencia con movimientos humanos (1.200) | Primer movimiento de puzzle (1.200) | Coincidencia con Stockfish (144) | Pérdida media de puntuación Stockfish (escala cp) |
|---|---:|---:|---:|---:|
| Checkpoint inicial | 34,25% | 38,25% | 54/144 | 606,67 |
| Imitación escalada (recomendado) | 36,92% | 56,08% | 67/144 | 433,56 |
| Imitación escalada + ranking energético | 28,17% | 53,83% | 53/144 | 512,88 |

Notas del autor: la precisión en puzzles mide solo el primer movimiento, no la solución completa. Las comprobaciones de motor usaron Stockfish 17.1 con 60.000 nodos por búsqueda. La pérdida de puntuación usa valores centipeón sintéticos para posiciones de mate. Las fuentes reservadas fueron partidas rated de Lichess de octubre de 2026 y una porción de puzzles reservada. Los tableros exactos de test se excluyeron de los pools de escalado, aunque puede haber solapamiento con aperturas históricas vistas por el checkpoint inicial.

Partida del checkpoint recomendado contra Stockfish 17.1 a Skill Level 0, 16.000 nodos por movimiento, un hilo de motor y 180 plies tras la apertura inicial: 3 victorias, 6 derrotas, 1 tablas y 2 partidas sin terminar (las partidas sin terminar no cuentan como tablas). Jugó con ambas piezas en seis aperturas, incluida la posición inicial. El autor indica que es una partida pequeña, no una estimación de Elo ni una afirmación de paridad con Stockfish a plena potencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 313.703 parámetros el modelo cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el autor documenta inferencia en CPU. El entrenamiento se realizó en dos Kaggle Tesla T4.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (e incluso en CPU), dado el tamaño reducido del checkpoint.
- Opciones de despliegue: módulo Python propio (`ebm_chess.EBMChess` y `load_weights`) con `torch`, `numpy`, `python-chess` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El autor únicamente compara sus propios checkpoints entre sí y frente a Stockfish 17.1 en una partida de pocas partidas, sin ofrecer tabla comparativa con otros modelos de ajedrez o políticas basadas en energía.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBM-Chess1 | 313.703 | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que el checkpoint prioriza la predicción de un solo movimiento: puede cometer errores materiales y repetir posiciones, y no sustituye a un motor con búsqueda.
- No realiza lookahead ni búsqueda durante la inferencia; su fuerza está muy lejos de un motor de ajedrez convencional.
- La partida contra Stockfish Skill Level 0 es demasiado pequeña para estimar Elo o afirmar paridad; el autor lo señala explícitamente.
- La precisión en puzzles mide solo el primer movimiento, no la solución completa.
- Puede existir solapamiento entre los tableros de test y aperturas históricas vistas por el checkpoint inicial.
- Las evaluaciones de motor y los cálculos en GPU pueden variar entre ejecuciones.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un modelo de dominio ajedrez, no aplica el análisis de sesgos lingüísticos habitual.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto experimental sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/DudePerson12/EDMChess-1
- Lichess Open Database: https://database.lichess.org/
- Lichess chess openings: https://github.com/lichess-org/chess-openings
- Stockfish 17.1: https://github.com/official-stockfish/Stockfish/releases/tag/sf_17.1
- Ficheros citados en la model card (dentro del repo): `match-results.json`, `EBM-Chess1-vs-Stockfish-0.pgn`, `model.safetensors.index.json`, `scaled-energy.safetensors.index.json`, `train_ebm.py`, `scale.py`, `ebm_chess` (módulo Python).
