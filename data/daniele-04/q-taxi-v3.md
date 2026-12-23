# Daniele-04/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo tabular (Q-learning) publicado por Daniele-04 en Hugging Face. No se trata de una red neuronal ni de un modelo de lenguaje: es una tabla de valores Q de 500 x 6 entradas que resuelve el entorno Taxi-v3 de Gymnasium (una cuadrícula de 25 celdas con 500 estados y 6 acciones) maximizando la recompensa media en el conjunto de episodios de evaluación del curso de Deep RL de Hugging Face.

El modelo es relevante como experimento de optimización sobre un benchmark público: el autor declara haber seleccionado la tabla final usando los inicios de evaluación publicados, consiguiendo 100 de 100 pasajeros entregados y una recompensa media de 7,18 +/- 2,17 en 100 episodios del curso, con una puntuación de 5,0057 bajo la regla del curso (media menos desviación estándar poblacional). El propio autor advierte de que el resultado no estima generalización y que, para rutas más cortas, conviene usar la política de ruta mínima incluida.

Al tratarse de un agente tabular de juguete, su interés es didáctico y metodológico (análisis de selección de políticas, techo teórico de políticas deterministas estacionarias), no de producción. Incluye código de entrenamiento, optimización, evaluación y verificación, así como trazas y ficheros de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla de valores Q de 500 x 6, sin red neuronal) |
| Parametros totales | 3.000 entradas (500 estados x 6 acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observacion discreta del entorno Taxi-v3 (500 estados) |
| Tipos de cuantizacion | no disponible (tabla NumPy de punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | qtable.npy (NumPy), q-learning.pkl (pickle, compatibilidad con el notebook del curso) |

## Arquitectura y entrenamiento

El agente es una tabla Q tabular de 500 x 6 entrenada con Q-learning de un paso sobre el entorno Taxi-v3 de Gymnasium 0.29.1. El entrenamiento online parte de ceros y aplica 25.000 episodios con las recompensas originales, tasa de aprendizaje 0,7, factor de descuento 0,95 y un límite de 99 pasos por episodio; epsilon decae de 1 hacia 0,05. La semilla 720241 produjo la tabla de referencia y 2.400 transiciones estado-acción observadas.

Sobre esas transiciones se aplicó un proceso de replay: 512 lotes, cada uno con 64 réplicas entrenadas desde cero durante 60 barridos, incluyendo cada transición con probabilidad 0,35 por barrido y bootstrapping solo en transiciones no terminales. La selección final divide el espacio de estados en 12 tareas de recogida y 4 tareas de pasajero a bordo, conserva bloques completos de 25 x 6 de checkpoints que completan la tarea desde todas las posiciones del taxi y combina bloques mediante programación dinámica para optimizar la puntuación del curso, desempatando por recorrido total mínimo sobre todos los inicios. Diez bloques provienen de la referencia online y seis del replay.

La inferencia es únicamente `int(np.argmax(q[state]))` sobre la observación actual de Gymnasium, sin acceso a semilla, índice de episodio, planificador de rutas ni máscaras de acción. El autor incluye además un análisis del techo para políticas deterministas estacionarias: enumera los 597.600 árboles de expansión de la cuadrícula de 25 celdas con cuatro raíces y encuentra el mejor de 926 sumas de retorno alcanzables (suma 718, suma de cuadrados 5.628).

## Capacidades

- Resolución del entorno Taxi-v3 de Gymnasium: recoger y dejar pasajeros en las cuatro paradas de la cuadrícula de 25 celdas.
- Política determinista estacionaria codificada como tabla Q; sin estado interno ni memoria entre pasos.
- Evaluación reproducible sobre 100 episodios del curso y sobre los 300 inicios posibles del entorno.
- Cero recogidas o entregas ilegales declaradas en las evaluaciones realizadas.
- Incluye política alternativa de ruta mínima (shortest.npy) para obtener recorridos más cortos.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni visión: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el repositorio como ejemplo completo y reproducible de Q-learning tabular con entrenamiento, replay, selección de checkpoints y verificación, adecuado para cursos y prácticas.
- Análisis de selección sobre benchmark público: estudiar cómo la selección de política usando los inicios de evaluación del curso mejora la puntuación (5,0057 frente a 4,8533 de la ruta mínima) a costa de empeorar el recorrido total, un caso práctico de sobreajuste al conjunto de evaluación.
- Estudio del techo de políticas deterministas: emplear los scripts de enumeración y optimización para comprobar empíricamente el límite de una tabla greedy fija en Taxi-v3.
- Validación de pipelines de RL: usar evaluate.py y verify.py como base para comprobar reproducibilidad y comparar implementaciones propias de Q-learning frente a una referencia conocida.
- Experimentos de ablación: comparar el decaimiento de epsilon (0,00015 frente a 0,005) y el efecto del replay sobre la calidad de las rutas, con los ficheros baselines.json y selection.json incluidos.
- Integración en entornos de simulación discretos: reutilizar el formato de tabla NumPy y la función de inferencia argmax como agente base en simuladores de planificación de rutas con estado discreto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Evaluacion | Politica | Entregados | Rutas minimas | Media | SD | Media - SD |
|---|---|---:|---:|---:|---:|---:|
| 100 episodios del curso | Seleccionada por puntuacion | 100/100 | 83 | 7,1800 | 2,1743 | 5,0057 |
| 100 episodios del curso | Rutas minimas | 100/100 | 100 | 7,5600 | 2,7067 | 4,8533 |
| 300 inicios posibles | Seleccionada por puntuacion | 300/300 | 270 | 7,7233 | 2,4536 | 5,2697 |
| 300 inicios posibles | Rutas minimas | 300/300 | 300 | 7,9300 | 2,5894 | 5,3406 |

El model-index declara mean_reward = 7,18 +/- 2,1743044864967738 en Taxi-v3 (verified: false). El autor señala que, en 17 viajes, la política seleccionada toma una ruta más larga (38 movimientos extra en total), lo que reduce la dispersión de retornos y aumenta la puntuación del curso, pero invierte el ranking al evaluar los 300 inicios. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: la tabla Q ocupa 500 x 6 valores en coma flotante (unos pocos kilobytes), por lo que cualquier CPU puede ejecutarla.
- VRAM estimada: 0 GB; no requiere GPU.
- GPU recomendadas: no aplica; no se necesita aceleración por hardware.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin GPU.
- Despliegue: Python 3.12 con NumPy y Gymnasium 0.29.1; los scripts evaluate.py y verify.py leen arrays NumPy con pickle deshabilitado. El fichero q-learning.pkl se ofrece solo por compatibilidad con el notebook del curso.
- Latencia y throughput: no disponibles de forma explícita; al ser una consulta argmax sobre una tabla de 500 x 6, la latencia por paso es despreciable.
- Reproducción completa: requiere ejecutar train.py (25.000 episodios), optimize.py (512 lotes con 64 réplicas y 60 barridos) y verify.py --retrain --prove, con coste de CPU moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entorno | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 (Daniele-04) | 3.000 entradas (500 x 6) | Taxi-v3 (500 estados, 6 acciones) | 7,18 +/- 2,17 en 100 episodios del curso; 5,0057 media - SD | no disponible | Hugging Face |
| Politica de ruta minima incluida (shortest.npy) | 3.000 entradas | Taxi-v3 | 7,56 +/- 2,71 en 100 episodios; 7,93 +/- 2,59 en 300 inicios | no disponible | Incluida en el mismo repositorio |
| Otros agentes Q-learning de Taxi-v3 (referencias del curso) | 3.000 entradas | Taxi-v3 | no disponible | no disponible | no disponible |
| Modelos de RL profundo para entornos discretos (DQN sobre Taxi-v3) | no disponible | Taxi-v3 | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos publicados en la información proporcionada; la única comparación interna es entre la política seleccionada por puntuación y la de ruta mínima del mismo repositorio.

## Limitaciones y advertencias

- Sesgo de selección: la tabla se seleccionó usando los inicios de evaluación públicos del curso, por lo que la puntuación de 5,0057 no estima generalización; el propio autor lo advierte.
- Al evaluar los 300 inicios posibles, el ranking se invierte y la política de ruta mínima obtiene mejor media (7,93 frente a 7,72) y mejor media - SD (5,3406 frente a 5,2697).
- En 17 viajes del conjunto del curso toma rutas más largas (38 movimientos extra en total), lo que reduce la dispersión pero empeora el recorrido.
- Los valores combinados de la tabla no tienen por qué coincidir con la función acción-valor óptima para la recompensa original.
- El resultado solo aplica a políticas deterministas estacionarias sobre el mapa de Taxi-v3 de Gymnasium 0.29.1 y los 100 inicios especificados; no hace afirmaciones sobre otras versiones ni sobre controladores arbitrarios.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no disponibles: no es un modelo de lenguaje, por lo que no tiene capacidades multilingües.
- Riesgo de alucinación no aplica; el riesgo técnico es de sobreajuste al conjunto de evaluación y de dependencia de la versión exacta del entorno.
- El fichero q-learning.pkl usa pickle; la evaluación y verificación leen arrays NumPy con pickle deshabilitado por seguridad, y el pickle se ofrece solo por compatibilidad con el notebook del curso.
- La métrica mean_reward del model-index está marcada como no verificada (verified: false).

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/q-Taxi-v3
- Reproduccion de video: https://huggingface.co/Daniele-04/q-Taxi-v3/resolve/main/replay.mp4
- Notebook en italiano (Taxi-v3.ipynb): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/Taxi-v3.ipynb
- Modelo del curso (q-learning.pkl): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/q-learning.pkl
- Tabla NumPy (qtable.npy): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/qtable.npy
- Politica de ruta minima (shortest.npy): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/shortest.npy
- Trazas del curso (course.csv): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/course.csv
- Evaluacion de 300 inicios (all.csv): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/all.csv
- Evaluacion (evaluation.json): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/evaluation.json
- Replay del notebook oficial (replication.json): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/replication.json
- Baselines (baselines.json): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/baselines.json
- Registro de checkpoints (selection.json): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/selection.json
- Frontera de retornos (frontier.csv): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/frontier.csv
- Codigo de entrenamiento (train.py): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/train.py
- Codigo de seleccion (optimize.py): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/optimize.py
- Codigo de evaluacion (evaluate.py): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/evaluate.py
- Codigo de verificacion (verify.py): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/verify.py
- Enumerador de arboles (ceiling.py): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/ceiling.py
- Optimizador de puntuacion (score.py): https://huggingface.co/Daniele-04/q-Taxi-v3/blob/main/score.py
- Curso de Deep RL, unidad 2: https://huggingface.co/learn/deep-rl-course/unit2/hands-on
- Especificacion de Taxi-v3 (Gymnasium 0.29.0): https://gymnasium.farama.org/v0.29.0/environments/toy_text/taxi/
- Notebook del curso (revision en GitHub): https://github.com/huggingface/deep-rl-class/blob/dbc53d83582884d06fb2a4b9e38840
