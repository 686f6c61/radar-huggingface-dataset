# kiteml/act_so101_blanket_extend

## Resumen

`kiteml/act_so101_blanket_extend` es una política de robótica basada en la arquitectura ACT (Action Chunking with Transformers) entrenada desde cero por Kite sobre el conjunto de datos `kiteml/so101_blanket_extend`. El modelo está diseñado para controlar un brazo robótico SO-101 en la tarea concreta de extender una manta, tomando como entrada el estado articular y dos vistas de cámara (superior y de pinza) para producir comandos de acción de 6 dimensiones.

Se publica en el formato nativo de LeRobot con pesos en safetensors y un total de 51.668.614 parámetros (aproximadamente 51,7 millones), lo que lo sitúa en la categoría de políticas ligeras de imitación para manipulación robótica. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento y despliegue de políticas de imitación reproducibles con LeRobot, aunque con un alcance muy acotado: una única tarea, un único robot y sin métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo implementa ACT, una política de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas mediante un transformer con codificador visual y un decodificador condicionado por la observación. Las entradas son `observation.state` (vector de 6 dimensiones), dos imágenes RGB de 3×480×640 (`observation.images.top` y `observation.images.gripper`) y la salida es un vector `action` de 6 dimensiones, correspondiente a los grados de libertad del brazo SO-101.

El entrenamiento se realizó desde cero (sin inicialización desde un checkpoint previo) sobre el dataset `kiteml/so101_blanket_extend`, durante 100.000 pasos con un tamaño de lote de 32. La model card no detalla la composición del dataset, el número de episodios, si hubo aumentos de datos ni si se aplicó algún tipo de regularización o post-entrenamiento.

## Capacidades

- Control robótico de imitación para el brazo SO-101 en la tarea de extender una manta.
- Predicción de acciones a partir de observaciones multimodales: estado articular (6 dimensiones) y dos cámaras RGB de 480×640.
- Generación de chunks de acción (característica definitoria de ACT), lo que reduce la acumulación de errores frente a políticas paso a paso.
- Integración nativa con el ecosistema LeRobot para carga, preprocesado y postprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de manipulación textil en laboratorio: el modelo puede ejecutar la secuencia de extensión de una manta sobre una superficie plana con un SO-101, siempre que el entorno y la posición inicial coincidan con los del dataset de entrenamiento.
- Base para fine-tuning en tareas relacionadas: al estar entrenado desde cero sobre un dataset propio, sirve como punto de partida o referencia para entrenar políticas ACT similares con LeRobot en otras tareas de manipulación.
- Evaluación de pipelines de imitación en robótica: útil como caso de estudio reproducible para comparar configuraciones de ACT (pasos, batch size, resolución de cámara) en un robot de bajo coste.
- Prototipado de demos con LeRobot: la API de carga (`get_policy_class("act").from_pretrained`) permite integrar la política en scripts de control y visualizar rollouts en simulación o hardware real.
- Investigación en aprendizaje por imitación con observaciones duales: el uso conjunto de cámara superior y de pinza permite estudiar el impacto de la vista egocéntrica en tareas de precisión.
- Integración en entornos educativos: el tamaño reducido (51,7 M de parámetros, repo de 0,2 GB) facilita su despliegue en estaciones de trabajo con GPU de gama media para prácticas de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (51,7 M de parámetros, repo de 0,2 GB) es razonable esperar que quepa en GPU consumer, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la documentación; el tamaño de pesos sugiere que sería viable en tarjetas con varios GB de VRAM, sin datos oficiales.
- Opciones de despliegue: LeRobot (librería oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otras políticas ACT o modelos comparables con datos de rendimiento.

## Limitaciones y advertencias

- Alcance muy restringido: entrenado para una única tarea (extender una manta) con un único robot (SO-101); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Sin tasa de éxito publicada: no hay evidencia cuantitativa del rendimiento real del checkpoint.
- Dependencia del entorno: el rendimiento depende de que las condiciones de cámara, iluminación y posición inicial se parezcan a las del dataset de entrenamiento.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido.
- Sin información sobre sesgos, alucinación o limitaciones de idioma: no aplican en el sentido habitual, pero tampoco hay documentación sobre fallos típicos de la política.
- Dataset de entrenamiento no documentado en detalle: se desconoce el número de episodios, la variabilidad de escenarios y si hubo datos de recuperación de errores.
- Repositorio con muy poca tracción (6 descargas, 0 likes): no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/act_so101_blanket_extend
- Dataset: https://huggingface.co/datasets/kiteml/so101_blanket_extend
- Paper de ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Sitio de Kite: https://kiteml.com
