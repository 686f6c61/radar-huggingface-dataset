# Arisp/chess-board-strong

## Resumen

chess-board-strong es un transformer de 22,2 millones de parámetros desarrollado por Arisp que predice el movimiento que jugaría un ajedrecista humano con Elo 2400 o superior a partir de la posición actual del tablero. El modelo se entrenó por imitación de 10 millones de partidas de Lichess (marzo de 2023 a junio de 2025) con ambos jugadores por encima de 2400, sin búsqueda, sin etiquetas de motor y sin máscara de legalidad. Es relevante porque ofrece un modelo de referencia abierto y ligero para imitación de juego humano y estudios de interpretabilidad, con un tamaño que cabe en cualquier GPU de consumo.

La entrada se representa como 64 tokens (una casilla cada uno) desde la perspectiva del bando que mueve, y pasa por un stem convolucional seguido de 12 bloques transformer. Dispone de dos cabezas: una de movimiento (source-destination sobre un vocabulario fijo de 1.968 movimientos) y otra de resultado (victoria, tablas o derrota). El modelo es la semilla 0 de un par de entrenamientos idénticos pensados para medir la varianza entre entrenamientos, y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con stem convolucional (3 conv 3x3 sobre tablero 8x8); 12 bloques pre-LayerNorm, d=384, 6 cabezas, MLP ReLU (x4), sin máscara |
| Parametros totales | 22.246.727 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de casilla (más tokens de estado: castling, en-passant, repetición y movimiento previo embebidos por casilla) |
| Tipos de cuantizacion | no disponible (pesos en bf16/safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo recibe 64 tokens, uno por casilla, en la vista del bando que mueve (para negras el tablero se espeja y se intercambian colores). A cada casilla se le suma la información de estado: derechos de enroque, casilla de paso, contador de repeticiones y casillas del movimiento previo. Un stem de tres convoluciones 3x3 sobre el tablero 8x8 produce una embedding por casilla, que alimenta 12 bloques transformer pre-LayerNorm (d=384, 6 cabezas, MLP ReLU con expansión x4, sin máscara). La cabeza de movimiento usa atención source-destination: cada casilla emite una query y una key, y el logit de un movimiento es el producto query-casilla-origen por key-casilla-destino, más un término de promoción, sobre un vocabulario fijo de 1.968 movimientos en el marco del que mueve. La cabeza de resultado produce victoria, tablas o derrota para el bando que mueve a partir de la media de los tokens finales.

El entrenamiento se hizo por imitación pura (sin búsqueda ni etiquetas de motor) sobre 10 millones de partidas rated de Lichess con ambos jugadores a 2400+, reloj inicial de al menos 180 s, y 5.000 partidas de validación (las más recientes). Cada época muestrea 16 posiciones aleatorias por partida (159,7 M posiciones por época). Se usó AdamW (betas 0.9/0.95, weight decay 0.1), batch de 2.048 posiciones en bf16, sobre una NVIDIA B200, durante 7 épocas con un único schedule coseno (pico 0.001, 2.000 pasos de warmup, hasta 1e-05), totalizando 545.860 pasos y aproximadamente 1.118 M posiciones. La pérdida combina entropía cruzada de movimiento (peso 1,0) y de resultado (peso 0,3). La pérdida de movimiento en validación bajó de 1,3988 (época 1) a 1,1972 (época 7), y se publicó el checkpoint con mejor pérdida de validación.

## Capacidades

- Predicción del movimiento más probable de un jugador humano de 2400+ Elo a partir de la posición actual.
- Estimación del resultado esperado (victoria, tablas o derrota) para el bando que mueve.
- Representación del tablero desde la perspectiva del bando que mueve, con espejado automático para negras.
- Incorporación de estado de partida: derechos de enroque, casilla de paso, repeticiones y movimiento previo.
- Evaluación restringida a movimientos legales mediante el vocabulario fijo de 1.968 movimientos y filtrado con python-chess.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento.
- Diseñado para estudios de interpretabilidad y comparación entre entrenamientos (semilla 0 frente a su gemelo).

## Casos de uso

- Análisis de estilo de juego humano: el modelo permite estimar qué jugaría un jugador de 2400+ en una posición dada, útil para estudiar aperturas, errores típicos y patrones de decisión en partidas de alto nivel.
- Entrenamiento de modelos de ajedrez por imitación: sirve como baseline reproducible para evaluar variantes de arquitectura, datos o representación de tablero en tareas de predicción de movimientos.
- Estudio de interpretabilidad: al ser un transformer pequeño con representación por casillas, permite analizar cómo distribuye la atención entre casillas, derechos de enroque o repeticiones en posiciones concretas.
- Evaluación de modelos de ajedrez: puede usarse como oponente para medir la calidad de otros modelos ligeros en partidas, siguiendo la escala de Maia-2 que el autor emplea (rating estimado de 2378 ± 37 frente a niveles del motor de Lichess).
- Investigación de variabilidad entre entrenamientos: comparado con su gemelo chess-board-strong-twin (mismos datos, distinta semilla) sirve para cuantificar cuánto cambia el comportamiento por azar en el entrenamiento.
- Generación de movimientos en pipelines de análisis estadístico: combinado con python-chess puede procesar lotes de posiciones y producir distribuciones de probabilidad sobre movimientos legales, útil para minería de datos de partidas.
- Prototipado docente o de divulgación: su tamaño de 22 M de parámetros y consumo reducido permiten ejecutarlo en un portátil para demostrar conceptos de imitación y transformers sobre tableros.

## Benchmarks y rendimiento

El autor reporta en la model card (evaluación sobre todas las posiciones de las 5.000 partidas de validación):

| Metrica | Valor |
|---|---|
| Perdida de movimiento (held-out) | 1,1975 |
| Top-1 (movimiento jugado es el top) | 58,9% |
| Entropia cruzada de resultado | 0,8615 |
| Rating en partidas contra niveles de Lichess (400 por nivel) | 2378 ± 37 (escala Maia-2) |

Pérdida de movimiento en validación al final de cada época: 1,3988; 1,3617; 1,3370; 1,3054; 1,2691; 1,2240; 1,1972. Comparación disponible sobre el modelo chess-board-weak, que obtiene 1939 ± 37 en la misma escala. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,2 M de parámetros en bf16 equivalen a unos 45 MB de pesos, más activaciones; el modelo cabe holgadamente en cualquier GPU consumer (incluso en 2-4 GB de VRAM con margen amplio, incluidas RTX 3060, RTX 4090 y similares).
- GPU recomendadas: cualquier GPU NVIDIA con soporte bf16 o fp16; el autor entrenó con una NVIDIA B200 para el entrenamiento, pero la inferencia es trivial en hardware muy modesto.
- Cabe en GPU consumer y en CPU; el cuello de botella suele ser la generación y filtrado de movimientos legales con python-chess más que la red.
- Opciones de despliegue: no hay integración oficial con vLLM, llama.cpp, Ollama o TGI; según la model card se carga con `safetensors.torch.load_file`, `torch` y las clases `BoardTransformer`, `encode_boards` y `mover_move_id` distribuidas en el repo. Requiere `torch`, `python-chess`, `numpy` y `safetensors`.
- Latencia y throughput: no disponibles de forma publicada; con 22 M de parámetros y 64 tokens de entrada, la inferencia por posición es del orden de milisegundos en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Rating (escala Maia-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-board-strong (este) | 22,2 M | Tablero actual (64 tokens) | 2378 ± 37 | MIT | Hugging Face (Arisp) |
| chess-board-weak | no disponible | Tablero actual | 1939 ± 37 | MIT (repositorio Arisp) | Hugging Face (Arisp) |
| chess-board-strong-twin | 22,2 M (misma arquitectura, otra semilla) | Tablero actual | no disponible | MIT (repositorio Arisp) | Hugging Face (Arisp) |
| chess-pgn-strong-twin | no disponible | Secuencia de movimientos en texto | no disponible | MIT (repositorio Arisp) | Hugging Face (Arisp) |
| chess-board-strong-rl | no disponible | Tablero actual, tras self-play | no disponible | MIT (repositorio Arisp) | Hugging Face (Arisp) |

No se dispone de comparación directa con modelos de otra familia (por ejemplo Maia-2) en los datos proporcionados, salvo la referencia a que la escala de rating empleada es la de Maia-2.

## Limitaciones y advertencias

- El modelo imita movimientos humanos de jugadores 2400+; no es un motor de ajedrez y no realiza búsqueda, por lo que su calidad táctica es limitada en posiciones críticas frente a motores.
- La cabeza de resultado define victoria, tablas o derrota, pero no existen garantías de calibración fuera de la distribución de datos de Lichess 2400+.
- El rating estimado (2378 ± 37 en escala Maia-2) no debe interpretarse como un Elo humano real; el propio autor advierte que no puede superar aproximadamente 2449 en esa escala.
- La evaluación top-1 del 58,9% indica que en más del 40% de las posiciones el movimiento jugado por el humano no es el más probable según el modelo.
- Está entrenado sobre partidas estándar de Lichess con reloj inicial de al menos 180 s y ambos jugadores a 2400+; el rendimiento fuera de ese régimen (partidas rápidas, niveles inferiores, variantes) no está documentado.
- No hay información sobre sesgos de estilo, aperturas o jugadores específicos, ni sobre el comportamiento en posiciones poco representadas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de uso de los datos de Lichess que subyacen al entrenamiento.
- El repositorio incluye código propio (`bt_model`, `bt_data`) que debe cargarse desde el snapshot; no hay integración estándar con servidores de inferencia.
- No es multilingüe ni un modelo de propósito general: no genera texto, código ni mantiene conversaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-board-strong
- Modelo gemelo (misma arquitectura, otra semilla): https://huggingface.co/Arisp/chess-board-strong-twin
- Modelo de secuencia PGN con los mismos juegos: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Modelo débil (1000-1300 Elo): https://huggingface.co/Arisp/chess-board-weak
- Modelo tras self-play: https://huggingface.co/Arisp/chess-board-strong-rl
- Código y experimentos: https://github.com/AriSpiesberger/Memorize
