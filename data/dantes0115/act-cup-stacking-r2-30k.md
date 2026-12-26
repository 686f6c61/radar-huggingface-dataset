# dantes0115/act-cup-stacking-r2-30k

## Resumen

El modelo `dantes0115/act-cup-stacking-r2-30k` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Ha sido entrenada por el usuario `dantes0115` sobre el dataset `dantes0115/cup-stacking-r2`, que contiene demostraciones de apilamiento de vasos, y publicada en el Hub mediante la librería LeRobot.

El modelo se distribuye como checkpoint de 51.673.736 parámetros totales (aproximadamente 51,7 millones) en formato safetensors, con un tamaño de repositorio de 0,2 GB y licencia Apache 2.0. Su relevancia es acotada: se trata de un checkpoint recién subido (creado el 25 de diciembre de 2026) con cero descargas y cero "likes", orientado a la evaluación de una tarea concreta de manipulación robótica en un robot seguidor como el SO-100.

No dispone de datos sobre idiomas, benchmarks propios ni arquitectura detallada en la información proporcionada; la única referencia técnica documentada es el artículo arXiv 2304.13705. Se trata, por tanto, de una ficha de contexto operativo, no de una comparativa de capacidades generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT), según referencia arXiv 2304.13705 |
| Parámetros totales | 51.673.736 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que produce salidas de fragmento de acción en vez de una acción por paso, lo que reduce el error de compuesto y suaviza la ejecución en tareas de manipulación. El checkpoint publicado corresponde a una política entrenada para la tarea de apilar vasos (`cup-stacking-r2`) a partir de datos de teleoperación aún no disponibles, con aproximadamente 51,7 millones de parámetros y almacenada en safetensors.

No se proporcionan detalles sobre el número de tokens de entrenamiento, composición del dataset, números de episodios, uso de técnicas como RLHF o DPO ni sobre la configuración exacta del transformer (número de capas, dimensión, ventana de observación). Tampoco se documentan innovaciones adicionales más allá del esquema base de ACT.

## Capacidades

- Aprendizaje por imitación para control robótico: predice fragmentos de acción continuos en tareas de manipulación.
- Control de robots seguidores de tipo SO-100 a través del entorno LeRobot (`lerobot-train`, `lerobot-record`).
- Ejecución en dispositivos CUDA y evaluación mediante episodios grabados.
- Integración con datasets del Hub (`datasets: dantes0115/cup-stacking-r2`) y con Weights & Biases si se activa.
- Capacidades de lenguaje natural: no disponible.
- Visión: no disponible.
- Tool calling o function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Apilamiento de vasos en laboratorio: ejecutar una política entrenada sobre un robot SO-100 para reproducir la secuencia de apilamiento observada en el dataset de teleoperación.
- Validación de datos de teleoperación: comprobar si la calidad del dataset `cup-stacking-r2` permite alcanzar una tasa de éxito aceptable usando la guía de entrenamiento de LeRobot.
- Investigación en aprendizaje por imitación: usar el checkpoint como línea base para comparar con otras políticas (diffusion policy, VQ-BeT,ฯ) en tareas de manipulación con objetos apilables.
- Prototipado de infraestructura LeRobot: servir de plantilla reproducible para pipelines de `lerobot-train` y `lerobot-record` con un dataset propio.
- Evaluación de precisión de agarre y colocación: medir el éxito de episodios de manipulación con `--episodes=10` y ajustar hiperparámetros.
- Benchmark interno de implantes robóticos: comparar el rendimiento del modelo ACT frente a controladores clásicos en un entorno idéntico de doble brazo o brazo único.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 51,7 millones de parámetros en precisión completa, el checkpoint ocupa alrededor de 0,2 GB, por lo que la inferencia es viable en GPUs de gama baja.
- GPU recomendadas: no disponibles en la información; la documentación de LeRobot sugiere entrenamiento en CUDA.
- ¿Cabe en GPU de consumo?: sí, por tamaño del checkpoint (0,2 GB en el repo) es compatible con GPUs consumer de gama media.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) con `--policy.path` apuntando al checkpoint local o del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dantes0115/act-cup-stacking-r2-30k | 51.673.736 | no disponible | no disponible | apache-2.0 | Hub, 0 descargas |
| Otros checkpoints ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas de imitación alternativas (Diffusion Policy, VQ-BeT) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de imitación sobre un dataset propio, heredará los sesgos de las demostraciones de teleoperación.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero sí existe riesgo de ejecutar acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el modelo está recién subido (0 descargas, 0 likes), no hay benchmarks, ni métricas de tasa de éxito, y la evaluación debe hacerse de forma empírica con `lerobot-record`. La tarea está acotada a apilamiento de vasos en el dataset `dantes0115/cup-stacking-r2`; extrapolar a otros objetos o entornos requiere validación local.

## Enlaces

- Hugging Face: https://huggingface.co/dantes0115/act-cup-stacking-r2-30k
- arXiv (ACT): https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
