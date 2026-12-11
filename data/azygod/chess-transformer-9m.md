# azygod/chess-transformer-9m

## Resumen

ChessTransformer-9.2M es una red neuronal de ajedrez de doble cabeza (política y valor) desarrollada por el usuario azygod, entrenada desde cero sobre 36,94 millones de posiciones públicas de Lichess. Con solo 9,24 millones de parámetros, está disenada para jugar ajedrez tanto en modo sin búsqueda (1-ply) como integrada en una búsqueda PUCT MCTS, lo que la hace relevante como pieza compacta y de código abierto para investigación en motores neuronales de ajedrez.

El modelo emplea una arquitectura de Board Transformer de 12 capas con representación canónica de 64 casillas, embeddings 2D RoPE sobre (rango, columna) y una cabeza de política de atención bilineal al estilo LC0 BT4 que cubre las 1.858 geometrías de movimiento legal canónicas. La cabeza de valor produce una distribución WDL (victoria, tablas, derrota) mediante atención agrupada con 4 consultas, complementada por una cabeza auxiliar escalar de centipeones.

Su interés radica en que demuestra que un modelo de menos de 10 millones de parámetros, entrenado en una sola GPU Tesla T4 en 7 horas, alcanza aproximadamente 2.000 Elo sin búsqueda y hasta 2.695 Elo con 400 simulaciones MCTS frente a Stockfish 19, con una tasa de movimientos legales sin máscara del 100%. El conjunto de datos, el código y los pesos se publican de forma abierta bajo licencias permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas Pre-RMSNorm con representación de tablero de 64 casillas (Board Transformer) |
| Parametros totales | 9.241.158 (9,241 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia fija de 64 casillas) |
| Tipos de cuantizacion | No disponible (pesos exportados en FP32) |
| Idiomas soportados | No aplica (modelo de ajedrez, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, ~37 MB) |

## Arquitectura y entrenamiento

El modelo es un Transformer de 12 capas con Pre-RMSNorm, dimensión de modelo d_model=256, 8 cabezas de atención y feed-forward SwiGLU de dimensión d_ff=640. La entrada es una secuencia canónica de 64 tokens de casilla orientada al lado que mueve, combinando embeddings de pieza (piece_emb[0..12]), de casilla (square_emb[0..63]), una proyección de enroque (castling_proj[4]) y un embedding de captura al paso sin ramas (ep_emb[0..8]). Usa embeddings posicionales rotatorios 2D (2D RoPE) sobre (rango, columna), QK-Norm y SDPA fusionada. La cabeza de política es una atención bilineal estilo LC0 BT4 con d_policy=128 sobre 1.858 geometrías de movimiento legal canónicas (incluidas las 66 subpromociones); la cabeza de valor es una WDL [Victoria, Tablas, Derrota] con atención agrupada de 4 consultas más una cabeza auxiliar escalar tanh(cp/600).

El entrenamiento se realizó desde cero sobre 36,94 millones de posiciones: 30.007.624 evaluaciones de Stockfish en la nube de Lichess (con 30.376 posiciones de validación sin fuga) y 6.933.253 posiciones de puzzles tácticos de Lichess (con 4.705 puzzles de test en 6 tramos de rating). Se usó una sola NVIDIA Tesla T4 (15 GB VRAM) con PyTorch 2.6 en FP16 y torch.compile(fullgraph=True), logrando 2.960-3.200 posiciones/s durante 7,0 horas y 73,62M position-steps. El calendario fue en dos etapas: la etapa 1 (5,5 h, 57,90M pos-steps) mezcló evaluaciones y puzzles con batch 1024, AdamW fusionado, LR coseno de 1,5e-3 a 1e-4 y EMA 0,999; la etapa 2 (1,5 h, 15,72M pos-steps) hizo annealing de alta profundidad sobre fragmentos con depth >= 24 y LR coseno de 2e-4 a 1e-5. Los pesos exportados son los de EMA en FP32.

## Capacidades

- Predicción de política de movimientos: distribución sobre 1.858 movimientos legales canónicos, con 100% de tasa de movimientos legales sin máscara en validación.
- Predicción de valor WDL: estimación de probabilidad de victoria, tablas y derrota, más una cabeza auxiliar de centipeones.
- Juego sin búsqueda (1-ply): selección directa del movimiento de mayor probabilidad, alcanzando ~2.000 Elo frente a Stockfish 19.
- Integración con búsqueda PUCT MCTS: uso de política y valor para guiar la búsqueda, alcanzando ~2.405 Elo con 100 simulaciones y ~2.695 Elo con 400 simulaciones.
- Resolución de puzzles tácticos: 70,2% de tasa de resolución completa en puzzles de Lichess no vistos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Motor de ajedrez ligero para análisis en tiempo real: el modelo puede evaluar posiciones y proponer movimientos en modo 1-ply con latencia mínima, adecuado para interfaces web o aplicaciones móviles donde no se dispone de GPU potente.
- Entrenamiento e investigación en motores neuronales: sirve como banco de pruebas compacto para estudiar el efecto de la búsqueda MCTS, la calibración WDL o el diseno de cabezas de política, gracias a su tamano reducido y a su pipeline reproducible en una T4.
- Análisis táctico automatizado: con un 70,2% de resolución de puzzles, puede integrarse en herramientas de entrenamiento que sugieran jugadas tácticas a jugadores de club.
- Generación de datasets etiquetados: la cabeza de valor y la política pueden usarse para anotar posiciones con evaluaciones WDL y centipeones, alimentando otros pipelines de aprendizaje.
- Benchmarking de búsqueda: al comparar los resultados 1-ply, MCTS-100 y MCTS-400, permite estudiar la curva de rendimiento frente a presupuesto de simulación en un motor de bajo coste.
- Despliegue embebido en aplicaciones de ajedrez: los pesos FP32 de ~37 MB y los 9,24M de parámetros permiten ejecución en CPU o GPU de gama baja, con integración vía UCI según el repositorio del autor.
- Educacion y divulgacion: como ejemplo didáctico de arquitectura Board Transformer con RoPE 2D y cabeza bilineal, útil en cursos de aprendizaje profundo aplicado a juegos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Policy Top-1 Accuracy | 54,30% |
| Policy Top-3 Accuracy | 83,01% |
| Policy Top-5 Accuracy | 91,99% |
| Policy Cross-Entropy | 1,3740 |
| Raw Unmasked Legal Move Rate | 100,00% (1.200/1.200) |
| WDL Accuracy | 85,13% |
| Win-Prob Brier Score | 0,0123 |
| Centipawn MAE (no mate) | 80,2 cp |
| Elo sin búsqueda (1-ply) vs Stockfish 19 | 2.000 ± 94 |
| Elo MCTS 100 sims vs Stockfish 19 | 2.405 ± 119 |
| Elo MCTS 400 sims vs Stockfish 19 | 2.695 ± 136 |

Resultados de la suite de 12 aperturas equilibradas frente a Stockfish 19: en modo 1-ply, +19=1-0 vs SF19-1320, +16=4-0 vs SF19-1500, +14=4-2 vs SF19-1700, +9=8-3 vs SF19-1900 y +6=6-8 vs SF19-2100. En MCTS-100: +20=0-0 vs SF19-1500, +17=1-2 vs SF19-1800, +14=5-1 vs SF19-2100 y +10=5-5 vs SF19-2400. En MCTS-400: +10=0-0 vs SF19-1800, +8=2-0 vs SF19-2100, +6=4-0 vs SF19-2400, +6=3-1 vs SF19-2600 y +0=7-3 vs SF19-2800.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (pesos de ~37 MB más activaciones de la secuencia de 64 tokens); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA Tesla T4 (15 GB), y la inferencia funciona en RTX 4090, RTX 3060 o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas de NVIDIA, AMD e Intel, y en CPU.
- Opciones de despliegue: PyTorch nativo (pesos safetensors), integración UCI según el repositorio del autor; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles para inferencia; durante el entrenamiento se alcanzaron 2.960-3.200 posiciones/s en una T4 con FP16 y torch.compile.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo (MCTS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessTransformer-9.2M | 9,24M | Secuencia fija de 64 casillas | 2.695 (400 sims) | MIT | Pesos y dataset abiertos en HF |
| Leela Chess Zero (redes pequenas) | No disponible | No aplica | No disponible | GPL (motor) / varias (redes) | Abierto |
| Stockfish NNUE | No disponible | No aplica | No disponible | GPLv3 | Abierto |

No se dispone de datos comparativos directos de benchmarks entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Los resultados de Elo y precision son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El modelo no es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y su "contexto" es una representacion fija de tablero.
- Riesgo de alucinacion en el sentido de movimientos suboptimos: aunque la tasa de legalidad sin mascara es del 100%, la precision Top-1 es del 54,3%, por lo que en modo 1-ply puede elegir jugadas inferiores a las de un motor con busqueda.
- Rendimiento limitado en posiciones de alta profundidad tactica: el Elo cae frente a Stockfish 19 a partir de 2.100 en modo 1-ply y de 2.800 en MCTS-400 (0 victorias, 7 tablas, 3 derrotas).
- Sesgos de los datos: entrenado sobre evaluaciones de Stockfish en la nube de Lichess y puzzles tacticos, lo que puede infrarrepresentar estilos de juego no tacticos o posiciones poco frecuentes en Lichess.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias; el dataset asociado es CC0-1.0.
- No se documentan limitaciones de idioma porque el modelo no es linguistico; no aplica.
- Para produccion, conviene validar el comportamiento en el rango de Elo objetivo y considerar el uso de MCTS para mitigar errores de la politica 1-ply.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azygod/chess-transformer-9m
- Dataset: https://huggingface.co/datasets/azygod/chess-transformer-37m
- Codigo fuente, pipeline de entrenamiento, UCI y Web UI: https://github.com/azygoss/chess-transformer
- Video de demostracion (partida vs Stockfish 19): https://huggingface.co/azygod/chess-transformer-9m/resolve/main/assets/chesstransformer_win_vs_sf19_2600.mp4
