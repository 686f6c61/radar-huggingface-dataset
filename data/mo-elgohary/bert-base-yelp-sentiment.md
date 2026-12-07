# Mo-Elgohary/bert-base-yelp-sentiment

## Resumen

bert-base-yelp-sentiment es un modelo de clasificación de texto obtenido mediante fine-tuning de google-bert/bert-base-uncased sobre un conjunto de datos no especificado, presumiblemente reseñas de Yelp. Lo desarrolla el usuario Mo-Elgohary y se distribuye con licencia Apache 2.0 en Hugging Face. El modelo resuelve la tarea de análisis de sentimiento en texto, devolviendo una etiqueta de clasificación por cada entrada.

Arquitectura BERT base (transformer encoder bidireccional) con 109.486.085 parámetros totales, pesos en safetensors y un tamaño de repositorio de 2,2 GB. La model card indica que se entrenó durante 4 épocas con un learning rate de 2e-05, batch size de 8 y optimizador AdamW fused, alcanzando una accuracy de 0,6543 y un macro F1 de 0,6067 en el conjunto de evaluación.

Es relevante como ejemplo de fine-tuning ligero de BERT para clasificación binaria o multiclase de sentimiento, aunque sus métricas son modestas y la documentación sobre datos de entrenamiento, etiquetas e idiomas es prácticamente inexistente. No se han publicado resultados de benchmarks formales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 109.486.085 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base admite hasta 512 tokens de entrada, aunque no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google-bert/bert-base-uncased, un transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 109,5 millones de parámetros. Se añade una cabeza de clasificación de secuencia sobre el token [CLS] para la tarea de text-classification. No se especifica el número de etiquetas ni su naturaleza exacta, aunque el nombre del modelo sugiere análisis de sentimiento sobre reseñas de Yelp.

El entrenamiento se realizó durante 4 épocas con learning rate 2e-05, batch size de entrenamiento 8, batch size de evaluación 16, semilla 42, optimizador AdamW torch fused con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. No se documenta el volumen de tokens, la composición del dataset, ni si hubo RLHF o DPO (no aplicable en un modelo de clasificación). No se describe ninguna innovación técnica adicional. La model card está generada automáticamente por el Trainer y contiene secciones marcadas como "More information needed".

## Capacidades

- Clasificación de texto: asigna una etiqueta de sentimiento (presumiblemente positiva/negativa o multinivel) a una secuencia de entrada.
- Análisis de sentimiento sobre reseñas: el nombre del modelo indica entrenamiento con datos tipo Yelp.
- Inferencia por lotes: compatible con el pipeline de text-classification de transformers.
- Compatible con text-embeddings-inference y endpoints_compatible según los tags del repositorio.
- No soporta tool calling ni function calling (modelo encoder de clasificación, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base es uncased en inglés, pero no se confirma el idioma de entrenamiento.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o servicios: el modelo puede clasificar reseñas de Yelp o similares en categorías de sentimiento, adecuado para monitorización de opiniones a pequeña escala dado su tamaño compacto.
- Filtrado de feedback de clientes: integrado en un pipeline de procesamiento por lotes para etiquetar automáticamente encuestas o comentarios y priorizar los negativos.
- Moderación de contenido basada en tono: clasificación rápida de comentarios en foros o plataformas para detectar tono negativo, con la cautela de su accuracy moderada (0,6543).
- Enriquecimiento de datasets: etiquetado automático de grandes volúmenes de texto para preentrenar o evaluar otros sistemas, aprovechando su bajo coste computacional.
- Prototipado rápido en investigación: como baseline de clasificación de sentimiento antes de optar por modelos mayores o específicos de dominio.
- Despliegue en CPU o GPUs consumer: al tener 109,5 M de parámetros, cabe en entornos con recursos limitados para tareas de clasificación en tiempo casi real.
- Análisis de opiniones en redes sociales: clasificación de tuits o posts para estudios de opinión, siempre que el dominio se parezca al de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin resultados formales; datos de la tabla de entrenamiento de la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,9177 |
| Accuracy | 0,6543 |
| Macro F1 | 0,6067 |
| Weighted F1 | 0,6559 |

Evolución por épocas:

| Epoca | Validation loss | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|---|
| 1 | 0,8127 | 0,6500 | 0,5918 | 0,6469 |
| 2 | 0,8301 | 0,6414 | 0,5480 | 0,6232 |
| 3 | 0,9174 | 0,6543 | 0,6074 | 0,6560 |
| 4 | 1,0295 | 0,6457 | 0,5900 | 0,6379 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (109,5 M de parámetros × 4 bytes) más overhead de activaciones; en fp16 unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sobradamente en RTX 3060, RTX 4090, A100 o H100, aunque no necesita hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, endpoints compatibles; no se documenta soporte específico para vLLM, llama.cpp u Ollama (no aplicables a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-base-yelp-sentiment | 109,5 M | no disponible (BERT base: 512) | 0,6543 | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 | no aplica (modelo base) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | no aplica (modelo base) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables de estos modelos en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Accuracy de 0,6543 y macro F1 de 0,6067: rendimiento modesto para una tarea de clasificación de sentimiento, lo que limita su uso en producción sin validación adicional.
- Dataset de entrenamiento no documentado: se desconoce el volumen, la composición, el número de etiquetas y el dominio exacto, lo que impide evaluar su generalización.
- Idiomas no especificados: el modelo base es uncased en inglés, pero no se confirma el idioma de los datos de fine-tuning.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas o sesgadas por el dominio de entrenamiento.
- Sesgos conocidos: no documentados; al derivar de bert-base-uncased, puede heredar sesgos del corpus original (inglés, predominantemente web).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el dataset, lo que puede plantear dudas legales sobre los datos de entrenamiento.
- Model card incompleta: secciones de descripción, usos previstos y datos de entrenamiento marcadas como "More information needed".
- Sin resultados de benchmarks formales publicados.
- El modelo se creó con versiones de framework poco habituales (Transformers 5.24.0, PyTorch 2.14.1+cpu), lo que puede generar problemas de compatibilidad con entornos estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Mo-Elgohary/bert-base-yelp-sentiment
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
