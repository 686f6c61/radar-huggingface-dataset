# EapenV/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, la variante destilada del transformer BERT de 6 capas desarrollada por Hugging Face. Lo publica el usuario EapenV en Hugging Face y su propósito declarado es el análisis de sentimiento, aunque la model card no especifica el conjunto de datos de entrenamiento ni las etiquetas utilizadas. Con 66.955.010 parámetros, es un modelo encoder-only de tamaño reducido pensado para inferencia de baja latencia en tareas de clasificación.

El modelo se ha entrenado durante 2 épocas con un learning rate de 2e-05, batch size de 16 y el optimizador AdamW fused, según los hiperparámetros registrados automáticamente por el Trainer de Transformers. El autor declara una accuracy de 0,8867 y un F1 de 0,8903 sobre un conjunto de evaluación no identificado, junto con una pérdida de 0,3284. Estos resultados no están respaldados por una model-index con entradas de benchmark, por lo que deben interpretarse con cautela.

Su relevancia práctica es limitada: se trata de un artefacto de fine-tuning sin documentación sobre los datos, sin evaluación reproducible y con cero descargas en el momento de la consulta. Resulta útil únicamente como punto de partida para experimentos propios de clasificación de sentimiento o como ejemplo de pipeline de ajuste fino con la librería Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; no confirmado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder-only de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento a partir de BERT-base. Sobre esta base se ha aplicado un fine-tuning supervisado para clasificación de texto, con una cabeza de clasificación cuyo número de etiquetas no se detalla en la model card. Los hiperparámetros registrados son: learning rate 2e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas.

No se especifica el dataset de entrenamiento, su composición, el número de tokens procesados ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO (poco habituales en modelos encoder de clasificación). Tampoco se documenta ninguna innovación técnica más allá del propio proceso de destilación heredado del modelo base. Las versiones de framework empleadas fueron Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado a análisis de sentimiento.
- Generación de texto: no soportada; es un modelo encoder-only sin cabeza generativa.
- Razonamiento, código y matemáticas: no soportados de forma nativa.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Embeddings de texto: compatible con text-embeddings-inference según los tags del repositorio, aunque su uso principal es la clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo puede clasificar textos cortos en categorías de sentimiento positivo o negativo, aprovechando su bajo coste computacional para procesar lotes grandes de reseñas en pipelines batch.
- Moderación de comentarios en foros: integrado como clasificador previo, permite filtrar mensajes con tono negativo antes de una revisión humana, con latencia de milisegundos en CPU.
- Monitorización de opinión en redes sociales: al ser un modelo de 66 millones de parámetros, se puede desplegar en contenedores ligeros y escalar horizontalmente para analizar volúmenes altos de publicaciones en tiempo casi real.
- Enrutamiento de tickets de soporte: clasificar el tono de las solicitudes entrantes para priorizar clientes insatisfechos, usando la salida del clasificador como señal adicional en un sistema de triaje.
- Etiquetado de datos para entrenamiento: utilizar el modelo como anotador automático preliminar de sentimiento en corpus no etiquetados, con revisión humana posterior para corregir errores.
- Prototipado rápido en investigación: servir como línea base reproducible de fine-tuning de DistilBERT para comparar contra arquitecturas mayores o enfoques de prompt engineering en tareas de clasificación.

## Benchmarks y rendimiento

La model-index del autor no contiene entradas de benchmark. Los únicos datos disponibles son las métricas declaradas en la model card sobre un conjunto de evaluación no identificado:

| Metrica | Valor |
|---|---|
| Loss | 0,3284 |
| Accuracy | 0,8867 |
| F1 | 0,8903 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible, por lo que no es posible comparar de forma rigurosa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 270 MB para los pesos (66,9 M de parámetros × 4 bytes); en fp16, unos 135 MB. El repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 2 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (según los tags del repositorio), ONNX Runtime y servidores de inferencia compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de pocos milisegundos por muestra en GPU y throughput alto en batch, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EapenV/Sentiment_analysis_finetuning | 66,9 M | no disponible | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | apache-2.0 | Hugging Face (oficial) |
| roberta-base (fine-tune para sentimiento) | ~125 M | 512 tokens | mit | Hugging Face |
| bert-base-uncased (fine-tune para sentimiento) | ~110 M | 512 tokens | apache-2.0 | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible, ya que el modelo no publica resultados en benchmarks estándar como SST-2 o GLUE. Frente a distilbert-base-uncased-finetuned-sst-2-english, la alternativa oficial de Hugging Face ofrece documentación completa y evaluación sobre un dataset público, mientras que este modelo carece de ambas.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica explícitamente "unknown dataset", lo que impide conocer la distribución, el dominio y las etiquetas reales del clasificador.
- Métricas no reproducibles: la accuracy y el F1 declarados corresponden a un conjunto de evaluación no identificado, sin model-index que los respalde.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no es posible evaluar sesgos de género, raza o dominio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de idioma: el modelo base es uncased en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero la ausencia de documentación sobre los datos de entrenamiento puede plantear dudas sobre la procedencia del corpus utilizado.
- Cero descargas y likes: no hay evidencia de uso comunitario ni validación externa del modelo.
- Para producción: no se recomienda su uso sin una evaluación propia sobre el dominio objetivo y sin comparación con alternativas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EapenV/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
