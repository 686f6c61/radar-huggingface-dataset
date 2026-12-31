# Arisp/chess-pgn-weak

## Resumen

chess-pgn-weak es un transformer decoder-only de 51 millones de parámetros desarrollado por Arisp que juega al ajedrez escribiendo movimientos en formato PGN, carácter a carácter. A diferencia de un motor de ajedrez clásico, el modelo nunca ve el tablero ni conoce las reglas: aprende únicamente a partir de 10 millones de partidas reales de Lichess donde ambos jugadores tenían un ELO entre 1000 y 1300, imitando el estilo y los errores de jugadores de ese nivel.

El modelo sigue el enfoque del artículo *Transcendence: Generative Models Can Outperform The Experts That Train Them* (Zhang et al., NeurIPS 2024), aplicando modelado de lenguaje a nivel de carácter sobre movimientos SAN concatenados (por ejemplo, `;1.e4 e5 2.Nf3 ...`). Con un contexto de 1.024 caracteres, puede reconstruir posiciones a partir del historial textual y predecir el siguiente movimiento con una tasa de acierto del 50% en posiciones de su banda de ELO.

Es relevante como experimento controlado de imitación de habilidades humanas en un dominio con reglas estrictas y como componente de la familia de modelos de ajedrez del mismo autor, que incluye variantes "strong" entrenadas con partidas de 2400+ y variantes basadas en tablero. Su licencia MIT y su reducido tamaño (0,2 GB) permiten ejecutarlo en CPU para análisis y estudios académicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 50.997.248 (~51 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantización | no disponible (pesos en safetensors; bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible (dominio específico: notación SAN de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 16 capas, dimensión oculta de 512, 8 cabezas de atención, MLP con activación ReLU, embeddings posicionales aprendidos y un vocabulario de 33 caracteres. El entrenamiento utiliza entropía cruzada de siguiente carácter sobre ventanas de 1.024 caracteres que siempre comienzan al inicio de una partida, con 128 ventanas (131.072 caracteres) por paso.

El dataset contiene 10 millones de partidas estándar valoradas de Lichess (junio de 2025 y parte de mayo de 2025), con ambos jugadores en la banda 1000-1300 y reloj inicial de al menos 180 segundos, lo que supone unos 3.420 millones de caracteres. Se empleó AdamW (betas 0,9/0,95, weight decay 0,1), learning rate de 2e-4 tras 2.000 pasos de warmup con decaimiento coseno hasta 2e-5, en precisión bf16 sobre una NVIDIA B200, durante 200.000 pasos máximos. El early stopping se activó en el paso 138.500 (mejor pérdida en validación en el paso 130.500), lo que equivale a unas 5 pasadas sobre los caracteres de entrenamiento. No se realizó RLHF ni DPO: el modelo es puramente imitativo.

## Capacidades

- Generación de movimientos de ajedrez en notación SAN carácter a carácter a partir del historial textual de la partida.
- Imitación del estilo de juego de jugadores de ELO 1000-1300, incluidos errores típicos de ese nivel.
- Reconstrucción implícita de la posición a partir del texto PGN, sin acceso al tablero.
- Generación muestreada (temperatura mayor que 0) o greedy para explorar variantes de juego.
- Tasa de movimientos legales del 99,67% en modo greedy y del 98,93% con muestreo T=1 sobre posiciones de su banda.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades multilingües generales.

## Casos de uso

- Investigación sobre imitación generativa de expertos: replicar el experimento del artículo de Zhang et al. en un dominio de reglas cerradas, comparando la precisión del modelo frente a la de los jugadores que lo entrenaron.
- Análisis de errores en ajedrez amateur: usar la distribución de probabilidad del modelo para estudiar qué movimientos son "plausibles" en la banda 1000-1300 y detectar patrones de error recurrentes.
- Generación sintética de partidas de nivel principiante: producir PGN con temperatura muestreada para aumentar datasets de jugadores de ese rango.
- Educación y entrenamiento: crear ejercicios de "encuentra el error" a partir de posiciones donde el modelo propone jugadas típicamente débiles.
- Benchmark de modelos: servir como referencia de jugador "débil" en comparaciones controladas junto a chess-pgn-strong y las variantes de tablero del mismo autor.
- Estudios de robustez fuera de dominio: evaluar cómo se degrada un modelo de lenguaje entrenado en una banda concreta al enfrentarse a posiciones de nivel 2400+.

## Benchmarks y rendimiento

| Métrica | Partidas 1000-1300 | Partidas 2400+ |
|---|---|---|
| Pérdida en validación (bits por carácter) | 0,4126 | no disponible |
| Acierto del movimiento top (greedy) | 50,0% | 41,4% |
| Sorpresa media del movimiento jugado (nats) | 1,56 | 1,85 |
| Movimientos ilegales, greedy | 0,33% | 0,30% |
| Movimientos ilegales, T=1 | 1,07% | 1,33% |

La evaluación de aciertos se realizó sobre 20.000 posiciones de validación (10.000 por banda) y la de legalidad sobre 3.000 posiciones por banda. No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precisión bf16/fp16 (~200 MB de pesos) y alrededor de 0,1 GB en int8; el modelo funciona en CPU.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM es suficiente (incluso iGPU); no requiere A100, H100 ni RTX 4090.
- Cabe sobradamente en cualquier GPU consumer, incluida una GTX 1050 o una RTX 3050.
- Opciones de despliegue: carga directa con PyTorch y safetensors usando el código `pgn_model.py` incluido en el repositorio; no se ha confirmado compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; con 51 M de parámetros y contexto de 1.024, la inferencia en CPU debería ser de decenas de milisegundos por movimiento, aunque no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acierto greedy (banda propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-pgn-weak | ~51 M | 1.024 caracteres | 50,0% | MIT | Hugging Face (Arisp) |
| chess-pgn-strong | no disponible | no disponible | no disponible | no disponible | Hugging Face (Arisp) |
| chess-pgn-weak-twin | no disponible | no disponible | no disponible | no disponible | Hugging Face (Arisp) |
| chess-board-weak | no disponible | no disponible | no disponible | no disponible | Hugging Face (Arisp) |

Los modelos de la familia del mismo autor comparten receta de entrenamiento y licencia según la información disponible; las variantes "strong" se entrenan con partidas de 2400+ y las "board" reciben la posición en lugar del texto PGN. No se dispone de datos de benchmarks de esas variantes en la información proporcionada.

## Limitaciones y advertencias

- Movimientos ilegales: el modelo no conoce las reglas y produce aproximadamente un 0,33% de jugadas ilegales en modo greedy y un 1,07% con muestreo; el código de generación reintenta hasta 5 veces y devuelve `None` si todas fallan.
- Contexto limitado a 1.024 caracteres: hacia el movimiento 80-100 el inicio de la partida deja de caber, el modelo pierde la reconstrucción de la posición y la tasa de acierto se reduce a la mitad. No se entrena con caracteres más allá de los primeros 1.024 de cada partida.
- No es un motor de ajedrez: imita a jugadores de 1000-1300 ELO, incluidos sus errores, y difícilmente superará a un motor tradicional en fuerza de juego.
- Sesgos de dominio: entrenado solo con partidas Lichess de una banda de ELO y un rango temporal concreto (mayo-junio de 2025), con reloj inicial de al menos 180 segundos.
- Licencia MIT, sin restricciones de uso comercial conocidas.
- Temperatura 0 con reintentos en bucle: el autor advierte de que en greedy los reintentos repiten los mismos caracteres, por lo que conviene muestrear cuando un movimiento resulte ilegal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-weak
- Twin por movimiento: https://huggingface.co/Arisp/chess-pgn-weak-twin
- Variante strong con PGN: https://huggingface.co/Arisp/chess-pgn-strong
- Variantes basadas en tablero: https://huggingface.co/Arisp/chess-board-weak, https://huggingface.co/Arisp/chess-board-strong
- Artículo de referencia: *Transcendence: Generative Models Can Outperform The Experts That Train Them* (Zhang et al., NeurIPS 2024), no disponible URL directa en la información proporcionada.
