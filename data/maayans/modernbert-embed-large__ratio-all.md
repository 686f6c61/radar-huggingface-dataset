# maayans/modernbert-embed-large__ratio-all

## Resumen

`modernbert-embed-large__ratio-all` es un modelo de embeddings de frases (retrieval denso) desarrollado por el usuario maayans, consistente en un fine-tuning de `lightonai/modernbert-embed-large` (395M parámetros) sobre los pares de entrenamiento del dataset RATIO (Retrieval Across Typed Ideation Operations). Resuelve un problema concreto: recuperar pasajes de literatura científica según el tipo de "movimiento ideacional" solicitado —Address (un pasaje que resuelve o mitiga un problema), Broaden (un pasaje que generaliza una afirmación) o Specify (un pasaje que la concreta)— indicando el movimiento como instrucción al inicio de la consulta.

El modelo es el retriever "All moves" de la Tabla 1 del paper asociado: un único modelo fine-tuneado sobre los tres movimientos, con la instrucción del movimiento embebida en el prefijo de la consulta. Según el autor, supera a los tres retrievers separados por movimiento (`ratio-address`, `-broaden`, `-specify`) en cada uno de los movimientos, y es el retriever recomendado de RATIO. Su relevancia radica en que un solo checkpoint cubre los tres tipos de recuperación con una dimensión de embedding de 1024 y una ventana máxima de 512 tokens, lo que simplifica el despliegue de pipelines de búsqueda científica orientada a ideación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `lightonai/modernbert-embed-large`) |
| Parametros totales | 394.781.696 (≈395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_length`) |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`; tamaño del repo 1.6 GB) |

Metadatos adicionales: pipeline `sentence-similarity`, dimensión de embedding 1024, tags de retrieval, scientific-literature, instruction-following y `text-embeddings-inference`/`endpoints_compatible`. Creado y actualizado el 2026-12-14; 1 descarga y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `lightonai/modernbert-embed-large`, un encoder ModernBERT de 395M parámetros, y se fine-tunea sobre los pares de entrenamiento de los tres movimientos de RATIO (Address, Broaden y Specify), según el Apéndice E.1 del paper. Los datos provienen de papers publicados entre 2015 y el 30 de septiembre de 2025. La tabla de la model card indica que para Address se usaron 195.605 pares (todos los del split de entrenamiento); los datos de Specify y Broaden aparecen truncados en la información disponible, por lo que no se puede confirmar el número exacto de pares empleados en esos dos movimientos.

La innovación técnica principal es el uso de instrucciones en el prefijo de la consulta para condicionar el tipo de recuperación: la misma consulta produce rankings distintos según el movimiento solicitado. El formato de entrada es estricto y debe respetarse byte a byte: las consultas usan `search_query: Instruct: <instrucción del movimiento>` seguido de un salto de línea y `Query: ` (con espacio final), mientras que los documentos usan el prefijo `search_document: `. Las instrucciones de cada movimiento son las del Apéndice C del paper. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa (no aplica a un encoder de embeddings).

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa (pipeline `sentence-similarity`).
- Recuperación condicionada por instrucción: tres movimientos ideacionales (Address, Broaden, Specify) seleccionables mediante el prefijo de la consulta.
- Retrieval sobre literatura científica: los documentos candidatos se codifican una vez con `search_document: ` y se consultan con el prefijo del movimiento deseado.
- Instruction-following a nivel de consulta (el movimiento se especifica como instrucción textual).
- Similitud por coseno entre embeddings de consulta y documento (dimensión 1024).
- Capacidad monolingüe: inglés únicamente.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo "thinking": es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda de inspiración científica: dado un enunciado que describe un problema o limitación, usar el prefijo Address para recuperar pasajes que lo resuelvan o mitiguen; útil en herramientas de ideación para investigadores que buscan soluciones a un cuello de botella concreto.
- Generalización de hallazgos: con el prefijo Broaden, recuperar principios o marcos más generales a partir de una afirmación específica, por ejemplo para construir marcos teóricos o relacionar resultados experimentales con principios amplios.
- Concretización de afirmaciones: con el prefijo Specify, recuperar instancias, detalles o casos especiales de una afirmación general, útil para encontrar evidencia empírica o ejemplos aplicados.
- Motor de recuperación en asistentes de revisión de literatura: indexar un corpus de papers una sola vez con `search_document: ` y servir consultas con el movimiento adecuado según la necesidad del usuario, gracias a la ventana de 512 tokens por pasaje.
- Sistemas de recomendación de lecturas relacionadas: comparar embeddings de consulta y documentos con similitud coseno para ordenar candidatos; el modelo está optimizado para retrieval sin reranking según el paper.
- Pipelines de generación aumentada por recuperación (RAG) en dominios científicos: usar los embeddings como primera etapa de recuperación antes de un modelo generador, aprovechando que un único checkpoint cubre los tres tipos de consulta.
- Clasificación y agrupamiento semántico de frases científicas: reutilizar los embeddings de 1024 dimensiones para clustering o deduplicación de pasajes, aunque el modelo está entrenado específicamente para retrieval con instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica cualitativamente que, en el paper, el ModernBERT-embed-large "All moves" es el retriever más fuerte sin reranking en cada movimiento y supera a los tres retrievers separados por movimiento (`ratio-address`, `ratio-broaden`, `ratio-specify`), pero no se incluyen cifras concretas (nDCG, Recall, MRR, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 395M parámetros en fp32 el peso ronda 1,6 GB y en fp16/bf16 aproximadamente 0,8 GB, más el overhead de activaciones para lotes de hasta 512 tokens.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPU de consumo (por ejemplo, RTX 3090/4090) y en GPUs de datacenter como A100 o H100 para cargas de alto throughput.
- Cabe en consumer GPU: sí, por el tamaño de parámetros (≈0,8 GB en fp16), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: `sentence-transformers` (probado con 6.3.0 y transformers 5.24.1; guardado con sentence-transformers 5.4.0 y transformers 4.48.2, versiones anteriores pueden no cargarlo) y `text-embeddings-inference` (el tag `text-embeddings-inference` y `endpoints_compatible` sugieren compatibilidad con TEI y endpoints de Hugging Face). No se documentan vLLM, llama.cpp ni Ollama (no aplican a un encoder de embeddings).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| `maayans/modernbert-embed-large__ratio-all` | 395M | 512 tokens | 1024 | apache-2.0 | Un solo modelo para los tres movimientos; el mejor sin reranking según el paper |
| `maayans/modernbert-embed-large__ratio-address` | 395M (base) | no disponible | no disponible | no disponible | Retriever específico para el movimiento Address; superado por el "All moves" según el autor |
| `maayans/modernbert-embed-large__ratio-broaden` | 395M (base) | no disponible | no disponible | no disponible | Retriever específico para Broaden; superado por el "All moves" según el autor |
| `maayans/modernbert-embed-large__ratio-specify` | 395M (base) | no disponible | no disponible | no disponible | Retriever específico para Specify; superado por el "All moves" según el autor |
| `lightonai/modernbert-embed-large` | 395M | no disponible | no disponible | no disponible | Modelo base sin fine-tuning específico para RATIO |

Los datos de los modelos comparables (contexto, dimensión, licencia) no están disponibles en la información proporcionada salvo para el modelo base, del que se conoce el número de parámetros (395M).

## Limitaciones y advertencias

- Idioma: entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está documentado.
- Formato de entrada estricto: el modelo espera los prefijos exactos (`search_query: Instruct: ...\nQuery: ` y `search_document: `) byte a byte; desviaciones pueden degradar la recuperación.
- Ventana máxima de 512 tokens: los documentos o consultas más largos deben truncarse o dividirse.
- Longitud de contexto y dimensión fijas: 512 tokens y 1024 dimensiones; no se documenta soporte para otras configuraciones.
- Riesgo de alucinación: no aplica en el sentido generativo (es un encoder), pero los rankings pueden devolver pasajes semánticamente próximos aunque no resuelvan realmente la consulta; el paper recomienda usar reranking para mejorar la precisión.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el corpus de entrenamiento son papers científicos de 2015 a septiembre de 2025, lo que puede sesgar hacia vocabulario y temas de ese período.
- Compatibilidad de versiones: guardado con sentence-transformers 5.4.0 y transformers 4.48.2; versiones anteriores de sentence-transformers pueden no cargarlo.
- Licencia apache-2.0: permite uso comercial con atribución y avisos de licencia; no se documentan restricciones adicionales.
- Adopción mínima: 1 descarga y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Datos incompletos: la model card está truncada en la tabla de pares de entrenamiento (faltan los valores de Specify y Broaden).

## Enlaces

- Hugging Face: https://huggingface.co/maayans/modernbert-embed-large__ratio-all
- Modelo base: https://huggingface.co/lightonai/modernbert-embed-large
- Dataset RATIO: https://huggingface.co/datasets/maayans/RATIO
- Paper (referencia arXiv): arxiv:2608.27394 (según los tags del Hub; no se proporciona URL directa en la información disponible)
