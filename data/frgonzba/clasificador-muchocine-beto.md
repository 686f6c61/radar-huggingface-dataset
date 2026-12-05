# frgonzba/clasificador-muchocine-beto

## Resumen

El clasificador muchocine BETO es un modelo de clasificación de texto en castellano desarrollado por el usuario frgonzba como parte de una práctica de posgrado. Se trata de un fine-tuning de BETO (dccuchile/bert-base-spanish-wwm-uncased), el BERT base entrenado específicamente para español con enmascaramiento de palabras completas, sobre el dataset rubrix/frases_muchocine. El modelo predice una puntuación de una a cinco estrellas a partir del resumen textual de una crítica cinematográfica.

La tarea es una clasificación multiclase de sentimiento con cinco etiquetas ordinales (LABEL_0 a LABEL_4), que se corresponden con las calificaciones de una a cinco estrellas. El modelo tiene 109.854.725 parámetros y un tamaño de repositorio de 0,4 GB, lo que lo hace ligero y desplegable en hardware modesto.

Su relevancia es fundamentalmente educativa y experimental: sirve como referencia de fine-tuning de BETO para análisis de sentimiento en español y como ejemplo de clasificación ordinal de reseñas. No obstante, la accuracy declarada del 99,94% debe interpretarse con cautela, ya que el propio autor advierte de un posible solapamiento entre los conjuntos de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, BETO con whole-word masking) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantización dinámica de PyTorch y ONNX, no documentado por el autor) |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base adaptado al español (BETO), con 12 capas, atención multi-cabeza y enmascaramiento de palabras completas durante el preentrenamiento. Sobre esta base se añadió una cabeza de clasificación de secuencias con cinco etiquetas de salida. El fine-tuning se realizó con la librería Hugging Face Transformers en Google Colab sobre una GPU NVIDIA T4 durante tres épocas, con un total de 1.962 pasos y una duración aproximada de 33 minutos y 8 segundos.

Los hiperparámetros principales fueron: learning rate de 5e-05, batch size de 64 (entrenamiento y evaluación), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, semilla 42 en la configuración del Trainer. El dataset rubrix/frases_muchocine contiene 69.732 ejemplos; se usó la columna review_summary como entrada y star_rating como etiqueta. La división inicial fue de 52.299 ejemplos para entrenamiento y 17.433 para test, y el conjunto de entrenamiento se subdividió después en 41.839 para entrenamiento final y 10.460 para evaluación. El conjunto de test inicial no se empleó para una evaluación independiente adicional. La tokenización aplicó truncamiento y padding dinámico con el tokenizador de BETO. No se documenta RLHF ni DPO, al tratarse de un fine-tuning supervisado convencional.

## Capacidades

- Clasificación multiclase de sentimiento en español con cinco niveles ordinales (de una a cinco estrellas).
- Análisis de sentimiento sobre textos cortos, especialmente resúmenes de críticas cinematográficas.
- Predicción de calificación numérica a partir de texto libre en castellano.
- Inferencia rápida y de bajo coste computacional gracias a su tamaño de 110 millones de parámetros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al español; no se ha evaluado en otras lenguas.

## Casos de uso

- Análisis de sentimiento en reseñas de cine: el modelo clasifica resúmenes de críticas en una escala de una a cinco estrellas, adecuado para agregar opiniones de usuarios en plataformas cinematográficas en español.
- Moderación y triaje de opiniones: permite priorizar reseñas muy negativas (una estrella) para atención al cliente o revisión manual en servicios de streaming y tiendas digitales.
- Enriquecimiento de datasets de opinión: se puede usar para etiquetar automáticamente grandes volúmenes de reseñas sin puntuación explícita, generando metadatos de sentimiento para análisis posteriores.
- Monitorización de reputación de títulos: al procesar críticas publicadas en medios o redes, el modelo permite seguir la evolución del sentimiento sobre un estreno a lo largo del tiempo.
- Filtrado previo en pipelines de recomendación: la puntuación predicha puede alimentar sistemas de recomendación de películas como señal adicional de calidad percibida.
- Investigación académica en PLN en español: sirve como baseline reproducible para experimentos de clasificación ordinal de sentimiento y para comparar arquitecturas de encoder en castellano.
- Prototipado rápido en entornos con recursos limitados: al ocupar 0,4 GB y caber en GPU de consumo, es viable para demos y pruebas de concepto en local.

## Benchmarks y rendimiento

El model-index oficial no incluye resultados. Los datos de evaluación provienen de la model card del autor:

| Metrica | Valor |
|---|---|
| Loss de evaluacion | 0,004281 |
| Accuracy de evaluacion | 0,999426 (99,94%) |

Evolución por época según la model card:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1 | 654 | 0,467304 | 0,037414 | 0,990631 |
| 2 | 1308 | 0,048275 | 0,007028 | 0,998470 |
| 3 | 1962 | 0,013077 | 0,004281 | 0,999426 |

El autor señala que la accuracy del 99,94% debe interpretarse con cautela por un posible solapamiento entre entrenamiento y evaluación, y que no se realizó una evaluación independiente sobre el conjunto de test reservado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para el modelo completo; menos de 0,5 GB con cuantización dinámica a int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA T4.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (el modelo está etiquetado como endpoints_compatible), ONNX Runtime, y servidores de inferencia ligeros. No se documenta soporte específico de vLLM, llama.cpp ni Ollama, aunque al ser un BERT podría convertirse a ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine-beto | 109,85 M | 512 tokens (estándar BERT) | Clasificación de sentimiento 1-5 estrellas en español | no disponible | Hugging Face |
| BETO base (dccuchile/bert-base-spanish-wwm-uncased) | 109,85 M | 512 tokens | Modelo base preentrenado, sin cabeza de clasificación | no disponible | Hugging Face |
| Modelo original con Electricidad (misma práctica) | no disponible | no disponible | Clasificación de sentimiento 1-5 estrellas en español | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; el autor indica que el modelo BETO obtuvo menor loss y mayor accuracy que el experimento original con Electricidad, pero advierte que las particiones aleatorias del dataset pueden diferir y limitar la comparación directa.

## Limitaciones y advertencias

- La accuracy del 99,94% es sospechosamente alta y el propio autor advierte de un posible solapamiento de resúmenes repetidos entre los conjuntos de entrenamiento y evaluación; no se ha verificado de forma independiente.
- No se utilizó el conjunto de test inicial (17.433 ejemplos) para una evaluación independiente, por lo que la generalización real no está medida.
- El modelo está entrenado únicamente sobre resúmenes de críticas cinematográficas; su rendimiento fuera de ese dominio es incierto.
- Las etiquetas son ordinales (1 a 5 estrellas), pero el modelo las trata como clases independientes; no explota la naturaleza ordinal de la escala.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o fuera de distribución.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset concreto de reseñas, puede heredar sesgos de ese corpus.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Uso previsto educativo y experimental; no recomendado para decisiones automatizadas en producción sin una evaluación adicional sobre datos independientes.
- La longitud de contexto de 512 tokens es la estándar de BERT, pero no se confirma explícitamente en la model card; textos más largos se truncan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frgonzba/clasificador-muchocine-beto
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Dataset rubrix/frases_muchocine: https://huggingface.co/datasets/rubrix/frases_muchocine
