# jdgxr9/dp_push_v1

## Resumen

dp_push_v1 es una política de control visuomotor entrenada con Diffusion Policy y publicada en Hugging Face por el usuario jdgxr9 mediante el framework LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de robótica que trata el control motor como un proceso generativo de difusión, produciendo trayectorias de acción suaves y multimodales especialmente adecuadas para tareas de manipulación con contacto rico.

El modelo se ha entrenado sobre el dataset jdgxr9/so101_push_v1, presumiblemente asociado al brazo robótico SO-101 (versión evolucionada del SO-100 de LeRobot), y está empaquetado en formato safetensors con 78.027.428 parámetros (aproximadamente 78 millones), lo que lo sitúa en un rango ligero y desplegable en hardware modesto. Su pipeline_tag es robotics y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante porque ejemplifica el flujo actual de entrenamiento y publicación de políticas robóticas con LeRobot: un pipeline reproducible que combina datasets teleoperados, entrenamiento de políticas de imitación (ACT o Diffusion) y evaluación directa sobre el robot. La ficha se redacta con la información disponible, que es escasa en cuanto a benchmarks y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 78.027.428 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Dataset de entrenamiento | jdgxr9/so101_push_v1 |
| Tamano del repositorio | 0,3 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, presentada en el artículo arXiv:2303.04137. El modelo formula el control visuomotor como un proceso de difusión generativo: en lugar de predecir una única acción determinista, aprende a denoizar una secuencia de acciones condicionada por observaciones visuales y de estado del robot. Esto permite generar trayectorias multimodales y suaves, lo que mejora el rendimiento en tareas de manipulación con contacto (empujar, insertar, ensamblar).

El entrenamiento se ha realizado con LeRobot sobre el dataset jdgxr9/so101_push_v1, que por el nombre sugiere episodios de empuje (push) con el robot SO-101. No se dispone de información sobre el número de episodios, la composición del dataset, el número de pasos de difusión, la resolución de las imágenes de entrada ni si se aplicó algún tipo de aumento de datos o regularización. Tampoco se documenta si hubo ajuste fino posterior o evaluación cuantitativa.

## Capacidades

- Generación de trayectorias de acción multimodales para control robótico de manipulación.
- Ejecución de tareas de empuje (push) sobre objetos, según el dataset de entrenamiento.
- Control visuomotor a partir de observaciones visuales y de estado del robot.
- Producción de secuencias de acción suaves gracias al proceso de difusión.
- Integración con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- Despliegue sobre el robot SO-101 (y potencialmente SO-100) mediante lerobot-record.
- No soporta tool calling, agentes conversacionales ni capacidades lingüísticas: no es un modelo de lenguaje.

## Casos de uso

- Manipulación de empuje en laboratorio: el modelo se usa para que el brazo SO-101 empuje objetos sobre una superficie, aprovechando la naturaleza generativa de Diffusion Policy para producir trayectorias suaves en tareas con contacto.
- Investigación en políticas de imitación: sirve como punto de partida reproducible para comparar Diffusion Policy frente a ACT u otras políticas de LeRobot sobre el mismo dataset.
- Reentrenamiento con datos propios: el pipeline de LeRobot permite sustituir el dataset so101_push_v1 por grabaciones teleoperadas propias y reentrenar la política con la misma receta.
- Evaluación de robustez al contacto: al ser un modelo entrenado en tareas de empuje, es adecuado para estudiar cómo se comporta la difusión ante variaciones de fricción, masa o posición inicial de los objetos.
- Docencia y prototipado en robótica: su tamaño ligero (78 M de parámetros, repo de 0,3 GB) permite entrenar y evaluar en estaciones de trabajo con una sola GPU consumer.
- Benchmark interno de políticas: se puede usar como referencia base para medir mejoras de nuevas políticas sobre el mismo conjunto de evaluación.
- Demostraciones de manipulación en vídeo: al ejecutarse con lerobot-record, permite grabar episodios de evaluación y publicarlos junto al checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 78 M de parámetros en fp32 el peso ronda los 0,3 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; una RTX 3060, RTX 4060 o superior es más que adecuada. Para entrenamiento se recomienda al menos una RTX 3090 o RTX 4090 por comodidad.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot (lerobot-record, lerobot-train), con soporte de checkpoints locales o del Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp_push_v1 (este) | 78 M | no aplica | no disponible | apache-2.0 | Hugging Face |
| ACT (Action Chunking Transformer, LeRobot) | no disponible | no aplica | no disponible | apache-2.0 (LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy original (referencia) | no disponible | no aplica | no disponible | MIT (repo original) | GitHub / paper |

No se dispone de datos cuantitativos para comparar rendimiento entre estas políticas en el mismo entorno. La comparación se limita a la categoría (políticas de imitación visuomotoras para LeRobot) y a la licencia.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para la tarea de empuje del dataset so101_push_v1; su generalización a otras tareas, objetos o entornos no está documentada.
- No se han publicado métricas de éxito, benchmarks ni evaluaciones cuantitativas, por lo que no es posible afirmar su robustez en producción.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- El rendimiento depende fuertemente de la configuración física del robot (SO-101), la cámara, la iluminación y la mesa de trabajo; cambios en el setup pueden degradar la política.
- Riesgo de sobreajuste al dataset de entrenamiento, dado el reducido tamaño del repositorio (0,3 GB) y la ausencia de información sobre número de episodios.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan sesgos ni riesgos éticos específicos; al ser un modelo robótico, los riesgos son físicos (colisiones, daños) y deben mitigarse con límites de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdgxr9/dp_push_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/jdgxr9/so101_push_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas en LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
