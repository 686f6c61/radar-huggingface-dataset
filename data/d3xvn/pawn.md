# d3xvn/pawn

## Resumen

Pawn es un transformer de ajedrez de 0,94 millones de parámetros desarrollado por el usuario d3xvn que juega sin búsqueda: un único forward pass por movimiento, sin árbol de búsqueda ni lookahead. Resuelve el 74,6% del conjunto de 10.000 puzzles de DeepMind, frente al 85,5% del modelo searchless de 9 millones de parámetros de DeepMind, y juega a un nivel estimado de unos 2000 Elo. Se entrenó desde cero en un solo MacBook (M4 Pro) en unas 10 horas, usando evaluaciones de Stockfish de la base de datos pública de Lichess.

El modelo es relevante porque demuestra que un transformer minúsculo, con sesgos atencionales geométricos específicos del ajedrez, puede alcanzar un rendimiento respetable en puzzles sin recurrir a búsqueda. Está implementado en MLX, la librería de Apple para silicio propio, lo que lo hace ejecutable en hardware de consumo.

La arquitectura es un transformer encoder-only sobre las 64 casillas, siempre visto desde el lado que mueve, con 8 bloques, anchura 96 y 4 cabezas. Incluye un sesgo de atención geométrico (GAB) tomado de Chessformer y una cabeza de movimiento bilineal que produce 4096 logits para pares from-square/to-square.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only sobre 64 casillas, con Geometric Attention Bias (GAB) |
| Parametros totales | 0,94M (942K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (una posición por forward pass) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo específico de ajedrez) |
| Licencia | MIT |
| Formato de pesos | MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only que procesa un token por casilla (13 tipos de pieza, tablero espejado cuando mueven las negras), más embeddings aprendidos de derechos de enroque y captura al paso añadidos a cada token. El cuerpo tiene 8 bloques pre-norm, anchura 96, 4 cabezas, QK-norm y MLP SwiGLU. La innovación principal es el Geometric Attention Bias (GAB) de Chessformer: cada capa comprime el tablero en un vector pequeño y lo usa para mezclar un banco de 16 plantillas aprendidas de sesgo de atención de 64×64, de modo que la atención puede seguir geometrías del ajedrez (diagonales, saltos de caballo) que cambian con la posición. El banco de plantillas se comparte entre capas para ajustarse al presupuesto de parámetros. La cabeza de movimiento es un score bilineal from-square/to-square que genera 4096 logits con unos 6K parámetros, y las jugadas ilegales se enmascaran en inferencia. La cabeza de valor predice la probabilidad de victoria del lado que mueve y se usa solo para el filtro de repetición.

El entrenamiento usó las primeras 180M posiciones de la base de datos de evaluaciones de Lichess, que almacena las mejores líneas de Stockfish (hasta 5) por posición. El objetivo de movimiento es una distribución suave sobre esas líneas, ponderada por probabilidad de victoria con temperatura 0,02; el objetivo de valor es la probabilidad de victoria de la mejor línea. Se usaron Muon (lr 0,02) para las matrices del transformer y AdamW (lr 3e-3) para embeddings, normas y cabezas, con batch de 1024, una pasada sobre los datos, 500 pasos de warmup, learning rate constante y decaimiento lineal en el último 25%. La pérdida es cross-entropy de movimiento + 0,5 × pérdida de valor. Los bloques del transformer se entrenaron en bfloat16 y los embeddings y cabezas en float32, porque los logits de movimiento superan 100 y bfloat16 solo representa enteros, lo que arruina el entrenamiento. Se entrenó en un MacBook Pro (M4 Pro, 48 GB) con MLX a unas 5000 posiciones por segundo.

## Capacidades

- Jugar al ajedrez sin búsqueda: un forward pass por movimiento, sin árbol ni lookahead.
- Resolver puzzles de ajedrez con precisión del 74,6% en el conjunto de DeepMind.
- Predecir la mejor jugada de Stockfish en posiciones retenidas con un 53,9% de acierto.
- Estimar la probabilidad de victoria del lado que mueve mediante la cabeza de valor.
- Filtro opcional de repetición (`--avoid-repetition`) que evita repetir posiciones cuando la cabeza de valor cree que va ganando.
- No soporta tool calling, function calling, agentes, multilingüismo ni otras capacidades generales: es un modelo específico de ajedrez.

## Casos de uso

- Análisis de puzzles de ajedrez: el modelo puede resolver puzzles de Lichess y clasificarlos por dificultad, útil para generar conjuntos de entrenamiento o validar ejercicios tácticos.
- Motor de ajedrez ligero en dispositivos Apple: al ejecutarse en MLX y tener menos de 1M de parámetros, puede integrarse en apps de macOS o iOS para sugerir jugadas sin conexión.
- Evaluación de posiciones: la cabeza de valor permite estimar quién va ganando en una posición dada, útil para anotar partidas o generar comentarios automáticos.
- Generación de jugadas para entrenamiento de otros modelos: sus movimientos pueden servir como datos de destilación o como baseline en experimentos de ajedrez searchless.
- Investigación en arquitecturas geométricas: el GAB y la cabeza bilineal son componentes reutilizables para estudiar sesgos atencionales en dominios con estructura espacial.
- Benchmark de eficiencia: sirve como referencia de hasta dónde llega un transformer de menos de 1M de parámetros en una tarea de razonamiento estructurado.

## Benchmarks y rendimiento

| Métrica | Pawn (0,94M) |
|---|---|
| Conjunto de puzzles de DeepMind (10.000 puzzles de Lichess, coincidencia exacta de secuencia) | 74,6% |
| Coincidencia con la mejor jugada de Stockfish en posiciones retenidas | 53,9% |
| Elo contra Stockfish 19 a fuerza fija (600 partidas) | ~2109 |

Precisión en puzzles por rating:

| Rating | 400–799 | 800–1199 | 1200–1599 | 1600–1999 | 2000–2399 | 2400–2799 |
|---|---|---|---|---|---|---|
| Resueltos | 98,1% | 94,1% | 84,5% | 64,6% | 37,0% | 12,7% |

Ablaciones, cada una entrenada sobre las mismas 2M posiciones:

| Configuración | Parámetros | Puzzles | Precisión mejor jugada |
|---|---|---|---|
| Anchura 128, 5 capas, sin GAB | 876K | 39,9% | 40,5% |
| Anchura 128, 5 capas, con GAB | 998K | 50,6% | 44,3% |
| Anchura 96, 8 capas, con GAB (final) | 942K | 52,3% | 45,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamaño de 0,94M de parámetros; los pesos en float32 ocupan unos 4 MB y en bfloat16 unos 2 MB, más el estado del tablero.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Apple Silicon (M4 Pro) con MLX.
- Cabe en cualquier GPU de consumo e incluso en CPU, aunque la librería MLX está orientada a silicio de Apple.
- Opciones de despliegue: MLX (librería nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el entrenamiento corrió a unas 5000 posiciones por segundo en un M4 Pro; la inferencia por movimiento es un único forward pass, por lo que la latencia es muy baja, aunque no se publican cifras exactas.

## Comparativa con modelos similares

| Modelo | Parámetros | Resultado reportado | ¿Compatible? |
|---|---|---|---|
| Pawn | 0,94M | 74,6% puzzles DeepMind; ~2109 contra Stockfish a fuerza fija | — |
| DeepMind searchless chess | 9M | 85,5% puzzles DeepMind; 2054 Lichess blitz (mayormente contra bots) | Puzzles: sí |
| searchless-chess ViT-Small | 2,64M | ~1817 estimado a partir de puzzles | Mismo método, puzzles distintos |
| searchless-chess ViT-Medium | 9,5M | ~1960 estimado a partir de puzzles | Mismo método, puzzles distintos |
| chess-lm XS (LLM de listas de movimientos) | 5,2M | ~1182 contra Stockfish a fuerza fija | Escala similar, ajustes distintos |
| Chessformer GAB-2.5M | 2,5M | 61,5% puzzles | Conjunto de puzzles distinto |

## Limitaciones y advertencias

- El Elo contra Stockfish está inflado: la mayoría de las tablas son repeticiones triples en posiciones donde el modelo va perdiendo y Stockfish a fuerza limitada no convierte. El número sirve para comparar modelos propios, no como rating humano.
- No tiene historial de partidas: solo ve la posición actual, por lo que no detecta repeticiones ni la regla de los cincuenta movimientos. El filtro `--avoid-repetition` es opcional y heurístico.
- Los peones siempre promocionan a dama: la cabeza de movimiento puntúa pares from-square/to-square, así que las subpromociones comparten ranura con la promoción a dama.
- Riesgo de alucinación: como todo modelo generativo, puede producir jugadas legales pero incorrectas; el enmascaramiento de ilegales evita jugadas inválidas, no errores estratégicos.
- Licencia MIT: permite uso comercial y modificación, pero el modelo es específico de ajedrez y no cubre otras tareas.
- No se publican datos sobre sesgos, idiomas ni cuantizaciones; el despliegue está ligado a MLX y a hardware Apple.

## Enlaces

- [Hugging Face: d3xvn/pawn](https://huggingface.co/d3xvn/pawn)
- [Paper DeepMind searchless chess (arXiv:2402.04494)](https://arxiv.org/abs/2402.04494)
- [Paper Chessformer (arXiv:2605.19091)](https://arxiv.org/abs/2605.19091)
- [Base de datos de evaluaciones de Lichess](https://database.lichess.org/#evals)
- [Repositorio searchless-chess de mateuszgrzyb-pl](https://github.com/mateuszgrzyb-pl/searchless-chess)
- [Modelo chess-lm XS en Hugging Face](https://huggingface.co/sinha/chess-lm)
- [Muon optimizer](https://kellerjordan.github.io/posts/muon/)
- [MLX](https://github.com/ml-explore/mlx)
