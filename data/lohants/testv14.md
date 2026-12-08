# LohanTS/TestV14

## Resumen

TestV14 es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario LohanTS en Hugging Face mediante la librería LeRobot de Hugging Face, y está entrenado sobre el dataset propio LohanTS/testV14. Con 51,6 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado a control robótico de manipulación, no a generación de texto.

El modelo implementa la arquitectura ACT descrita en el paper arXiv:2304.13705, que combina un codificador visual y un transformer que genera secuencias de acciones (chunks) a partir de observaciones y estados del robot. Este enfoque reduce el error de acumulación típico de las políticas paso a paso y suele alcanzar tasas de éxito altas en tareas de manipulación aprendidas de demostraciones teleoperadas.

Es relevante porque ejemplifica el flujo de trabajo estándar de LeRobot: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y despliegue sobre robots como el SO-100 follower. Su licencia Apache 2.0 facilita su reutilización, aunque la información pública es mínima (0 descargas y 0 likes en el momento de la consulta) y no hay benchmarks ni detalles del dataset publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es una política de aprendizaje por imitación que combina un backbone visual (codificador de imágenes) con un transformer que modela la secuencia de acciones. En lugar de predecir una única acción por paso, genera un chunk de acciones futuras, lo que aporta consistencia temporal y mitiga el compounding error de las políticas reactivas. El modelo se entrena con datos de teleoperación, típicamente pares de observaciones (imágenes y estado de las articulaciones) y acciones objetivo.

En este caso, el entrenamiento se ha realizado con LeRobot sobre el dataset LohanTS/testV14, cuyo contenido, número de episodios y composición no están documentados en la información disponible. No se especifican tokens de entrenamiento (no aplica en el sentido de LLM), ni si hubo RLHF/DPO (no procede en robótica de imitación). Tampoco se detalla la configuración exacta del transformer (número de capas, dimensión, tamaño del chunk) más allá del recuento total de parámetros.

## Capacidades

- Control robótico de manipulación mediante predicción de chunks de acciones.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Procesamiento de observaciones visuales y de estado del robot (según configuración ACT).
- Integración con el ecosistema LeRobot para entrenamiento y evaluación.
- Despliegue sobre robots compatibles, como el SO-100 follower mencionado en la model card.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni funciones de lenguaje.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo aprende tareas de pick-and-place a partir de demostraciones teleoperadas y las reproduce sobre un brazo SO-100, aprovechando la predicción de chunks para mayor estabilidad.
- Investigación en aprendizaje por imitación: sirve como punto de partida para comparar ACT con otras políticas (diffusion policy, VLA) usando el mismo pipeline de LeRobot.
- Automatización de tareas repetitivas en entornos controlados: con 51,6 M de parámetros, puede ejecutarse en hardware modesto y desplegarse en estaciones de trabajo con GPU consumer.
- Prototipado rápido de políticas: el flujo `lerobot-train` y `lerobot-record` permite iterar sobre datasets propios y evaluar episodios en pocas horas.
- Docencia y formación en robótica: modelo pequeño y ligero (0,2 GB) adecuado para prácticas de entrenamiento y evaluación de políticas.
- Benchmarking interno de datasets: al estar entrenado sobre LohanTS/testV14, sirve para validar la calidad de ese dataset y detectar problemas de recolección de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 M de parámetros, la inferencia en fp32 requiere aproximadamente 0,2 GB solo para pesos, más memoria para activaciones y codificador visual.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para GPUs consumer.
- Cabe en GPU consumer: sí, con margen amplio, incluso en GPUs de gama media.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LohanTS/TestV14 (ACT) | 51,6 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no disponible | reportado en paper | no disponible | paper |
| Otras políticas LeRobot (p. ej. diffusion policy) | variable | no disponible | no disponible | variable | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay documentación sobre el dataset de entrenamiento, lo que impide evaluar su calidad, cobertura y posibles sesgos.
- Riesgo de sobreajuste al entorno y al robot concretos con los que se recogieron las demostraciones.
- Sin benchmarks publicados, no es posible validar su tasa de éxito frente a otras políticas.
- La model card no especifica la configuración del transformer ni el tamaño del chunk de acciones.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datos de entrenamiento antes de un uso comercial.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- El repositorio tiene 0 descargas y 0 likes, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LohanTS/TestV14
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
