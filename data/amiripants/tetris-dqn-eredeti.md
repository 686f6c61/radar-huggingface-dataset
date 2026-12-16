# amiripants/tetris-dqn-eredeti

## Resumen

`amiripants/tetris-dqn-eredeti` es un agente de aprendizaje por refuerzo entrenado con el algoritmo DQN (Deep Q-Network) mediante la librería Stable-Baselines3 para jugar a una variante concreta de Tetris denominada Polyois Tetris. El autor lo publica como proyecto de asignatura ("Megerősítéses tanulás beadandó", es decir, trabajo de aprendizaje por refuerzo), entrenado sobre el entorno `tetris_gym_szte` del repositorio `szegedai/tetris_gym_szte`, con un tablero de 8×16 casillas y 9 tipos de piezas.

El modelo no es un modelo de lenguaje ni una red neuronal generativa: es una política de control entrenada con 1.000.000 de pasos de entrenamiento (6,5 minutos en CPU) usando hiperparámetros por defecto de Stable-Baselines3 y la recompensa original del entorno. Su relevancia es limitada fuera del ámbito académico: sirve como ejemplo reproducible de un pipeline de RL con SB3 y como referencia de resultados en un entorno Tetris pequeño. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DQN (Deep Q-Network) sobre Stable-Baselines3, hiperparámetros por defecto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación = estado del tablero + pieza actual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | formato nativo de Stable-Baselines3 (no se detalla en la model card) |

## Arquitectura y entrenamiento

Se trata de un agente DQN implementado con Stable-Baselines3, entrenado con los hiperparámetros por defecto de la librería. La observación del entorno combina el estado del tablero (8×16) y la pieza actual. La recompensa utilizada es la "original" del entorno `tetris_gym_szte`. El entrenamiento se realizó durante 1.000.000 de pasos, con un tiempo total de 6,5 minutos en CPU.

No se documenta en la información disponible el número exacto de capas, el tamaño de las capas ocultas, el tipo de red (MLP o convolucional), ni detalles sobre la exploración (epsilon-greedy), target network o replay buffer. Tampoco se indica si hubo ajuste de hiperparámetros o variantes del algoritmo.

## Capacidades

- Control de un entorno Tetris concreto: tablero de 8×16 y 9 tipos de piezas, según el entorno `tetris_gym_szte`.
- Selección de acciones discreta a partir de la observación (tablero + pieza actual).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling, agentes multi-paso ni modos de razonamiento.
- No es un modelo generalista: su política está especializada en la dinámica específica de este entorno.

## Casos de uso

- Docencia y prácticas de aprendizaje por refuerzo: el agente sirve como ejemplo reproducible de un pipeline completo con Stable-Baselines3, entrenamiento corto (6,5 minutos en CPU) y evaluación sobre 100 partidas con semillas 0–99.
- Línea base (baseline) para comparar algoritmos de RL: al usar hiperparámetros por defecto, permite medir la mejora de variantes como Double DQN, Dueling DQN, PPO o A2C sobre el mismo entorno.
- Reproducción de experimentos académicos: el resultado reportado (media 28,5 puntos, desviación 7,6, mínimo 14, máximo 46, 0,62 líneas eliminadas de media y 23,5 piezas colocadas) puede replicarse como referencia.
- Integración en un entorno de evaluación automatizado: el agente puede cargarse dentro del bucle de `TetrisGym` para generar trayectorias y analizar el comportamiento de la política (por ejemplo, con la animación `jatek.gif` que menciona la model card).
- Estudio de recompensas y diseño de entornos: al usar la recompensa original, permite comparar el efecto de modificar la función de recompensa en el mismo algoritmo y presupuesto de pasos.
- Prototipado de agentes en entornos pequeños: el tamaño reducido del tablero (8×16) y el bajo coste de entrenamiento lo hacen adecuado para pruebas rápidas de ideas antes de escalar a entornos mayores.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 100 partidas de test (semillas 0–99, puntuación original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 28,5 |
| Desviacion tipica | 7,6 |
| Minimo | 14 |
| Maximo | 46 |
| Lineas eliminadas (media) | 0,62 |
| Piezas colocadas (media) | 23,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no se trata de un modelo de lenguaje. Tampoco se incluyen comparaciones con otros agentes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entrenamiento se realizó en CPU en 6,5 minutos, lo que sugiere que la inferencia es muy ligera y no requiere GPU.
- GPU recomendadas: no aplica; el autor entrenó en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: carga mediante Stable-Baselines3 (formato nativo de la librería) e integración con el entorno `tetris_gym_szte`. No se documentan exportaciones a ONNX, TorchScript ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros agentes DQN sobre el mismo entorno `tetris_gym_szte` en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa. Como referencia cualitativa, el propio autor indica que usa DQN con hiperparámetros por defecto de Stable-Baselines3, lo que lo sitúa como línea base frente a variantes más elaboradas (Double DQN, Dueling DQN, PPO, A2C) que no se han evaluado en esta ficha.

| Modelo | Algoritmo | Entorno | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amiripants/tetris-dqn-eredeti | DQN (SB3, defaults) | Tetris 8×16, 9 piezas | 1.000.000 | no disponible | Hugging Face |
| Alternativas DQN/PPO sobre el mismo entorno | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: con una media de 0,62 líneas eliminadas y 23,5 piezas colocadas por partida, la política no alcanza un nivel de juego competitivo; es un resultado propio de un entrenamiento corto con hiperparámetros por defecto.
- Especialización extrema: el agente solo es válido para el entorno `tetris_gym_szte` con tablero 8×16 y 9 piezas; no generaliza a otras variantes de Tetris ni a otros entornos.
- Sin licencia declarada: la model card no especifica licencia, por lo que el uso comercial y la redistribución no están autorizados de forma explícita.
- Documentación incompleta: no se detallan la arquitectura de la red, el formato exacto de los pesos ni los hiperparámetros utilizados.
- Sin información sobre sesgos ni alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo de que la política falle en estados no vistos durante el entrenamiento.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento documentado.
- El código de ejemplo de la model card asume que el contenido del repositorio está en una carpeta `agent`, lo que puede requerir ajustes de rutas para su ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-dqn-eredeti
- Entorno Tetris utilizado: https://github.com/szegedai/tetris_gym_szte
- Librería Stable-Baselines3: https://stable-baselines3.readthedocs.io/
