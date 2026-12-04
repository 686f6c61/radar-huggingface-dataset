# flintglass/PrismEmbed-Multilingual

## Resumen

PrismEmbed-Multilingual es un modelo de embeddings de frases (bi-encoder) desarrollado por flintglass, construido sobre el backbone `jhu-clsp/mmBERT-base` con 306.939.648 parámetros. Su propósito es generar representaciones vectoriales densas para búsqueda semántica, recuperación aumentada por generación (RAG) y similitud de frases, con una ventana de contexto nativa de 8.192 tokens y soporte declarado para más de 1.800 idiomas gracias al vocabulario de 256K tokens de mmBERT.

Su rasgo diferencial es la combinación de tres propiedades poco frecuentes en un mismo modelo: licencia Apache-2.0 con entrenamiento declarado como 100% comercialmente seguro (sin datos de MS MARCO), dimensiones Matryoshka (768/512/256/128) que permiten truncar el vector reduciendo memoria en bases de datos vectoriales, y ausencia de prefijos de prompt obligatorios, lo que simplifica su integración como sustituto directo en `sentence-transformers` y `onnxruntime`.

El modelo se distribuye con exportaciones ONNX FP32 e INT8 incluidas, lo que facilita el despliegue en CPU. Según la model card, encabeza la métrica LongDoc-8K con 75,54% NDCG@10 frente a `BAAI/bge-m3` (72,51%) y `Qwen3-Embedding-0.6B` (66,23%), si bien conviene tratar estas cifras con cautela porque proceden del propio autor y el modelo cuenta con muy poca tracción en el ecosistema (27 descargas en el momento de redactar esta ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (ModernBERT, backbone `jhu-clsp/mmBERT-base`), mean pooling + L2 normalize |
| Parametros totales | 306.939.648 (307M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (per-channel QUInt8); cuantizacion GGUF no disponible |
| Idiomas soportados | 1.800+ idiomas (vocabulario mmBERT de 256K); etiquetado como `en` y `multilingual` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` FP32, `onnx/model_quantized.onnx` INT8), compatible con sentence-transformers |
| Dimension de embedding | 768 (Matryoshka: 768 / 512 / 256 / 128) |
| Prefijos de prompt | Ninguno obligatorio |
| Tamano del repo | 3,0 GB |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso basado en ModernBERT (variante multilingue mmBERT de JHU CLSP), con pooling por media y normalizacion L2 integrados en la configuracion nativa de `sentence-transformers`. Emplea RoPE nativo para alcanzar 8.192 tokens de contexto y una cabeza de embedding de 768 dimensiones entrenada con Matryoshka Representation Learning, de modo que los vectores pueden truncarse a 512, 256 o 128 dimensiones con perdida gradual de calidad.

El entrenamiento se describe en dos etapas. La primera consistio en preentrenamiento contrastivo bidireccional simetrico con InfoNCE y perdida Matryoshka multiescala sobre 580.710 pares, usando exclusivamente datasets Apache-2.0, MIT y CC-BY-4.0 (`allenai/gooaq` 350K, `qiaojin/PubMedQA` 115.6K, `miracl/miracl` 16 idiomas 74.8K, `mr-tydi` 11 idiomas 18.2K, `ServiceNow/repliqa` 13.7K, `Shitao/MLDR` 13 idiomas 8.5K). La segunda etapa anadio negativos duros y destilacion KL desde un teacher cross-encoder Apache-2.0 (`Qwen/Qwen3-Reranker-4B`) sobre 105.558 grupos de 8 documentos en contextos de 1.024 a 8.192 tokens. El autor declara deduplicacion SHA-256 estricta contra los siete benchmarks de evaluacion para evitar fuga de datos.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion densa.
- Recuperacion multilingue en mas de 1.800 idiomas declarados, con vocabulario de 256K tokens.
- Contexto largo de 8.192 tokens para embeddings de documentos completos sin troceado agresivo.
- Dimensiones Matryoshka truncables (768/512/256/128) para ajustar coste de almacenamiento y latencia.
- Inferencia en CPU mediante ONNX INT8 con latencia declarada de 209 ms a 256 tokens con 4 hilos.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- Sin prefijos de prompt: no requiere instrucciones tipo `query:` o `passage:`.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un modelo de representacion.

## Casos de uso

- RAG sobre documentacion tecnica larga: con 8.192 tokens de contexto puede indexar secciones completas de manuales o articulos sin fragmentarlos, reduciendo la perdida de coherencia que introduce el chunking.
- Busqueda semantica multilingue: un unico indice sirve consultas en castellano, ingles u otros idiomas, util para bases de conocimiento corporativas con contenido heterogeneo.
- Bases de datos vectoriales con presupuesto de memoria ajustado: el truncado Matryoshka a 128 o 256 dimensiones reduce el almacenamiento entre 6x y 36x respecto a 768 dimensiones, con una caida de calidad declarada moderada.
- Despliegue en CPU sin GPU: las exportaciones ONNX INT8 permiten servir embeddings en entornos con recursos limitados, como funciones serverless o contenedores pequenos.
- Deduplicacion y clusterizacion de corpus: similitud coseno sobre documentos largos para detectar near-duplicates en pipelines de limpieza de datos.
- Primera etapa de un pipeline de recuperacion con reranking: combinado con los rerankers PrismRerank del mismo autor para recuperar candidatos y reordenarlos despues.
- Moderacion y clasificacion semantica por similitud con prototipos, sin necesidad de entrenar un clasificador especifico.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (NDCG@10, recuperacion densa zero-shot sobre corpus completo):

| Modelo | Params | Dim | Ctx max | Sin MS MARCO | BEIR-5 Avg | Mr.TyDi (11 idiomas) | LongDoc-8K | All-7 Avg | MRL 128d All-7 |
|---|---:|---:|---:|:---:|---:|---:|---:|---:|---:|
| all-MiniLM-L6-v2 | 22M | 384 | 256 | Mixto | 41,40 | 23,76 | 59,98 | 41,54 | 37,05 |
| multilingual-e5-small | 118M | 384 | 512 | Mixto | 43,74 | 96,89 | 62,72 | 54,04 | 44,04 |
| BAAI/bge-m3 | 568M | 1024 | 8.192 | No | 45,71 | 97,26 | 72,51 | 56,90 | 45,39 |
| Qwen3-Embedding-0.6B | 600M | 1024 | 32K | Mixto | 51,73 | 92,84 | 66,23 | 59,67 | 54,49 |
| PrismEmbed-Small | 140M | 384 | 8.192 | Si | 36,97 | 89,99 | 70,72 | 49,36 | 46,51 |
| **PrismEmbed-Multilingual** | **307M** | **768** | **8.192** | **Si** | **41,45** | **91,57** | **75,54** | **53,48** | **48,19** |
| PrismEmbed-Large | 395M | 1024 | 8.192 | Si | 43,10 | 76,84 | 70,79 | 51,88 | 48,33 |

Desglose por benchmark de PrismEmbed-Multilingual: SciFact 57,07; NFCorpus 27,55; FiQA 23,38; ArguAna 35,73; TREC-COVID 63,50. En la media global de siete benchmarks queda por debajo de `bge-m3` y `Qwen3-Embedding-0.6B`, y su ventaja se concentra en LongDoc-8K y en el truncado a 128 dimensiones. No se han publicado resultados independientes que verifiquen estas cifras.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 1,3 GB para pesos, mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en FP16/BF16: aproximadamente 0,7 GB de pesos.
- GPU recomendadas: cualquier RTX 3060 o superior para lotes grandes; A100/H100 solo necesarias para alto throughput con lotes muy grandes y contexto de 8K.
- Cabe holgadamente en GPU consumer (RTX 4090, RTX 3060, incluso iGPU con ONNX).
- Despliegue: `sentence-transformers`, `onnxruntime` (FP32/INT8), `text-embeddings-inference`; soporte de vLLM, llama.cpp u Ollama no disponible al no ser un modelo generativo.
- Latencia declarada: 209 ms en CPU INT8 con 4 hilos para 256 tokens. Throughput en GPU no disponible.

## Comparativa con modelos similares

| Criterio | PrismEmbed-Multilingual | BAAI/bge-m3 | Qwen3-Embedding-0.6B |
|---|---|---|---|
| Parametros | 307M | 568M | 600M |
| Dimension | 768 (MRL 128-768) | 1024 | 1024 |
| Contexto | 8.192 | 8.192 | 32K |
| All-7 Avg (autor) | 53,48 | 56,90 | 59,67 |
| LongDoc-8K | 75,54 | 72,51 | 66,23 |
| Entrenado con MS MARCO | No | Si | Mixto |
| Licencia | Apache-2.0 | MIT | Apache-2.0 |
| Madurez ecosistema | Muy baja (27 descargas) | Alta | Alta |

La eleccion depende del caso: PrismEmbed-Multilingual aventaja en documentos largos y en entornos donde el requisito de no usar MS MARCO sea estricto, mientras que `bge-m3` y `Qwen3-Embedding-0.6B` ofrecen mejor rendimiento global declarado, mayor contexto en el caso de Qwen y un ecosistema mucho mas contrastado.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor; no hay evaluacion independiente que los valide.
- El modelo tiene muy poca adopcion (27 descargas, 0 likes), lo que implica escaso soporte comunitario y riesgo de mantenimiento.
- Rendimiento por debajo de alternativas consolidadas en la media BEIR-5 y en Mr.TyDi; su fuerte es el contexto largo, no la recuperacion general.
- El soporte de 1.800+ idiomas es una afirmacion del autor basada en el vocabulario del backbone; la calidad real por idioma no esta documentada, y el castellano no aparece evaluado especificamente.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero los embeddings pueden producir similitudes espurias en dominios alejados de los datos de entrenamiento (mayoritariamente QA, biomedico y retrieval multilingue).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar de forma independiente la procedencia de los datos de entrenamiento si el cumplimiento es critico.
- El truncado Matryoshka a 128 dimensiones degrada la calidad; validar en el dominio propio antes de adoptarlo en produccion.
- No dispone de version GGUF ni integracion con Ollama/llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Multilingual
- Demo CPU ONNX INT8 con explorador Matryoshka: https://huggingface.co/spaces/flintglass/PrismEmbed-Demo
- PrismEmbed-Large: https://huggingface.co/flintglass/PrismEmbed-Large
- PrismEmbed-Small: https://huggingface.co/flintglass/PrismEmbed-Small
- PrismRerank-Large: https://huggingface.co/flintglass/PrismRerank-Large
- PrismRerank-Multilingual: https://huggingface.co/flintglass/PrismRerank-Multilingual
- PrismRerank-Small: https://huggingface.co/flintglass/PrismRerank-Small
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
