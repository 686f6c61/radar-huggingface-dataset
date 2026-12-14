# alphaedge-ai/granite-embedding-107m-jpn-16384

## Resumen

`granite-embedding-107m-jpn-16384` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la tecnica de *trimming* de vocabulario, especializado en japones. Lo publica el usuario `alphaedge-ai` sobre la base del modelo original de IBM, y su proposito es ofrecer un encoder mucho mas ligero para recuperacion de informacion y similitud semantica en japones, reduciendo el coste de memoria y almacenamiento de los indices vectoriales.

La reduccion es notable: el vocabulario pasa de 250.002 a 16.384 tokens (93,45% menos) y el recuento de parametros de 106.994.304 a 17.284.992 (83,84% menos). El modelo conserva la arquitectura del original (familia XLM-RoBERTa, segun los tags del Hub) y se distribuye en formato safetensors, listo para `sentence-transformers` y compatible con Text Embeddings Inference (TEI).

Es relevante porque demuestra una via practica para desplegar embeddings multilingues en produccion con una fraccion del coste, a cambio de sacrificar cobertura linguistica fuera del japones. La ventana de contexto implicita en el nombre (16.384) indica la longitud maxima de secuencia soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia XLM-RoBERTa, segun tags del Hub) |
| Parametros totales | 17.284.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers/TEI) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa, la arquitectura base de la familia Granite Embedding de IBM. No se entrena desde cero: se aplica *trimming* de vocabulario, un procedimiento que elimina del vocabulario del modelo original los tokens poco frecuentes en japones y reindexa las matrices de embedding y de salida en consecuencia. El vocabulario resultante tiene 16.384 tokens, seleccionados mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

No hay informacion en la model card sobre el volumen de tokens de entrenamiento adicional, el uso de RLHF/DPO ni tecnicas de atencion especificas. El modelo original de IBM se describe en el paper "Granite Embedding Models" (arXiv:2502.20204), que cubre la familia completa; el proceso de trimming se documenta en el blog "Introduction to Trimming" de Hugging Face. El modelo se presenta como un derivado cuantizado/recortado del original, no como un reentrenamiento completo.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (retrieval).
- Soporte de `encode_query` y `encode_document` mediante la API de `sentence-transformers`, lo que permite separar representaciones de consulta y de pasaje.
- Calculo de similitudes y ranking de documentos frente a una consulta.
- Especializado en japones: el vocabulario recortado esta optimizado para ese idioma.
- Compatible con Text Embeddings Inference (TEI) y con endpoints del Hub (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente de embeddings.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos japoneses y recuperar los pasajes mas relevantes para una consulta, usando `encode_document` para el indice y `encode_query` en tiempo de consulta.
- RAG (retrieval-augmented generation) sobre documentacion en japones: el modelo actua como recuperador ligero dentro de un pipeline que alimenta a un LLM generador, con bajo coste de memoria por vector.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o resenas japonesas por similitud coseno para detectar duplicados o temas recurrentes.
- Clasificacion zero-shot por similitud: comparar embeddings de textos contra embeddings de etiquetas descriptivas para categorizar contenido sin entrenamiento supervisado.
- Moderacion y filtrado de contenido: calcular similitud contra un conjunto de referencia de textos problematicos para priorizar revision humana.
- Recomendacion de contenido: representar items y preferencias de usuario como vectores y ordenar candidatos por cercania semantica en un catalogo en japones.
- Despliegue en entornos con recursos limitados: al tener solo 17,3 M de parametros y un repo de 0,1 GB, cabe en CPU y en GPUs de gama baja, lo que facilita servir el modelo en edge o en contenedores pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las metricas de reduccion de vocabulario y parametros (93,45% y 83,84% respectivamente), sin evaluaciones de MTEB, JMTEB ni tareas de retrieval en japones.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17,3 M de parametros en fp32 el modelo ocupa aproximadamente 70 MB, y en fp16 alrededor de 35 MB. El coste dominante sera el de los embeddings de salida y el batch, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo esta sobredimensionado para GPUs de datacenter. Una RTX 4090, A100 o H100 lo ejecutaran con holgura y el cuello de botella sera el throughput de batches grandes.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en CPU. Tambien es viable en entornos sin GPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (referencia en la model card), Text Embeddings Inference (TEI) para servir via HTTP, y cualquier stack compatible con modelos safetensors de Hugging Face. Ollama y llama.cpp no son la via natural para un encoder de embeddings de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera latencia de milisegundos por batch en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/granite-embedding-107m-jpn-16384` | 17,3 M | 16.384 (segun nombre) | Japones | Apache 2.0 | Version recortada del Granite 107m multilingual |
| `ibm-granite/granite-embedding-107m-multilingual` | 107,0 M | No disponible en la informacion | Multilingue | Apache 2.0 | Modelo original, cobertura multilingue completa |
| `intfloat/multilingual-e5-small` | 118 M aprox. | 512 | Multilingue | MIT | Alternativa multilingue muy usada en retrieval |
| `BAAI/bge-m3` | 568 M | 8.192 | Multilingue | MIT | Modelo de retrieval mas pesado y con mas capacidades |

La comparativa de rendimiento no esta disponible: no hay benchmarks publicados para el modelo recortado ni datos en la informacion proporcionada para comparar con las alternativas. La ventaja principal del modelo es el tamano (17,3 M de parametros) y la desventaja, la perdida de cobertura fuera del japones.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en japones; el modelo puede degradarse en otros idiomas, tal como advierte la propia model card.
- No hay benchmarks publicados que confirmen que el rendimiento en japones se mantiene cercano al del modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Al ser un derivado de un modelo de IBM publicado por un tercero (`alphaedge-ai`), conviene verificar la procedencia y la integridad de los pesos antes de usarlo en produccion.
- La longitud de contexto de 16.384 tokens se deduce del nombre del modelo y no esta confirmada explicitamente en la model card.
- Riesgo de sesgos heredados del corpus de mineria (`fineweb-2-trimming`) y del modelo base; no se documentan evaluaciones de sesgo.
- Como todo modelo de embeddings, no genera texto: no debe usarse para tareas generativas ni de razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de IBM y del dataset de mineria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-jpn-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper "Granite Embedding Models": https://arxiv.org/abs/2502.20204
