# Juro2008/act_test

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales. Este repositorio concreto, publicado por el usuario Juro2008 bajo el identificador `Juro2008/act_test`, contiene una política ACT entrenada con LeRobot sobre el dataset `Juro2008/so101_jenga_old_light`, orientada presumiblemente a una tarea de manipulación con el brazo SO-101.

El modelo es un transformer de 51.668.614 parámetros (aproximadamente 51,7 millones) empaquetado en safetensors con un tamaño de repositorio de 0,2 GB. No es un modelo de lenguaje: no genera texto ni procesa instrucciones en lenguaje natural, sino que mapea observaciones visuales y de estado del robot a comandos de control motor. Su relevancia es la de un artefacto de investigación reproducible para entrenamiento y evaluación de políticas robóticas con el ecosistema LeRobot.

La licencia es Apache 2.0 y la librería asociada es LeRobot. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026 según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para aprendizaje por imitación (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación definidas por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que, a partir de observaciones (típicamente imágenes de cámaras y estado de las articulaciones), predice un chunk de acciones futuras de longitud fija. La innovación central del método es precisamente esa predicción por chunks, que reduce el error de acumulación del comportamiento (compounding error) típico de las políticas que predicen un único paso, y suaviza las trayectorias. El paper original (arXiv:2304.13705) describe además el uso de una CVAE (variational autoencoder condicional) para modelar la variabilidad de las demostraciones humanas durante el entrenamiento.

El entrenamiento de esta política concreta se ha realizado con LeRobot sobre el dataset `Juro2008/so101_jenga_old_light`, que por el nombre sugiere una tarea de manipulación de piezas de Jenga con un robot SO-101. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens o pasos de entrenamiento, ni sobre el uso de RLHF/DPO (no aplicable en este contexto). No hay datos publicados sobre la configuración de hiperparámetros en la información disponible.

## Capacidades

- Control robótico por imitación: genera chunks de acciones de control a partir de observaciones visuales y de estado.
- Manipulación de objetos: entrenado específicamente para una tarea de manipulación (presumiblemente Jenga) con el brazo SO-101.
- Ejecución de políticas en tiempo real mediante `lerobot-record` con `--policy.path`.
- Reproducibilidad del pipeline de entrenamiento y evaluación con LeRobot.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general ni audio; la visión está integrada únicamente como entrada de observación para la política.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline de entrenamiento de ACT con LeRobot para estudiar el efecto del chunking de acciones en tareas de manipulación.
- Evaluación de políticas robóticas: ejecutar `lerobot-record` con el checkpoint para medir la tasa de éxito en la tarea de Jenga sobre el robot SO-101.
- Punto de partida para fine-tuning: reutilizar los pesos como inicialización para una tarea de manipulación similar con el mismo robot y espacio de acciones.
- Docencia y divulgación: ejemplo práctico de un modelo de robótica completo y ligero (0,2 GB) para cursos sobre aprendizaje por imitación.
- Benchmark interno de infraestructura: usar el modelo como carga de trabajo pequeña para validar pipelines de despliegue de políticas en el borde (edge).
- Comparación de métodos: servir como referencia ACT frente a otras políticas de LeRobot (p. ej. Diffusion Policy) en la misma tarea y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; una RTX 3060 o superior es más que suficiente. Para entrenamiento se recomienda al menos una RTX 4090 o una A100 si se aumenta el tamaño de lote.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 2-4 GB de VRAM efectiva para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record`), con soporte de dispositivo CUDA o CPU mediante `--policy.device`.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_test (este) | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no aplica | reportado en paper | no disponible | paper/repo |
| Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | no disponible | LeRobot |
| Otras políticas LeRobot (p. ej. TDMPC) | no disponible | no aplica | no disponible | no disponible | LeRobot |

No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado para una tarea concreta (Jenga con SO-101); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Sin datos de evaluación: no hay métricas publicadas de tasa de éxito ni de robustez.
- Sesgos: al aprender de demostraciones humanas, puede heredar sesgos de las trayectorias del operador y fallar ante condiciones no vistas.
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí existe riesgo de acciones erráticas fuera de distribución.
- Limitaciones de contexto e idioma: no procesa texto ni lenguaje natural; no hay soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Repositorio con cero descargas y cero likes: sin validación comunitaria; tratar como artefacto experimental.
- Fecha de creación en metadatos (2026-12-08) posterior a la consulta: verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_test
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset: https://huggingface.co/datasets/Juro2008/so101_jenga_old_light
