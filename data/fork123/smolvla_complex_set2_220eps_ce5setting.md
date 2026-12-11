# Fork123/smolvla_complex_set2_220eps_ce5Setting

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación y desplegable en hardware de consumo. Esta ficha concreta corresponde a un fine-tuning del modelo base `lerobot/smolvla_base` publicado por el usuario Fork123, entrenado sobre un dataset propio de 220 episodios para una tarea específica de manipulación: recoger un perfil de aluminio, usarlo para pulsar un botón luminoso rojo y devolver el perfil a una zona marcada con cinta amarilla.

El modelo consume observaciones multimodales (estado articular de 6 dimensiones y tres cámaras de 256x256 píxeles: muñeca, frontal y superior) y produce un vector de acción de 6 dimensiones. Está empaquetado con la librería LeRobot 0.6.2 y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que demuestra el flujo completo de fine-tuning de un VLA compacto sobre datos de teleoperación propios, con un coste computacional reducido y posibilidad de ejecución en GPUs de consumo, lo que facilita la experimentación en robótica de manipulación sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Especificaciones adicionales del policy:

| Parametro | Valor |
|---|---|
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Cámaras | wrist, front, top (3 cámaras, 256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Dataset de entrenamiento | Fork123/Test6-220eps-complex-set2 |
| Episodios | 220 |
| Frames | 133988 |
| Frame rate | 30 FPS |
| Pasos de entrenamiento | 20000 |
| Batch size | 64 |
| Optimizador | AdamW |
| Learning rate | 0.0001 |
| Seed | 1000 |
| Versión de LeRobot | 0.6.2 |
| Tamaño del repo | 0.0 GB (según Hugging Face, posiblemente incompleto o vacío) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones, según se describe en el paper arXiv:2506.01844. El modelo está pensado para aprender políticas de imitación a partir de demostraciones de teleoperación, mapeando observaciones (imágenes de varias cámaras y estado del robot) a comandos de acción de bajo nivel. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición exacta del dataset de preentrenamiento del modelo base ni si se emplearon técnicas de RLHF o DPO.

Este fine-tuning concreto se entrenó durante 20000 pasos con batch size 64, AdamW y learning rate 0.0001, sobre un dataset de 220 episodios y 133988 frames a 30 FPS, grabados con un robot so_follower y tres cámaras. La tarea aprendida es una secuencia de manipulación de varios pasos (recoger un perfil de aluminio, pulsar un botón rojo y devolver el perfil a una zona marcada). No se documentan innovaciones técnicas adicionales específicas de este fine-tuning.

## Capacidades

- Control robótico de manipulación mediante imitación: genera acciones de 6 dimensiones a partir de observaciones visuales y de estado.
- Percepción multimodal con tres cámaras simultáneas (muñeca, frontal y superior) a resolución 256x256.
- Ejecución de tareas de múltiples pasos encadenadas (recoger objeto, usarlo como herramienta, pulsar un botón, devolver el objeto).
- Integración con el ecosistema LeRobot para rollout y entrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- Despliegue en hardware de consumo según las características del modelo base SmolVLA.
- No se documentan capacidades de tool calling, agentes basados en lenguaje, razonamiento textual ni multilingüismo, al tratarse de un modelo de política robótica.

## Casos de uso

- Automatización de una celda de manipulación con robot so_follower: el modelo ejecuta la secuencia completa de recogida, pulsado de botón y reposicionamiento, adecuado por haber sido entrenado específicamente sobre esa tarea y ese robot.
- Prototipado rápido de políticas de imitación: sirve como referencia de flujo de trabajo para equipos que quieran grabar sus propios datasets y fine-tunear SmolVLA con LeRobot.
- Investigación en aprendizaje por imitación: permite reproducir y comparar el comportamiento de un VLA compacto sobre una tarea de manipulación concreta con 220 episodios de demostración.
- Docencia y formación en robótica: el bajo coste computacional y la licencia Apache 2.0 facilitan su uso en laboratorios y cursos con GPUs de consumo.
- Benchmark interno de pipelines de teleoperación: al estar entrenado sobre un dataset documentado (220 episodios, 133988 frames, 30 FPS), permite evaluar la calidad de la grabación y del etiquetado de datos.
- Base para fine-tuning posterior en tareas similares: al derivar de `lerobot/smolvla_base`, puede reutilizarse como punto de partida para variantes de la misma tarea u objetos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- GPU recomendadas: no disponibles de forma específica para este fine-tuning; por las características del modelo base, se orienta a GPUs de consumo (gama RTX) y a GPUs de datacenter (A100, H100) para entrenamiento.
- Cabe en GPU de consumo: sí, según las características del modelo base SmolVLA; no se detalla la VRAM exacta necesaria.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con política cargada desde el Hub; entrenamiento con `lerobot-train` en CUDA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fork123/smolvla_complex_set2_220eps_ce5Setting | VLA fine-tuned para tarea específica | no disponible | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | VLA base preentrenado | no disponible | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Otros VLA de manipulación (p. ej. OpenVLA, π0) | VLA | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una única tarea y un único tipo de robot (so_follower); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasas de éxito ni métricas de robustez que permitan estimar su fiabilidad en producción.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento; un montaje distinto puede degradar el comportamiento.
- Riesgo de sobreajuste al entorno de grabación: cambios de iluminación, posiciones de objetos o distractores pueden afectar al rendimiento.
- Tamaño del repo indicado como 0.0 GB: conviene verificar que los pesos estén efectivamente disponibles antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el comportamiento del robot y las medidas de seguridad física.
- Sin información sobre sesgos, idiomas ni alucinación textual, al no ser un modelo generativo de texto.
- No se documentan limitaciones específicas de contexto ni de cuantización en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fork123/smolvla_complex_set2_220eps_ce5Setting
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Fork123/Test6-220eps-complex-set2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Fork123/Test6-220eps-complex-set2
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
