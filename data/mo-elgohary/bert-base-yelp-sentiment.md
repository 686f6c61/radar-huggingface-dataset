# Mo-Elgohary/bert-base-yelp-sentiment

## Resumen

`bert-base-yelp-sentiment` es un modelo de clasificación de texto obtenido mediante fine-tuning de `google-bert/bert-base-uncased` sobre un conjunto de reseñas de Yelp. Lo publica el usuario Mo-Elgohary en Hugging Face bajo licencia Apache 2.0 y está pensado para la tarea de análisis de sentimiento en reseñas de restaurantes y negocios locales. El modelo se generó con la librería `transformers` y la utilidad `Trainer` (tag `generated_from_trainer`), por lo que su propósito es acotado y práctico: clasificar polaridad en textos cortos del dominio Yelp.

Arquitectónicamente es un BERT base estándar (encoder transformer bidireccional) con 109.486.085 parámetros, sin cambios estructurales respecto al modelo original de Google. El autor no documenta la composición exacta del dataset ni el número de etiquetas, aunque las métricas reportadas (accuracy 0.6543, macro F1 0.6067) sugieren un problema de clasificación multiclase con clases desbalanceadas.

Su relevancia es limitada pero concreta: sirve como referencia de fine-tuning ligero de BERT para sentimiento en dominios de reseñas, es desplegable en CPU y GPU de consumo, y su licencia permisiva permite uso comercial. No obstante, el rendimiento declarado es modesto y el modelo no incluye documentación sobre datos de entrenamiento ni evaluación fuera del conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer bidireccional) |
| Parametros totales | 109.486.085 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base, no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (modelo base `bert-base-uncased`, entrenado originalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `bert-base-uncased`, un encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 109,5 millones de parámetros. La cabeza de clasificación se añade sobre el token `[CLS]` para producir logits de sentimiento. No hay innovaciones arquitectónicas: se trata de un ajuste supervisado clásico con `Trainer`.

Los hiperparámetros documentados son: learning rate 2e-5, batch de entrenamiento 8, batch de evaluación 16, semilla 42, optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-8), scheduler lineal y 4 épocas. El conjunto de datos es "un dataset de reseñas de Yelp", sin más detalle sobre tamaño, número de clases, proporción train/valid ni proceso de anotación. No se menciona RLHF, DPO ni técnicas de aumento de datos. Las versiones de framework son Transformers 5.24.0, PyTorch 2.14.1+cpu, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de sentimiento en reseñas de texto (polaridad o categorías, número de clases no documentado).
- Generación de embeddings contextuales de frases vía el encoder BERT subyacente.
- Procesamiento de secuencias de hasta 512 tokens (límite estándar de BERT, no confirmado en la model card).
- Inferencia en CPU viable por el tamaño reducido del modelo.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.
- Capacidades multilingües no documentadas; el modelo base es de inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de restaurantes: el modelo clasifica la polaridad de reseñas cortas de Yelp, tarea para la que fue ajustado, con accuracy declarada de 0.6543 en validación.
- Monitorización de reputación online: integrado en un pipeline que recoge reseñas de plataformas y las etiqueta por sentimiento para alertar de picos negativos.
- Enrutamiento de tickets de soporte: clasificar quejas de clientes por tono para priorizar las negativas hacia agentes senior.
- Análisis de voz del cliente a escala: procesar lotes de reseñas en CPU (modelo de 109M de parámetros) sin necesidad de GPU.
- Filtrado de datos para entrenamiento: usar el clasificador para etiquetar o limpiar corpus de reseñas antes de entrenar modelos mayores.
- Prototipado rápido de clasificadores de texto: servir como línea base de fine-tuning BERT para dominios de reseñas antes de invertir en modelos mayores.
- Extracción de features para clustering: usar los embeddings del encoder para agrupar reseñas por temática y sentimiento combinados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index vacío, datos tomados de la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0.9177 |
| Accuracy | 0.6543 |
| Macro F1 | 0.6067 |
| Weighted F1 | 0.6559 |

Evolución por época según la model card:

| Epoca | Validation loss | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|---|
| 1 | 0.8127 | 0.6500 | 0.5918 | 0.6469 |
| 2 | 0.8301 | 0.6414 | 0.5480 | 0.6232 |
| 3 | 0.9174 | 0.6543 | 0.6074 | 0.6560 |
| 4 | 1.0295 | 0.6457 | 0.5900 | 0.6379 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (109,5M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB.
- En fp16: aproximadamente 0,22 GB de pesos; en int8: aproximadamente 0,11 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Inferencia en CPU viable y recomendable para lotes pequeños; el autor entrenó con PyTorch en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (según tags), ONNX Runtime, o exportación a GGUF vía herramientas externas para llama.cpp (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; para un BERT base en GPU moderna se espera del orden de milisegundos por muestra en batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-base-yelp-sentiment | 109,5M | 512 (estándar BERT) | Clasificación de sentimiento en Yelp | Apache 2.0 | Hugging Face |
| `nlptown/bert-base-multilingual-uncased-sentiment` | ~178M | 512 | Sentimiento multilingüe (1-5 estrellas) | MIT | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~67M | 512 | Sentimiento binario (SST-2) | Apache 2.0 | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125M | 512 | Sentimiento en redes sociales | MIT | Hugging Face |

Los modelos comparables no han sido evaluados en el mismo conjunto que `bert-base-yelp-sentiment`, por lo que no se puede establecer una comparación de rendimiento directa. La accuracy de 0.6543 del modelo objeto es inferior a la que suelen reportar los clasificadores de sentimiento binario en SST-2 (habitualmente por encima de 0.90), aunque la diferencia puede deberse a un problema multiclase y a un dataset distinto.

## Limitaciones y advertencias

- Accuracy declarada de 0.6543 y macro F1 de 0.6067: rendimiento modesto, especialmente en clases minoritarias (macro F1 inferior a weighted F1 indica desbalance).
- La loss de validación aumenta a partir de la época 1 (0.8127 → 1.0295 en la época 4), señal de sobreajuste; el checkpoint final no es el mejor en validación.
- Dataset de entrenamiento no documentado: se desconoce el número de clases, el tamaño, la procedencia exacta de las reseñas y el idioma.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de clasificaciones erróneas fuera del dominio Yelp.
- El modelo base es de inglés; no hay evidencia de soporte para castellano ni otros idiomas.
- Sesgos potenciales heredados de `bert-base-uncased` y del corpus de reseñas de Yelp (sesgo de plataforma, de tipo de negocio y geográfico), no evaluados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de procedencia de los datos, lo que puede complicar el cumplimiento normativo.
- No usar como sistema de decisión automatizada en ámbitos sensibles sin validación adicional.
- Repositorio con 47 descargas y 0 likes: poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mo-Elgohary/bert-base-yelp-sentiment
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
