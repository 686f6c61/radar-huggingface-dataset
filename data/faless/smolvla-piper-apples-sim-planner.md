# Faless/smolvla-piper-apples-sim-planner

## Resumen

SmolVLA apple harvesting, planner demonstrations es un modelo de política robótica basado en SmolVLA, desarrollado por el usuario Faless a partir del checkpoint base `lerobot/smolvla_base`. Está especializado en una tarea concreta: recoger manzanas de un seto una a una y depositarlas en una cesta mediante un brazo robótico AgileX PiPER, operando en espacio articular (joint space). El modelo se ha ajustado fino sobre las demostraciones de un recolector automático en simulación del dataset `AIRLab-POLIMI/piper-apples-sim-planner`.

La arquitectura es la de SmolVLA, un modelo de visión-lenguaje-acción (VLA) para robótica con aproximadamente 450 millones de parámetros, que combina dos cámaras (muñeca y frontal) y un estado de 8 dimensiones (6 articulaciones, posición y esfuerzo del gripper) para predecir acciones de 7 dimensiones en bloques de 40. El checkpoint publicado corresponde al paso 44k (época 4) del entrenamiento, con batch 96 y una tasa de aprendizaje máxima de 1e-4 con planificación coseno.

Su relevancia radica en que demuestra el ajuste fino de un VLA compacto para una tarea agrícola simulada con métricas concretas de éxito: 592/609 manzanas en el conjunto de test principal, 567/609 en el conjunto reservado y 155/354 en una fila enrejada no vista durante el entrenamiento. Es un caso práctico de transferencia de un modelo base robótico a un dominio específico con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, política robótica basada en `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`, tamaño del repo 2.7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA del checkpoint base `lerobot/smolvla_base`, un modelo de visión-lenguaje-acción orientado a control robótico. La entrada está formada por dos flujos de imagen: la cámara de muñeca (`observation.images.camera1`, renombrada desde `ego` en el dataset) y la cámara frontal (`observation.images.camera2`, renombrada desde `front`), junto con un vector de estado de 8 dimensiones que comprende 6 posiciones articulares, la posición del gripper y el esfuerzo del gripper. La salida es una acción de 7 dimensiones (6 articulaciones más gripper), emitida en bloques de 40 pasos (action chunks).

El ajuste fino se realizó sobre el dataset `AIRLab-POLIMI/piper-apples-sim-planner`, compuesto por demostraciones de un recolector automático en simulación. Los hiperparámetros reportados son batch 96, planificación coseno con tasa de aprendizaje máxima 1e-4, y el checkpoint publicado corresponde al paso 44k (época 4). No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, dado que se trata de un modelo de política robótica y no de un modelo de lenguaje generativo.

## Capacidades

- Control robótico en espacio articular para un brazo AgileX PiPER: predice 6 posiciones articulares y el estado del gripper.
- Percepción visual multimodal mediante dos cámaras (muñeca y frontal) procesadas conjuntamente con el estado propioceptivo.
- Generación de acciones en bloques de 40 pasos (action chunking), lo que reduce la frecuencia de replanificación.
- Ejecución de una tarea de recogida y depósito: coger manzanas de un seto una a una y soltarlas en una cesta.
- Operación en simulación con métricas de éxito reportadas en tres escenarios (test principal, conjunto reservado y fila enrejada no vista).
- Integración con la librería `lerobot` mediante la clase `SmolVLAPolicy`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje generalista.

## Casos de uso

- Recolección agrícola simulada: el modelo ejecuta la política de recogida de manzanas en el entorno simulado del proyecto LearningToHarvest, sirviendo como referencia para evaluar estrategias de cosecha antes de trasladarlas a hardware real.
- Investigación en aprendizaje por imitación robótica: el checkpoint permite reproducir el estudio del autor (paso 44k, época 4) y comparar variantes de ajuste fino sobre el mismo dataset.
- Evaluación de generalización a escenarios no vistos: la métrica de 155/354 en la fila enrejada no vista permite estudiar la degradación del modelo ante cambios de disposición del entorno.
- Punto de partida para ajuste fino en otras tareas de manipulación: al derivar de `lerobot/smolvla_base` con licencia Apache 2.0, puede reentrenarse sobre nuevos datasets de demostraciones con la misma interfaz de observación y acción.
- Integración en pipelines de `lerobot`: la carga mediante `SmolVLAPolicy.from_pretrained` facilita su uso dentro de scripts de evaluación y despliegue del ecosistema LeRobot.
- Docencia y divulgación en robótica: el modelo y su código asociado en GitHub ofrecen un ejemplo completo y reproducible de entrenamiento de un VLA para una tarea concreta con métricas cuantitativas.
- Simulación de gemelo digital de un brazo PiPER: el modelo puede emplearse para validar trayectorias en espacio articular antes de desplegar controladores en el robot físico.

## Benchmarks y rendimiento

Los resultados reportados por el autor en su laboratorio simulado (tres pasadas sobre 60 escenas, 609 manzanas) son los siguientes:

| Escenario | Manzanas recogidas | Tasa de éxito |
|---|---|---|
| Test principal | 592 / 609 | 97,2 % |
| Conjunto reservado (held-out) | 567 / 609 | 93,1 % |
| Fila enrejada no vista | 155 / 354 | 43,8 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors y un repositorio de 2,7 GB, la inferencia en precisión completa requiere del orden de 2-4 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: la única vía documentada es la librería `lerobot` mediante `SmolVLAPolicy.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/smolvla-piper-apples-sim-planner | 450.046.176 | no disponible | 592/609 en test principal (tarea de recogida simulada) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros modelos VLA de robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el checkpoint base `lerobot/smolvla_base`, del que deriva por ajuste fino; no se dispone de métricas del base en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (recogida de manzanas con brazo AgileX PiPER en espacio articular) y no es transferible sin reentrenamiento a otras tareas o morfologías.
- La generalización a escenarios no vistos es limitada: la tasa de éxito cae al 43,8 % en la fila enrejada no vista, frente al 97,2 % en el test principal.
- Todos los resultados proceden de simulación; no hay evidencia en la información disponible de despliegue en robot físico ni de robustez ante condiciones reales (iluminación, oclusiones, variabilidad de objetos).
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento ante entradas fuera de distribución más allá de la métrica de la fila no vista.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen pueden tener condiciones adicionales que conviene verificar antes de un despliegue productivo.
- El repositorio ocupa 2,7 GB para 450 millones de parámetros, lo que sugiere la inclusión de artefactos adicionales (posiblemente optimizador o checkpoints intermedios); conviene revisar el contenido antes de descargarlo.
- No hay información sobre cuantizaciones soportadas ni sobre el rendimiento en precisión reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim-planner
- Dataset de entrenamiento: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-planner
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
