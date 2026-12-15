# Faless/xvla-piper-apples-sim

## Resumen

X-VLA apple harvesting (AgileX PiPER, joint space) es un modelo de política robótica basado en la arquitectura X-VLA, desarrollado por el usuario Faless y ajustado fino desde `lerobot/xvla-base`. Resuelve una tarea concreta de manipulación: recoger manzanas de un seto una a una y depositarlas en una cesta, empleando un brazo AgileX PiPER de 6 articulaciones con pinza paralela. El modelo se entrenó sobre 600 episodios de teleoperación en simulación del dataset `Faless/piper-apples-sim-teleop`.

La relevancia de esta ficha radica en que documenta un caso real de ajuste fino de una política visomotora generalista (X-VLA) a una tarea de recolección agrícola, con resultados cuantitativos publicados tanto en el entorno de laboratorio simulado como en escenarios no vistos durante el entrenamiento (fila con espaldera y fila densa). Con 879,7 millones de parámetros y pesos en safetensors, el modelo se integra en el ecosistema LeRobot (versión 0.6.2 o superior) y se distribuye bajo licencia Apache 2.0.

El checkpoint de referencia del estudio es `checkpoints/384000` (época 3), mientras que los pesos en la raíz del repositorio corresponden al paso final de 640k. El modelo no es un modelo de lenguaje: no procesa texto ni idiomas, sino observaciones visuales y de estado articular para producir acciones en el espacio de articulaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (política visomotora para robótica, librería LeRobot) |
| Parametros totales | 879.738.545 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación basada en chunks de acción de 43 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/xvla-base |
| Dataset de ajuste fino | Faless/piper-apples-sim-teleop (600 episodios teleoperados en simulación) |
| Entrada de estado | 8 dimensiones (6 articulaciones, posición de pinza, esfuerzo de pinza) |
| Salida de acción | 7 dimensiones (6 articulaciones y pinza), en chunks de 43 |
| Cámaras de entrada | `observation.images.image` (frontal, `front`) y `observation.images.image2` (muñeca, `ego`) |
| Tamaño del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/xvla-base`, una política visomotora de la familia X-VLA integrada en LeRobot, y se ajusta fino para controlar un brazo AgileX PiPER en espacio de articulaciones. La entrada combina dos vistas de cámara (frontal como vista principal y de muñeca como secundaria, renombradas de `front` y `ego` a `observation.images.image` y `observation.images.image2` mediante `rename_map` en `train_config.json`) con un vector de estado de 8 dimensiones. La salida es un chunk de 43 acciones de 7 dimensiones.

El ajuste fino se realizó sobre los 600 episodios de teleoperación en simulación del dataset `Faless/piper-apples-sim-teleop`, con batch de 8, schedule coseno con pico de learning rate de 1e-4 y 640.000 pasos. El checkpoint empleado en el estudio es `checkpoints/384000` (época 3); los pesos de la raíz del repositorio corresponden al paso final de 640k. No se dispone de información sobre la composición interna del dataset, el número de tokens (no aplica en el sentido de LLM) ni sobre el uso de RLHF o DPO, que no se mencionan en la model card.

## Capacidades

- Control robótico visomotor en espacio de articulaciones para un brazo AgileX PiPER de 6 articulaciones con pinza paralela.
- Política de imitación entrenada por teleoperación en simulación (600 episodios).
- Procesamiento de dos vistas de cámara simultáneas (frontal y de muñeca) junto con estado articular y de pinza.
- Generación de secuencias de acción en chunks de 43 pasos y 7 dimensiones.
- Ejecución de una tarea específica: recoger manzanas de un seto una a una y depositarlas en una cesta.
- Integración con LeRobot (versión 0.6.2 o superior) mediante `XVLAPolicy.from_pretrained`.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento textual ni procesamiento multilingüe.

## Casos de uso

- Recolección agrícola simulada: el modelo ejecuta la tarea completa de recoger manzanas de un seto y depositarlas en una cesta, sirviendo como referencia para evaluar políticas de manipulación en entornos de laboratorio simulado.
- Investigación en aprendizaje por imitación: el checkpoint permite reproducir el ajuste fino de X-VLA sobre 600 episodios teleoperados y comparar el rendimiento entre distintas épocas (por ejemplo, `checkpoints/384000` frente al paso final 640k).
- Evaluación de generalización a escenarios no vistos: el modelo se ha probado en una fila con espaldera nunca vista en entrenamiento (143/354 manzanas) y en una fila densa (53/294), lo que lo hace útil para estudiar la degradación de políticas visomotoras fuera de distribución.
- Desarrollo de pipelines de robótica con LeRobot: al cargarse con `XVLAPolicy.from_pretrained` en LeRobot 0.6.2 o superior, puede integrarse en flujos de simulación y control de robot existentes en ese ecosistema.
- Base para ajuste fino en tareas agrícolas relacionadas: al derivar de `lerobot/xvla-base` y publicarse bajo Apache 2.0, sirve como punto de partida para nuevas tareas de recolección o manipulación con brazos PiPER.
- Reproducción de experimentos académicos: el código de simulación y robot está disponible en el repositorio `AIRLab-POLIMI/LearningToHarvest`, lo que facilita replicar los resultados del estudio.
- Análisis de fiabilidad en manipulación con pinza: la inclusión del esfuerzo de pinza en el estado de 8 dimensiones permite estudiar el comportamiento de agarre en tareas de recolección.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint `checkpoints/384000` (época 3):

| Escenario | Resultado |
|---|---|
| Laboratorio simulado, conjunto de test principal (3 pasadas sobre 60 escenas, 609 manzanas) | 558/609 manzanas depositadas |
| Laboratorio simulado, conjunto held-out (3 pasadas sobre 60 escenas, 609 manzanas) | 534/609 manzanas depositadas |
| Fila con espaldera simulada, nunca vista en entrenamiento | 143/354 manzanas |
| Fila densa simulada | 53/294 manzanas objetivo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 879,7 millones de parámetros en safetensors (repositorio de 3,5 GB), el peso en precisión completa ronda los 3,5 GB, por lo que la inferencia en fp32 requeriría del orden de 4 GB de VRAM más el overhead de las dos cámaras y del runtime.
- GPU recomendadas: no disponible; no se especifican GPU concretas en la model card.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque por tamaño de parámetros el modelo es susceptible de caber en GPU de consumo con VRAM suficiente; no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: LeRobot 0.6.2 o superior mediante `XVLAPolicy.from_pretrained`; el código de simulación y robot está en `https://github.com/AIRLab-POLIMI/LearningToHarvest`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/xvla-piper-apples-sim | 879,7 M | Chunks de acción de 43 pasos | 558/609 en test principal; 534/609 en held-out; 143/354 en espaldera; 53/294 en fila densa | Apache 2.0 | Hugging Face (11 descargas, 0 likes) |
| lerobot/xvla-base | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Otras políticas de LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado fino para una única tarea (recoger manzanas de un seto y depositarlas en una cesta) y un único robot (AgileX PiPER de 6 articulaciones con pinza paralela); no es generalista.
- Rendimiento degradado fuera de distribución: en la fila con espaldera nunca vista en entrenamiento entrega 143/354 manzanas y en la fila densa solo 53/294, muy por debajo del 558/609 del test principal.
- Entrenado exclusivamente en simulación (600 episodios teleoperados); no hay evidencia publicada de transferencia a robot real en la información disponible.
- No dispone de capacidades de lenguaje, tool calling ni agentes; no debe emplearse para tareas de texto.
- No se han publicado datos sobre sesgos, alucinación (no aplica en el sentido de LLM) ni comportamiento ante condiciones de iluminación, oclusión o variedad de objetos distintas a las del dataset.
- Requiere LeRobot 0.6.2 o superior; versiones anteriores no cargarán la política X-VLA.
- Los pesos de la raíz del repositorio corresponden al paso 640k, no al checkpoint `checkpoints/384000` usado en el estudio; debe descargarse explícitamente el subdirectorio correcto con `hf download ... --include "checkpoints/384000/*"`.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- El repositorio tiene pocas descargas (11) y ningún like, por lo que no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/xvla-piper-apples-sim
- Dataset de teleoperación: https://huggingface.co/datasets/Faless/piper-apples-sim-teleop
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
