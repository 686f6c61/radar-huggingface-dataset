# altslate/indic-embed-small

## Resumen

indic-embed-small es un modelo de embeddings de frases (sentence embeddings) de 140 millones de parámetros desarrollado por altslate, diseñado específicamente para las lenguas de la India tal y como sus hablantes las escriben en la práctica: en escritura nativa, romanizadas (por ejemplo, "kal meeting cancel ho gayi") y con mezcla de código (code-mixing, hinglish). El modelo también cubre el inglés y establece un espacio de representación compartido entre las distintas formas de escritura, de modo que una consulta romanizada queda cerca de su original en escritura nativa y de su traducción al inglés.

Técnicamente es un proceso de destilación de BAAI/bge-m3 (568M parámetros) sobre jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 140M parámetros. La innovación principal es el objetivo de entrenamiento: las entradas romanizadas y nativas se alinean con el embedding del profesor para la frase nativa, mientras que las entradas en lenguas índicas se alinean con el embedding del profesor para la traducción al inglés. Esto permite búsqueda semántica cruzada entre escrituras sin necesidad de transliterar previamente.

El modelo es relevante para aplicaciones de recuperación de información, búsqueda semántica y deduplicación en contextos multilingües indios, donde la variabilidad de escritura (romanización, transliteración, code-mixing) es un problema recurrente. La revisión commercial-clean del 5 de diciembre de 2026 sustituyó un dataset de licencia incierta por datos generados y de licencia verificada, manteniendo o mejorando los resultados. La licencia Apache 2.0 y el tamaño reducido lo hacen apto para despliegue en producción y en el navegador mediante ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), destilado de BAAI/bge-m3 |
| Parametros totales | 140.493.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | fp32 y fp16 en ONNX; no hay int8 (la cuantización dinámica int8 degrada demasiado: coseno medio 0.94 frente a fp32) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT de 140M parámetros, y se entrena mediante destilación desde BAAI/bge-m3 (568M). La salida es un vector de 1024 dimensiones, normalizado en L2, de modo que la similitud coseno equivale al producto escalar. El entrenamiento se estructura en cuatro rondas, con la selección de checkpoint realizada sobre los splits de desarrollo.

El objetivo de destilación alinea tres tipos de entrada con los embeddings del profesor: las entradas romanizadas y las nativas se aproximan al embedding del profesor para la frase en escritura nativa, mientras que las entradas en lenguas índicas se aproximan al embedding del profesor para la traducción al inglés. Los datos de entrenamiento incluyen pares de Dakshina (romanizado-nativo), FLORES (inglés-índico), SNLI (frases cotidianas en inglés, añadidas en la v2 para mejorar la similitud gradual) y, tras la revisión commercial-clean, pares de Hinglish generados por Ornith-1.5-35B-A3B (MIT), el split de entrenamiento de COMI-LINGUA MT y el split de entrenamiento de PHINC (ambos CC BY 4.0). No se requiere prefijo ni instrucción en la inferencia.

## Capacidades

- Generación de embeddings de frases de 1024 dimensiones, normalizados en L2, para similitud coseno.
- Alineación cross-lingual entre escritura nativa, romanizada y traducción al inglés para diez lenguas índicas más inglés.
- Manejo de code-mixing y hinglish, incluyendo texto romanizado tal y como se escribe en conversaciones reales.
- Búsqueda semántica cruzada entre escrituras: consultas romanizadas contra documentos en escritura nativa y viceversa.
- Extracción de características para similitud de frases (pipeline sentence-similarity).
- Inferencia en navegador y Node mediante transformers.js con ONNX fp32 y fp16.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus índicos con consultas romanizadas: un usuario escribe "kal meeting cancel ho gayi" y el sistema recupera documentos en escritura devanagari, tamil o bengalí sin transliterar la consulta, gracias a la alineación cross-escritura del modelo.
- Atención al cliente multilingüe: indexar el histórico de conversaciones en escritura nativa y permitir que los agentes busquen por frases romanizadas o en inglés, con recuperación de contexto relevante en las diez lenguas soportadas.
- Deduplicación de contenidos en redes sociales: detectar publicaciones equivalentes escritas en romanizado, nativo o mezcla de código, un escenario frecuente en plataformas indias donde el mismo mensaje circula en múltiples formas.
- Moderación de contenido y clustering de temas: agrupar mensajes por similitud semántica independientemente de la escritura, facilitando el análisis de tendencias en tiempo real.
- Sistemas de recomendación y descubrimiento: calcular similitud entre perfiles, artículos o productos descritos en distintas lenguas y escrituras para generar recomendaciones cross-linguales.
- RAG (retrieval-augmented generation) sobre documentación multilingüe: usar el modelo como recuperador en pipelines que alimentan a un LLM generativo, con la ventaja de su reducido tamaño y su capacidad de ejecutarse en CPU o en el navegador.
- Búsqueda en aplicaciones web sin backend pesado: integración mediante transformers.js con el modelo ONNX fp16 (282 MB) para búsqueda semántica local en el cliente.

## Benchmarks y rendimiento

Los conjuntos de test están reservados: ninguna frase de los mismos (ni de sus splits de desarrollo) se usó en entrenamiento. Recall@1 se promedia en ambas direcciones y sobre las diez lenguas; STS es Spearman multiplicado por 100.

| Modelo | Parámetros | Romanizado ↔ nativo (Dakshina) | Inglés ↔ índico (FLORES) | Inglés ↔ índico romanizado (FLORES) | Inglés ↔ índico STS | Inglés STS |
|---|---|---|---|---|---|---|
| altslate/indic-embed-small (esta revisión) | 140M | 0.993 | 0.999 | 0.996 | 53.0 | 84.1 |
| revisión anterior (v2, f8207bb) | 140M | 0.992 | 0.999 | 0.996 | 53.0 | 83.9 |
| primera versión (v1) | 140M | 0.993 | 0.999 | 0.996 | 53.0 | 80.0 |
| l3cube-pune/indic-sentence-similarity-sbert | 237M | 0.824 | 0.996 | 0.652 | 56.3 | 85.3 |
| BAAI/bge-m3 (profesor) | 568M | 0.608 | 0.999 | 0.413 | 53.2 | 84.8 |
| sentence-transformers/LaBSE | 471M | 0.507 | 1.000 | 0.423 | 56.5 | 72.2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en fp32 y 0.3 GB en fp16, dado el tamaño de 140M parámetros y las salidas de 1024 dimensiones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o RTX 3060 ejecutan el modelo con holgura. En entornos de servidor, A100 o H100 permiten alto throughput por batching, aunque el modelo no las requiere.
- Cabe en GPU consumer y también en CPU: el modelo ONNX fp16 ocupa 282 MB y el fp32 564 MB, por lo que puede ejecutarse en navegador y en dispositivos con recursos limitados.
- Opciones de despliegue: sentence-transformers, transformers.js (navegador y Node), text-embeddings-inference, endpoints de Hugging Face y ONNX Runtime.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. La longitud máxima de 128 tokens mantiene el coste de inferencia bajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dakshina (romanizado ↔ nativo) | Inglés STS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| altslate/indic-embed-small | 140M | 128 tokens | 0.993 | 84.1 | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| l3cube-pune/indic-sentence-similarity-sbert | 237M | no disponible | 0.824 | 85.3 | no disponible en la información | Hugging Face |
| BAAI/bge-m3 | 568M | no disponible | 0.608 | 84.8 | no disponible en la información | Hugging Face |
| sentence-transformers/LaBSE | 471M | no disponible | 0.507 | 72.2 | no disponible en la información | Hugging Face |
| intfloat/multilingual-e5-small | 118M | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |

La ventaja diferencial de indic-embed-small es el rendimiento en romanizado ↔ nativo (0.993 frente a 0.824 del siguiente mejor) y en inglés ↔ índico romanizado (0.996 frente a 0.652), con un tamaño mucho menor que bge-m3 y LaBSE. En inglés STS puro, l3cube-pune y bge-m3 obtienen puntuaciones ligeramente superiores.

## Limitaciones y advertencias

- La longitud máxima de entrada es de 128 tokens; textos más largos se truncan y pueden perder información relevante.
- El modelo está especializado en diez lenguas índicas más inglés; su rendimiento en otras lenguas no está documentado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; su uso se limita a embeddings y similitud.
- No se han publicado análisis de sesgos en la información disponible; como todo modelo entrenado con datos web, puede reflejar sesgos presentes en los corpus.
- El riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en dominios muy especializados.
- La cuantización int8 dinámica degrada la calidad (coseno medio 0.94 frente a fp32); si se necesita reducir tamaño, usar fp16 (coseno mínimo 0.9997).
- No debe usarse el pipeline feature-extraction: haría mean-pooling de los estados de 384 dimensiones y omitiría la cabeza de proyección; hay que leer la salida sentence_embedding.
- La licencia Apache 2.0 permite uso comercial, pero la revisión commercial-clean eliminó un dataset de licencia incierta; las versiones anteriores (v1, v2) podrían no ser aptas para uso comercial.
- No se han publicado cifras de latencia ni throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-embed-small
- Demo de búsqueda romanizada: https://huggingface.co/spaces/altslate/indic-romanized-search
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Profesor (bge-m3): https://huggingface.co/BAAI/bge-m3
- Modelo comparable l3cube-pune: https://huggingface.co/l3cube-pune/indic-sentence-similarity-sbert
- Modelo comparable LaBSE: https://huggingface.co/sentence-transformers/LaBSE
- Modelo comparable multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Revisión anterior (v2): https://huggingface.co/altslate/indic-embed-small/tree/f8207bb
