# amiripants/tetris-a2c-jutalom-v2

## Resumen

`tetris-a2c-jutalom-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo A2C (Advantage Actor-Critic) de la librería Stable-Baselines3 para jugar a una variante del Tetris denominada Polyois Tetris. Lo publica el usuario `amiripants` en Hugging Face como parte de un trabajo académico de aprendizaje por refuerzo, utilizando el entorno `tetris_gym_szte` (tablero de 8×16 y 9 tipos de piezas). El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes.

El modelo resuelve una tarea de control secuencial discreta: dada una observación compuesta por el estado del tablero y la pieza actual, selecciona una acción de colocación. Se entrenó durante 1.000.000 de pasos en unos 10,8 minutos sobre CPU con los hiperparámetros por defecto de A2C y una función de recompensa "v2" descrita como de penalización leve.

Su relevancia es limitada fuera del ámbito educativo: no es un modelo de lenguaje ni de propósito general, sino una política de RL de pequeño tamaño para un entorno específico. Resulta útil como referencia reproducible de entrenamiento A2C y como ejemplo de integración con Stable-Baselines3 y Gym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política Actor-Critic (A2C) de Stable-Baselines3 sobre red neuronal; topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observación por paso, no modelo de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Stable-Baselines3 (archivo `.zip` del agente); no se especifica en la información disponible |

## Arquitectura y entrenamiento

El agente emplea el algoritmo A2C (Advantage Actor-Critic) implementado en Stable-Baselines3 con los hiperparámetros por defecto. La observación combina el estado del tablero y la pieza activa, y la acción corresponde a la colocación de la pieza en el entorno `tetris_gym_szte` (tablero de 8×16 con 9 tipos de pieza). No se detalla la topología de la red (número de capas, unidades ocultas ni funciones de activación), por lo que esos datos deben considerarse no disponibles.

El entrenamiento se realizó durante 1.000.000 de pasos en 10,8 minutos sobre CPU, con una función de recompensa etiquetada como "v2 (penalización leve)". No se menciona uso de RLHF, DPO, decodificación especulativa ni otras innovaciones técnicas. El único dato de evaluación disponible es una batería de 100 partidas de test (semillas 0–99) con puntuación original: media 54,7, desviación estándar 12,7, mínimo 29, máximo 90, 3,05 líneas eliminadas de media y 29,9 piezas colocadas de media.

## Capacidades

- Control de política para el entorno Polyois Tetris (tablero 8×16, 9 tipos de pieza).
- Toma de decisiones secuenciales discretas a partir de observaciones de tablero y pieza.
- Inferencia mediante la API `act(obs)` de Stable-Baselines3.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agentes multi-paso fuera del bucle propio del entorno de RL.
- Sin capacidades multilingües (no es un modelo de lenguaje).
- Sin modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Docencia e investigación en aprendizaje por refuerzo: sirve como ejemplo reproducible de entrenamiento A2C con Stable-Baselines3 en un entorno Gym, útil para comparar hiperparámetros y funciones de recompensa.
- Evaluación de entornos `tetris_gym_szte`: permite validar el comportamiento del entorno con una política de referencia conocida (media de 54,7 puntos en 100 semillas).
- Línea base en experimentos de RL: puede usarse como baseline frente a políticas entrenadas con PPO, DQN u otros algoritmos sobre el mismo tablero 8×16.
- Reproducción de resultados académicos: el entrenamiento corto (10,8 minutos en CPU) facilita repetir el experimento en equipos sin GPU.
- Demostraciones interactivas: integrable en scripts o notebooks que rendericen partidas del entorno usando `env.reset(seed=...)` y `agent.act(obs)`.
- Estudio de diseño de recompensas: la variante "jutalom v2" (penalización leve) permite analizar el efecto de la función de recompensa en la puntuación final y en el número de líneas eliminadas.
- Prototipado de pipelines de RL: ejemplo mínimo de carga de un agente `.zip` de Stable-Baselines3 y ejecución contra un entorno Gym personalizado.

## Benchmarks y rendimiento

Resultados publicados por el autor en 100 partidas de test (semillas 0–99, puntuación original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 54,7 |
| Desviacion estandar | 12,7 |
| Puntuacion minima | 29 |
| Puntuacion maxima | 90 |
| Lineas eliminadas (media) | 3,05 |
| Piezas colocadas (media) | 29,9 |

No se han publicado resultados de benchmarks comparativos con otros agentes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entrenamiento se realizó íntegramente en CPU en 10,8 minutos, lo que indica que la inferencia es viable sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU es opcional dado el tamaño reducido del agente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se detalla el tamaño de la red.
- Opciones de despliegue: carga mediante Stable-Baselines3 (`Agent(env)` y `agent.act(obs)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre agentes comparables publicados en la misma categoría (A2C sobre `tetris_gym_szte`) en la información proporcionada.

| Modelo | Algoritmo | Entorno | Pasos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tetris-a2c-jutalom-v2 | A2C (SB3) | Polyois Tetris 8×16 | 1.000.000 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: media de 54,7 puntos y 3,05 líneas eliminadas por partida en 100 semillas, lejos de un jugador competente.
- Entrenamiento muy corto (1.000.000 de pasos, 10,8 minutos en CPU) con hiperparámetros por defecto, lo que limita la calidad de la política.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Repositorio de 0,0 GB y sin descargas ni likes: no hay evidencia de mantenimiento ni de soporte.
- Dependencia estricta del entorno `tetris_gym_szte` y de la versión de Stable-Baselines3; cambios en el entorno o en la librería pueden romper la carga del agente.
- Observaciones y acciones específicas del tablero 8×16 con 9 piezas; no generaliza a otras variantes de Tetris.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas ni multilingües.
- La model card está en húngaro y no documenta la topología de la red ni los detalles de la función de recompensa "v2".
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá de las 100 semillas evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-a2c-jutalom-v2
- Entorno `tetris_gym_szte`: https://github.com/szegedai/tetris_gym_szte
- Stable-Baselines3: https://stable-baselines3.readthedocs.io/
