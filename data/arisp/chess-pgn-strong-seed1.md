# Arisp/chess-pgn-strong-seed1

## Resumen

`chess-pgn-strong-seed1` es un transformer a nivel de carácter de 51 millones de parámetros desarrollado por el usuario Arisp, entrenado para predecir el siguiente carácter en notación PGN (Portable Game Notation) de partidas de ajedrez. El modelo lee la partida como texto, un carácter cada vez, y aprende a continuar la secuencia de jugadas, imitando el estilo de jugadores con puntuación Elo de 2400 o superior a partir de 10 millones de partidas de Lichess.

Se trata de la segunda ejecución de entrenamiento del modelo `chess-pgn-strong` (que usó la semilla 0), realizada con una semilla aleatoria distinta (semilla 1) y una planificación de tasa de aprendizaje ligeramente diferente. Su propósito principal es servir de control experimental: un segundo entrenamiento idéntico en arquitectura y datos permite aislar cuánta diferencia entre modelos se debe al azar de la inicialización y del orden de las ventanas de entrenamiento frente a diferencias reales de método.

Su relevancia reside en el ámbito de la investigación experimental sobre modelos de ajedrez a nivel de carácter y en la interpretación de resultados de entrenamiento, no en el rendimiento como motor de ajedrez. El contexto de 1.024 caracteres es una restricción importante: más allá de la jugada 80-100 la partida deja de caber.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter (PGNTransformer) |
| Parámetros totales | 50.997.248 (aproximadamente 51 M) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrada: notación PGN de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer a nivel de carácter que procesa la notación PGN como una secuencia de caracteres y se entrena con pérdida de entropía cruzada de predicción del siguiente carácter sobre ventanas de 1.024 caracteres, cada una comenzando al inicio de una partida. En cada paso se procesan 128 ventanas (131.072 caracteres). El optimizador es AdamW con betas 0,9/0,95 y decaimiento de pesos 0,1, en precisión bf16, sobre una única GPU NVIDIA B200.

La tasa de aprendizaje es de 0,0002 tras 2.000 pasos de calentamiento, con decaimiento coseno hasta 2e-05 a lo largo de 250.000 pasos, en una sola ejecución sin parada temprana. El checkpoint corresponde al mejor valor de pérdida en el conjunto de validación, en el paso 242.500. La diferencia principal respecto a `chess-pgn-strong` (además de la semilla) es la planificación: `chess-pgn-strong` usó un coseno de 200.000 pasos seguido de tres reinicios cortos de ajuste fino, mientras que este modelo ejecutó un único coseno de 250.000 pasos.

## Capacidades

- Generación de texto en notación PGN a nivel de carácter, prediciendo la siguiente jugada dado el historial de la partida.
- Modelado del estilo de juego de jugadores con Elo 2400+ mediante imitación de texto.
- Continuación de secuencias de partidas de ajedrez a partir de una posición representada por su historial en PGN.
- Generación de jugadas SAN a partir de un tablero cuyo estado se deduce del historial de movimientos.
- Capacidad de control experimental: permite medir variabilidad entre entrenamientos con la misma arquitectura y datos.
- No dispone de soporte de tool calling, agentes, visión, audio ni capacidades multilingües generales.

## Casos de uso

- Control experimental de entrenamientos: usado junto a `chess-pgn-strong` para comparar dos ejecuciones con la misma arquitectura y datos pero distinta semilla y planificación, y así determinar si las diferencias observadas entre modelos superan la variabilidad natural del entrenamiento.
- Investigación sobre modelos de lenguaje a nivel de carácter en dominios estructurados: el PGN como texto permite estudiar cómo un transformer a nivel de carácter aprende reglas de un dominio formal (movimientos legales de ajedrez) sin un módulo específico.
- Análisis de la variabilidad de semillas en modelos de 51 millones de parámetros: sirve como ejemplo reproducible de cuánto cambia un modelo de este tamaño al reentrenarlo con otra semilla.
- Estudio del efecto de la planificación de tasa de aprendizaje: la comparación con `chess-pgn-strong` (coseno de 200.000 pasos más reinicios frente a un único coseno de 250.000) permite aislar el impacto de la planificación.
- Generación de continuaciones de partidas con jugadas de nivel alto: para posiciones con historial PGN dentro de los 1.024 caracteres, el modelo puede proponer jugadas razonables imitando a jugadores de 2400+.
- Benchmarking de modelos de jugadas a nivel de carácter: los resultados de pérdida de validación (0,3566 bits por carácter) permiten comparar arquitecturas o configuraciones de entrenamiento sobre el mismo conjunto de partidas.
- Evaluación de la ilegalidad de jugadas generadas: el modelo ocasionalmente produce jugadas ilegales, lo que sirve para estudiar cómo un modelo de lenguaje puntual aprende restricciones formales cuando la validación se delega al postprocesado.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Pérdida de validación (conjunto de 5.000 partidas) | 0,3566 bits por carácter (0,2472 nats) |
| Pérdida de validación de `chess-pgn-strong` (referencia) | 0,3622 bits por carácter (0,2511 nats) |
| Variación de pérdida en los últimos 10.000 pasos | Menos de 0,0005 nats |

No se han publicado resultados de benchmarks en la información disponible (no hay evaluación en partidas ni en problemas de ajedrez).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51 millones de parámetros en fp32 rondaría los 200 MB, y en bf16/fp16 alrededor de 100 MB, aunque no se ha confirmado una estimación oficial.
- GPU recomendadas: entrenado con una NVIDIA B200; para inferencia, cualquier GPU o incluso CPU debería ser suficiente por el tamaño del modelo (en el ejemplo de uso se pasa `dev="cpu"`).
- Cabe en GPU de consumo: sí, con 51 millones de parámetros cabe con holgura en cualquier GPU de consumo actual, aunque no se ha publicado una tabla de hardware recomendado.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la clase `PGNTransformer` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pérdida de validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chess-pgn-strong-seed1` (este) | 51 M | 1.024 caracteres | 0,3566 bits/carácter | MIT | Público |
| `chess-pgn-strong` | 51 M | 1.024 caracteres | 0,3622 bits/carácter | MIT | Público |
| `chess-pgn-strong-twin` | 51 M | 1.024 caracteres | No disponible | MIT | Público |
| `chess-pgn-weak` | No disponible | 1.024 caracteres (según `chess-pgn-strong`) | No disponible | MIT | Público |

## Limitaciones y advertencias

- El modelo conoce la posición únicamente a partir del historial de movimientos; no utiliza una representación explícita del tablero.
- Ocasionalmente genera jugadas ilegales; en el ejemplo de uso se aplica un filtro tras cinco intentos fallidos.
- El contexto de 1.024 caracteres limita la longitud de la partida: pasada la jugada 80-100, la partida ya no cabe en la ventana.
- Imita a jugadores de 2400+, incluidos sus errores; no es un motor de ajedrez y no debe usarse como tal en producción competitiva.
- No ha sido evaluado en partidas ni en problemas de ajedrez según la model card.
- No hay datos sobre sesgos conocidos ni sobre restricciones idiomáticas, aunque el dominio de uso es estrictamente el PGN de ajedrez.
- La licencia MIT permite uso comercial, pero no hay información sobre cuantización, optimizaciones de inferencia ni soporte de despliegue.
- El historial de entrenamiento es reproducible (B200, bf16, pasos documentados), pero no se especifica el conjunto de datos completo más allá de las 10 millones de partidas de Lichess con jugadores de 2400+.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-strong-seed1
- Modelo de referencia `chess-pgn-strong`: https://huggingface.co/Arisp/chess-pgn-strong
- `chess-pgn-strong-twin`: https://huggingface.co/Arisp/chess-pgn-strong-twin
- `chess-pgn-strong-rl`: https://huggingface.co/Arisp/chess-pgn-strong-rl
- `chess-pgn-weak`: https://huggingface.co/Arisp/chess-pgn-weak
- `chess-board-strong`: https://huggingface.co/Arisp/chess-board-strong
- `chess-board-weak`: https://huggingface.co/Arisp/chess-board-weak
- `chess-board-strong-twin`: https://huggingface.co/Arisp/chess-board-strong-twin
- `chess-board-strong-rl`: https://huggingface.co/Arisp/chess-board-strong-rl
- `chess-board-weak-rl`: https://huggingface.co/Arisp/chess-board-weak-rl
- `chess-board-strong-5ep`: https://huggingface.co/Arisp/chess-board-strong-5ep
- `chess-board-strong-5ep-reply`: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- `chess-pgn-weak-twin`: https://huggingface.co/Arisp/chess-pgn-weak-twin
- `chess-pgn-strong-rl`: https://huggingface.co/Arisp/chess-pgn-strong-rl
- `chess-pgn-weak-rl`: https://huggingface.co/Arisp/chess-pgn-weak-rl
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
