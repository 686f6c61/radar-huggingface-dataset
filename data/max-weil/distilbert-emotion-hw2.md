# max-weIl/distilbert-emotion-hw2

## Resumen

`max-weIl/distilbert-emotion-hw2` es un modelo de clasificación de texto en inglés obtenido por ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased` sobre el conjunto de datos `dair-ai/emotion`. Su tarea es asignar a un texto corto en inglés una de seis etiquetas de emoción: sadness, joy, love, anger, fear y surprise. Lo publica el usuario de Hugging Face `max-weIl` y, por los metadatos disponibles, se trata de un experimento académico o de curso (el sufijo "hw2" sugiere una entrega de trabajo práctico), no de un modelo de producción.

El modelo emplea la arquitectura DistilBERT, un transformer encoder destilado de BERT con 6 capas y 66.958.086 parámetros totales, al que se añade una cabeza de clasificación de seis clases. El repositorio ocupa 0,3 GB y los pesos están en formato `safetensors`. La relevancia de este modelo es limitada: sirve como ejemplo reproducible de fine-tuning de un encoder pequeño para análisis de sentimiento/emoción en textos cortos, con un coste de inferencia muy bajo.

Según la model card, el modelo alcanza un 92,65% de exactitud en el conjunto de test de 2.000 muestras del dataset Emotion, frente al 62,75% de una línea base con encoder congelado y regresión logística. No hay datos de descargas ni de "likes" en el momento de la consulta (0 y 0), y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder de 6 capas) con cabeza de clasificación de 6 clases |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de distilbert-base-uncased, 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas, no documentado por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | dair-ai/emotion |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder de 6 capas con tokenizador de vocabulario en minúsculas. Sobre la representación del primer token (token de clasificación) se aplica una capa lineal que produce seis logits, uno por emoción. El entrenamiento usa pérdida de entropía cruzada y actualiza conjuntamente el encoder y la cabeza de clasificación (fine-tuning completo, no solo la cabeza).

El conjunto `dair-ai/emotion` contiene 16.000 muestras de entrenamiento, 2.000 de validación y 2.000 de test. La selección del checkpoint final se hizo por F1 ponderado en validación. La configuración reportada es: tasa de aprendizaje 2×10⁻⁵, tamaño de lote 8 y 3 épocas. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de destilación adicionales durante el ajuste.

## Capacidades

- Clasificación de texto corto en inglés en seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de etiqueta única (top-1) con puntuación de confianza (`score`) por muestra.
- Procesamiento por lotes mediante la API `pipeline("text-classification")` de Transformers.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles según los tags del Hub.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno.
- Capacidad multilingüe: no; solo inglés.
- No dispone de modo "thinking", visión, audio ni otras modalidades.

## Casos de uso

- Análisis de sentimiento en reseñas cortas: clasificar comentarios de producto o app en las seis emociones para agregar métricas de satisfacción por lotes; el modelo es adecuado por su bajo coste y su exactitud del 92,65% en textos cortos de dominio similar.
- Monitorización de redes sociales: etiquetar tuits o mensajes breves en tiempo real para detectar picos de anger o fear; la ventana de contexto corta encaja con publicaciones de una o dos frases.
- Enrutado de tickets de soporte: usar la emoción detectada como señal auxiliar para priorizar quejas (anger) frente a consultas neutras, combinándolo con reglas de negocio.
- Moderación de contenido: marcar mensajes con carga emocional negativa (anger, fear, sadness) para revisión humana, siempre con supervisión dado el riesgo de falsos positivos.
- Investigación en psicología o ciencias sociales: etiquetar corpus de texto breve en inglés para estudios de afecto, aprovechando que el modelo es pequeño y reproducible.
- Componente de pipeline de embeddings/clasificación: integrarlo en un servicio de inferencia ligero (por ejemplo, con Text Embeddings Inference o un contenedor de Transformers) para preprocesar grandes volúmenes de texto antes de un análisis posterior.
- Filtrado de datos de entrenamiento: detectar y balancear emociones en datasets antes de entrenar otros modelos, usando la etiqueta predicha como heurística.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Conjunto | Exactitud | F1 ponderado | F1 macro |
|---|---:|---:|---:|
| Validación (2.000 muestras) | 94,05% | 94,04% | 91,67% |
| Test (2.000 muestras) | 92,65% | 92,58% | 88,02% |

Comparación interna reportada: el fine-tuning completo supera en 29,90 puntos porcentuales de exactitud a una línea base con encoder congelado y regresión logística (62,75% en test).

Dato adicional de la model card: en la clase `surprise`, de 66 muestras anotadas en test solo 43 se identificaron correctamente, lo que supone una recall del 65,15%.

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈268 MB de pesos) y en torno a 150-200 MB en fp16; con cuantización int8 bajaría a unos 70-100 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU con latencias de milisegundos por muestra.
- Opciones de despliegue: Transformers (`pipeline`), Text Embeddings Inference (tag del Hub), contenedores de inferencia estándar; no se documenta soporte específico para vLLM, llama.cpp u Ollama (no son formatos GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (66,9 M de parámetros) se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `max-weIl/distilbert-emotion-hw2` | 66,9 M | no disponible (heredada de DistilBERT, 512) | Clasificación de 6 emociones en inglés | no disponible | Hugging Face (0 descargas, 0 likes) |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | Análisis de sentimiento binario (positivo/negativo) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| `bhadresh-savani/distilbert-base-uncased-emotion` | 66,9 M | 512 | Clasificación de 6 emociones en inglés | no disponible | Hugging Face, con uso extendido |
| `j-hartmann/emotion-english-distilroberta-base` | 82,1 M (RoBERTa-base) | 512 | Clasificación de 7 emociones en inglés | no disponible | Hugging Face, con uso extendido |

La comparativa se basa en modelos de la misma categoría (encoders pequeños ajustados para clasificación de emociones); los datos de licencia y disponibilidad de los alternativos provienen de conocimiento general y no de la información proporcionada en esta consulta, por lo que deben verificarse antes de usarlos en producción.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre `dair-ai/emotion`, hereda los sesgos de ese dataset (textos cortos en inglés, probablemente de dominio social).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas; la recall de `surprise` es solo del 65,15%, por lo que esa clase se infiere con fiabilidad baja.
- Limitaciones de contexto e idioma: solo inglés y textos cortos; el rendimiento en chino, textos largos u otros dominios no está validado según el propio autor.
- Salida de etiqueta única: no representa emociones mixtas, lo que limita su uso en textos con afecto ambiguo.
- Restricciones de licencia: la licencia no está especificada en el Hub, lo que impide confirmar si el uso comercial es legalmente seguro; conviene contactar con el autor o asumir la licencia del modelo base (Apache 2.0 para DistilBERT) con cautela.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, y el nombre sugiere un trabajo académico; no hay garantías de mantenimiento, soporte ni evaluación externa. El F1 macro (88,02%) es notablemente inferior al ponderado (92,58%), lo que indica desequilibrio entre clases.
- La longitud de contexto no está confirmada en la ficha del modelo; debe verificarse en `config.json` antes de usarlo con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/max-weIl/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
