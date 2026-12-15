# Faless/smolvla-piper-apples-sim

## Resumen

SmolVLA es un modelo de política visuomotora basado en Vision-Language-Action (VLA) que combina un modelo de lenguaje pequeño con codificadores visuales para generar acciones robóticas directamente a partir de observaciones de cámara y estado del robot. La variante `Faless/smolvla-piper-apples-sim` es un fine-tuning de `lerobot/smolvla_base` especializado en la tarea de recogida de manzanas en simulación con un brazo AgileX PiPER de 6 articulaciones y pinza paralela.

El modelo consume dos cámaras (muñeca y frontal) más un vector de estado de 8 dimensiones (6 articulaciones, posición de pinza y esfuerzo de pinza) y predice acciones de 7 dimensiones en chunks de 43 pasos. Con 450 millones de parámetros y licencia Apache 2.0, es relevante porque demuestra que un VLA compacto entrenado exclusivamente con datos de teleoperación simulados puede transferir a un brazo físico real, un resultado poco común en robótica de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), política de imitación sobre modelo base VLM |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana de observación multimodal y horizonte de acción de 43 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no orientado a texto multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que fusiona un modelo de visión-lenguaje compacto con un decodificador de acciones. La entrada está compuesta por dos flujos de cámara (`observation.images.camera1` para la cámara de muñeca y `observation.images.camera2` para la frontal, renombradas desde `ego` y `front` mediante `rename_map` en `train_config.json`) y un vector de estado de 8 dimensiones (6 articulaciones, posición de pinza y esfuerzo de pinza). La salida es una secuencia de acciones de 7 dimensiones (6 articulaciones y pinza) en chunks de 43 pasos, lo que permite ejecutar trayectorias cortas sin replanificar en cada paso.

El fine-tuning parte de `lerobot/smolvla_base` y se realizó exclusivamente sobre 600 episodios de teleoperación en simulación del dataset `Faless/piper-apples-sim-teleop`: 55.000 pasos de entrenamiento (cinco épocas), batch de 96 y schedule coseno con learning rate pico de 1e-4. No se usaron datos reales durante el entrenamiento, lo que convierte la transferencia a hardware físico en la innovación técnica más destacable del trabajo.

## Capacidades

- Generación de acciones robóticas en espacio articular (6 articulaciones y pinza) a partir de observaciones visuales y estado propioceptivo.
- Política de imitación multimodal: integra dos cámaras simultáneas más estado del robot.
- Predicción de acciones en chunks de 43 pasos para ejecución de trayectorias cortas.
- Especialización en tarea de recogida y depósito de manzanas en una estructura tipo seto, con agarre y liberación en cesta.
- Transferencia sim-to-real: ejecución en brazo AgileX PiPER físico con manzanas artificiales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Recogida automatizada de fruta en invernadero o línea de cultivo: el modelo ejecuta la política de agarre y depósito en cesta directamente desde las cámaras de muñeca y frontal, con chunks de 43 acciones que reducen la frecuencia de replanificación.
- Investigación en sim-to-real para manipulación: sirve como referencia reproducible de fine-tuning de SmolVLA sobre un brazo PiPER con datos exclusivamente simulados, útil para estudiar la brecha entre simulación y hardware.
- Prototipado rápido de políticas VLA en laboratorio: al cargarse con `SmolVLAPolicy.from_pretrained("Faless/smolvla-piper-apples-sim")` y ocupar menos de 1 GB en disco, permite iterar en estaciones de trabajo con GPU de gama media.
- Benchmark de manipulación en entornos estructurados: los resultados publicados (561/609 en el conjunto principal, 261/354 en fila de emparrado no vista, 126/294 en fila densa) permiten comparar nuevas políticas frente a una línea base conocida.
- Base para fine-tuning en tareas de recolección similares: el checkpoint puede reentrenarse sobre nuevos datasets de teleoperación con la misma configuración de entrada (dos cámaras más estado de 8 dimensiones) para otras frutas o cultivos.
- Evaluación de robustez a distribución: la caída de rendimiento en fila densa (126/294) frente al set principal (561/609) lo convierte en un caso de estudio para medir generalización fuera de distribución en políticas visuomotoras.

## Benchmarks y rendimiento

Resultados publicados en la model card, sin datos reales en entrenamiento:

| Escenario | Resultado |
|---|---|
| Laboratorio simulado, conjunto principal (3 pasadas sobre 60 escenas, 609 manzanas) | 561/609 entregadas |
| Laboratorio simulado, conjunto held-out (609 manzanas) | 561/609 entregadas |
| Fila de emparrado simulada, nunca vista en entrenamiento | 261/354 |
| Fila densa simulada | 126/294 manzanas objetivo |
| Brazo físico, manzanas artificiales | 105/149 recolectadas sin ayuda del operador |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros en safetensors y un repo de 0,9 GB, la inferencia en precisión nativa debería caber holgadamente en GPUs de consumo, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible; por tamaño del modelo, cualquier GPU consumer con al menos 4-8 GB de VRAM debería ser suficiente, pero no hay confirmación del autor.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del checkpoint, aunque no se especifica una GPU concreta validada.
- Opciones de despliegue: librería `lerobot` (carga mediante `SmolVLAPolicy.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/smolvla-piper-apples-sim | 450 M | chunks de 43 acciones | 561/609 en set principal simulado; 105/149 en brazo físico | apache-2.0 | Hugging Face (17 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Otras políticas VLA (p. ej. OpenVLA, Octo) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas queda limitada porque la información proporcionada solo cubre el modelo base `lerobot/smolvla_base` y no incluye datos de otros VLA.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de simulación: el rendimiento en el mundo real puede degradarse fuera de las condiciones del simulador, aunque se reportan 105/149 recolecciones en brazo físico.
- Caída notable de rendimiento en escenarios fuera de distribución: 126/294 en fila densa frente a 561/609 en el set principal.
- Especializado en una única tarea (recogida de manzanas con PiPER); no es un modelo generalista y no debe esperarse que funcione en otras tareas sin fine-tuning.
- Depende de la configuración exacta de entradas (dos cámaras con nombres específicos y estado de 8 dimensiones); cambios en la disposición de sensores requieren reentrenamiento o remapeo.
- Sin información sobre sesgos, alucinación o comportamiento en condiciones de iluminación adversas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de teleoperación pueden tener condiciones adicionales no detalladas en la información disponible.
- Solo 17 descargas y 0 likes: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim
- Dataset de teleoperación: https://huggingface.co/datasets/Faless/piper-apples-sim-teleop
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
