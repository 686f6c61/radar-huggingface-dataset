# hardik-3117/monolith

## Resumen

monolith (también referido en la model card como monolith_embedd) es un modelo de embeddings de frases multilingüe de 512 dimensiones desarrollado por el usuario de Hugging Face hardik-3117. Cubre inglés, hindi, maratí, tamil, telugu y cannáda, y se ha obtenido mediante destilación del modelo BAAI/bge-m3 (1024 dimensiones, aproximadamente 568 millones de parámetros) sobre el backbone de intfloat/multilingual-e5-small.

El modelo resuelve el problema de disponer de representaciones vectoriales de calidad para lenguas índicas en un tamaño compacto: cuenta con 117.850.880 parámetros totales (unos 118 millones), menos de una cuarta parte del profesor, y produce vectores L2-normalizados de 512 dimensiones aptos para búsqueda semántica, recuperación de información y similitud textual.

Es relevante porque, según los datos de la model card, recupera el 98,3 % de la correlación de Spearman macro en STS del profesor bge-m3 con aproximadamente 4,8 veces menos parámetros y la mitad de dimensión de embedding, y mejora de forma clara al backbone base multilingual-e5-small en varias lenguas índicas (por ejemplo, +5,36 puntos en telugu y +2,73 en maratí). El repositorio ocupa 0,5 GB y se publicó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone intfloat/multilingual-e5-small) con cabeza de proyección lineal a 512 dimensiones, masked mean pooling y normalización L2 |
| Parametros totales | 117.850.880 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en), hindi (hi), maratí (mr), tamil (ta), telugu (te), cannáda (kn) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilación profesor-alumno. El profesor es BAAI/bge-m3, que genera embeddings densos de 1024 dimensiones en FP16 normalizados con L2. El alumno parte de intfloat/multilingual-e5-small (backbone de 384 dimensiones) al que se añade una cabeza de proyección lineal hasta 512 dimensiones; la salida se obtiene con masked mean pooling y normalización L2, y los embeddings de tokens permanecen congelados.

El conjunto de entrenamiento consta de 2,5 millones de frases deduplicadas: 1,5 millones de frases monolingües de IndicCorpV2 en las seis lenguas y 500.000 pares paralelos de Samanantar (1,0 millón de filas en las direcciones en-{hi,mr,ta,te,kn}), con FLORES-200 filtrado para evitar fugas en evaluación. La función objetivo es un MSE sobre la similitud coseno por pares fuera de la diagonal (pairwise_cosine_mse), con microbatches mixtos al 50/50 de datos paralelos y monolingües. El entrenamiento usa un calendario de descongelación gradual en tres etapas; el checkpoint publicado corresponde al paso 14.000 (etapa 2), seleccionado por pérdida de validación.

## Capacidades

- Generación de embeddings de frases y textos en seis lenguas: inglés, hindi, maratí, tamil, telugu y cannáda.
- Similitud semántica textual (STS) y recuperación de frases relacionadas (SemRel).
- Recuperación cross-lingual en las diez direcciones en <-> {hi, mr, ta, te, kn}.
- Representaciones de 512 dimensiones normalizadas con L2, listas para índice vectorial y distancia coseno o producto escalar.
- No es un modelo generativo: no produce texto, no hace razonamiento conversacional ni tool calling, y no se documentan capacidades de visión, audio o modo thinking.
- No se documenta soporte de function calling ni de agentes.
- Uso mediante la API de Python de la model card (StudentEmbeddingModel + MultilingualEmbedder) o cargando model.safetensors con safetensors y el tokenizador con transformers.

## Casos de uso

- Búsqueda semántica multilingüe en catálogos índicos: indexar documentos en hindi, maratí, tamil, telugu, cannáda e inglés con vectores de 512 dimensiones y recuperar por similitud coseno con una consulta en cualquiera de las seis lenguas, aprovechando la MRR de 0,9995 en FLORES-200.
- Recuperación cross-lingual en atención al cliente: una consulta en inglés puede recuperar respuestas o artículos escritos en hindi o tamil gracias al entrenamiento con pares paralelos de Samanantar.
- Deduplicación y agrupación de contenidos: calcular embeddings de titulares o párrafos y aplicar clustering o umbral de coseno para detectar noticias duplicadas entre ediciones en distintas lenguas índicas.
- Reranking ligero en pipelines RAG: por su tamaño de unos 118 millones de parámetros, puede actuar como reranker de segundo nivel sobre candidatos recuperados por BM25 o por un índice vectorial de menor dimensión.
- Moderación y clasificación semántica: comparar mensajes de usuario contra un conjunto de prototipos etiquetados (spam, queja, consulta) usando la similitud de los embeddings, sin necesidad de un modelo generativo.
- Sistemas de recomendación de contenido: representar ítems y perfiles de usuario en el mismo espacio de 512 dimensiones y ordenar por similitud, con coste de inferencia reducido respecto a bge-m3.
- Evaluación de calidad de traducción: medir la similitud semántica entre una frase original y su traducción en las cinco lenguas índicas cubiertas para detectar desviaciones graves.

## Benchmarks y rendimiento

Datos publicados en la model card: correlación de Spearman en STS/SemRel y Macro MRR en FLORES-200 devtest (10 direcciones en <-> hi, mr, ta, te, kn).

| Modelo | Dim | stsb_en | semrel_eng | semrel_hin | semrel_mar | semrel_tel | STS Macro | FLORES-200 MRR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base intfloat/multilingual-e5-small | 384 | 0.8411 | 0.7970 | 0.7251 | 0.7754 | 0.7584 | 0.7794 | 0.9969 |
| monolith_embedd (paso 14k) | 512 | 0.8324 | 0.8028 | 0.7398 | 0.8027 | 0.8120 | 0.7979 | 0.9995 |
| Profesor BAAI/bge-m3 | 1024 | 0.8485 | 0.7882 | 0.7777 | 0.8147 | 0.8316 | 0.8121 | 0.9996 |

Según la model card, el modelo recupera el 98,3 % del STS Macro Spearman del profesor con aproximadamente 4,8 veces menos parámetros y la mitad de dimensión, y supera al backbone base en +5,36 puntos en telugu, +2,73 en maratí y +1,47 en hindi. En stsb_en queda ligeramente por debajo del base (0,8324 frente a 0,8411). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,47 GB solo de pesos (117,85 millones de parámetros) más activaciones; en FP16/BF16, alrededor de 0,24 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; se puede ejecutar en CPU, como muestra el ejemplo de la model card (device="cpu"). Modelos como A100, H100, RTX 4090 o RTX 3060 son sobredimensionados para este modelo, aunque permiten procesar lotes grandes.
- Cabe en cualquier GPU de consumo actual e incluso en iGPU o CPU, dado su tamaño.
- Opciones de despliegue: carga directa con safetensors y transformers según el ejemplo de la model card; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y no se publican pesos GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Rendimiento STS Macro | Disponibilidad |
|---|---|---|---|---|---|---|
| monolith (hardik-3117) | ~118 M | 512 | No disponible | No disponible | 0.7979 | Hugging Face (0 descargas, 0 likes) |
| intfloat/multilingual-e5-small | ~118 M (backbone) | 384 | No disponible | No disponible en esta ficha | 0.7794 | Hugging Face |
| BAAI/bge-m3 | ~568 M | 1024 | No disponible | No disponible en esta ficha | 0.8121 | Hugging Face |

Frente a multilingual-e5-small, monolith usa un backbone equivalente pero con proyección a 512 dimensiones y destilación desde bge-m3, lo que se traduce en mejoras en lenguas índicas. Frente a bge-m3, monolith es unas 4,8 veces menor y reduce la dimensión a la mitad, con una pérdida de 0,0142 puntos en STS Macro (0,7979 frente a 0,8121) y prácticamente la misma MRR en FLORES-200 (0,9995 frente a 0,9996).

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor del repositorio.
- Modelo de embeddings, no generativo: no sirve para generación de texto, razonamiento, código ni diálogo.
- Cobertura lingüística limitada a seis lenguas (en, hi, mr, ta, te, kn); no se documenta comportamiento en otras lenguas índicas ni en castellano.
- Longitud máxima de contexto no documentada; el masked mean pooling y el backbone e5-small limitan la extensión práctica de los textos a representar.
- Riesgo de alucinación semántica: como cualquier bi-encoder, puede asignar alta simplicidad a textos superficialmente parecidos pero semánticamente distintos; conviene validar umbrales en el dominio de uso.
- Sesgos: no se documenta análisis de sesgos; el entrenamiento con IndicCorpV2 y Samanantar puede heredar sesgos de esas fuentes.
- El checkpoint publicado corresponde a la etapa 2 de un calendario de descongelación gradual (paso 14.000), no al final del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes y depende de código externo (módulos `multilingual_embedding.export.inference` y `multilingual_embedding.student.model`) que no está incluido en el repositorio de Hugging Face según la información disponible, lo que complica su uso directo.
- No se publican cuantizaciones ni formatos GGUF/ONNX, por lo que el despliegue en entornos ligeros requiere exportación propia.

## Enlaces

- Hugging Face: https://huggingface.co/hardik-3117/monolith
- Profesor: https://huggingface.co/BAAI/bge-m3
- Backbone: https://huggingface.co/intfloat/multilingual-e5-small
