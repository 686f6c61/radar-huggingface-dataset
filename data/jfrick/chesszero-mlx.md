# jfrick/chesszero-mlx

## Resumen

ChessZero (MLX) es un motor de ajedrez de estilo AlphaZero entrenado desde cero mediante aprendizaje por refuerzo con autojuego puro. Lo desarrolla el autor jfrick, con código fuente alojado en el repositorio `koogle/mlx-playground`, y se publica como checkpoints intermedios de entrenamiento en MLX, la librería de arrays y aprendizaje automático de Apple. El modelo no emplea partidas humanas, libros de aperturas, tablas de finales ni preentrenamiento sobre otros motores: todas las señales de entrenamiento provienen de partidas que el propio sistema genera contra sí mismo.

La red neuronal, denominada `ChessNet`, tiene una arquitectura residual convolucional de 8 bloques con 128 canales y un total de 12.498.305 parámetros (12.493.825 entrenables), lo que ocupa 47,7 MiB en float32 en formato safetensors. Recibe un tensor de 19 planos de 8×8 (bits de piezas blancas y negras, turno, derechos de enroque, contador de jugadas y reloj de medio movimiento) y produce dos salidas: una política sobre 4.672 planos de movimiento y un valor escalar entre -1 y +1.

Es relevante ahora por su carácter completamente abierto y reproducible: todo el pipeline (MCTS en Rust mediante PyO3 sobre `shakmaty` y `rayon`, inferencia metal/CUDA en MLX en FP16 y entrenamiento distribuido en GPUs NVIDIA L4 en Modal) está documentado, con 215.040 partidas de autojuego en 175 épocas y un coste aproximado de 135 dólares en cómputo cloud. El checkpoint de la época 140 alcanza una fuerza verificada estimada de ~1.020 Elo, venciendo dos veces a un Stockfish calibrado con `UCI_Elo=1350` en un gauntlet de 20 partidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional `ChessNet` (8 × 128): stem conv 3×3 + torre de 8 bloques residuales + cabeza de política y cabeza de valor |
| Parametros totales | 12,498,305 (12,493,825 entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada fija de 19 × 8 × 8 planos por posición; contexto de búsqueda fijado por las simulaciones MCTS (64, 128 o 256 según etapa) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors; el autor menciona backends de inferencia FP16 en CUDA) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; entrada y salida son posiciones y jugadas de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (47,7 MiB en float32) para MLX |

## Arquitectura y entrenamiento

`ChessNet` procesa la posición como un tensor NHWC (lote, 8, 8, 19). Un stem convolucional de 3×3 con 128 filtros, normalización por lotes y ReLU alimenta una torre de 8 bloques residuales, cada uno con dos convoluciones 3×3, recortes de activación a ±10 y conexiones de salto. La cabeza de política aplica una convolución 1×1 a 32 canales, aplanado a 2048 y una línea lineal de 2048 a 4.672 logits de política. La cabeza de valor usa la misma convolución 1×1 a 32 canales, aplanado, lineal de 2048 a 256 con ReLU y lineal de 256 a 1 con tanh.

El entrenamiento emplea autojuego puro en tres etapas sin retrocesos por validación. La etapa 1 (épocas 1 a 60) usa 1.024 partidas por época en 4 GPU L4, 64 simulaciones MCTS y un búfer de 200k posiciones con muestreo equilibrado decreciente de 0,5 a 0,18; parte de pesos aleatorios. La etapa 2 (épocas 61 a 140) mantiene 1.024 partidas y 4 L4, sube a 128 simulaciones y reduce la tasa de aprendizaje de 6,5e-4 a 1e-4. La etapa 3 (épocas 141 a 175) pasa a 2.048 partidas por época con 8 L4, 256 simulaciones y un búfer unificado FIFO de 400k posiciones, con tasa de aprendizaje de 1,8e-4 a 1,2e-4.

El sistema de autojuego combina un coordinador en CPU con trabajadores GPU L4 que ejecutan MCTS con ruido de Dirichlet y PUCT (c_puct=1,5) en Rust, y evaluación de redes con inferencia MLX CUDA en FP16 con plegado de normalización por lotes en convoluciones y compilación con `mx.compile`. El rendimiento de generación alcanza 90 a 125 partidas por minuto en una L4, unas 30 veces más que el MCTS original en Python, y 210 a 250 partidas por minuto con 4 a 8 trabajadores. El entrenador ejecuta entre 150 y 300 pasos de Adam con tamaño de lote 512, función de pérdida de entropía cruzada para la política, error cuadrático medio para el valor y regularización L2 de 1e-6.

## Capacidades

- Juego de ajedrez completo, con generación de movimientos legales y evaluación de posiciones en formato UCI/PGN.
- Búsqueda guiada por red mediante MCTS con PUCT y ruido de Dirichlet durante el autojuego.
- Doble salida por posición: política sobre 4.672 planos de movimiento coordinado de AlphaZero y valor escalar de posición.
- Reproducción de fuerza configurable mediante el número de simulaciones MCTS (64, 128 o 256 en los checkpoints publicados).
- Evaluación de posiciones intermedias y táctica a 2 y 3 plies, con mejoras medidas en capturas tácticas a partir de la etapa 3.
- Sin capacidad de generación de lenguaje, visión, audio ni tool calling: la entrada y salida están restringidas al dominio del ajedrez.
- Multilingüe no aplica por ser un modelo específico de juego; no hay soporte de idiomas naturales.

## Casos de uso

- Motor de referencia para experimentos de aprendizaje por refuerzo: el pipeline completo (autojeugo, búfer, entrenamiento por épocas y gauntlet de evaluación) sirve como plantilla reproducible para investigar AlphaZero con cómputo modesto (135 dólares en GPU L4).
- Entrenamiento de jugadores de club y estudio de partidas: con ~1.020 Elo el modelo es adecuado para analizar posiciones y movimientos de nivel intermedio-bajo sin depender de motores propietarios ni libros de aperturas.
- Desarrollo de apps de ajedrez didácticas: la salida de política permite mostrar las mejores jugadas candidatas con sus probabilidades en vez de un único movimiento, útil para explicar alternativas a estudiantes.
- Integración en torneos de ajedrez por computadora de bajo Elo: la fuerza configurable y la licencia MIT facilitan su uso en eventos de motores calibrados y en competiciones con restricciones de cómputo.
- Investigación en arquitecturas ligeras para juegos de tablero: los 12,5 millones de parámetros y la torre residual de 8 × 128 sirven de línea base para comparar con redes más grandes o con arquitecturas híbridas y transformers.
- Benchmark de rendimiento para entornos Apple y CUDA: el proyecto documenta el back-end MLX con FP16 y plegado de normalización, útil para medir el rendimiento de MLX en inferencia convolucional de grafos de juego.
- Generación de datos tácticos etiquetados: a partir de las partidas de autojuego y de las salidas de valor se pueden extraer conjuntos de posiciones con etiquetas de resultado y política de referencia para entrenar otros modelos supervisados.

## Benchmarks y rendimiento

Los resultados publicados corresponden a gauntlets de 20 partidas (10 con blancas y 10 con negras, 128 simulaciones MCTS) contra oponentes calibrados:

| Checkpoint | Partidas totales | Random (~250) | Greedy-1ply (~600) | AlphaBeta-2ply (~900) | Stockfish Skill 0 (~1100) | Stockfish UCI 1350 | Elo estimado |
|---|---:|---|---|---|---|---|---|
| Época 60 | 61.440 | 18/2/0 (95,0 %) | 17/1/2 (87,5 %) | 0/3/17 (7,5 %) | 0/0/20 (0,0 %) | 0/0/20 (0,0 %) | ~750–800 |
| Época 140 | 143.360 | 18/2/0 (95,0 %) | 19/1/0 (97,5 %) | 11/5/4 (67,5 %) | 2/1/17 (12,5 %) | 2/1/17 (12,5 %) | ~1.020 |
| Época 175 (última) | 215.040 | 16/4/0 (90,0 %) | pendiente | pendiente | pendiente | pendiente | pendiente |

Las cifras de la época 175 corresponden a la fase de entrenamiento con 64 simulaciones (`policy loss = 1.936`, `value loss = 0.382`); su gauntlet completo está pendiente de publicación. El juego contra Stockfish UCI 1350 de la época 140 se documenta con PGN de ejemplo en la model card. No se aportan resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de ajedrez y no de lenguaje natural: no aplica.

## Requisitos de hardware

- Inferencia en float32: 47,7 MiB de pesos, más activaciones de convolución para lotes de posiciones; cabe holgadamente en cualquier GPU consumer moderna (RTX 4060, RTX 4090, Apple Silicon con MLX) y en CPU con MLX.
- Inferencia en FP16: el back-end CUDA de MLX del proyecto sirve para la evaluación de red en L4; la carga es pequeña frente al trabajo de MCTS en CPU.
- GPU recomendadas: NVIDIA L4 para autojuego y entrenamiento (el autor midió 90–125 partidas por minuto por L4), NVIDIA A100 o H100 si se escala el número de simulaciones o de partidas simultáneas; Apple Silicon con MLX para inferencia local.
- Escalado de entrenamiento: el autor usó 4 GPU L4 en las etapas 1 y 2 y 8 GPU L4 en la etapa 3, con coordinador en CPU.
- Opciones de despliegue: librería MLX (Python) o carga directa de safetensors; no hay soporte documentado de llama.cpp, vLLM, Ollama ni TGI por ser un modelo propio de ajedrez.
- Latencia y throughput: el MCTS con Rust más MLX FP16 da 90–125 partidas por minuto por L4 y 210–250 partidas por minuto con 4–8 L4; no se reportan latencias por posición.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrenamiento | Fuerza aproximada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessZero (MLX), época 140 | 12,5 M | Autojeugo puro estilo AlphaZero con MCTS | ~1.020 Elo, vence a Stockfish `UCI_Elo=1350` en 2 de 20 partidas | MIT | Hugging Face, safetensors para MLX y código en GitHub |
| Stockfish (calibrado) | No disponible | Búsqueda alfa-beta más NNUE y ajuste de fuerza | Elo configurable; ~1350 con `UCI_Elo=1350` | GPLv3 | Ampliamente disponible |
| Lc0 (Leela Chess Zero) | Millones (redes publicadas de distintos tamaños) | Autojeugo con MCTS y preentrenamiento y recursos distribuidos voluntarios | Fuerza de nivel top de motor en las redes grandes | GPLv3 | Disponible; requiere formato runtime propio |

La comparativa directa con Leela Chess Zero de redes pequeñas no está documentada en la información proporcionada: el autor no incluye referencias a redes locales de Lc0 ni cifras homogéneas de fuerza.

## Limitaciones y advertencias

- Sesgos de dominio: al entrenarse solo con autojuego, el modelo carece de aperturas humanas conocidas y puede presentar repertorio poco convencional; la fuerza a 1.020 Elo es baja en comparación con motores de nivel intermedio alto.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la política puede asignar probabilidad subóptima a posiciones fuera de la distribución de autojuego (finales largos, posiciones de tablas), pues las tablas de finales no se usaron en el entrenamiento.
- Restricciones de licencia: licencia MIT, sin restricciones de uso comercial conocidas; no obstante, el código y los trabajos derivados deben conservar el aviso de copyright.
- Caveats de producción: son checkpoints intermedios de entrenamiento, no una versión final; la época 175 no tiene gauntlet completo publicado y la 140 solo se ha verificado en 20 partidas por oponente, con intervalos de confianza amplios por el tamaño de muestra.
- La fuerza depende de las simulaciones MCTS (64, 128 o 256); reducir las simulaciones por debajo de las usadas en entrenamiento degrada el rendimiento.
- No es apto para tareas de lenguaje natural ni para entry points esperados de un LLM: no tiene tokenizador, contexto de texto ni interfaz conversacional.
- Los datos de cuantización no están documentados; para despliegue en contextos de memoria muy restringida habría que convertir y validar los pesos a formatos de menor precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jfrick/chesszero-mlx
- Código fuente (directorio `chesszero/`): https://github.com/koogle/mlx-playground
- MLX (Apple): https://github.com/ml-explore/mlx
