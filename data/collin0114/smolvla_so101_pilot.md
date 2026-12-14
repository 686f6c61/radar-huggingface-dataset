# collin0114/smolvla_so101_pilot

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Este repositorio concreto, `collin0114/smolvla_so101_pilot`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio del autor, orientado a una tarea específica de manipulación con un robot SO-101.

El modelo resuelve el problema de la política de imitación visual: dado un estado articular de 6 dimensiones y hasta tres cámaras de 256x256 píxeles, predice una acción de 6 dimensiones para el efector final. Con aproximadamente 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, está pensado para ejecutarse en hardware de consumo, lo que lo aleja de los VLA de gran escala que requieren clústeres de GPU.

Es relevante ahora porque demuestra el flujo completo de fine-tuning de un VLA open source con licencia Apache 2.0 sobre un robot de bajo coste, aunque con un dataset muy reducido (10 episodios) y sin evaluación publicada, lo que lo sitúa como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), basada en transformer con codificadores visuales y de lenguaje fusionados con un cabezal de acciones |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; el modelo base está entrenado con instrucciones en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Cámaras de entrada | `top`, `wrist` (hasta 3 cámaras de 256x256) |
| Dimensión de estado | 6 |
| Dimensión de acción | 6 |
| Tamaño del repositorio | 0,9 GB |
| Librería | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual (procesa imágenes de 3x256x256), un codificador de lenguaje (procesa la instrucción de tarea) y un cabezal de predicción de acciones que emite vectores de 6 dimensiones correspondientes al estado articular del robot SO-101. La arquitectura sigue el diseño presentado en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamaño manteniendo un rendimiento competitivo en tareas de manipulación.

Este checkpoint concreto se ha fine-tuneado desde `lerobot/smolvla_base` con LeRobot 0.7.1 durante 3000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset de entrenamiento (`collin0114/so101_pilot`) contiene 10 episodios y 7476 frames a 30 FPS, con una única tarea: "Pick up the red cube and place it on the blue cube". No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO; al tratarse de aprendizaje por imitación, el entrenamiento es supervisado sobre demostraciones.

## Capacidades

- Control robótico de manipulación: predice acciones de 6 dimensiones a partir de observaciones visuales y de estado articular.
- Percepción visual multi-cámara: procesa hasta tres cámaras (configuradas como `top` y `wrist` en este checkpoint).
- Condicionamiento por lenguaje natural: la tarea se especifica como instrucción de texto ("Pick up the red cube and place it on the blue cube").
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Ejecución en hardware de consumo: el tamaño de 450M parámetros permite despliegue en GPU de gama media.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni otras modalidades (audio, vídeo) en la información disponible.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un cubo rojo y colocarlo sobre uno azul, replicando las demostraciones del dataset. Adecuado para validar pipelines de imitación en robots SO-101.
- Prototipado de políticas VLA en bajo coste: sirve como punto de partida para equipos que quieran experimentar con SmolVLA sin infraestructura de GPU de gama alta, dado su tamaño de 450M parámetros.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del número de episodios y la composición del dataset sobre el rendimiento de un VLA compacto.
- Base para fine-tuning con datos propios: al estar publicado con licencia Apache 2.0 y formato safetensors, puede reentrenarse con el comando `lerobot-train` sobre nuevos datasets de manipulación.
- Docencia y demostraciones: útil para mostrar el flujo completo de LeRobot (grabación de datos, entrenamiento, rollout) en cursos de robótica.
- Validación de hardware SO-101: permite comprobar la integración de cámaras, calibración y puertos serie antes de invertir en datasets mayores.
- No se documentan casos de uso fuera del ámbito robótico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política. El paper de referencia (arXiv:2506.01844) contiene resultados para el modelo base SmolVLA, pero no se dispone de ellos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en fp32 el peso ronda 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, más overhead de activaciones y cámaras.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU consumer con 8 GB o más debería ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: probablemente sí, dado el tamaño, pero no se documenta una lista de GPUs validadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=collin0114/smolvla_so101_pilot`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS según el dataset, pero no se publican métricas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `collin0114/smolvla_so101_pilot` | 450M | no disponible | Manipulación SO-101 (pick-and-place) | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | no disponible en la información | no disponible | VLA base para fine-tuning | Apache 2.0 (según repositorio base) | Hugging Face |
| Otros VLA de gran escala (p. ej. RT-2, OpenVLA) | no disponible en la información | no disponible | Manipulación general | varía | varía |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido: solo 10 episodios y 7476 frames, lo que limita la generalización.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real reportadas.
- Tarea única: el modelo está especializado en "Pick up the red cube and place it on the blue cube"; no se espera que generalice a otras instrucciones.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con los usados en el entrenamiento (`top`, `wrist`).
- Riesgo de sobreajuste a posiciones, iluminación y objetos específicos del dataset.
- No se documentan sesgos, pero al ser un modelo robótico de imitación, hereda los sesgos de las demostraciones (posiciones, velocidades, objetos).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No apto para producción sin validación adicional en el robot objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/collin0114/smolvla_so101_pilot
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/collin0114/so101_pilot
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=collin0114/so101_pilot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
