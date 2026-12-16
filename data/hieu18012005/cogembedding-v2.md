# Hieu18012005/CogEmbedding-v2

## Resumen

CogEmbedding-v2 es un checkpoint de BERT-base-uncased (108.891.648 parametros) desarrollado por el usuario Hieu18012005, publicado en Hugging Face bajo la libreria sentence-transformers. Se trata de un modelo de extraccion de caracteristicas y generacion de embeddings de frases orientado al dominio de la psicologia, obtenido mediante preentrenamiento continuado con masked language modeling sobre texto psicologico en ingles. El modelo se distribuye en dos variantes dentro del mismo repositorio: en la raiz, un encoder BERT con mean pooling sobre tokens no de padding y normalizacion L2 que produce embeddings de 768 dimensiones; en la subcarpeta `mlm/`, el mismo BERT junto con la cabeza de masked language modeling entrenada.

El modelo parte de google-bert/bert-base-uncased y fue entrenado sobre 693.231 documentos que, tras tokenizacion WordPiece, generaron 8.275.113 bloques de hasta 512 tokens. Una epoca completa supuso 16.163 actualizaciones de AdamW con batch efectivo de 512 bloques, learning rate pico de 5e-5, warmup del 2% y decaimiento coseno. El checkpoint seleccionado (step 16.163) alcanzo una loss de validacion MLM de 1,2065, frente a 2,5011 inicial. Es relevante ahora porque ofrece un encoder especializado en psicologia listo para generar embeddings o como inicializacion para fine-tuning, aunque carece de validacion clinica y de entrenamiento supervisado de recuperacion (que si estaba presente en la version anterior CogEmbedding).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional, base-uncased) |
| Parametros totales | 108.891.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloques de entrenamiento de hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16); repositorio de 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un BERT encoder de tipo transformer bidireccional con tokenizacion WordPiece, derivado de google-bert/bert-base-uncased. El checkpoint raiz aplica mean pooling sobre los tokens no de padding y normalizacion L2 para producir embeddings de 768 dimensiones; las capas de pooling a nivel de frase no tienen pesos aprendidos. La subcarpeta `mlm/` contiene el BERT con la cabeza de masked language modeling entrenada, util para predecir tokens enmascarados o continuar el entrenamiento.

El entrenamiento consistio en preentrenamiento continuado con masked language modeling sobre texto psicologico en ingles: 693.231 documentos tokenizados en 8.275.113 bloques de hasta 512 tokens. Se realizo una epoca con 16.163 actualizaciones AdamW, batch efectivo de 512 bloques, learning rate pico de 5e-5, warmup del 2% y decaimiento coseno. La validacion empleo 78.186 posiciones objetivo fijas en 1.024 bloques. El checkpoint se selecciono exclusivamente por loss MLM (1,2065 en el step 16.163, partiendo de 2,5011). La release contiene pesos BF16 y omite el estado del optimizador y las cabezas de tareas downstream. No se menciona RLHF, DPO ni entrenamiento supervisado de recuperacion en esta version.

## Capacidades

- Generacion de embeddings de frases de 768 dimensiones mediante mean pooling y normalizacion L2.
- Extraccion de caracteristicas a nivel de token con `AutoModel.from_pretrained(..., add_pooling_layer=False)`.
- Prediccion de tokens enmascarados y continuacion de preentrenamiento MLM mediante la subcarpeta `mlm/`.
- Inicializacion para fine-tuning en tareas downstream del dominio psicologico.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- Soporte multilingue: no disponible (solo ingles).
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponibles.

## Casos de uso

- Busqueda semantica en corpus psicologicos: el modelo genera embeddings normalizados de 768 dimensiones que permiten indexar y recuperar documentos por similitud coseno en articulos, manuales o transcripciones clinicas en ingles.
- Clustering de textos psicologicos: los embeddings de frases facilitan agrupar relatos, notas de casos o respuestas de cuestionarios por tematica sin entrenamiento adicional.
- Clasificacion de textos con fine-tuning: el encoder puede inicializarse y ajustarse para tareas como deteccion de sintomas, categorizacion de trastornos o analisis de sentimiento en textos de psicologia.
- Deduplicacion y deteccion de similitud documental: los vectores permiten identificar documentos casi duplicados en grandes colecciones de 693.231 documentos o similares.
- RAG sobre literatura psicologica: integrado en un pipeline de recuperacion aumentada, el modelo actua como retriever denso para alimentar a un LLM con fragmentos relevantes de manuales o papers.
- Analisis de cuestionarios abiertos: el encoder convierte respuestas textuales en vectores comparables para estudios cuantitativos o seguimiento longitudinal.
- Prediccion de tokens enmascarados en investigacion: la variante `mlm/` sirve para explorar completado de texto o como base para seguir preentrenando con nuevos corpus del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la loss de validacion MLM: 1,2065 en el step 16.163 frente a 2,5011 inicial, medida sobre 78.186 posiciones objetivo en 1.024 bloques.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en BF16 para los pesos (108,9 M de parametros); en FP32 rondaria 0,45 GB. Con overhead de activaciones y batch pequeno, cabe holgadamente en menos de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference (segun tags), y exportacion a ONNX no confirmada en la informacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogEmbedding-v2 | 108,9 M | 512 tokens | Psicologia (ingles) | no disponible | Hugging Face, repo publico |
| google-bert/bert-base-uncased | 110 M aprox. | 512 tokens | General (ingles) | Apache 2.0 (modelo base) | Hugging Face |
| CogEmbedding (v1) | no disponible | no disponible | Psicologia (ingles) | no disponible | Hugging Face |

La comparativa con otros modelos de embeddings especializados en psicologia o con sentence-transformers de dominio general no esta disponible en la informacion proporcionada. Respecto a su modelo base, CogEmbedding-v2 anade preentrenamiento continuado MLM sobre texto psicologico, pero carece del entrenamiento supervisado de recuperacion que si incluye la version anterior CogEmbedding.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de BERT-base-uncased y entrenarse sobre texto psicologico en ingles, hereda los sesgos del corpus original y del dataset psicologico no descrito.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder, pero la variante `mlm/` puede generar predicciones plausibles no veraces.
- Limitaciones de contexto e idioma: ventana maxima de 512 tokens y soporte exclusivo de ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de produccion.
- El autor indica explicitamente que es un checkpoint de investigacion sin validacion clinica; no debe usarse en contextos clinicos o diagnosticos sin evaluacion previa.
- Las capas de pooling de frase no tienen pesos aprendidos; el rendimiento en recuperacion depende de evaluar el modelo en la tarea prevista antes de usarlo.
- La seleccion del checkpoint se hizo solo por loss MLM, no por metricas de retrieval o clasificacion downstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hieu18012005/CogEmbedding-v2
- Subcarpeta MLM: https://huggingface.co/Hieu18012005/CogEmbedding-v2/tree/v2/mlm
- Version anterior CogEmbedding: https://huggingface.co/Hieu18012005/CogEmbedding
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased/tree/86b5e0934494bd15c9632b12f734a8a67f723594
