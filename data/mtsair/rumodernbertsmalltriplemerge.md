# MTSAIR/RuModernBertSmallTripleMerge

## Resumen

RuModernBertSmallTripleMerge es un codificador ModernBERT compacto para ruso e inglés desarrollado por MTS AI (MTSAIR). Se obtiene mediante la fusión por media aritmética de tres ramas de post-entrenamiento inicializadas desde RuModernBertSmall, todas ellas entrenadas sobre diálogos del corpus ruso de ZeroAgency. El resultado es un encoder bidireccional puro de 34,4 millones de parámetros con la misma arquitectura y tokenizador que el checkpoint de partida, pensado como backbone para clasificación de texto, etiquetado de tokens, ranking y extracción de representaciones contextuales.

El modelo no genera texto ni responde instrucciones: es un `ModernBertModel` que devuelve estados ocultos por token. Su relevancia radica en que explora una técnica de post-entrenamiento (una "desviación" por language modeling causal seguida de retorno a atención bidireccional, junto con objetivos auxiliares de recuperación de continuaciones y detección de spans inyectados) que mejora ligeramente la accuracy media en RussianSuperGLUE respecto al Small original, a costa de un pequeño retroceso en las representaciones congeladas medidas por Encodechka.

Con 21 capas, tamaño oculto 320, 8 cabezas de atención y un vocabulario de 50.368 tokens, el modelo está configurado para hasta 8.192 tokens de secuencia, aunque la etapa de destilación del modelo original solo usó secuencias de hasta 2.048 tokens. Se distribuye en safetensors FP32 bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (encoder transformer bidireccional) |
| Parametros totales | 34.409.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados; entrenamiento del modelo base con secuencias de hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 Safetensors) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP32) |
| Capas transformer | 21 |
| Tamano oculto | 320 |
| Tamano intermedio | 480 |
| Cabezas de atencion | 8 |
| Vocabulario | 50.368 tokens |
| Pipeline | feature-extraction |
| Libreria | transformers (config exportada con Transformers 5.24.1) |

## Arquitectura y entrenamiento

La arquitectura es un encoder ModernBERT estándar: 21 capas transformer con atención bidireccional, tamaño oculto 320, capa intermedia de 480 y 8 cabezas de atención. ModernBERT incorpora mejoras de eficiencia respecto a BERT clásico (rotary positional embeddings, atención con flash attention y alternancia de capas globales/locales), aunque la model card no detalla la configuración concreta de estas variantes para este checkpoint. El modelo parte de RuModernBertSmall, que a su vez es una destilación del modelo Base de MTS AI.

El post-entrenamiento se realizó sobre diálogos del dataset ZeroAgency/ru-big-russian-dataset con tres ramas independientes. La rama CLM50 promedia dos checkpoints: uno entrenado con language modeling causal sobre 90 millones de tokens objetivo de respuestas del asistente y otro que vuelve a atención bidireccional y hace unos 10 millones de tokens de MLM sobre texto natural. La rama Future-CLS usa la representación `[CLS]` del contexto para que un encoder auxiliar recupere una continuación fuertemente enmascarada mientras el encoder principal aprende con MLM; el encoder auxiliar se descarta tras el entrenamiento. La rama Span injection combina MLM con la detección de un span sustituido por un fragmento de otro diálogo y la localización de sus límites. La fusión final promedia las tres ramas con el mismo peso, dando lugar a un único encoder bidireccional con la misma arquitectura y tokenizador que el checkpoint inicial.

El trabajo está respaldado por el paper "A Causal Language Modeling Detour Improves Encoder Continued Pretraining" (arXiv:2605.12438) y se apoya en la arquitectura descrita en el paper de ModernBERT (arXiv:2412.13663).

## Capacidades

- Extracción de características: genera estados ocultos contextuales por token y embeddings de frase mediante pooling (el ejemplo de la model card usa mean pooling sobre tokens no de padding).
- Clasificación de texto supervisada: sirve como backbone para añadir una cabeza de clasificación y hacer fine-tuning por tarea.
- Etiquetado de tokens (token classification): adecuado para NER, POS tagging y tareas similares tras añadir la cabeza correspondiente.
- Ranking y recuperación: puede usarse como punto de partida para entrenar un modelo de retrieval, aunque requiere validar el pooling y la calidad de ranking en datos propios.
- Experimentos con características congeladas: expone representaciones directamente utilizables sin fine-tuning.
- Multilingüe limitado a ruso e inglés, con entrenamiento adicional sobre datos rusos de diálogo.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo causal de generación.
- No incluye cabeza de predicción de tokens enmascarados ni de etiquetas en la release; solo contiene los pesos del encoder.

## Casos de uso

- Clasificación de intenciones en atención al cliente: añadir una cabeza lineal sobre el encoder y hacer fine-tuning con ejemplos etiquetados de diálogos; el modelo parte de un post-entrenamiento específicamente realizado sobre diálogos rusos, lo que debería ayudar en este dominio.
- Detección de toxicidad y contenido inapropiado en moderación: la puntuación de 94,0 en la tarea de toxicidad de Encodechka con encoder congelado sugiere que las representaciones ya separan bien esta clase, lo que permite entrenar clasificadores ligeros con pocos datos.
- Análisis de sentimiento en reseñas y soporte: con 75,8 en la tarea de sentimiento de Encodechka, es un punto de partida razonable para clasificadores de polaridad en ruso.
- Extracción de entidades nombradas (NER): usar el encoder como backbone para token classification en dominios como facturación o documentos legales, con la ventaja de que el modelo procesa hasta 8.192 tokens si la calidad se valida a esa longitud.
- Búsqueda semántica y ranking de documentos: entrenar un bi-encoder de retrieval sobre estas representaciones, validando pooling y métricas de ranking en el corpus propio antes de producción.
- Deduplicación y similitud de textos: calcular embeddings de frase con mean pooling y comparar por similitud coseno para agrupar consultas o detectar duplicados en bases de conocimiento rusas.
- Filtrado previo en pipelines de datos: usar el encoder congelado como extractor de características barato (34M parámetros, 0,1 GB) para preclasificar grandes volúmenes de texto antes de modelos más costosos.

## Benchmarks y rendimiento

Resultados publicados en la model card. RussianSuperGLUE es accuracy de validación en porcentaje, media de siete tareas con desviación estándar sobre diez semillas. Encodechka es la media de diez tareas con encoder congelado, escala 0-100.

| Modelo | RussianSuperGLUE accuracy | Encodechka score |
|---|---:|---:|
| RuModernBertSmall (base) | 66,61 % | 60,8 |
| RuModernBertSmallTripleMerge | 67,07 % | 60,4 |
| RuModernBertBase | 71,29 % | 64,2 |
| RuModernBertBaseTripleMerge | 72,40 % | 65,7 |

Desglose por tarea en RussianSuperGLUE (accuracy de validación, %):

| Tarea | Accuracy |
|---|---:|
| RCB | 52,55 ± 2,33 |
| PARus | 55,90 ± 1,52 |
| MuSeRC | 75,56 ± 0,63 |
| TERRa | 64,66 ± 1,12 |
| RUSSE | 94,17 ± 0,58 |
| RWSD | 56,27 ± 0,45 |
| DaNetQA | 70,41 ± 1,80 |
| Media | 67,07 |

Desglose por tarea en Encodechka (escala 0-100):

| Tarea | Score |
|---|---:|
| STS-B | 67,4 |
| Paraphraser | 56,2 |
| XNLI | 35,2 |
| Sentiment | 75,8 |
| Toxicity | 94,0 |
| Inappropr. | 74,7 |
| Intents | 75,1 |
| IntentsX | 45,9 |
| FactRu | 41,0 |
| RuDReC | 38,4 |
| Media | 60,4 |

Respecto al Small original, Triple-Merge mejora 0,46 puntos porcentuales la accuracy media en RussianSuperGLUE y reduce 0,4 puntos la media de Encodechka. El Small original obtiene mejores representaciones congeladas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 ocupa aproximadamente 0,14 GB (34,4M parámetros × 4 bytes); en FP16 unos 0,07 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia, dominado por las activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes con secuencias de 8.192 tokens conviene una GPU con al menos 16-24 GB (RTX 4090, A100, H100). Para lotes pequeños o secuencias cortas, una GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 4 GB de VRAM para inferencia con lotes moderados y secuencias de hasta 2.048 tokens.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el modelo está etiquetado como `text-embeddings-inference` y `endpoints_compatible`), y exportación a ONNX u otros runtimes compatibles con encoders transformer. No se publican pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RussianSuperGLUE | Encodechka | Licencia |
|---|---:|---:|---:|---:|---|
| RuModernBertSmallTripleMerge | 34,4M | 8.192 | 67,07 % | 60,4 | Apache 2.0 |
| RuModernBertSmall | 34,4M (misma arquitectura) | 8.192 | 66,61 % | 60,8 | Apache 2.0 |
| RuModernBertBase | no disponible | no disponible | 71,29 % | 64,2 | Apache 2.0 |
| RuModernBertBaseTripleMerge | no disponible | no disponible | 72,40 % | 65,7 | Apache 2.0 |

La comparativa se limita a la familia RuModernBert de MTS AI, que es la única con datos publicados en la model card. Frente al Small original, Triple-Merge gana en fine-tuning supervisado y pierde ligeramente en características congeladas. Frente al Base, queda por debajo en ambas métricas, como corresponde a un modelo de menor tamaño.

## Limitaciones y advertencias

- Solo se publican evaluaciones en benchmarks rusos, aunque el entrenamiento incluyó datos en inglés; el rendimiento en inglés no está cuantificado.
- La etapa de destilación del modelo original usó secuencias de hasta 2.048 tokens, pero la configuración permite 8.192; la calidad en la longitud máxima está pendiente de evaluar.
- Para retrieval, es necesario validar el pooling y la calidad de ranking en datos propios; el ejemplo de mean pooling es solo una demostración de extracción de características.
- Una auditoría de datos encontró tres pares de validación de STS-B en inglés con etiquetas de similitud dentro del corpus de post-entrenamiento, cuyas traducciones al ruso están en Encodechka; la tabla reporta el agregado completo de diez tareas, por lo que la métrica puede estar ligeramente contaminada.
- Es un encoder sin cabeza: no genera texto, no responde instrucciones y no soporta tool calling ni agentes.
- Riesgo de sesgos y alucinación: no aplica generación, pero los sesgos presentes en los datos de diálogo rusos pueden reflejarse en las representaciones y en clasificadores entrenados sobre ellas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset ZeroAgency/ru-big-russian-dataset usado en el post-entrenamiento.
- Requiere Transformers 5.24.1 o compatible para cargar la configuración exportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MTSAIR/RuModernBertSmallTripleMerge
- Modelo base: https://huggingface.co/MTSAIR/RuModernBertSmall
- Variante Base: https://huggingface.co/MTSAIR/RuModernBertBase
- Variante Base TripleMerge: https://huggingface.co/MTSAIR/RuModernBertBaseTripleMerge
- Dataset de entrenamiento: https://huggingface.co/datasets/ZeroAgency/ru-big-russian-dataset
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper sobre el detour de language modeling causal: https://arxiv.org/abs/2605.12438
- RussianSuperGLUE: https://russiansuperglue.com/tasks/
- Encodechka: https://github.com/avidale/encodechka
