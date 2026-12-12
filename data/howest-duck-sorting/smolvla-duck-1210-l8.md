# howest-duck-sorting/smolvla-duck-1210-l8

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Esta ficha concreta, `howest-duck-sorting/smolvla-duck-1210-l8`, es un fine-tuning del checkpoint base `lerobot/smolvla_base` realizado por el usuario howest-duck-sorting para la tarea específica de recoger patos de goma con un robot SO-101.

El modelo consume tres cámaras (superior, frontal y de muñeca) junto con el estado de 6 articulaciones, y produce comandos de acción de 6 dimensiones a 30 FPS. Con 322 millones de parámetros, está pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y aficionados que no disponen de GPUs de datacenter.

La relevancia de este checkpoint es doble: por un lado demuestra el flujo completo de imitación en LeRobot (grabación de datos, entrenamiento y despliegue); por otro, sirve como ejemplo reproducible de fine-tuning de SmolVLA para una tarea concreta. No obstante, se trata de un modelo de nicho, entrenado sobre un único dataset de 251 episodios, sin resultados de evaluación publicados y sin garantías de generalización fuera de su entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 322.265.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-101) |
| Cámaras de entrada | top_cam, front_cam, wrist_cam |
| Dimensión de observación | state (6,), 3 imágenes (3, 256, 256) |
| Dimensión de acción | (6,) |
| Dataset de entrenamiento | howest-duck-sorting/so101-duck-1210 (251 episodios, 64.777 frames, 30 FPS) |
| Tarea | "pick up ducks" |
| Pasos de entrenamiento | 12.000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 1e-4 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.1 |
| Tamaño del repositorio | 10,3 GB |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que combina un codificador visual, un codificador del estado proprioceptivo y un decodificador de acciones, siguiendo el paradigma vision-language-action descrito en el paper arXiv:2506.01844. El modelo está diseñado para ser compacto (322 M de parámetros) y desplegable en hardware de consumo, manteniendo un rendimiento competitivo frente a políticas más grandes. La entrada son tres imágenes RGB de 256×256 píxeles y un vector de estado de 6 dimensiones; la salida es un vector de acción de 6 dimensiones que se ejecuta a 30 FPS.

Este checkpoint concreto se ha obtenido por fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `howest-duck-sorting/so101-duck-1210`, compuesto por 251 episodios y 64.777 frames grabados a 30 FPS con un robot SO-101. El entrenamiento se realizó durante 12.000 pasos con batch size 32, optimizador AdamW y learning rate 1e-4, usando la versión 0.7.1 de LeRobot. No se especifica en la model card si se aplicaron técnicas de RLHF, DPO o aumentación de datos; tampoco se detalla la composición exacta del dataset más allá de la tarea "pick up ducks".

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot SO-101 a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente tres vistas (superior, frontal y de muñeca) a 256×256 píxeles.
- Imitación de tareas específicas: entrenado para la tarea "pick up ducks" (recoger patos de goma).
- Operación a 30 FPS: el dataset y el pipeline de inferencia están configurados para control en tiempo real a esa frecuencia.
- Despliegue en hardware de consumo: el tamaño de 322 M de parámetros permite ejecución en GPUs de gama media.
- Integración con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train` del ecosistema.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es un modelo puramente de robótica, no un modelo de lenguaje.

## Casos de uso

- Recogida automatizada de objetos en laboratorio: el modelo ejecuta la tarea "pick up ducks" sobre un robot SO-101, permitiendo demostrar pipelines de manipulación pick-and-place en entornos controlados.
- Docencia y formación en robótica: sirve como ejemplo reproducible de fine-tuning de SmolVLA, ya que la model card documenta el dataset, la configuración de entrenamiento y los comandos de despliegue.
- Prototipado rápido de políticas de imitación: un equipo puede partir de este checkpoint y reentrenarlo con su propio dataset para una tarea similar, usando `lerobot-train` con `--policy.path=lerobot/smolvla_base`.
- Validación de hardware SO-101: el modelo permite verificar la calibración de cámaras y articulaciones ejecutando una política ya entrenada antes de grabar datos propios.
- Benchmark interno de infraestructura de inferencia: al ser un modelo pequeño, se puede usar para medir latencia y throughput de pipelines LeRobot en GPUs de consumo.
- Investigación en VLA compactos: sirve como punto de partida para estudiar el efecto del tamaño del dataset y de los hiperparámetros en el rendimiento de políticas de imitación.
- Demostraciones educativas: la simplicidad de la tarea y la disponibilidad de los datos permiten visualizar el dataset y reproducir el entrenamiento en un Space de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet"). No se dispone de tasas de éxito, métricas de precisión de agarre ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 322 M de parámetros en precisión FP32 se requieren aproximadamente 1,3 GB solo para los pesos, más el overhead de las tres cámaras y del pipeline de LeRobot. En FP16/BF16 el peso ronda los 0,65 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia; se recomienda una RTX 3060/4060 o superior para operar con margen.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (322 M de parámetros).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El modelo está pensado para operar a 30 FPS, pero no se publican mediciones de latencia por paso de inferencia.
- Almacenamiento: el repositorio ocupa 10,3 GB, por lo que conviene disponer de espacio suficiente para checkpoints y logs de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-duck-1210-l8 (este) | 322 M | VLA fine-tuned para SO-101 | 3 cámaras 256×256 + estado (6,) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | VLA base | multimodal visual + estado | Apache 2.0 | Hugging Face |
| Otras políticas LeRobot (ACT, Diffusion Policy) | no disponible en la información | Políticas de imitación | variables según configuración | variable | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito ni métricas de robustez, por lo que se desconoce su fiabilidad real en producción.
- Dataset muy reducido y de una sola tarea: 251 episodios y una única tarea ("pick up ducks") limitan severamente la generalización a otros objetos, posiciones o entornos.
- Dependencia del entorno de entrenamiento: cambios en iluminación, posición de objetos, fondo o calibración de cámaras pueden degradar el rendimiento de forma significativa.
- Sin capacidades de lenguaje: no es un modelo conversacional ni soporta instrucciones en lenguaje natural más allá de la etiqueta de tarea.
- Sin soporte multilingüe: la noción de idiomas no aplica a este tipo de política.
- Riesgo de sobreajuste: con 12.000 pasos sobre un dataset pequeño, es probable que la política memorice trayectorias específicas en lugar de generalizar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las licencias del modelo base y del dataset.
- Hardware específico: está entrenado para el robot SO-101 con tres cámaras concretas; no es directamente transferible a otras plataformas sin reentrenamiento.
- Repositorio de gran tamaño: 10,3 GB pueden suponer un coste de almacenamiento y de descarga relevante para equipos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howest-duck-sorting/smolvla-duck-1210-l8
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/howest-duck-sorting/so101-duck-1210
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=howest-duck-sorting/so101-duck-1210
