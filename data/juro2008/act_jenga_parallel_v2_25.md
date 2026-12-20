# Juro2008/act_jenga_parallel_v2_25

## Resumen

`act_jenga_parallel_v2_25` es una política de imitación robótica basada en Action Chunking with Transformers (ACT), publicada por el usuario Juro2008 en Hugging Face y entrenada con la librería LeRobot. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica que reduce el error de acumulación en tareas de manipulación y suele mejorar las tasas de éxito en robots teleoperados. Está asociado al dataset `Juro2008/so101_jenga_parallel_v2`, lo que sugiere un entrenamiento orientado a una tarea concreta de manipulación tipo Jenga con el brazo SO-101.

El checkpoint ocupa aproximadamente 0,2 GB y contiene 51.668.614 parámetros, un tamaño coherente con una política ACT con codificador visual y cabeza transformadora para predicción de acciones. Se distribuye en formato safetensors bajo licencia Apache 2.0 y se integra en el ecosistema LeRobot para entrenamiento, registro de episodios y evaluación. Es relevante ahora porque LeRobot se ha consolidado como una de las infraestructuras abiertas de referencia para aprendizaje por imitación en robótica de bajo coste, y este tipo de checkpoints permite reproducir políticas entrenadas con hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de aprendizaje por imitación con codificador visual y cabeza transformadora |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Juro2008/so101_jenga_parallel_v2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un codificador visual (habitualmente un backbone tipo ResNet o ViT) que procesa las observaciones de cámara con un transformador que modela la secuencia de estados y genera como salida un chunk de acciones futuras. Predecir varios pasos de una vez, en lugar de un único paso, mitiga el problema de compounding error típico de las políticas reactivas y permite ejecutar movimientos más suaves y coherentes.

El entrenamiento se ha realizado con LeRobot a partir de datos de teleoperación del dataset `Juro2008/so101_jenga_parallel_v2`, orientado a una tarea de manipulación con el brazo SO-101. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens o pasos de entrenamiento, ni sobre si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se documenta el uso de RLHF/DPO, algo que no aplica en el paradigma de imitación supervisada de ACT.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Procesamiento de observaciones visuales mediante codificador de imágenes.
- Ejecución de políticas entrenadas con LeRobot en robots compatibles (por ejemplo, SO-100/SO-101 follower).
- Integración con el flujo de entrenamiento y evaluación de LeRobot (`lerobot-train`, `lerobot-record`).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Manipulación de piezas tipo Jenga con el brazo SO-101: el modelo reproduce la política aprendida para apilar o extraer bloques en paralelo, aprovechando la predicción de chunks para movimientos más estables.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de ACT, hiperparámetros o datasets en el marco de LeRobot.
- Reproducción de experimentos: permite volver a evaluar la política con `lerobot-record` sobre el mismo robot y dataset sin reentrenar desde cero.
- Prototipado de pipelines de robótica de bajo coste: al ocupar 0,2 GB y 51,7 M de parámetros, es viable en GPUs de consumo para inferencia y evaluación.
- Benchmark interno de tareas de precisión: útil como línea base en tareas de apilado o extracción de bloques donde se mida tasa de éxito por episodio.
- Formación y docencia: ejemplo práctico de entrenamiento y despliegue de una política ACT con LeRobot sobre hardware asequible.
- Automatización de laboratorio en tareas repetitivas de pick-and-place con objetos pequeños, siempre que el dominio coincida con el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB), la inferencia en fp32 ronda los 0,3-0,5 GB de pesos, más el coste del codificador visual y los buffers de observación.
- GPU recomendadas: cualquier GPU con CUDA y al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100) según el tamaño del dataset y el batch.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), ejecución local en el robot SO-100/SO-101 follower; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_parallel_v2_25 | 51.668.614 | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT de LeRobot (checkpoints genéricos) | variable | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas Diffusion Policy en LeRobot | variable | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas VQ-BeT / TDMPC en LeRobot | variable | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; las filas de alternativas reflejan familias de políticas soportadas por LeRobot, no checkpoints concretos verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset concreto (`so101_jenga_parallel_v2`), la política está sesgada hacia esa tarea, ese robot y esas condiciones de iluminación y cámara.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (objetos, posiciones o fondos distintos).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar obligaciones de redistribución.
- Caveats para producción: el checkpoint tiene 9 descargas y 0 likes, sin benchmarks publicados; no hay evidencia de robustez en entornos reales distintos del de entrenamiento. El tamaño del repo (0,2 GB) y los metadatos indican un uso experimental más que de producción. Se recomienda validar la tasa de éxito en el robot objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_v2_25
- Dataset: https://huggingface.co/datasets/Juro2008/so101_jenga_parallel_v2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
