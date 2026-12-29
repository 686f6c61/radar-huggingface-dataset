# learner1119/gr00t-n1.7-square-initial-200-end-s101

## Resumen

`learner1119/gr00t-n1.7-square-initial-200-end-s101` es un ajuste fino (fine-tuning) del modelo de robotica generalista NVIDIA GR00T-N1.7-3B, orientado al control de manipulacion de brazo unico. El autor, `learner1119`, ha entrenado el modelo sobre la tarea Square del simulador robomimic, un entorno estandar de manipulacion robotica simulado que requiere insertar una pieza cuadrada en un agujero con precision.

El modelo es relevante como ejemplo de adaptacion de un VLA (Vision-Language-Action) de 3.000 millones de parametros a una tarea concreta con 200 demostraciones guionizadas. Se le proporcionan dos camaras (exterior y de muneca), la pose de la mano y la apertura de los dedos como estado, con salida de 16 acciones a 20 Hz. El repositorio ocupa 12,6 GB en formato safetensors textual (pesos Safetensors), lo que es coherente con pesos en precision alta del modelo base de 3B.

La informacion disponible es muy escasa: el autor no publica licencia, idiomas, pipeline ni datos cuantitativos de evaluacion. La ficha se completa con las siguientes especificaciones sobre lo que si consta en la model card y la informacion de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: GR00T-N1.7-3B, VLA de NVIDIA; tipo transformer no confirmado en la model card) |
| Parametros totales | no disponible explicitamente; el modelo base es de 3.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 12,6 GB |
| Tarea de entrenamiento | robomimic Square (brazo unico, simulacion) |
| Entradas | 2 camaras (outside, wrist), pose de mano, apertura de dedos, etiqueta de embodiment LIBERO_PANDA |
| Acciones | 16 acciones a 20 Hz |
| Hiperparametros | batch 64, learning rate 1e-4, 200 demostraciones guionizadas |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint base NVIDIA GR00T-N1.7-3B, un modelo de vision-lenguaje-accion disenado para robotica generalista. La model card no detalla la arquitectura interna del checkpoint, por lo que no se dispone de informacion sobre el tipo de transformer, mecanismos de atencion ni encoder de vision utilizado. La model card indica que las acciones se generan para un robot de un solo brazo (etiqueta LIBERO_PANDA) y que la salida del modelo es un vector de 16 acciones a 20 Hz.

El entrenamiento se ha realizado sobre la tarea Square del simulador robomimic con 200 demostraciones guionizadas del primer codigo de recogida. El autor especifica que cada paso de una demostracion se usa como entrada y que las acciones mas alla del final repiten la ultima accion (el cargador publico omite los ultimos 15 pasos). Se entrena con batch 64 y learning rate 1e-4. No se menciona el numero total de tokens ni la composicion del dataset completo, ni si se emplea tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de acciones de manipulacion robotica en entorno simulado robomimic Square.
- Control de brazo unico con la etiqueta de embodiment LIBERO_PANDA.
- Percepcion visual mediante dos camaras (exterior y de muneca).
- Uso de estado proprioceptivo (pose de mano y apertura de dedos).
- Salida de 16 acciones discretas/continuas a 20 Hz.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, ni capacidades multilingues.
- No se menciona modo de pensamiento (thinking mode), vision adicional, audio ni capacidades generativas de texto.

## Casos de uso

- Entrenamiento de politicas de manipulacion en simulacion: el modelo puede usarse como inicializador para tareas de insercion y ensamblaje en robomimic, aprovechando el ajuste fino sobre la tarea Square para acelerar la convergencia de nuevas politicas.
- Evaluacion de estrategias de recogida de datos: al incorporar 200 demostraciones guionizadas con todas las acciones (incluyendo relleno en el final), sirve para analizar el efecto del preprocesado de demostraciones en el resultado final.
- Benchmark interno de referencia: como checkpoint reproducido en un fine-tuning controlado, puede servir de linea base para comparar variantes de datos o hiperparametros en simulacion.
- Investigacion en aprendizaje por imitacion: el modelo es util para estudiar como un VLA de 3B se adapta a una tarea concreta con solo 200 demostraciones.
- Desarrollo de entornos de pruebas para robotica de brazo unico: permite validar pipelines de evaluacion con dos camaras y estado proprioceptivo bajo la etiqueta LIBERO_PANDA.
- Replicacion y auditoria de experimentos: al documentar el uso de pasos completos y el relleno de acciones al final, sirve para reproducir y auditar diferencias con el cargador publico de robomimic.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,6 GB en safetensors, lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos en precision alta; la model card no proporciona estimaciones de VRAM.
- GPU recomendadas: no disponible. No se indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el formato safetensors es compatible en principio con frameworks de transformers, pero el modelo base es un VLA y no se detalla el stack de ejecucion).
- Latencia y throughput: no disponibles. Solo se conoce la frecuencia de control de las acciones (20 Hz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| learner1119/gr00t-n1.7-square-initial-200-end-s101 | no disponible (base 3B) | no disponible | no publicado | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Otras variantes fine-tuned de GR00T N1.7 | no disponibles | no disponible | no disponible | no disponible | no disponible |

La model card cita el modelo base `nvidia/GR00T-N1.7-3B` como origen; no se dispone de datos comparativos adicionales.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente sobre la tarea Square de robomimic en simulacion; su aplicacion fuera de ese entorno o tarea no esta documentada.
- La model card advierte de que las acciones mas alla del final de una demostracion repiten la ultima, y que el cargador publico omite los ultimos 15 pasos; esto puede introducir diferencias si se evalua con el cargador estandar.
- No se publica licencia, por lo que el uso comercial y la redistribucion no estan autorizados explicitamente.
- No se proporcionan datos de evaluacion ni benchmarks; no hay evidencia publicada de rendimiento.
- No se documentan sesgos, tasas de alucinacion ni idiomas de soporte.
- El repo tiene 0 descargas y 0 likes, lo que sugiere un estado experimental y no validado por la comunidad.
- El modelo base y el fine-tuning son de robotica simulada; no se menciona validacion en robot fisico (sim-a-real).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-initial-200-end-s101
- Modelo base citado en la model card: nvidia/GR00T-N1.7-3B (no se proporciona URL en la informacion disponible)
