# MakinoKF/rebot_pick_nut_on_scale_dataset_20261119_153700_wrist_cam_act-policy-v1

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto contiene una política ACT entrenada con LeRobot sobre un conjunto de datos de teleoperación para la tarea "pick the nut." (recoger una tuerca) con un robot `rebot_b601_follower` y dos cámaras (`top`, `left`).

El modelo es una política visomotora específica: consume el estado articular de 7 dimensiones y una imagen RGB de 480x640 del punto de vista izquierdo, y produce un vector de acción de 7 dimensiones. Con 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de consumo, no a razonamiento general.

Es relevante ahora porque ejemplifica el flujo actual de robótica open source basado en LeRobot: datasets reproducibles, políticas ligeras y despliegue directo en robots de bajo coste. No obstante, se trata de una política de nicho con cero descargas y sin resultados de evaluación publicados, por lo que su utilidad práctica está acotada al robot y al entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de acción fijo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica; no procesa lenguaje natural como entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT propuesta en el paper arXiv:2304.13705. Se compone de un codificador visual que procesa la imagen de la cámara `left` (3x480x640), una proyección del estado articular (7 dimensiones) y un transformer que genera un chunk de acciones de 7 dimensiones por paso. La innovación central de ACT es predecir bloques de acciones en lugar de acciones aisladas, lo que mitiga el error compuesto típico de las políticas de imitación paso a paso.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_nut_on_scale_dataset_20261119_153700`, compuesto por 120 episodios y 29.539 fotogramas a 30 FPS, todos ellos de la tarea "pick the nut.". La configuración fue de 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF ni DPO; se trata de aprendizaje supervisado por imitación a partir de demostraciones teleoperadas. La model card menciona dos cámaras (`top`, `left`), pero la tabla de entradas solo declara `observation.images.left`, lo que conviene verificar antes del despliegue.

## Capacidades

- Generación de acciones de manipulación robótica en bucle cerrado a partir de imágenes y estado articular.
- Aprendizaje por imitación de una tarea concreta de picking ("pick the nut.").
- Predicción de chunks de acciones que reducen la acumulación de error.
- Control visomotor con una cámara RGB a 480x640 y 30 FPS.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Recogida automatizada de piezas pequeñas: la política está entrenada específicamente para coger una tuerca sobre una balanza, por lo que puede desplegarse en una celda de ensamblaje con el robot `rebot_b601_follower` para esa operación concreta.
- Base para fine-tuning con nuevos datasets: al ser una política ACT estándar en LeRobot, sirve como punto de partida para reentrenar con otras tareas de picking y ampliar el repertorio del robot.
- Validación de pipelines de imitación: útil en laboratorio para verificar el flujo completo de grabación, entrenamiento y despliegue con LeRobot 0.6.0 antes de escalar a tareas más complejas.
- Prototipado de manipulación de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, cabe en GPUs de consumo y permite iterar rápidamente en entornos de investigación con presupuesto limitado.
- Docencia y reproducción de resultados: el dataset y la configuración están publicados, lo que facilita reproducir el entrenamiento en cursos de robótica o laboratorios de aprendizaje automático.
- Benchmark interno de políticas visomotoras: puede usarse como referencia base para comparar nuevas arquitecturas sobre la misma tarea y el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 51,7 M de parámetros; en la práctica, la carga visual y el preprocesamiento dominan el consumo, por lo que 2-4 GB de VRAM son suficientes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de NVIDIA, e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; también puede exportarse a TorchScript o ONNX para integración en otros runtimes, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles. La política está pensada para operar a 30 FPS junto con el robot, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakinoKF act-policy-v1 (este) | 51,7 M | chunk de acciones, no disponible | Pick the nut (robot rebot_b601) | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT genéricas de LeRobot | variable (decenas de M) | chunk de acciones | Manipulación diversa | Apache 2.0 | Hub de LeRobot |
| Diffusion Policy (referencia) | variable | horizonte de difusión | Manipulación visomotora | MIT / Apache según implementación | Repos públicos |
| RT-2 / VLA de gran escala | miles de M | contexto multimodal | Manipulación generalista | propietaria / restrictiva | No abiertas en su mayoría |

No se dispone de datos de rendimiento comparables para este modelo concreto, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Política de nicho: entrenada únicamente para la tarea "pick the nut." con un robot y una disposición de cámaras concretos; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, lo que impide estimar su fiabilidad en producción.
- Posible inconsistencia de entradas: la model card menciona cámaras `top` y `left`, pero la tabla de entradas solo declara `observation.images.left`; verificar antes de desplegar.
- Riesgo de alucinación en el sentido de acciones erróneas ante cambios de iluminación, posiciones de objeto o distracciones no vistas en el dataset.
- Sesgos de dataset: 120 episodios de un único operador y entorno; cualquier variación en la posición de la tuerca o de la balanza puede degradar el rendimiento.
- Sin capacidades de lenguaje ni de razonamiento: no es un modelo conversacional ni un VLA; no debe usarse para tareas fuera de la manipulación visomotora.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación hace recomendable validar exhaustivamente antes de cualquier despliegue real.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_nut_on_scale_dataset_20261119_153700_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_nut_on_scale_dataset_20261119_153700
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_nut_on_scale_dataset_20261119_153700
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
