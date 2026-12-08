# Murtazo07/news-classification-results

## Resumen

`Murtazo07/news-classification-results` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert-base-uncased` con la librería Transformers. Lo publica el usuario Murtazo07 en Hugging Face y está pensado, por su nombre y su pipeline, para clasificar noticias. Se trata de un artefacto de entrenamiento: la model card fue generada automáticamente por el Trainer y el autor no ha documentado el dataset, las etiquetas ni el uso previsto.

El modelo parte de DistilBERT, una destilación de BERT-base con 6 capas y 66,9 millones de parámetros, lo que lo sitúa en la gama ligera: es apto para inferencia en CPU y en GPUs de consumo con un consumo de memoria mínimo. El checkpoint ocupa 0,3 GB en formato safetensors.

Su relevancia es limitada fuera del contexto del autor: no tiene descargas ni likes, no declara idiomas y no aporta resultados en el model-index. Los únicos datos de rendimiento son las métricas de validación reportadas en la model card (accuracy 0,9453, F1 0,9452), que no pueden interpretarse sin conocer el conjunto de evaluación ni el número de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT destilado (DistilBERT, 6 capas) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés, pero el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un encoder Transformer de 6 capas, 12 cabezas de atención y dimensión oculta 768, destilado desde BERT-base. Sobre esa base se ha añadido una cabeza de clasificación de secuencias ajustada al número de clases del problema (no especificado). El tokenizador es el de `distilbert-base-uncased`, con vocabulario WordPiece de 30.522 tokens y normalización a minúsculas.

El entrenamiento se realizó con el Trainer de Transformers durante 3 épocas, con learning rate 2e-5, batch de entrenamiento 16, batch de evaluación 32, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8), scheduler lineal y precisión mixta nativa (AMP). El conjunto de datos no se documenta ("unknown dataset" en la model card). El modelo alcanza 20.250 pasos de entrenamiento, lo que sugiere un corpus de decenas de miles de ejemplos, pero el autor no aporta el tamaño ni la composición. No hay indicios de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada mediante la cabeza de clasificación.
- Probable orientación a clasificación de noticias (categoría temática), inferida del nombre del modelo; las etiquetas concretas no están documentadas.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no declaradas; el modelo base es monolingüe en inglés.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Clasificación de titulares y cuerpos de noticias por categoría temática: el modelo recibe un texto de hasta 512 tokens y devuelve una etiqueta; es adecuado por su bajo coste computacional, siempre que las etiquetas coincidan con las del entrenamiento original.
- Enrutamiento de contenidos en un CMS o agregador: usar la predicción para dirigir artículos a secciones (política, deportes, economía) antes de la revisión editorial.
- Filtrado y moderación de flujos de noticias: clasificar grandes volúmenes en lote con inferencia en CPU, dado el reducido tamaño del checkpoint.
- Etiquetado asistido para curación de datasets: preetiquetar noticias y revisar manualmente solo los casos de baja confianza.
- Prototipado rápido de pipelines de NLP: servir como baseline de clasificación antes de invertir en modelos mayores o en un LLM.
- Extracción de señales para sistemas de recomendación de noticias: usar la categoría predicha como feature en un motor de ranking.
- Análisis de tendencias por sección: agregar las predicciones sobre un corpus histórico para medir la distribución temática en el tiempo.

## Benchmarks y rendimiento

El model-index del autor está vacío (`results: []`). Las únicas métricas disponibles son las del conjunto de evaluación interno reportadas en la model card:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2036 |
| Accuracy | 0,9453 |
| Precision | 0,9456 |
| Recall | 0,9453 |
| F1 | 0,9452 |

Evolución por época según la model card:

| Epoca | Paso | Validation loss | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 1 | 6750 | 0,1825 | 0,9417 | 0,9425 | 0,9417 | 0,9418 |
| 2 | 13500 | 0,2087 | 0,9447 | 0,9456 | 0,9447 | 0,9447 |
| 3 | 20250 | 0,2289 | 0,9446 | 0,9449 | 0,9446 | 0,9446 |

No hay comparación con otros modelos ni resultados en benchmarks públicos (MMLU, GLUE, etc.). La validation loss empeora a partir de la primera época mientras la accuracy se estabiliza, lo que sugiere un ligero sobreajuste en las épocas 2 y 3.

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros, ~268 MB de pesos); en fp16, ~134 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: Transformers (pipeline `text-classification`), Text Embeddings Inference (el repo está marcado como `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime y conversión a otros formatos.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, es esperable un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Murtazo07/news-classification-results | 66,9 M | 512 (estándar DistilBERT) | apache-2.0 | Fine-tuning sin dataset documentado; métricas solo internas |
| distilbert-base-uncased | 66,9 M | 512 | apache-2.0 | Modelo base sin cabeza de clasificación; requiere fine-tuning |
| bert-base-uncased | 110 M | 512 | apache-2.0 | Mayor tamaño y coste; habitualmente mejor rendimiento tras fine-tuning |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | apache-2.0 | Fine-tuning conocido y documentado para análisis de sentimiento |

No se dispone de comparaciones de rendimiento con estos modelos porque el autor no publica resultados en benchmarks comunes ni describe el conjunto de evaluación.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el número de clases, el dominio exacto y la distribución de etiquetas, lo que impide validar su generalización.
- Idiomas no declarados: el modelo base es inglés uncased; el comportamiento en castellano no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos fuera de distribución.
- Sesgos: no documentados; al heredar de DistilBERT, puede reproducir sesgos presentes en los datos originales de BERT.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación de la comunidad: no hay evidencia externa de su calidad.
- Métricas internas sin contexto: accuracy y F1 de 0,945 no son interpretables sin conocer el número de clases y el conjunto de evaluación.
- Sobreajuste probable: la validation loss aumenta en las épocas 2 y 3.
- No apto para tareas generativas, de razonamiento ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Murtazo07/news-classification-results
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
