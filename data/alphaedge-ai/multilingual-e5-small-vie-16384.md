# alphaedge-ai/multilingual-e5-small-vie-16384

## Resumen

multilingual-e5-small-vie-16384 es un modelo de embeddings de frases (sentence-similarity) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en vietnamita. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a solo 16.384, lo que rebaja el tamaño del modelo de 117.653.760 a 27.931.008 parámetros (un 76,26% menos). El objetivo es conservar el comportamiento del E5 multilingüe para vietnamita con una huella de memoria mucho menor.

La arquitectura subyacente es BERT (encoder transformer) con 12 capas y dimensión oculta 384, tal como corresponde a la variante *small* de E5. El recorte de vocabulario se hizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming en vietnamita, de modo que los tokens eliminados son los poco frecuentes en ese idioma. Esto lo hace útil para despliegues de búsqueda semántica o RAG en vietnamita donde el espacio y la latencia importan.

Es relevante ahora porque demuestra una vía práctica de comprimir modelos de embeddings multilingües para un solo idioma sin reentrenar desde cero: se mantiene la licencia MIT, el formato safetensors y la compatibilidad con sentence-transformers y text-embeddings-inference. El coste es que pierde capacidad para otros idiomas, ya que los tokens de esos idiomas se han eliminado del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base intfloat/multilingual-e5-small |
| Parametros totales | 27.931.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base E5-small admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de sentence-transformers) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de la familia E5, concretamente la variante *small* (12 capas, 384 dimensiones ocultas, 12 cabezas de atención). No se ha reentrenado: se ha aplicado *trimming* de vocabulario, una técnica que elimina del vocabulario los tokens que no aparecen en un corpus representativo del idioma objetivo y reindexa las matrices de embeddings y de la capa de salida en consecuencia. El corpus de minado fueron 200.000 textos en vietnamita del dataset lbourdois/fineweb-2-trimming.

La model card no detalla el proceso de entrenamiento original de E5 (que en el paper de referencia incluye preentrenamiento contrastivo débilmente supervisado y ajuste fino supervisado con pares de preguntas y respuestas), ni si se aplicó alguna fase adicional de destilación o ajuste tras el trimming. Tampoco se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá del corpus de minado. La innovación técnica destacable es precisamente el recorte de vocabulario: reduce un 93,44% el tamaño del vocabulario y un 76,26% el número de parámetros, manteniendo presumiblemente un rendimiento similar al original en vietnamita.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación de información.
- Búsqueda semántica y ranking de pasajes en vietnamita mediante similitud coseno.
- Soporte de las APIs `encode_query`, `encode_document` y `similarity` de sentence-transformers.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- Capacidades multilingües limitadas: solo vietnamita de forma fiable; otros idiomas pueden degradarse porque sus tokens se han eliminado.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en vietnamita: indexar un corpus de documentos vietnamitas y recuperar los pasajes más relevantes para una consulta, aprovechando la reducción de memoria para servir el índice en hardware modesto.
- RAG (retrieval-augmented generation) en vietnamita: usar el modelo como recuperador de contexto para un LLM generativo, con embeddings de documentos y de consulta separados mediante `encode_document` y `encode_query`.
- Deduplicación y clustering de textos: agrupar noticias, reseñas o tickets de soporte en vietnamita por similitud de embeddings para detectar duplicados o temas recurrentes.
- Moderación y clasificación de contenido: calcular similitud contra un conjunto de textos de referencia etiquetados para filtrar contenido similar en vietnamita.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario en vietnamita y recomendar por cercanía semántica.
- Despliegue en edge o contenedores ligeros: al ocupar aproximadamente 0,1 GB en safetensors y tener menos de 28 millones de parámetros, cabe en CPU y en GPUs de consumo para servicios de baja latencia.
- Evaluación de calidad de traducción o paráfrasis: comparar embeddings de frases originales y traducidas en vietnamita para medir similitud semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (27,9 millones de parámetros, unos 112 MB); en fp16 alrededor de 56 MB, más overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L4; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), endpoints de Hugging Face, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño reducido se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-vie-16384 | 27.931.008 | no disponible | vietnamita | MIT | Hugging Face |
| intfloat/multilingual-e5-small (base) | 117.653.760 | no disponible (512 en E5) | multilingüe | MIT | Hugging Face |
| intfloat/multilingual-e5-base | no disponible en la informacion | no disponible (512 en E5) | multilingüe | MIT | Hugging Face |

El modelo recortado ofrece aproximadamente una cuarta parte de los parámetros del E5-small original y un vocabulario un 93,44% menor, a cambio de perder cobertura multilingüe. Frente a E5-base, la comparación directa no es posible con los datos disponibles, ya que no se han publicado métricas de rendimiento para esta variante recortada.

## Limitaciones y advertencias

- Solo está optimizado para vietnamita; el rendimiento en otros idiomas puede degradarse notablemente porque se han eliminado sus tokens del vocabulario.
- No se han publicado benchmarks que confirmen que el rendimiento en vietnamita se mantiene respecto al original; la afirmación de la model card es una expectativa, no un resultado medido.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir similitudes engañosas si se usa fuera del dominio o idioma para el que fue recortado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- El repositorio tiene muy pocas descargas (33) y ningún like, por lo que la validación comunitaria es escasa.
- La longitud de contexto no se especifica en la model card; si se hereda del E5-small, sería de 512 tokens, pero no está confirmado.
- Al ser un recorte de vocabulario, los tokens fuera del vocabulario vietnamita se mapean a tokens desconocidos o subóptimos, lo que puede afectar a textos con mezcla de idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-vie-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
