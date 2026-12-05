# joma27/distilbert-imdb

## Resumen

distilbert-imdb es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, la variante destilada de BERT desarrollada originalmente por Hugging Face. Lo publica el usuario joma27 en Hugging Face y está pensado, por el nombre y por la convención habitual de estos experimentos, para clasificación binaria de reseñas de cine (análisis de sentimiento sobre el corpus IMDb), aunque la model card no lo confirma de forma explícita.

El modelo conserva la arquitectura transformer encoder de DistilBERT con 66.955.010 parámetros totales, lo que lo sitúa en la gama ligera: es adecuado para inferencia en CPU y en GPU de consumo con latencias de milisegundos. No incorpora capacidades generativas ni de razonamiento; su única tarea es asignar una etiqueta a una secuencia de texto de entrada.

Su relevancia es la de un artefacto de referencia para tareas de clasificación con recursos limitados: licencia Apache 2.0, pesos en safetensors, compatibilidad con la librería transformers y con text-embeddings-inference. No obstante, la documentación publicada es mínima (generada automáticamente por el Trainer) y no declara métricas de evaluación ni la composición exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros que se obtuvo por destilación de BERT-base. La cabeza de clasificación se inicializa para text-classification, presumiblemente con dos etiquetas (positivo/negativo) dado el nombre del modelo, aunque la model card no lo especifica.

Los hiperparámetros declarados en la model card son: learning rate 2e-05, batch size de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW torch fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal, 2 épocas de entrenamiento. Las versiones de framework indicadas son Transformers 5.17.0, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.2. La model card indica que el dataset de entrenamiento es "unknown dataset" y no aporta información sobre composición, número de tokens ni si hubo etapas de ajuste adicionales. No se documenta ninguna innovación técnica más allá de la propia destilación del modelo base.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada; por el nombre del modelo, se orienta a análisis de sentimiento binario sobre reseñas.
- Extracción de representaciones: al ser un encoder, puede emplearse para generar embeddings de frases o documentos, aunque no está entrenado específicamente para similitud semántica.
- Inferencia en CPU: el tamaño reducido (66,9 M de parámetros) permite ejecución sin GPU.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face, según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no declaradas; el modelo base es uncased en inglés, por lo que el rendimiento fuera del inglés es incierto.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o cine: el modelo se carga con `AutoModelForSequenceClassification` y clasifica cada reseña en una etiqueta; su tamaño permite procesar lotes grandes en CPU con bajo coste.
- Moderación de comentarios: filtrado rápido de textos con polaridad negativa en foros o secciones de comentarios, usando el clasificador como primera pasada antes de una revisión humana.
- Enriquecimiento de pipelines de datos: etiquetado masivo de corpus de texto para construir datasets de entrenamiento o para análisis exploratorio de opiniones a escala.
- Clasificación de tickets de soporte: adaptando la cabeza de clasificación o usando el encoder como extractor de features, se puede integrar en un sistema de triaje de incidencias.
- Prototipado rápido en entornos sin GPU: al caber en memoria de cualquier máquina, sirve para validar una idea de clasificación antes de invertir en modelos mayores.
- Servicio de inferencia de baja latencia: desplegado con text-embeddings-inference o con un endpoint de Hugging Face, responde en milisegundos por petición en hardware modesto.
- Componente de un ensemble: sus predicciones pueden combinarse con las de modelos mayores para mejorar la robustez en tareas de clasificación binaria.

## Benchmarks y rendimiento

El model-index declarado por el autor está vacío (`results: []`) y la model card no incluye la sección de resultados de entrenamiento. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (66,9 M de parámetros × 4 bytes), más activaciones; en la práctica, menos de 1 GB.
- En fp16: aproximadamente 135 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y cuantización dinámica de PyTorch. No se documenta soporte de vLLM ni llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se esperan latencias del orden de milisegundos en GPU y decenas de milisegundos en CPU para secuencias de longitud media.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joma27/distilbert-imdb | 66,9 M | 512 (estándar DistilBERT) | Clasificación de texto | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Análisis de sentimiento | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Encoder general | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 514 | Encoder general | MIT | Hugging Face |

La comparación se limita a parámetros, contexto y licencia, ya que no hay métricas publicadas para este modelo. Frente a distilbert-base-uncased-finetuned-sst-2-english, la diferencia principal es la documentación: el modelo de Hugging Face declara su dataset y sus métricas, mientras que distilbert-imdb no. bert-base-uncased y roberta-base son alternativas de mayor tamaño con mejor rendimiento potencial en tareas de clasificación, a costa de más cómputo.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, las etiquetas ni las métricas; no se puede verificar su calidad sin evaluarlo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- El modelo base es uncased en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos: al derivar de distilbert-base-uncased, hereda los sesgos presentes en los corpus web usados para preentrenar el modelo base (género, raza, etc.), no evaluados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias del modelo base y del dataset de entrenamiento (no declarado).
- Contexto limitado a 512 tokens; textos más largos deben truncarse o dividirse, lo que puede degradar la clasificación.
- Solo 80 descargas y 0 likes en el momento de la consulta: modelo de bajo uso, sin validación comunitaria.
- No apto para tareas generativas, de razonamiento o de agentes; su uso debe restringirse a clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joma27/distilbert-imdb
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
