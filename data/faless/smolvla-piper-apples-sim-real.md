# Faless/smolvla-piper-apples-sim-real

## Resumen

`Faless/smolvla-piper-apples-sim-real` es un modelo de política robótica basado en SmolVLA, desarrollado por el usuario Faless sobre el checkpoint base `lerobot/smolvla_base`. Su propósito es controlar un brazo robótico AgileX PiPER de 6 articulaciones con pinza paralela para realizar una tarea de recolección de manzanas: tomar una manzana de un seto y depositarla en un cesto. Es un ajuste fino (fine-tuning) del checkpoint 044000 de `Faless/smolvla-piper-apples-sim-planner`, entrenado durante una época adicional sobre un dataset mixto de episodios simulados y reales (`Faless/piper-apples-sim-real-5m`).

El modelo tiene 450.046.176 parámetros (aproximadamente 450 M) y se distribuye en formato safetensors con un tamaño de repositorio de 0,9 GB. La entrada combina dos cámaras (muñeca y frontal) con un vector de estado de 8 dimensiones (6 articulaciones, posición de la pinza y esfuerzo de la pinza), y produce acciones de 7 dimensiones (6 articulaciones y pinza) en bloques de 40 pasos. Es relevante porque demuestra la transferencia de simulación a realidad en manipulación robótica con un modelo compacto de tipo visión-lenguaje-acción (VLA), y porque reporta métricas concretas de éxito en un entorno simulado de laboratorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (política de tipo visión-lenguaje-acción, VLA) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no es de texto; no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un SmolVLA, una política de tipo VLA (visión-lenguaje-acción) que toma observaciones visuales de dos cámaras (`observation.images.camera1`, cámara de muñeca, y `observation.images.camera2`, cámara frontal) junto con un estado de 8 dimensiones (6 articulaciones, posición de la pinza y esfuerzo de la pinza) y genera acciones de 7 dimensiones (6 articulaciones y pinza) en bloques de 40 pasos. La arquitectura se apoya en `lerobot.policies.smolvla.modeling_smolvla.SmolVLAPolicy`, la implementación de SmolVLA en la librería LeRobot.

El entrenamiento parte del checkpoint 044000 de `Faless/smolvla-piper-apples-sim-planner` y añade una época sobre el dataset `Faless/piper-apples-sim-real-5m`, que mezcla episodios simulados y reales. Se realizaron 55.000 pasos con tamaño de lote 96, programación de tasa de aprendizaje coseno con pico de 5e-5, optimizador AdamW y una copia en float32 de los pesos. El entrenamiento se realizó con LeRobot 0.7.0. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre composición detallada del dataset más allá de la mezcla sim-real.

## Capacidades

- Control robótico de manipulación en el espacio de articulaciones para un brazo AgileX PiPER de 6 articulaciones con pinza paralela.
- Política de visión-lenguaje-acción: procesa dos cámaras simultáneamente (muñeca y frontal) más estado propioceptivo.
- Generación de acciones en bloques de 40 pasos (action chunking), lo que permite planificación a corto plazo.
- Ejecución de una tarea específica: recoger manzanas de un seto una a una y depositarlas en un cesto.
- Transferencia simulación a realidad: entrenado con mezcla de episodios simulados y reales.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; el modelo no es de texto.

## Casos de uso

- Recolección agrícola automatizada: el modelo controla un brazo PiPER para recoger manzanas de un seto y depositarlas en un cesto, con métricas de éxito del 99,0 % (201/203) en el conjunto de test principal y del 96,1 % (195/203) en el conjunto reservado en simulación.
- Investigación en manipulación robótica sim-to-real: sirve como punto de partida para experimentos de transferencia de políticas VLA entrenadas en simulación y ajustadas con datos reales.
- Benchmark de políticas VLA compactas: con 450 M de parámetros y 0,9 GB de repo, es un candidato para evaluar políticas VLA de bajo coste computacional en entornos de laboratorio.
- Prototipado de tareas de pick-and-place en el espacio de articulaciones: la salida de 7 dimensiones (6 articulaciones y pinza) en bloques de 40 facilita integrar el modelo en controladores de bajo nivel para brazos de 6 ejes.
- Docencia y formación en robótica: el código de simulación y robot está disponible en el repositorio `AIRLab-POLIMI/LearningToHarvest`, lo que permite reproducir el entorno y el entrenamiento.
- Integración en pipelines de LeRobot: el modelo se carga con `SmolVLAPolicy.from_pretrained` y se integra directamente en el ecosistema LeRobot 0.7.0 para evaluación y despliegue.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados en la model card son las tasas de éxito en el laboratorio simulado del autor (60 escenas, 203 manzanas, una pasada):

| Conjunto | Este modelo (checkpoint final) | Checkpoint base (`smolvla-piper-apples-sim-planner`, 044000) |
|---|---|---|
| Test principal | 201/203 (99,0 %) | 97,2 % |
| Conjunto reservado (held-out) | 195/203 (96,1 %) | 93,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 M de parámetros en safetensors (0,9 GB de repo), la inferencia en precisión completa requiere aproximadamente 1,8 GB de VRAM solo para pesos (450 M × 4 bytes), más el coste de las dos cámaras y del procesamiento de visión.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080; no se confirma en la model card.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 450 M de parámetros, aunque no se especifica.
- Opciones de despliegue: la model card solo documenta la carga mediante `lerobot.policies.smolvla.modeling_smolvla.SmolVLAPolicy.from_pretrained` con LeRobot 0.7.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Faless/smolvla-piper-apples-sim-real` | 450.046.176 | no disponible | 201/203 (99,0 %) test principal; 195/203 (96,1 %) held-out en simulación | Apache 2.0 | Hugging Face, librería LeRobot |
| `Faless/smolvla-piper-apples-sim-planner` (checkpoint 044000) | no disponible | no disponible | 97,2 % test principal; 93,1 % held-out en simulación | no disponible | Hugging Face |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face, librería LeRobot |

No se dispone de datos suficientes para comparar con otras políticas VLA de terceros (por ejemplo, familias OpenVLA o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Tarea muy específica: el modelo está entrenado exclusivamente para recoger manzanas de un seto y depositarlas en un cesto con un brazo AgileX PiPER; no generaliza a otras tareas de manipulación.
- Dependencia del hardware: las acciones están definidas en el espacio de articulaciones de un brazo PiPER de 6 articulaciones con pinza paralela; no es transferible sin reentrenamiento a otros brazos.
- Dependencia de las cámaras: requiere dos cámaras (muñeca y frontal) con los nombres de observación `observation.images.camera1` y `observation.images.camera2`; un cambio de configuración de sensores invalida la política.
- Métricas solo en simulación: las tasas de éxito reportadas (99,0 % y 96,1 %) provienen del laboratorio simulado del autor; no se reportan métricas en robot real.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la política puede producir acciones erróneas fuera de la distribución de entrenamiento; no se documentan mecanismos de seguridad ni límites de par o fuerza.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base `lerobot/smolvla_base` debe verificarse por separado.
- Dataset de entrenamiento pequeño y específico: 55.000 pasos con lote 96 sobre una mezcla sim-real; no se documenta la composición exacta ni el número de episodios reales.
- Sin información sobre cuantización, latencia ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim-real
- Checkpoint base del fine-tuning: https://huggingface.co/Faless/smolvla-piper-apples-sim-planner
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-real-5m
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
