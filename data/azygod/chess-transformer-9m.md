# azygod/chess-transformer-9m

## Resumen

ChessTransformer-9.2M es un modelo neuronal compacto de ajedrez desarrollado por el usuario azygod, publicado en Hugging Face bajo licencia MIT. Se trata de una red de política y valor (policy-value network) de 9.241.158 parámetros construida sobre una arquitectura Board Transformer de 12 capas, entrenada desde cero sobre 36,94 millones de posiciones públicas de Lichess (30,01 millones de evaluaciones de Stockfish en la nube más 6,93 millones de posiciones de puzzles tácticos). El modelo resuelve el problema de la evaluación y selección de jugadas sin necesidad de búsqueda explícita, y también puede integrarse en búsqueda MCTS con PUCT.

La relevancia del modelo reside en su relación entre tamaño y rendimiento: con menos de 10 millones de parámetros alcanza unos 2150 Elo en modo sin búsqueda (1-ply) y hasta 2835 Elo con 400 simulaciones MCTS frente a Stockfish 17.1, según los datos declarados por el autor. Además, el pipeline completo de entrenamiento se ejecutó en 7 horas sobre una única GPU NVIDIA Tesla T4, lo que lo convierte en un caso práctico de entrenamiento de un motor de ajedrez neuronal con recursos muy limitados.

El modelo se distribuye como pesos FP32 en safetensors (aproximadamente 37 MB) y forma parte de un ecosistema más amplio que incluye el dataset abierto ChessTransformer-37M (CC0-1.0) y el repositorio GitHub con código fuente, pipeline de entrenamiento e interfaces UCI y web. No es un modelo de lenguaje: su dominio es exclusivamente el ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Board Transformer de 12 capas, Pre-RMSNorm, doble cabeza (política y valor) |
| Parametros totales | 9.241.158 (9.241M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia fija de 64 casillas) |
| Tipos de cuantizacion | No disponible (pesos exportados en FP32) |
| Idiomas soportados | No aplica (modelo específico de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, ~37 MB) |

Detalles adicionales de arquitectura declarados por el autor: `d_model=256`, `n_heads=8`, `d_ff=640` con SwiGLU, embeddings posicionales rotatorios 2D (2D RoPE) sobre rango y columna, QK-Norm y SDPA fusionada. La cabeza de política es de tipo bilinear attention (estilo LC0 BT4) con `d_policy=128` sobre 1.858 geometrías canónicas de jugadas legales, incluidas las 66 subpromociones. La cabeza de valor es una WDL `[Win, Draw, Loss]` con attention pooling de 4 consultas más una cabeza auxiliar escalar de centipeones con `tanh(cp / 600)`.

## Arquitectura y entrenamiento

El modelo procesa una representación de tablero como secuencia de 64 tokens canónicos desde la perspectiva del lado al que le toca mover: un embedding de pieza (13 valores), un embedding de casilla (64 valores), una proyección de enroques (4 valores) y un embedding de captura al paso sin ramas (9 valores). El backbone es un Transformer de 12 capas con Pre-RMSNorm, atención de 8 cabezas y feed-forward SwiGLU de dimensión 640, con RoPE 2D sobre las coordenadas del tablero. Las dos cabezas se entrenan conjuntamente: la de política predice la distribución sobre las 1.858 jugadas legales canónicas y la de valor estima WDL y centipeones.

El entrenamiento se realizó en dos etapas sobre una única Tesla T4 (15 GB de VRAM) con PyTorch 2.6 en FP16 y `torch.compile(fullgraph=True)`, a unas 2.960–3.200 posiciones por segundo. La etapa 1 (5,5 horas, 57,90M pasos de posición) usó la mezcla completa de 36,94M posiciones con batch de 1024, AdamW fusionado, LR coseno de 1,5e-3 a 1e-4 y EMA con decaimiento 0,999. La etapa 2 (1,5 horas, 15,72M pasos) aplicó un annealing de alta profundidad sobre fragmentos de evaluaciones de Stockfish con profundidad mayor o igual a 24, con LR coseno de 2e-4 a 1e-5. En total, 7 horas y 73,62M pasos de posición. Los pesos exportados son los del EMA en FP32.

## Capacidades

- Predicción de política de jugadas: distribución sobre 1.858 jugadas legales canónicas, con 100% de tasa de jugadas legales sin máscara en la validación declarada.
- Evaluación de posición: cabeza WDL (victoria, tablas, derrota) y cabeza auxiliar de centipeones.
- Juego sin búsqueda (1-ply): selección directa de jugada a partir de la política, con ~2150 Elo declarado frente a Stockfish 17.1.
- Integración en búsqueda MCTS con PUCT: usa política y valor WDL para guiar el árbol, alcanzando ~2475 Elo con 100 simulaciones y ~2835 Elo con 400 simulaciones.
- Resolución de puzzles tácticos: 70,2% de resolución completa y 83,8% de acierto en el primer movimiento en modo sin búsqueda sobre puzzles de Lichess retenidos.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; el multi-paso se limita a la búsqueda MCTS.
- Capacidades multilingües: no aplica.
- Capacidades especiales: representación canónica lado-a-mover, inclusión de subpromociones, cabeza WDL calibrada (Brier 0,0123) y cabeza de centipeones.

## Casos de uso

- Motor de ajedrez ligero para análisis en tiempo real: el modelo puede evaluar posiciones y proponer jugadas en una sola pasada, con latencia baja en GPU de consumo, lo que lo hace adecuado para análisis interactivo en aplicaciones de escritorio o web sin depender de Stockfish.
- Entrenamiento e investigación en ajedrez neuronal: al ser un modelo pequeño con pipeline reproducible y dataset abierto CC0-1.0, sirve como banco de pruebas para experimentos de arquitectura, funciones de pérdida o esquemas de búsqueda en entornos con una sola GPU.
- Integración en interfaces UCI: el repositorio GitHub incluye una interfaz UCI, por lo que el modelo puede conectarse a GUIs de ajedrez convencionales (Arena, CuteChess, lichess-bot) para partidas y torneos automatizados.
- Generación de puzzles y material didáctico: la cabeza de política y la tasa de resolución de puzzles permiten construir ejercicios tácticos y evaluar su dificultad por franjas de rating.
- Análisis de partidas y detección de errores: la cabeza de centipeones (MAE de 80,2 cp en posiciones sin mate) permite señalar jugadas imprecisas en partidas amateur con una calibración razonable.
- Despliegue en entornos con recursos limitados: con ~37 MB de pesos FP32 y 9,24M de parámetros, cabe en GPUs de consumo e incluso en CPU para inferencia sin búsqueda, lo que facilita su uso en dispositivos embebidos o servicios de bajo coste.
- Componente de un sistema híbrido de búsqueda: puede usarse como red de política y valor dentro de un motor MCTS propio, sustituyendo o complementando evaluaciones de Stockfish en etapas de poda o priorización.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente).

Validación retenida con 30.000 posiciones de Stockfish sin fuga de datos:

| Metrica | Valor |
|---|---:|
| Policy Top-1 Accuracy | 54,30% |
| Policy Top-3 Accuracy | 83,01% |
| Policy Top-5 Accuracy | 91,99% |
| Policy Cross-Entropy | 1,3740 |
| Raw Unmasked Legal Move Rate | 100,00% (1.200/1.200) |
| WDL Accuracy | 85,13% |
| Win-Prob Brier Score | 0,0123 |
| Centipawn MAE (non-mate) | 80,2 cp |

Torneo contra Stockfish 17.1 (12 aperturas estándar, blancas y negras equilibradas):

| Modo | Elo estimado (IC 95%) | Resultados destacados |
|---|---:|---|
| Searchless (1-ply) | 2150,0 ± 108,0 | SF-1320: +20=0-0; SF-1500: +19=1-0; SF-1700: +17=3-0; SF-1900: +11=6-3; SF-2100: +10=7-3 |
| MCTS (100 sims) | 2475,0 ± 128,0 | SF-1500: +19=1-0; SF-1800: +18=1-1; SF-2100: +14=5-1; SF-2400: +11=8-1 |
| MCTS (400 sims) | 2835,0 ± 215,0 | SF-1800: +10=0-0; SF-2100: +9=1-0; SF-2400: +9=1-0; SF-2600: +8=0-2 |

Puzzles tácticos de Lichess retenidos (6 franjas de rating):

| Rating del puzzle | Resolucion completa sin busqueda (n=200) | Primer movimiento sin busqueda | Resolucion completa MCTS-100 (n=40) | Primer movimiento MCTS-100 |
|---|---:|---:|---:|---:|
| <1200 | 0,0% | 0,0% | 0,0% | 0,0% |
| 1200-1500 | 0,0% | 0,0% | 0,0% | 0,0% |
| 1500-1800 | 0,0% | 0,0% | 0,0% | 0,0% |
| 1800-2100 | 0,0% | 0,0% | 0,0% | 0,0% |
| 2100-2400 | 0,0% | 0,0% | 0,0% | 0,0% |
| 2400+ | 0,0% | 0,0% | 0,0% | 0,0% |
| Global | 70,2% | 83,8% | 79,6% | 90,4% |

Nota: la tabla por franjas de rating aparece con valores 0,0% en todas las filas en la información proporcionada, mientras que la fila global indica 70,2% y 83,8%; se reproduce tal cual, sin corregir, porque no se dispone de los datos desglosados reales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos FP32 ocupan ~37 MB, por lo que la inferencia sin búsqueda cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM, y en CPU es viable.
- GPU recomendadas: el modelo se entrenó en una única NVIDIA Tesla T4 (15 GB); para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060 o superiores. Para MCTS con 400 simulaciones conviene una GPU dedicada para reducir la latencia por simulación.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con soporte CUDA; también es posible ejecutarlo en CPU para el modo sin búsqueda.
- Opciones de despliegue: el repositorio GitHub incluye código fuente, pipeline de entrenamiento, interfaz UCI y UI web. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. El despliegue típico sería mediante PyTorch con safetensors o a través de la interfaz UCI.
- Latencia y throughput: el autor declara unas 2.960–3.200 posiciones por segundo durante el entrenamiento en T4 FP16; no se proporcionan cifras de latencia de inferencia ni throughput en producción en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessTransformer-9.2M (azygod) | 9,24M | Tablero de 64 casillas | ~2150 Elo sin búsqueda; ~2835 Elo MCTS-400 | MIT | Hugging Face + GitHub |
| Leela Chess Zero (redes pequeñas, p. ej. BT4) | Decenas de millones | Tablero de 64 casillas | No disponible en la información proporcionada | GPL / otras según red | lczero.org |
| Stockfish (NNUE) | No aplica (motor clásico + red) | Tablero | Referencia de comparación en los torneos del autor | GPLv3 | stockfishchess.org |

No se dispone de datos comparativos verificados de otros modelos neuronales de ajedrez de tamaño similar en la información proporcionada; la comparación con LC0 y Stockfish se ofrece solo como referencia contextual y no debe interpretarse como una evaluación equiparable, ya que las condiciones de entrenamiento, búsqueda y evaluación difieren.

## Limitaciones y advertencias

- Los benchmarks y Elo son datos declarados por el autor y marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- La tabla de puzzles por franjas de rating aparece con valores 0,0% en todas las filas, lo que sugiere un posible error de publicación o de extracción; la cifra global (70,2%) no está respaldada por el desglose mostrado.
- El modelo es específico de ajedrez: no procesa lenguaje natural, no tiene capacidades multilingües ni de tool calling, y no debe presentarse como un LLM.
- Riesgo de alucinación en el sentido de jugadas legales: aunque el autor declara un 100% de jugadas legales sin máscara en validación, no hay garantía formal fuera de la distribución de entrenamiento; conviene mantener una máscara de legalidad en producción.
- Limitación de contexto: la entrada es una posición de tablero de 64 casillas; no maneja historial de partida ni variantes más allá de lo codificado en la representación canónica.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; el dataset asociado es CC0-1.0, pero conviene revisar los términos de las evaluaciones de Stockfish subyacentes si se redistribuyen derivados.
- Caveat para producción: el rendimiento Elo depende fuertemente del número de simulaciones MCTS; el modo sin búsqueda (~2150 Elo) es notablemente inferior al modo con búsqueda (~2835 Elo a 400 simulaciones), por lo que la elección del modo debe alinearse con los requisitos de latencia y calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria ni reportes de terceros sobre su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azygod/chess-transformer-9m
- Dataset ChessTransformer-37M: https://huggingface.co/datasets/azygod/chess-transformer-37m
- Repositorio GitHub (código, pipeline, UCI y UI web): https://github.com/azygoss/chess-transformer
- No se han encontrado otros enlaces (papers, blogs o demos) en la información proporcionada.
