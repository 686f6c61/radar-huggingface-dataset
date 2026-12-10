# JHC1226/dp_cup_r3

## Resumen

El modelo `JHC1226/dp_cup_r3` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y distribuida a través del ecosistema LeRobot de Hugging Face. Lo desarrolla el usuario JHC1226 y está diseñado para tareas de manipulación robótica, concretamente para el control de un brazo robótico en tareas de agarre de una taza (según indica el identificador del dataset `cup_r3`). El modelo trata el control visuomotor como un proceso generativo de difusión, lo que le permite producir trayectorias de acción suaves y multimodales, especialmente adecuadas para manipulación con contacto rico.

Con 266.802.120 parámetros y un tamaño de repositorio de 1,1 GB, se trata de un modelo de tamaño medio orientado a inferencia en tiempo real sobre hardware de robótica. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. Es relevante para desarrolladores e investigadores que trabajan en imitación de políticas robóticas con LeRobot, ya que sirve como ejemplo reproducible de entrenamiento de Diffusion Policy sobre un dataset propio.

Cabe señalar que el modelo se publicó con fecha de creación y actualización en diciembre de 2026, sin descargas ni likes, y que la model card no incluye información sobre benchmarks, idiomas ni detalles de entrenamiento más allá de la referencia al paper de Diffusion Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 266.802.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | JHC1226/cup_r3 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que formula el control visuomotor como un proceso generativo de difusión. En lugar de predecir directamente una acción o una secuencia de acciones mediante regresión, el modelo aprende a generar trayectorias de acción multimodales mediante un proceso iterativo de eliminación de ruido, lo que produce movimientos suaves y coherentes temporalmente. Esta formulación es especialmente robusta en tareas de manipulación con contacto rico, donde las distribuciones de acciones son multimodales y una regresión simple tiende a promediar modos incompatibles.

El entrenamiento se realizó con LeRobot sobre el dataset `JHC1226/cup_r3`, presumiblemente compuesto por demostraciones teleoperadas de una tarea de agarre de taza. No se dispone de información sobre el número de tokens, la composición exacta del dataset, el número de episodios ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La model card incluye un comando de entrenamiento de ejemplo que referencia `--policy.type=act`, lo que parece un residuo de plantilla y no refleja necesariamente el tipo de política realmente entrenada, dado que el modelo está etiquetado como `diffusion`.

## Capacidades

- Generación de trayectorias de acción robótica multimodales y suaves mediante difusión.
- Control visuomotor a partir de observaciones visuales (cámaras) y estado del robot.
- Manipulación con contacto rico, adecuada para tareas de agarre y colocación de objetos.
- Inferencia en tiempo real sobre hardware de robótica mediante LeRobot.
- Integración con el pipeline de evaluación de LeRobot (`lerobot-record`) para despliegue en robots como SO-100 follower.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto: es un modelo puramente de robótica.
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Agarre de tazas en entorno controlado: el modelo genera trayectorias de aproximación y cierre de pinza sobre una taza, entrenado específicamente para esa tarea con el dataset `cup_r3`. Es adecuado por su formulación de difusión, que evita promediar modos de agarre incompatibles.
- Investigación en imitación de políticas: sirve como punto de partida reproducible para comparar Diffusion Policy frente a otras políticas de LeRobot (ACT, TDMPC) en una tarea concreta de manipulación.
- Prototipado de pipelines de evaluación robótica: se puede desplegar con `lerobot-record` sobre un SO-100 follower para validar el flujo completo de entrenamiento, checkpoint y evaluación en 10 episodios.
- Benchmark interno de manipulación con contacto: útil para medir robustez de políticas generativas en tareas donde el contacto físico es crítico.
- Docencia y formación en robótica de imitación: ejemplo completo y ligero (1,1 GB) para ilustrar el ciclo de vida de una política Diffusion Policy en LeRobot.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0 y en formato safetensors, puede reentrenarse sobre datasets de agarre de otros objetos con la misma configuración.
- Despliegue en laboratorio con GPU de consumo: su tamaño de 266 M de parámetros permite inferencia en GPUs de gama media, facilitando pruebas en estaciones de trabajo sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 266,8 M de parámetros en FP32 el peso ronda 1,07 GB, por lo que la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM, aunque el consumo real depende del tamaño de las observaciones visuales y del número de pasos de difusión.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 8 GB de VRAM es suficiente; para entrenamiento se recomienda una RTX 3090/4090 o superior.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte para checkpoints locales o del Hub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de pasos de difusión y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JHC1226/dp_cup_r3 | 266,8 M | no disponible | Diffusion Policy para agarre de taza | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT en LeRobot | no disponible | no disponible | Imitación con transformer condicionado | Apache 2.0 (segun LeRobot) | Hugging Face (LeRobot) |
| Políticas TDMPC en LeRobot | no disponible | no disponible | Control con modelo del mundo | Apache 2.0 (segun LeRobot) | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada, por lo que la comparativa se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de agarre de taza del dataset `cup_r3`; su generalización a otros objetos o entornos no está documentada.
- No se han publicado métricas de éxito, benchmarks ni evaluaciones cuantitativas, por lo que no es posible afirmar su rendimiento real.
- La model card contiene un comando de entrenamiento con `--policy.type=act`, lo que puede inducir a confusión sobre la política real; el modelo está etiquetado como `diffusion`.
- Riesgo de sobreajuste al entorno de demostración (iluminación, posición de cámara, mesa) y degradación fuera de esa distribución.
- No hay información sobre sesgos, pero al ser un modelo de robótica no aplican sesgos lingüísticos; sí pueden aparecer sesgos de demostración (posiciones, velocidades, objetos).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación comunitaria: el modelo no ha sido verificado por terceros.
- No apto para tareas de lenguaje, visión general o agentes conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JHC1226/dp_cup_r3
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/JHC1226/cup_r3
