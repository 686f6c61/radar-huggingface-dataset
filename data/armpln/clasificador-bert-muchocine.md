# armpln/clasificador-bert-muchocine

## Resumen

`armpln/clasificador-bert-muchocine` es un modelo de clasificación de texto en español obtenido mediante fine-tuning de `nlptown/bert-base-multilingual-uncased-sentiment` sobre el conjunto de datos `rubrix/frases_muchocine`. Su tarea es predecir una puntuación de 1 a 5 estrellas a partir del resumen de una crítica cinematográfica escrita en español. Lo publica el usuario de Hugging Face `armpln` como ejercicio académico de ajuste fino con la API `Trainer` de Hugging Face.

El modelo se plantea como comparación práctica frente a `armpln/clasificador-muchocine`, que parte de `mrm8488/electricidad-base-discriminator` y se entrenó con el mismo dataset y la misma configuración. La relevancia es limitada: se trata de un experimento educativo con 38 descargas y sin uso en producción declarado, pero ilustra el flujo completo de fine-tuning de un encoder BERT multilingüe para una tarea de clasificación de sentimiento en cinco clases.

Arquitectónicamente es un transformer encoder BERT base (uncased, multilingüe) con 167.360.261 parámetros y una cabeza de clasificación de cinco etiquetas (`LABEL_0` a `LABEL_4`). El repositorio ocupa 0,7 GB y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base multilingüe (encoder transformer, uncased) con cabeza de clasificación de 5 clases |
| Parametros totales | 167.360.261 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base BERT, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (entrenamiento); el modelo base es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nlptown/bert-base-multilingual-uncased-sentiment`, un BERT base multilingüe sin distinción de mayúsculas ya ajustado para clasificar reseñas de productos en seis idiomas con una escala de 1 a 5 estrellas. Sobre esa base se añade una cabeza de clasificación de cinco clases y se reentrena con el dataset `rubrix/frases_muchocine`, compuesto por 69.732 frases extraídas de resúmenes de críticas de cine en español publicadas en MuchoCine. La entrada es la columna `review_summary` tokenizada con truncamiento y la etiqueta es `star_rating` renombrada a `label`.

El procedimiento de partición descrito en la model card es el siguiente: primero se divide el dataset completo con `train_test_split()` en proporción 75/25 (52.299 y 17.433 ejemplos), descartando la porción de 17.433; después se vuelve a dividir los 52.299 ejemplos en 80% de entrenamiento (41.839) y 20% de validación (10.460). El entrenamiento usa `learning_rate` 5e-05, `train_batch_size` y `eval_batch_size` de 64, semilla 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas. La evolución registrada es: época 1 con pérdida de validación 0,0783 y accuracy 0,9775; época 2 con 0,0246 y 0,9959; época 3 con 0,0166 y 0,9979. No se menciona RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación de texto en español en cinco clases (1 a 5 estrellas) a partir de resúmenes de críticas cinematográficas.
- Análisis de sentimiento con salida etiquetada como `LABEL_0` a `LABEL_4`, donde `LABEL_0` corresponde a 1 estrella y `LABEL_4` a 5 estrellas.
- Inferencia mediante `pipeline("text-classification")` de Transformers y compatible con Text Embeddings Inference y endpoints.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- Capacidad multilingüe heredada del modelo base, aunque el ajuste fino se realizó únicamente en español.

## Casos de uso

- Clasificación de resúmenes de críticas de cine en español: el modelo recibe el texto de `review_summary` y devuelve una etiqueta de 1 a 5 estrellas, lo que permite etiquetar automáticamente reseñas en un corpus cinematográfico.
- Ejercicio docente de fine-tuning: sirve como referencia reproducible para comparar el ajuste de un BERT multilingüe frente a un modelo en español como `mrm8488/electricidad-base-discriminator` sobre el mismo dataset y configuración.
- Análisis exploratorio de sentimiento en datasets de opinión: al estar entrenado sobre `rubrix/frases_muchocine`, puede emplearse para estudiar la distribución de valoraciones en corpus de reseñas de películas.
- Comparación de arquitecturas base en tareas de clasificación: permite medir el efecto de partir de un modelo multilingüe ya ajustado a sentimiento frente a un encoder monolingüe en español.
- Prototipado rápido con la API `pipeline`: la integración directa con Transformers facilita pruebas en cuadernos y scripts de evaluación sin infraestructura adicional.
- Servicio de inferencia ligero: al ser un BERT base de 167 millones de parámetros en safetensors, puede desplegarse en endpoints compatibles o con Text Embeddings Inference para experimentos de bajo volumen.

## Benchmarks y rendimiento

La model card declara métricas de validación durante el entrenamiento, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El `model-index` oficial no contiene resultados.

| Metrica | Valor |
|---|---|
| Validation loss (epoca 3) | 0,0166 |
| Accuracy (epoca 3) | 0,9979 |
| Validation loss (epoca 2) | 0,0246 |
| Accuracy (epoca 2) | 0,9959 |
| Validation loss (epoca 1) | 0,0783 |
| Accuracy (epoca 1) | 0,9775 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,7 GB de pesos más overhead de activaciones; en fp16 o bf16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precisión reducida; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060 o superiores.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles; no se indica soporte explícito de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `armpln/clasificador-bert-muchocine` | 167.360.261 | no disponible | Accuracy 0,9979 en validación (dataset propio) | MIT | Hugging Face, 38 descargas |
| `armpln/clasificador-muchocine` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| `nlptown/bert-base-multilingual-uncased-sentiment` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base) |
| `mrm8488/electricidad-base-discriminator` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base de la comparación) |

La comparación directa propuesta por el autor es con `armpln/clasificador-muchocine`, entrenado sobre el mismo dataset y con la misma configuración pero partiendo de `mrm8488/electricidad-base-discriminator`. No se han publicado métricas de ese modelo en la información disponible.

## Limitaciones y advertencias

- El modelo se entrenó sobre resúmenes de críticas de cine; su rendimiento puede degradarse en otros tipos de texto como frases sueltas, tuits o reseñas de productos.
- Las etiquetas de salida son `LABEL_0` a `LABEL_4` en lugar de nombres legibles, lo que requiere un mapeo manual a estrellas.
- Las predicciones se emiten con confianza superior al 99%, lo que sugiere sobreconfianza del modelo y hace recomendable calibrar o revisar los umbrales antes de usar las probabilidades como medida fiable.
- Aunque el modelo base es multilingüe, este ajuste fino se realizó solo en español; el comportamiento en otros idiomas no está validado.
- La model card indica explícitamente que no está pensado para uso en producción ni para tomar decisiones sobre usuarios o contenidos reales.
- La accuracy de 0,9979 corresponde a una partición de validación derivada del mismo dataset y no a una evaluación independiente, por lo que no debe interpretarse como rendimiento generalizable.
- El truncamiento de la entrada puede descartar parte del texto si los resúmenes superan la longitud máxima del tokenizador.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su empleo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/clasificador-bert-muchocine
- Modelo base: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Dataset: https://huggingface.co/datasets/rubrix/frases_muchocine
- Modelo de comparación: https://huggingface.co/armpln/clasificador-muchocine
- Modelo base de la comparación: https://huggingface.co/mrm8488/electricidad-base-discriminator
