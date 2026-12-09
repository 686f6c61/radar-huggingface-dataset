# Chen1236/isom5160-hw3-web-attack

## Resumen

El modelo `Chen1236/isom5160-hw3-web-attack` es un clasificador de texto basado en BERT Mini, afinado por el usuario Chen1236 en el contexto de la asignatura ISOM5160. Su tarea consiste en etiquetar texto de peticiones HTTP o entradas de registro (logs) como `Benign` o `Payload`, es decir, detectar posibles intentos de ataque web en cadenas de texto. Se trata de un prototipo docente de revisión supervisada, no de un sistema de seguridad listo para producción.

El modelo parte de `google/bert_uncased_L-4_H-256_A-4`, una variante reducida de BERT con 4 capas y 256 dimensiones ocultas, y ha sido afinado sobre 4.000 ejemplos del conjunto de datos `YangYang-Research/web-attack-detection`. Con 11.171.074 parámetros totales, es un modelo muy ligero, adecuado para experimentación rápida y despliegue en hardware modesto.

La relevancia de esta ficha es limitada: se trata de un checkpoint de tipo académico, con cero descargas y cero likes en el momento de la consulta, y sin datos publicados sobre su comportamiento en tráfico real. Resulta útil como ejemplo de afinamiento de BERT para clasificación binaria de seguridad, pero no debe confundirse con una herramienta de detección de ataques validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT Mini: 4 capas, 256 dimensiones ocultas, 4 cabezas de atención) |
| Parametros totales | 11.171.074 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por entrada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo uncased, orientado a texto técnico en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT Mini (`google/bert_uncased_L-4_H-256_A-4`) con una cabeza de clasificación de secuencias para dos clases (`Benign` y `Payload`). La arquitectura es un transformer encoder estándar con 4 capas, 256 dimensiones ocultas y 4 cabezas de atención, lo que da un total de 11.171.074 parámetros. La tokenización es uncased y la entrada se trunca a 128 tokens.

El afinamiento se realizó sobre 4.000 ejemplos del conjunto `YangYang-Research/web-attack-detection`. Según la model card, el checkpoint retenido (época 4) alcanzó un 99,50% sobre una partición de validación separada de 1.200 filas y un 99,55% sobre un test local de desarrollo de 2.000 filas; ambas particiones estaban balanceadas por clase y deduplicadas a nivel de secuencia de tokens. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un ajuste supervisado convencional.

## Capacidades

- Clasificación binaria de texto: etiqueta una entrada como `Benign` o `Payload`.
- Detección de patrones de ataque web en cadenas de peticiones HTTP o líneas de registro.
- Procesamiento de entradas de hasta 128 tokens.
- Clasificación de texto genérica mediante `pipeline("text-classification")` de transformers.
- Compatible con Text Embeddings Inference y endpoints compatibles según las etiquetas del repositorio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no documentadas; el modelo base es uncased y el conjunto de datos parece orientado a texto técnico en inglés.

## Casos de uso

- Filtrado previo en un laboratorio de seguridad: usar el modelo como primer clasificador para separar peticiones sospechosas de tráfico benigno en un entorno controlado, antes de aplicar reglas más estrictas o revisión humana.
- Docencia y prácticas de clasificación: sirve como ejemplo reproducible de afinamiento de BERT Mini para una tarea binaria de seguridad, con métricas de validación y test documentadas.
- Etiquetado asistido de conjuntos de datos: clasificar lotes de peticiones HTTP o logs para generar etiquetas preliminares que luego se revisan manualmente.
- Prototipado de un WAF ligero: integrar el modelo en un script que lea líneas de log y marque candidatas a inspección, siempre con un control de seguridad de producción detrás.
- Análisis de tráfico en entornos de desarrollo: revisar peticiones de prueba en un entorno de staging para detectar cadenas con apariencia de payload antes de desplegar.
- Demostración de pipelines de transformers: ilustrar el uso de `pipeline("text-classification")` con un modelo pequeño que cabe en CPU y en GPU de consumo.
- Evaluación comparativa de modelos pequeños: servir de referencia para comparar el rendimiento de BERT Mini frente a modelos mayores en tareas de clasificación de seguridad.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy (validación) | 99,50% | 1.200 filas balanceadas y deduplicadas |
| Accuracy (test local) | 99,55% | 2.000 filas balanceadas y deduplicadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de la model card y corresponden a particiones internas del autor, no a evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 (11,2 M de parámetros); en la práctica cabe en cualquier GPU de consumo y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPU integradas y en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers con `pipeline`, Text Embeddings Inference (según etiquetas del repo), servidores compatibles con endpoints, y exportación a ONNX o GGUF no documentada.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos en CPU y throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chen1236/isom5160-hw3-web-attack | 11,2 M | 128 tokens | Clasificación binaria benigno/payload | Apache 2.0 | Hugging Face (0 descargas) |
| google/bert_uncased_L-4_H-256_A-4 | 11,2 M | 512 tokens (BERT estándar) | Modelo base sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base para clasificación y otras tareas | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento con otros clasificadores de ataques web en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que la tasa de falsos positivos sobre tráfico de producción y la detección de nuevas familias de ataques no se han medido.
- El modelo es un prototipo docente, no un control de seguridad validado; el tráfico real requiere un control de seguridad de producción adicional.
- Las métricas del 99,50% y 99,55% proceden de particiones internas del autor y no de una evaluación independiente; pueden no generalizar.
- Contexto limitado a 128 tokens, lo que puede truncar peticiones o logs largos.
- Sesgos conocidos: no documentados; al entrenarse sobre un conjunto específico, puede sobrerrepresentar patrones de ese dataset.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea en entradas fuera de distribución.
- Idiomas soportados no documentados; el modelo base es uncased y probablemente esté orientado a texto en inglés.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor.
- Sin descargas ni validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Chen1236/isom5160-hw3-web-attack
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Conjunto de datos: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
