# Arisp/chess-board-weak-rl

## Resumen

chess-board-weak-rl es un modelo Transformer de ajedrez desarrollado por Arisp que predice el movimiento más probable y el resultado esperado de una posición a partir de la representación del tablero actual. Se trata de un ajuste por aprendizaje por refuerzo (self-play) del modelo base Arisp/chess-board-weak, que a su vez se entrenó con partidas de jugadores de nivel 1000-1300 Elo. El modelo tiene 22.246.727 parámetros y se distribuye en formato safetensors con licencia MIT.

La relevancia del modelo radica en que documenta un experimento de RL puro sin motor de ajedrez ni movimientos humanos en la fase de refuerzo: el modelo jugó contra sí mismo y contra versiones anteriores, aprendiendo únicamente de los resultados. Se publican cuatro checkpoints intermedios (actualizaciones 937, 2.342, 4.685 y 9.370) y una completa tabla de evaluación frente al modelo de partida, frente a chess-board-strong y en tareas de puzzles y predicción de movimientos humanos.

Es un modelo de investigación orientado a estudiar cómo evoluciona la fuerza de juego y la calibración de probabilidades bajo self-play, no un motor de ajedrez para producción. No incorpora búsqueda (sin MCTS ni alpha-beta) y sus métricas se expresan en puntos por partida sobre 2.000 partidas, con un intervalo del 95% de como máximo ±0,022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (BoardTransformer) sobre representación del tablero de ajedrez |
| Parametros totales | 22.246.727 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada basada en posición de tablero, no en secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (Pytorch) |

## Arquitectura y entrenamiento

El modelo es un Transformer denominado BoardTransformer que recibe una codificación del tablero actual (mediante las funciones `encode_boards` y `mover_move_id` del módulo `bt_data`) y produce dos salidas: una distribución de probabilidad sobre movimientos legales (`out["move"]`) y una distribución de resultado para el bando que mueve (`out["result"]`, con clases victoria/empate/derrota). La implementación se apoya en `torch`, `python-chess`, `numpy` y `safetensors`.

La fase de RL parte de Arisp/chess-board-weak, entrenado con partidas de jugadores de 1000-1300 Elo. En el ajuste por refuerzo se usaron 599.690 posiciones iniciales provenientes de partidas humanas, con lotes de 64 posiciones × 16 partidas por actualización y todos los pesos entrenables. Se empleó Dr. GRPO con un segundo modelo del mismo tamaño como crítico, un paso por lote, tasa de aprendizaje de 1e-5, penalización de 0,01 por alejarse del modelo de partida, y temperatura de muestreo de movimientos de 1, y de 0,5 tras 8 plies. El entrenamiento se realizó los días 21 y 22 de diciembre de 2026. Algunos ajustes, como la semilla, no se registraron. El código y las verificaciones están en el repositorio AriSpiesberger/Memorize.

## Capacidades

- Predicción del movimiento más probable en una posición de ajedrez dada, con probabilidades por movimiento legal.
- Estimación del resultado esperado (victoria, empate o derrota) para el bando que mueve.
- Evaluación de posiciones de ajedrez codificadas como tablero, incluyendo la pila de movimientos para detectar el último movimiento y las repeticiones.
- Soporte para evaluación sin búsqueda (el modelo no integra MCTS ni alpha-beta).
- Capacidad de resolver puzzles de ajedrez (44,7% de acierto en 22.517 puzzles difíciles de Lichess en el checkpoint final).
- Capacidad de predecir movimientos humanos (50,8% de coincidencia con el movimiento jugado en 10.000 posiciones de partidas online).
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni agentes.
- No dispone de capacidades multilingües al no ser un modelo de lenguaje.

## Casos de uso

- Análisis de posiciones de ajedrez en herramientas de estudio: el modelo puede sugerir el movimiento más probable y estimar el resultado esperado para el bando que mueve, útil para generar explicaciones o comparar alternativas en un tablero.
- Investigación en aprendizaje por refuerzo: sirve como punto de partida para reproducir y extender el experimento de self-play con Dr. GRPO y critic, evaluando la evolución de la fuerza de juego en los checkpoints intermedios.
- Generación de datos sintéticos de ajedrez: el modelo puede muestrear movimientos según sus probabilidades para producir partidas etiquetadas con resultado, útiles para entrenar otros modelos o para análisis estadísticos.
- Evaluación de jugadores y posiciones: al predecir el movimiento humano, puede usarse para medir la similitud entre las decisiones de un jugador real y las del modelo, en el rango 1000-1300 Elo.
- Detección de desviaciones en aperturas: permite comparar la variedad de aperturas generadas por el modelo frente a las de jugadores humanos del mismo nivel, útil en estudios de estilo de juego.
- Benchmarks de puzzles: sirve como referencia para medir la capacidad de resolución de puzzles de Lichess en modelos de ajedrez sin búsqueda, con la métrica publicada del 44,7% en el checkpoint final.
- Estudio de calibración de probabilidades: al comparar los resultados con y sin control de seguridad ("made equally sure"), se puede analizar cómo la confianza del modelo afecta a su fuerza de juego.

## Benchmarks y rendimiento

Los datos publicados en la model card se presentan en la siguiente tabla. Las puntuaciones son puntos por partida (victoria 1, empate 0,5) sobre 2.000 partidas sin búsqueda; 0,5 indica igualdad. El intervalo de confianza del 95% es como máximo ±0,022. La columna "made equally sure" ajusta el modelo de partida para que tenga la misma seguridad media que el checkpoint evaluado. Los puzzles son el primer movimiento correcto en 22.517 puzzles difíciles de Lichess. Los movimientos humanos son coincidencia del movimiento predicho con el jugado en 10.000 posiciones de partidas online.

| Checkpoint | Actualización | Fracción del pase | Contra el modelo de partida | Made equally sure | Contra chess-board-strong | Puzzles resueltos | Movimientos humanos predichos |
|---|---|---|---|---|---|---|---|
| inicio | 0 | 0 | – | – | 0,042 | 33,1% | 53,8% |
| update-937 | 937 | 0,1 | 0,920 | 0,852 | 0,314 | 39,9% | 51,1% |
| update-2342 | 2.342 | 0,25 | 0,934 | 0,881 | 0,338 | 42,9% | 50,9% |
| update-4685 | 4.685 | 0,5 | 0,949 | 0,902 | 0,378 | 42,9% | 51,1% |
| update-9370 | 9.370 | 1,0 | 0,954 | 0,902 | 0,403 | 44,7% | 50,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada, pero con 22,2 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 89 MB de pesos, por lo que la inferencia cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de VRAM libre es suficiente, incluidas RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: carga directa con PyTorch y `safetensors` siguiendo el código de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de tablero de ajedrez).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card incluye una tabla de la familia de modelos del autor. Se comparan los modelos "Board" relevantes:

| Modelo | Tipo | Datos de entrenamiento | Self-play RL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-board-weak-rl (este) | Board, ve la posición actual | Jugadores 1000-1300 Elo + self-play | Sí, un pase completo | MIT | Público en Hugging Face |
| chess-board-weak | Board, ve la posición actual | Jugadores 1000-1300 Elo | No | no disponible | Público en Hugging Face |
| chess-board-strong | Board, ve la posición actual | Jugadores 2400+ Elo | No | no disponible | Público en Hugging Face |
| chess-board-strong-rl | Board, ve la posición actual | Jugadores 2400+ Elo + self-play | Sí, checkpoints | no disponible | Público en Hugging Face |

En la comparación publicada, el checkpoint final de chess-board-weak-rl obtiene 0,403 puntos por partida contra chess-board-strong (0,5 sería igualdad), frente a 0,042 del modelo de partida. No se dispone de comparativas con motores de ajedrez externos ni con modelos de otras familias.

## Limitaciones y advertencias

- Los movimientos se muestrean aleatoriamente según sus probabilidades, por lo que un modelo que simplemente es más seguro en sus movimientos ya puntúa mejor; la comparación "made equally sure" intenta controlar este efecto.
- El modelo predice peor los movimientos humanos que el modelo de partida (50,8% frente a 53,8%) y juega menos aperturas distintas.
- No ha jugado contra ningún motor de ajedrez, por lo que las puntuaciones no equivalen a una puntuación Elo.
- Solo se ha realizado una ejecución con una semilla, y algunos ajustes (como la semilla) no se registraron; la variabilidad entre ejecuciones no se conoce.
- No se dispone de información sobre sesgos, idiomas, cuantizaciones ni latencia.
- La licencia MIT permite uso comercial, pero el modelo es de investigación y no está pensado para producción como motor de ajedrez.
- No incorpora búsqueda, por lo que su fuerza de juego es limitada en comparación con motores de ajedrez convencionales.
- La información sobre el modelo base chess-board-weak es limitada y no se detallan sus datos de entrenamiento más allá del rango Elo de los jugadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-board-weak-rl
- Modelo base: https://huggingface.co/Arisp/chess-board-weak
- Modelo chess-board-strong: https://huggingface.co/Arisp/chess-board-strong
- Otros modelos de la familia chess-board: https://huggingface.co/Arisp/chess-board-strong-twin, https://huggingface.co/Arisp/chess-board-strong-rl, https://huggingface.co/Arisp/chess-board-strong-5ep, https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Modelos PGN: https://huggingface.co/Arisp/chess-pgn-strong, https://huggingface.co/Arisp/chess-pgn-weak, https://huggingface.co/Arisp/chess-pgn-strong-twin, https://huggingface.co/Arisp/chess-pgn-weak-twin, https://huggingface.co/Arisp/chess-pgn-strong-seed1, https://huggingface.co/Arisp/chess-pgn-strong-rl, https://huggingface.co/Arisp/chess-pgn-weak-rl
- Código y verificaciones: https://github.com/AriSpiesberger/Memorize
