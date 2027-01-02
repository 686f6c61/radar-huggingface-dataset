# Javitoo02/e5-small-javi

## Resumen
`Javitoo02/e5-small-javi` es un modelo de embeddings de frases y oraciones, derivado de la familia E5 (intfloat/multilingual-e5-small), publicado por el usuario Javitoo02 en Hugging Face. Convierte texto en vectores densos normalizados y está pensado para tareas de similitud semántica, búsqueda semántica, recuperación aumentada (RAG) y clasificación por embeddings, tal como indica su pipeline `sentence-similarity` y la librería `sentence-transformers`.

El modelo es un encoder tipo BERT de 117.653.760 parámetros y cubre más de 90 idiomas, entre ellos el español. Su peso reducido (el repositorio ocupa aproximadamente 1,1 GB, incluyendo pesos en ONNX y safetensors) lo hace adecuado para despliegues en CPU, en GPUs de consumo y en servicios HTTP compatibles con TEI o endpoints de Hugging Face. La relevancia actual radica en que permite disponer de búsqueda multilingüe y RAG de bajo coste con un encoder pequeño, aunque su rendimiento declarado corresponde al modelo original `intfloat/multilingual-e5-small` y no a un ajuste específico de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX en el repositorio) |
| Idiomas soportados | Más de 90, incluidos `es`, `en`, `de`, `fr`, `it`, `pt`, `ca`, `eu`, `gl`, `zh`, `ja`, `ar`, `hi` y otros |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de `intfloat/multilingual-e5-small`: un encoder BERT multilingüe de 117.653.760 parámetros que produce embeddings densos por media de tokens (*mean pooling*) y los normaliza L2 para su uso en similitud coseno. La librería declarada es `sentence-transformers`, y el repositorio incluye además pesos en ONNX para inferencia optimizada.

No se dispone en la información proporcionada de datos del proceso de entrenamiento propio de este repositorio: número de tokens, composición del corpus, uso de RLHF/DPO u otras fases no están documentados. Los datos de evaluación declarados en el `model-index` corresponden al modelo referenciado `intfloat/multilingual-e5-small`, por lo que se presentan como resultados heredados y no verificados por el autor (`verified: false`).

## Capacidades
- Generación de embeddings de frases y párrafos para similitud semántica y búsqueda.
- Recuperación de documentos en más de 90 idiomas, incluido el español.
- Clasificación por embeddings (zero-shot y entrenada) mediante los cambios de cabecera habituales en `sentence-transformers`.
- Uso como encoder en pipelines de recuperación (RAG) y reordenamiento ligero.
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints de Hugging Face (`endpoints_compatible`).
- Inferencia en CPU y GPU gracias a la exportación ONNX además de safetensors.
- No es un modelo generativo: no admite generación de texto, tool calling ni agentes.

## Casos de uso
- Búsqueda semántica multilingüe: se generan embeddings de consultas y documentos y se ordenan por similitud coseno; el soporte de más de 90 idiomas permite consultar en español y recuperar documentos en otros idiomas sin traductores intermedios.
- RAG en aplicaciones internas: el encoder indexa fragmentos de documentación o bases de conocimiento en un almacén vectorial y sirve como etapa de recuperación para un LLM generativo, con bajo coste de cómputo y de memoria.
- Atención al cliente con FAQ: se indexan preguntas y respuestas ya resueltas y se devuelven las más cercanas semánticamente a la consulta del usuario, evitando búsquedas por palabras clave.
- Clasificación de reseñas y tickets: se extraen embeddings de cada texto y se entrenan clasificadores ligeros (regresión logística, SVM o head densa) para etiquetar sentimiento o categoría en varios idiomas.
- Deduplicación y agrupación de documentos: se calculan embeddings de noticias, formularios o registros y se agrupan por clústeres para detectar duplicados, sin necesidad de procesar manualmente cada texto.
- Detección de similitud semántica en moderación: se compara el texto entrante con un repertorio de frases de referencia para marcar coincidencias semánticas en tiempo real, gracias a la baja latencia de un encoder de 117 millones de parámetros.
- Búsqueda en catálogos de productos multilingües: permite que una consulta en español recupere fichas en distintos idiomas y ordenar resultados por afinidad semántica sin reglas manuales.

## Benchmarks y rendimiento
Los siguientes resultados provienen del `model-index` declarado en la model card y corresponden a `intfloat/multilingual-e5-small`. El autor los marca como no verificados. Se muestran los valores principales disponibles; no se han inventado datos adicionales.

| Tarea MTEB | Metrica | Valor |
|---|---|---|
| AmazonCounterfactual (en) | accuracy | 73,79 |
| AmazonCounterfactual (de) | accuracy | 71,65 |
| AmazonCounterfactual (en-ext) | accuracy | 75,81 |
| AmazonCounterfactual (ja) | accuracy | 64,19 |
| AmazonPolarity | accuracy | 88,70 |
| AmazonReviews (en) | accuracy | 44,70 |
| AmazonReviews (de) | accuracy | 40,25 |
| AmazonReviews (es) | accuracy | 40,39 |
| AmazonReviews (fr) | accuracy | 38,86 |
| AmazonReviews (ja) | accuracy | 37,68 |
| AmazonReviews (zh) | accuracy | 37,50 |
| ArguAna | nDCG@10 | 39,06 |
| ArguAna | recall@100 | 91,32 |

## Requisitos de hardware
- VRAM estimada: en FP32 unos 470 MB de pesos (117,6 millones de parámetros); en FP16/BF16 alrededor de 235 MB; la memoria total en inferencia depende del tamaño de lote y de los tokens procesados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, por ejemplo RTX 3060, RTX 4060, RTX 4090, A100 o H100; el cuello de botella es el batching, no la memoria del modelo.
- Cabe en GPUs de consumo y también en CPU: es viable generar embeddings en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), ONNX Runtime (por los pesos ONNX incluidos), endpoints de Hugging Face y servidores propios basados en FastAPI o Triton con la exportación ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; con 117 millones de parámetros y salida en FP16 se esperan tasas de cientos a miles de fragmentos por segundo por GPU, pero no hay cifras verificadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Javitoo02/e5-small-javi` | 117,6 M | no disponible | Más de 90 | MIT | Hugging Face |
| `intfloat/multilingual-e5-small` | 117,6 M | no disponible | Más de 90 | MIT | Hugging Face |
| `paraphrase-multilingual-MiniLM-L12-v2` | 117,6 M aprox. | no disponible | Más de 50 | Apache 2.0 | Hugging Face |
| `BAAI/bge-m3` | 568 M aprox. | 8.192 | Más de 100 | MIT | Hugging Face |

Los datos de parámetros de los competidores son orientativos y no se detallan en la información proporcionada; las cifras del comparativo deben considerarse de referencia. En la categoría de encoders multilingües pequeños, `e5-small-javi` comparte arquitectura y tamaño con `multilingual-e5-small`, del que deriva.

## Limitaciones y advertencias
- Los benchmarks del `model-index` corresponden a `intfloat/multilingual-e5-small` y no a una evaluación propia del autor; el autor los marca como no verificados (`verified: false`).
- El repositorio no documenta una fase de entrenamiento o ajuste específica, por lo que puede comportarse de forma idéntica o muy similar al modelo original.
- Al ser un encoder, no genera texto ni admite instrucciones; no sirve para chat, tool calling ni agentes.
- El rendimiento en idiomas con menos recursos dentro del conjunto multilingüe (por ejemplo `yi`, `om`, `sa`) será notablemente peor que en inglés o español.
- No se documenta la longitud máxima de secuencia; los modelos E5 suelen usar alrededor de 512 tokens, pero este dato no consta en la ficha y conviene verificarlo antes de indexar fragmentos largos.
- Licencia MIT: permite uso comercial, pero no exime de revisar las obligaciones de atribución en su caso; la licencia no se acompañan en esta ficha de garantías.
- Las descargas y "likes" del repositorio son 0, lo que indica que no hay pruebas de producción ni comunidad que lo respalde.
- El repositorio ocupa aproximadamente 1,1 GB por incluir pesos duplicados (safetensors, ONNX y ficheros auxiliares); conviene descargar solo el formato necesario.

## Enlaces
- Hugging Face: https://huggingface.co/Javitoo02/e5-small-javi
- Modelo de referencia: https://huggingface.co/intfloat/multilingual-e5-small
- Paper E5 (arXiv:2212.03533, no citado explícitamente en la ficha; referencia a la familia E5)
- Papers citados en las etiquetas del repositorio: arxiv:2402.05672, arxiv:2108.08787, arxiv:2104.08663, arxiv:2210.07316
- Librería: https://github.com/UKPLab/sentence-transformers
- TEI: https://github.com/huggingface/text-embeddings-inference
