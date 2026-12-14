# alphaedge-ai/multilingual-e5-small-ydd-16384

## Resumen

multilingual-e5-small-ydd-16384 es un modelo de embeddings de frases (sentence-similarity) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en el idioma yidis (código ISO 639-3 `ydd`). Lo publica el usuario alphaedge-ai en Hugging Face y mantiene la licencia MIT del modelo original. El objetivo es reducir drásticamente el coste de memoria y almacenamiento de un encoder multilingüe descartando los tokens del vocabulario que no se usan en yidis, conservando el comportamiento del modelo base para ese idioma.

La arquitectura subyacente es BERT (familia E5), un transformer encoder de tipo sentence-transformers. El vocabulario pasa de 250.037 a 16.384 tokens (reducción del 93,44 %) y el número de parámetros de 117.653.760 a 27.931.008 (reducción del 76,26 %). El repositorio ocupa aproximadamente 0,1 GB y los pesos están en safetensors.

Es relevante para quien necesite búsqueda semántica, deduplicación o RAG en yidis con un modelo ligero que quepa en entornos con recursos limitados. La contrapartida es que, al haber eliminado tokens no usados en yidis, su rendimiento en otros idiomas se degrada respecto al modelo original. El contexto de entrenamiento del E5 base es de 512 tokens; la model card no declara una longitud de contexto distinta para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (familia E5), sentence-transformers |
| Parametros totales | 27.931.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el E5 base usa 512 tokens) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors) |
| Idiomas soportados | yidis (`ydd`); el resto de idiomas del base no estan garantizados |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de la familia E5 (Multilingual E5 Text Embeddings, Wang et al., 2024) sometido a un proceso de *trimming* de vocabulario. No se reentrena el modelo: se conserva la arquitectura y los pesos del base y se recorta la matriz de embeddings y la capa de salida al subconjunto de tokens relevantes para yidis, quedando un vocabulario de 16.384 entradas. El modelo resultante se distribuye con la librería sentence-transformers y expone los métodos `encode_query` y `encode_document` propios de E5.

La selección de tokens se hizo *mining* sobre 125.061 textos del dataset lbourdois/fineweb-2-trimming, filtrando por frecuencia de uso en yidis. No se documenta en la model card ningún entrenamiento adicional, ajuste fino, RLHF ni DPO tras el recorte. La innovación técnica es exclusivamente la reducción de vocabulario: menos parámetros, menor huella de memoria y menor tamaño en disco, a cambio de perder cobertura léxica fuera del idioma objetivo.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y ranking.
- Búsqueda semántica y recuperación de información (retrieval) en yidis.
- Deduplicación y clustering de textos mediante similitud de vectores.
- Soporte de los métodos `encode_query` / `encode_document` de sentence-transformers.
- Compatible con text-embeddings-inference y endpoints del Hub (según tags).
- Capacidades multilingües: limitadas; el vocabulario recortado cubre yidis y degrada otros idiomas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en yidis: indexar un corpus en yidis con `encode_document` y consultar con `encode_query` para recuperar pasajes relevantes, aprovechando el vocabulario especializado.
- RAG sobre documentación en yidis: usar los embeddings como recuperador en un pipeline de generación aumentada, con un modelo generativo aparte que consuma los pasajes recuperados.
- Deduplicación de corpus: calcular similitudes entre documentos con `model.similarity` para eliminar duplicados o near-duplicates en datasets en yidis.
- Clustering y clasificación no supervisada: agrupar noticias o textos en yidis por temática a partir de los vectores generados.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y 27,9 M de parámetros, cabe en CPU y en GPUs de gama baja, útil para servicios de búsqueda ligeros.
- Filtrado y moderación de contenido: comparar embeddings de mensajes con vectores de referencia para detectar contenido similar en aplicaciones en yidis.
- Prototipado rápido de sistemas de recomendación de texto: similitud entre ítems textuales en yidis con latencia baja por el reducido tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de tamaño (reducción del 93,44 % de vocabulario y del 76,26 % de parámetros) y afirma que el modelo recortado "debería comportarse de forma similar" al original en yidis, sin cifras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,9 M de parámetros en fp32 son aproximadamente 0,11 GB de pesos, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (según tags), y exportación a ONNX si se necesita.
- Latencia y throughput estimados: no disponibles en la model card; por el tamaño, se espera latencia de milisegundos por lote en GPU y throughput alto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| multilingual-e5-small-ydd-16384 (este) | 27,9 M | 16.384 | no disponible | MIT | Embeddings en yidis, recortado |
| intfloat/multilingual-e5-small (base) | 117,7 M | 250.037 | 512 tokens | MIT | Embeddings multilingües |
| Otros recortes de la familia E5 (por idioma) | variable | variable | 512 tokens | MIT | Embeddings por idioma |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a tamaño, vocabulario y licencia.

## Limitaciones y advertencias

- Rendimiento degradado fuera del yidis: los tokens no usados en yidis se eliminaron del vocabulario, por lo que el modelo no es fiable para otros idiomas.
- No es un modelo generativo: solo produce embeddings; no genera texto, código ni respuestas.
- Riesgo de alucinación no aplica directamente, pero la similitud semántica puede producir falsos positivos en recuperación si el corpus es heterogéneo.
- Sesgos: hereda los sesgos de los datos de *mining* (fineweb-2-trimming) y del modelo base; no se documenta mitigación.
- Longitud de contexto: no declarada en la model card; asumir el límite de 512 tokens del E5 base salvo verificación.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de *mining*.
- Advertencia de producción: validar la calidad de recuperación en yidis con un conjunto propio antes de desplegar, dado que no hay benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-ydd-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de mining: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
