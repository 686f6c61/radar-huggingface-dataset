# alphabot2/Phat_4_Dec_to_7_Dec_act_slot1_ACT

## Resumen

Phat_4_Dec_to_7_Dec_act_slot1_ACT es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario alphabot2 en Hugging Face y se ha entrenado y exportado con LeRobot, la librería de robótica de Hugging Face. Su propósito es controlar un robot manipulador (el pipeline apunta a un seguidor so100) reproduciendo tareas de manipulación aprendidas a partir de datos de teleoperación.

El modelo tiene 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras que pueden ejecutarse en tiempo real sobre hardware modesto. Está especializado en una tarea concreta (el nombre sugiere la inserción o manipulación de un objeto en una ranura, "slot1"), por lo que no es un modelo de propósito general sino un controlador entrenado para un entorno y una tarea específicos.

Es relevante ahora porque ejemplifica el flujo actual de LeRobot: entrenar políticas de imitación con datasets propios, publicarlas en el Hub y desplegarlas con el mismo conjunto de herramientas. El modelo se distribuye con licencia Apache 2.0 y formato safetensors, y su interés práctico está en servir como referencia reproducible para pipelines de robótica basada en aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | alphabot2/Phat_4_Dec_to_7_Dec_act_slot1_filtered |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador de observaciones (típicamente imágenes de cámaras y estado de las articulaciones) con un transformer que genera un "chunk" o bloque de acciones futuras de forma conjunta, en lugar de predecir una sola acción por paso. Esta predicción por bloques reduce el error de acumulación y mejora la consistencia temporal del movimiento, y es la razón por la que ACT alcanza tasas de éxito altas en tareas de manipulación con datos de teleoperación.

El entrenamiento se ha realizado con LeRobot sobre el dataset alphabot2/Phat_4_Dec_to_7_Dec_act_slot1_filtered, que contiene episodios de teleoperación filtrados. La model card no detalla el número de episodios, el número de tokens ni la composición exacta del dataset, ni indica si hubo etapas de refinamiento adicionales. Tampoco se documentan innovaciones extra más allá del propio esquema de action chunking. Toda la información técnica disponible proviene de la model card y de los metadatos del repositorio.

## Capacidades

- Control de robot manipulador mediante imitación: genera trayectorias de acciones a partir de observaciones visuales y del estado del robot.
- Predicción de bloques de acciones (action chunking) para movimientos suaves y temporalmente coherentes.
- Ejecución de una tarea específica de manipulación (inserción o colocación en una ranura, según el nombre del modelo).
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatibilidad con el robot seguidor so100 en el flujo de evaluación documentado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de manipulación: la política reproduce la tarea de inserción en ranura aprendida del dataset, ejecutándose en bucle sobre el robot so100 con las observaciones de cámara y el estado de las articulaciones.
- Prototipado rápido de políticas con LeRobot: sirve como punto de partida reproducible para equipos que quieran entrenar su propia política ACT y comparar resultados con una referencia publicada.
- Evaluación de hardware de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, puede ejecutarse en GPUs de consumo, lo que permite validar brazos robóticos económicos sin infraestructura dedicada.
- Investigación en aprendizaje por imitación: útil como baseline para estudiar el efecto del filtrado del dataset (el nombre incluye "filtered") en la tasa de éxito de la política.
- Docencia y demostraciones: el flujo completo de entrenamiento y evaluación con `lerobot-train` y `lerobot-record` es un ejemplo didáctico de pipeline de robótica basada en datos.
- Reentrenamiento sobre datos propios: la licencia Apache 2.0 y el formato safetensors permiten adaptar la política a nuevas tareas o entornos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en FP32 los pesos ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento se recomienda al menos una RTX 3090 o superior, aunque la model card solo indica `--policy.device=cuda` sin especificar modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM; el cuello de botella real será el procesamiento de imágenes en tiempo real, no el tamaño del modelo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phat_4_Dec_to_7_Dec_act_slot1_ACT | 51,7 M | ACT (imitación) | no aplica | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | ACT (imitación) | no aplica | Apache 2.0 | Hugging Face |
| Diffusion Policy | no disponible | imitación por difusión | no aplica | no disponible | repositorios de investigación |
| RT-2 / VLA de gran escala | miles de millones | vision-language-action | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada; la comparación se limita a categoría, tamaño y licencia.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea y un entorno concretos (slot1); no generaliza a otras tareas sin reentrenamiento.
- Dependencia del dataset: el comportamiento queda determinado por los episodios de teleoperación de alphabot2/Phat_4_Dec_to_7_Dec_act_slot1_filtered, cuyos detalles no se documentan.
- Sin datos de evaluación: no hay tasas de éxito ni métricas publicadas, por lo que el rendimiento real es desconocido.
- Sin información sobre sesgos: no se documentan sesgos de comportamiento, pero al ser una política de imitación puede heredar sesgos de las demostraciones humanas.
- Riesgo de fallo en producción: como toda política de imitación, puede fallar ante cambios de iluminación, posición de objetos o variaciones del entorno no presentes en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento del modelo.
- Sin soporte lingüístico ni de texto: no debe evaluarse como un modelo de lenguaje; las filas de idiomas y contexto no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphabot2/Phat_4_Dec_to_7_Dec_act_slot1_ACT
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/alphabot2/Phat_4_Dec_to_7_Dec_act_slot1_filtered
