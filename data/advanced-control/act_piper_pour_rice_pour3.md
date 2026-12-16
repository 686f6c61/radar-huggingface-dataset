# advanced-control/act_piper_pour_rice_pour3

## Resumen

`advanced-control/act_piper_pour_rice_pour3` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), entrenada con LeRobot y publicada en Hugging Face Hub. ACT predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación y suele lograr tasas de éxito altas con datos de teleoperación.

El repositorio corresponde a una tarea concreta de vertido de arroz sobre el robot Piper, con tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) y un vector de estado de 7 dimensiones como entrada, produciendo acciones de 7 dimensiones. El modelo tiene 51,67 millones de parámetros, un tamaño de repo de 0,2 GB y se distribuye bajo licencia Apache 2.0. Es relevante como ejemplo reproducible de entrenamiento y despliegue de políticas de imitación con el stack de LeRobot, aunque no incluye evaluación en robot real ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y transformer |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación fijada por la política ACT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone de visión (encoder tipo ResNet) con un transformer que predice un chunk de acciones futuras a partir de observaciones multimodales. La política consume `observation.state` con forma `(7,)` y tres imágenes RGB de `(3, 360, 640)` procedentes de las cámaras `camera_hand`, `camera_chest` y `camera_top`, y produce una acción de forma `(7,)`.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_pour_1215b`, compuesto por 50 episodios, 41.642 frames a 15 FPS, con la tarea etiquetada genéricamente como `task`. La configuración de entrenamiento fue de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta composición del dataset, número de tokens (no aplica) ni uso de RLHF/DPO; se trata de aprendizaje supervisado por imitación a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico por imitación: predice chunks de acciones de 7 dimensiones a partir de estado y tres vistas de cámara.
- Percepción visual multimodal: procesa tres cámaras simultáneas a resolución 360x640.
- Ejecución de una tarea específica de manipulación (vertido de arroz) en el robot Piper.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generalista ni audio.

## Casos de uso

- Automatización de tareas de vertido en laboratorio: la política reproduce la secuencia de vertido de arroz aprendida de 50 episodios teleoperados, adecuada para validar el pipeline completo de LeRobot en un robot Piper.
- Recolección y replicación de demostraciones: sirve como referencia para entrenar políticas ACT propias sobre nuevos datasets con la misma configuración (100.000 pasos, batch 8, lr 1e-05).
- Evaluación de infraestructura de inferencia robótica: permite probar `lerobot-rollout` con tres cámaras OpenCV y un robot físico antes de escalar a tareas más complejas.
- Base para fine-tuning en tareas similares de manipulación: al estar bajo Apache 2.0 y en formato safetensors con LeRobot, se puede reentrenar con nuevos datos de vertido o tareas afines.
- Docencia e investigación en aprendizaje por imitación: ejemplo reproducible de ACT con dataset, configuración de entrenamiento y comandos de despliegue documentados.
- Integración en pipelines de robótica de investigación: como componente de control de bajo nivel en experimentos que requieran una política de manipulación entrenada con datos teleoperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 51,67 millones de parámetros y un repo de 0,2 GB, por lo que la inferencia en FP32 ocuparía del orden de unos pocos cientos de MB de pesos, pero no se documenta la memoria total con buffers de visión.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles; el dataset se grabó a 15 FPS, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, ACT es el método descrito en el paper arXiv:2304.13705 y la política sigue la implementación de LeRobot; no se han encontrado en la búsqueda web alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Tarea muy específica: entrenada únicamente para vertido de arroz en el robot Piper; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de las cámaras: requiere exactamente las tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) con los nombres y resoluciones de observación usados en entrenamiento.
- Dataset pequeño: 50 episodios y 41.642 frames; posible sobreajuste a posiciones, iluminación y condiciones de la recogida.
- Sin datos de sesgos ni riesgos de alucinación aplicables (no es un modelo de lenguaje), pero sí riesgo de fallos de manipulación física.
- Licencia Apache 2.0: permite uso comercial con atribución; no obstante, el uso en robot real conlleva riesgos físicos que deben gestionarse con salvaguardas.
- No se documentan cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_pour3
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_pour_1215b
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_pour_1215b
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
