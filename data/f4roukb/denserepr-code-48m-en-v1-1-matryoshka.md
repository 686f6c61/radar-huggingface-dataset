# f4roukb/denserepr-code-48M-EN-v1.1-matryoshka

## Resumen

denserepr-code-48M-EN-v1.1-matryoshka es un modelo de embeddings especializado en búsqueda y recuperación de código, desarrollado por el usuario f4roukb. Con 47,6 millones de parámetros, genera representaciones vectoriales de 384 dimensiones (con prefijo Matryoshka de 128 dimensiones) para consultas en lenguaje natural y fragmentos de código, permitiendo emparejar descripciones textuales con implementaciones concretas. Su ventana de contexto alcanza los 8.192 tokens, suficiente para indexar funciones y ficheros completos sin truncamiento agresivo.

El modelo parte de la arquitectura ModernBERT (heredada de granite-embedding-small-english-r2) y se entrena en dos fases: un preentrenamiento contrastivo sobre unos 23 millones de pares de código y un ajuste fino sobre 4,4 millones de muestras de recuperación con negativos duros minados y destilación de google/embeddinggemma-2. La innovación principal es el entrenamiento Matryoshka, que permite truncar cada embedding a 128 dimensiones y reducir el índice vectorial aproximadamente a un tercio sin perder demasiada calidad (67,89 frente a 71,45 de nDCG@10 en CoIR).

Su relevancia actual radica en la relación calidad/tamaño: según la model card, a fecha de 2 de diciembre de 2026 ningún modelo de menos de 149M de parámetros en el leaderboard MTEB CoIR obtiene mejores resultados. Esto lo convierte en una opción atractiva para desplegar búsqueda semántica de código en infraestructura modesta, con requisitos de memoria muy inferiores a los de alternativas de 150M-300M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (derivada de granite-embedding-small-english-r2) |
| Parametros totales | 47.662.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors; se ejecuta con autocast bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |
| Dimension del embedding | 384 (Matryoshka: prefijo de 128) |
| Pooling | CLS pooling |
| Similitud | coseno |
| Tamano del repo | 0,4 GB |
| Libreria | sentence-transformers |
| Modelo base | f4roukb/denserepr-code-48M-pretrain-EN-v1 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 48M de parámetros que produce embeddings de 384 dimensiones mediante CLS pooling. Se ejecuta con pesos en fp32 y autocast bf16. No emplea prompts ni instrucciones: consultas y documentos se codifican de la misma forma, y las similitudes se calculan por coseno. El entrenamiento se estructura en dos etapas: primero, un preentrenamiento contrastivo continuado de granite-embedding-small-english-r2 sobre aproximadamente 23 millones de pares de código; después, un ajuste fino directo desde ese checkpoint sobre 4,4 millones de muestras de recuperación de código.

La fase de ajuste fino combina entrenamiento contrastivo con negativos duros minados y destilación listwise de google/embeddinggemma-2. La etapa final entrena conjuntamente el embedding de 384 dimensiones y su prefijo de 128 dimensiones (entrenamiento Matryoshka), lo que permite truncar los vectores en inferencia y renormalizarlos en L2 para obtener un índice más compacto. Los datos de ajuste fino proceden de F2LLM-v2 (OCGI, ProCQA, xCodeEval), de los splits de entrenamiento de CoIR-Retrieval (CodeSearchNet, CodeSearchNet-CCR, CodeFeedback) y de otros conjuntos como SynSQL-2.5M, rStar-Coder, CoSQA_Plus, code_contests, TACO y codeforces; el conjunto está deduplicado y descontaminado frente a los test sets de CoIR.

## Capacidades

- Generación de embeddings de código y de texto para búsqueda semántica y recuperación (retrieval).
- Codificación conjunta de consultas en lenguaje natural y fragmentos de código en un mismo espacio vectorial.
- Embeddings Matryoshka: truncables a 128 dimensiones con renormalización L2, manteniendo calidad competitiva.
- Contexto de 8.192 tokens, apto para funciones largas y ficheros de tamaño medio.
- Soporte de sentence-similarity y feature-extraction vía sentence-transformers.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Búsqueda de código en lenguaje natural: indexar un repositorio con embeddings de 128 dimensiones y recuperar funciones relevantes a partir de una descripción como "leer un CSV en una lista de diccionarios"; el contexto de 8.192 tokens permite indexar funciones completas sin truncar.
- Asistentes de IDE y autocompletado semántico: recuperar fragmentos de código similares al contexto del cursor para sugerencias o ejemplos, con latencia baja gracias al tamaño reducido del modelo.
- Documentación técnica enlazada a código: mapear fragmentos de documentación o preguntas de Stack Overflow a las funciones del repositorio que las implementan, usando el par consulta-documento del mismo espacio vectorial.
- Deduplicación y detección de código clonado: comparar embeddings de funciones para identificar duplicados o variantes casi idénticas, con índice Matryoshka de 128 dimensiones para explorar grandes bases de código a bajo coste.
- Recuperación aumentada para agentes de código: servir como retriever en pipelines RAG que alimentan a un LLM generador con ejemplos relevantes del repositorio, reduciendo alucinaciones en tareas de reparación o generación.
- Búsqueda de texto a SQL: el modelo se ha entrenado con datos de text2SQL (SyntheticText2SQL, WikiSQL, SynSQL) y puede recuperar consultas SQL existentes a partir de una descripción en inglés.
- Filtrado previo en pipelines de revisión de código: recuperar fragmentos similares a un parche propuesto para sugerir revisiones o tests relacionados.
- Indexación de documentación de API: construir un índice de fragmentos de documentación y resolver consultas de desarrolladores sobre qué función usar, con embeddings truncados para ahorrar memoria.

## Benchmarks y rendimiento

Resultados en CoIR (MTEB), nDCG@10 ×100 a 8.192 tokens, medidos con `mteb`:

| Tarea | pretrain-EN-v1 | EN-v1 | Este modelo | Este modelo, 128 |
|---|---|---|---|---|
| AppsRetrieval | 30,75 | 48,69 | 60,32 | 53,50 |
| CodeFeedbackMT | 81,19 | 87,71 | 90,11 | 86,88 |
| CodeFeedbackST | 81,26 | 83,40 | 84,10 | 82,07 |
| CodeSearchNetCCRetrieval | 75,97 | 84,17 | 88,76 | 84,24 |
| CodeTransOceanContest | 80,00 | 81,30 | 81,84 | 75,49 |
| CodeTransOceanDL | 34,84 | 35,19 | 35,72 | 36,44 |
| CosQA | 33,84 | 31,87 | 35,45 | 32,53 |
| COIRCodeSearchNetRetrieval | 79,90 | 81,06 | 81,98 | 77,45 |
| StackOverflowQA | 90,97 | 92,14 | 92,40 | 87,54 |
| SyntheticText2SQL | 59,69 | 63,04 | 63,80 | 62,73 |
| Media | 64,84 | 68,86 | 71,45 | 67,89 |

Resultados en RTEB(Code) (MTEB), nDCG@10 ×100 a 8.192 tokens, sobre las 7 tareas públicas:

| Tarea | Este modelo | Este modelo, 128 |
|---|---|---|
| AppsRetrieval | 60,32 | 53,50 |
| DS1000Retrieval | 52,35 | 49,14 |
| HumanEvalRetrieval | 87,34 | 78,78 |
| MBPPRetrieval | 84,58 | 79,72 |
| WikiSQLRetrieval | 97,82 | 95,59 |
| FreshStackRetrieval | 28,62 | 22,64 |
| SWEbenchCodeRetrieval | 3,80 | 3,06 |
| Media | 59,26 | 54,63 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 47,6M de parámetros en fp32 los pesos ocupan unos 190 MB; en bf16, unos 95 MB. El cuello de botella es el batch y la longitud de secuencia (hasta 8.192 tokens), no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes moderados; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU para cargas pequeñas.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (etiqueta text-embeddings-inference), endpoints de Hugging Face (endpoints_compatible). La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoIR (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| denserepr-code-48M-EN-v1.1-matryoshka | 47,6M | 8.192 | 71,45 (384d) / 67,89 (128d) | Apache 2.0 | Hugging Face |
| LateOn-Code | 149M | no disponible | 73,40 | no disponible | Hugging Face |
| UltraBERT-Embed-150M | 151M | no disponible | 72,73 | no disponible | Hugging Face |
| embeddinggemma-300m | 308M | no disponible | 65,36 (RTEB(Code)) | no disponible | Hugging Face |

Según la model card, es el modelo de menos de 149M de parámetros con mejor puntuación en el leaderboard MTEB CoIR a 2 de diciembre de 2026, superando a alternativas casi tres veces más grandes en parámetros. En RTEB(Code) el modelo más pequeño que lo supera es embeddinggemma-300m (308M, 65,36).

## Limitaciones y advertencias

- Modelo monolingüe: solo inglés; las consultas en castellano u otros idiomas no están soportadas de forma fiable.
- Es un modelo de embeddings, no generativo: no produce texto, código ni respuestas, solo vectores.
- Riesgo de recuperación irrelevante en dominios muy específicos: SWEbenchCodeRetrieval obtiene solo 3,80 de nDCG@10 y FreshStackRetrieval 28,62, lo que indica bajo rendimiento en escenarios de issues de repositorio y código reciente no visto en entrenamiento.
- Las puntuaciones publicadas son mediciones locales del autor, no del leaderboard oficial de MTEB; el mean de RTEB(Code) excluye las dos tareas privadas que solo ejecutan los mantenedores.
- El truncamiento a 128 dimensiones requiere renormalización L2 explícita; si no se renormaliza, las similitudes por coseno pueden degradarse.
- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse con código y preguntas técnicas en inglés, puede infrarrepresentar estilos de código o comunidades no presentes en los datasets.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo o sus derivados.
- Fecha de creación futura (2026-11-30) en los metadatos de Hugging Face; verificar la vigencia de los datos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1.1-matryoshka
- Modelo base de preentrenamiento: https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Versión anterior: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1
- Modelo de destilación: https://huggingface.co/google/embeddinggemma-2
- Dataset F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Organización CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
- Dataset cornstack: https://huggingface.co/datasets/lightonai/cornstack
- Dataset StackOverflowQA: https://huggingface.co/datasets/mteb/StackOverflowQA
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Dataset rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset CoSQA_Plus: https://huggingface.co/datasets/thinkerhui/CoSQA_Plus
- Dataset code_contests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset TACO: https://huggingface.co/datasets/BAAI/TACO
- Dataset codeforces: https://huggingface.co/datasets/open-r1/codeforces
