# Arisp/chess-board-strong-rl

## Resumen

chess-board-strong-rl es una versión de ajedrez entrenada con aprendizaje por refuerzo mediante auto-juego (self-play) a partir del modelo base chess-board-strong, desarrollado por el usuario Arisp. El modelo recibe la posición actual del tablero y predice la jugada más probable junto con la probabilidad de victoria, tablas o derrota para el bando que mueve. No utiliza ningún motor de ajedrez ni movimientos humanos en la fase de refuerzo: aprende exclusivamente de partidas contra sí mismo y contra versiones anteriores.

El modelo parte de un transformer de 22,2 millones de parámetros inicializado con pesos afinados sobre partidas de jugadores con Elo 2400+. El entrenamiento de refuerzo se realizó con Dr. GRPO y un crítico del mismo tamaño, con 558.282 posiciones iniciales y hasta 4.362 actualizaciones (aproximadamente la mitad de un pase completo de 8.723). Se publican tres checkpoints (0.1, 0.25 y 0.5 del pase) en el repositorio, lo que permite evaluar la evolución del rendimiento.

Es relevante porque demuestra que el RL por auto-juego sin motor mejora sustancialmente la capacidad táctica frente a la imitación supervisada, aunque a costa de predecir peor los movimientos humanos y reducir la variedad de aperturas. La licencia MIT y el formato safetensors facilitan su uso en investigación y experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (BoardTransformer) |
| Parámetros totales | 22.246.727 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: posición actual del tablero; no se especifica ventana) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo específico de ajedrez, no multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer denominada BoardTransformer que codifica la posición actual del tablero (con historial de jugadas para detectar repeticiones) y produce dos salidas: una distribución sobre jugadas y una distribución sobre resultados (victoria, tablas, derrota). El entrenamiento de RL utilizó Dr. GRPO con un modelo crítico del mismo tamaño que el actor, 64 posiciones por lote y 16 partidas por actualización, sobre un conjunto de 558.282 posiciones iniciales procedentes de partidas humanas. El learning rate fue de 1e-5, con una penalización de 0,01 por alejarse del modelo de partida, muestreo a temperatura 1 y temperatura 0,5 a partir de la jugada 8.

Se anuncia una única ejecución con una sola semilla (no registrada), lo que limita la reproducibilidad estadística. El entrenamiento se realizó íntegramente sobre auto-juego desde el modelo base, sin motores ni supervisión humana en esta fase. La documentación indica que el proceso se detuvo de forma inexplicada aproximadamente a mitad de un pase completo (4.362 de 8.723 actualizaciones).

## Capacidades

- Predicción de la siguiente jugada en una posición de ajedrez dados los parámetros del tablero.
- Estimación del resultado de la partida (victoria, tablas o derrota) desde el punto de vista del bando que mueve.
- Tiene en cuenta el historial de jugadas para detectar repeticiones.
- Evaluación de posiciones de ajedrez sin necesidad de motor externo.
- Soporte de tool calling, function calling o agentes: no disponible.
- Capacidades multilingües: no disponible (modelo específico de ajedrez).
- Capacidad táctica: resuelve el 77,2% de 22.517 puzzles difíciles de Lichess en el checkpoint 0.5, frente al 70,9% del modelo base.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a juegos: el modelo sirve como base para replicar experimentos de auto-juego sin motores y analizar el efecto del RL sobre un transformer pequeño.
- Evaluación comparativa de checkpoints: los tres checkpoints publicados permiten estudiar la curva de mejora frente al modelo base con métricas objetivas (puntos por partida, puzzles resueltos).
- Generación de jugadas en interfaces de análisis aficionado: integrable con python-chess para sugerir movimientos en partidas de práctica, dado su bajo requisito de recursos.
- Estudio de diversidad de aperturas: permite analizar cómo el RL reduce la variedad de jugadas en posiciones iniciales respecto al modelo base.
- Benchmark de jugadores sintéticos: las métricas de puntos por partida contra chess-board-strong y chess-board-weak permiten construir torneos sintéticos de comparación.
- Docencia e investigación en ajedrez computacional: por su licencia MIT y tamaño reducido (0,3 GB de repositorio), resulta adecuado como caso de estudio en asignaturas de aprendizaje automático.

## Benchmarks y rendimiento

Datos proporcionados por el autor, sobre 2.000 partidas sin búsqueda (intervalo de confianza del 95% de ±0,022 en puntos por partida):

| Actualización | Proporción del pase | Contra el modelo inicial | Contra el inicial "igualmente seguro" | Contra chess-board-weak | Puzzles resueltos | Movimientos humanos predichos |
|---|---|---|---|---|---|---|
| inicio | 0 | – | – | 0,956 | 70,9% | 52,1% |
| 872 | 0,1 | 0,765 | 0,653 | 0,991 | 75,9% | 48,7% |
| 2.181 | 0,25 | 0,787 | 0,707 | 0,993 | 76,3% | 48,4% |
| 4.362 | 0,5 | 0,784 | 0,720 | 0,992 | 77,2% | 48,1% |

Los puzzles corresponden a 22.517 puzzles difíciles de Lichess; los movimientos humanos, a 10.000 posiciones de partidas en línea. No se han publicado resultados de benchmarks comparables con MMLU, HumanEval o GSM8K por tratarse de un modelo específico de ajedrez.

## Requisitos de hardware

- Parámetros totales de 22,2 millones, lo que implica una huella de memoria muy reducida.
- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (float32), sin cuantización publicada; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con más de 1 GB de memoria, incluidas tarjetas integradas y RTX series 30/40; no se requiere A100 ni H100.
- Opciones de despliegue: inferencia directa con PyTorch (safetensors + python-chess); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- El repositorio completo ocupa 0,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arisp/chess-board-strong-rl | 22,2 M | no disponible | 0,765–0,787 vs base; 77,2% puzzles | MIT | Público en HF |
| Arisp/chess-board-strong (base) | no disponible en la información | no disponible | 70,9% puzzles; referencia 0,5 vs sí mismo | MIT (según tabla de la model card) | Público en HF |
| Arisp/chess-board-weak | no disponible | no disponible | no disponible | no disponible | Público en HF |
| Arisp/chess-board-strong-twin | no disponible | no disponible | no disponible | no disponible | Público en HF |

Los modelos de la familia chess-board de Arisp constituyen las alternativas naturales; no se dispone de datos de benchmarks frente a motores de ajedrez ni frente a otros modelos ajedrecísticos externos.

## Limitaciones y advertencias

- Las jugadas se muestrean según sus probabilidades, de forma que un modelo más seguro de sí mismo obtiene mejor puntuación; el autor publica también resultados "igualmente seguros" para controlar este sesgo.
- Predice peor los movimientos humanos que el modelo base (48,1% frente a 52,1%) y juega menos aperturas distintas.
- No ha jugado contra ningún motor de ajedrez; las cifras no son una estimación de rating Elo.
- Existe una sola ejecución con una única semilla, y la semilla no fue registrada, lo que limita la reproducibilidad.
- El entrenamiento se detuvo aproximadamente a mitad de pase por causas no documentadas.
- El idioma y el dominio son muy restringidos: el modelo solo procesa posiciones de ajedrez.
- No hay datos sobre cuantizaciones ni sobre despliegue en motores de inferencia optimizados.
- La licencia MIT permite uso comercial, pero no se han documentado términos adicionales específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-board-strong-rl
- Modelo base: https://huggingface.co/Arisp/chess-board-strong
- Modelo weak: https://huggingface.co/Arisp/chess-board-weak
- Twin: https://huggingface.co/Arisp/chess-board-strong-twin
- Variante RL weak: https://huggingface.co/Arisp/chess-board-weak-rl
- Variante 5 épocas: https://huggingface.co/Arisp/chess-board-strong-5ep
- Variante 5 épocas con réplica: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- PGN strong: https://huggingface.co/Arisp/chess-pgn-strong
- PGN strong twin: https://huggingface.co/Arisp/chess-pgn-strong-twin
- PGN strong seed1: https://huggingface.co/Arisp/chess-pgn-strong-seed1
- PGN strong RL: https://huggingface.co/Arisp/chess-pgn-strong-rl
- Código y comprobaciones: https://github.com/AriSpiesberger/Memorize
