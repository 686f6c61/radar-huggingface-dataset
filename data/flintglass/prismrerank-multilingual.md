# flintglass/PrismRerank-Multilingual

## Resumen

PrismRerank-Multilingual es un reranker de tipo cross-encoder desarrollado por flintglass, construido sobre el backbone `jhu-clsp/mmBERT-base` (307 millones de parametros). Su funcion es reordenar documentos recuperados en pipelines de RAG (Retrieval-Augmented Generation) y busqueda semantica, asignando una puntuacion de relevancia a cada par consulta-documento. Su propuesta diferencial es que se entrena exclusivamente con datos de licencia permisiva, sin usar MS MARCO, lo que lo convierte en una opcion comercialmente segura bajo licencia Apache-2.0.

El modelo maneja una ventana de contexto de 8.192 tokens de forma nativa (RoPE) y declara soporte para mas de 1.800 idiomas, gracias al vocabulario de 256K tokens del backbone mmBERT. Compite directamente con rerankers mas grandes como `BAAI/bge-reranker-v2-m3` (568M) o `Qwen3-Reranker-0.6B` (600M), a los que supera en algunos benchmarks multilingues y de contexto largo segun los datos del autor.

Es relevante ahora porque la mayoria de rerankers populares dependen de MS MARCO, cuya licencia restringe el uso comercial. PrismRerank ofrece una alternativa Apache-2.0 con pesos ONNX pre-exportados (FP32 e INT8) pensados para despliegue en produccion, incluida inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (backbone `jhu-clsp/mmBERT-base`, ModernBERT) |
| Parametros totales | 307.531.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8 (per-channel QUInt8); compatible con cuantizacion via transformers |
| Idiomas soportados | 1.800+ idiomas (declarado), con `en` y `multilingual` como etiquetas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe conjuntamente la consulta y el documento y produce una puntuacion de relevancia mediante atencion cruzada completa, en lugar de comparar embeddings independientes como hacen los bi-encoders. Se apoya en mmBERT-base, un transformer de la familia ModernBERT con vocabulario de 256K tokens y atencion con RoPE que permite contexto de 8.192 tokens. El resultado es una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) que emite un score por par.

El entrenamiento se realizo sobre 105.558 grupos de 8 documentos (844.464 pares consulta-documento) procedentes exclusivamente de datasets de licencia permisiva: `allenai/gooaq` (Apache-2.0), `miracl/miracl` (Apache-2.0), `castorini/mr-tydi` (Apache-2.0), `qiaojin/PubMedQA` (MIT), `ServiceNow/repliqa` (CC-BY-4.0) y `Shitao/MLDR` (MIT). La destilacion se hizo con logits suaves de `Qwen/Qwen3-Reranker-4B` (Apache-2.0), y los datos se deduplicaron con SHA-256 contra los siete benchmarks de evaluacion para garantizar una evaluacion zero-shot. No se empleo MS MARCO en ninguna fase.

## Capacidades

- Reordenacion de documentos (reranking) en pipelines de recuperacion y RAG, con salida de una puntuacion de relevancia por par consulta-documento.
- Procesamiento de pares largos de hasta 8.192 tokens, adecuado para documentos extensos o fragmentos con mucho contexto.
- Cobertura multilingue declarada de mas de 1.800 idiomas, con evaluacion especifica en 11 idiomas via Mr.TyDi.
- Funcionamiento como cross-encoder de clasificacion de texto (`text-ranking`, `text-classification`).
- Despliegue en CPU mediante ONNX INT8 con latencia declarada de 139 ms por par de 256 tokens a 4 hilos.
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo; su rol es puntuar y ordenar.

## Casos de uso

- RAG sobre documentacion corporativa: se usa como segunda etapa tras un retriever bi-encoder para reordenar los candidatos recuperados y elevar la precision de los fragmentos que se pasan al LLM generador, aprovechando su contexto de 8.192 tokens para fragmentos largos.
- Busqueda multilingue en catalogo: al cubrir mas de 1.800 idiomas, permite reordenar resultados de consultas en distintos idiomas sobre un mismo corpus sin desplegar un reranker por lengua.
- Atencion al cliente con base de conocimiento: reordena articulos de ayuda y FAQ recuperados antes de que el modelo generativo componga la respuesta, reduciendo respuestas basadas en pasajes irrelevantes.
- Recuperacion biomedica y cientifica: entrenado con PubMedQA, es adecuado para reordenar pasajes de literatura cientifica en herramientas de revision o asistencia a investigadores.
- Busqueda en documentos largos (needle-in-haystack): su contexto de 8K y el entrenamiento con Repliqa y MLDR lo hacen util para localizar informacion dentro de informes o contratos extensos.
- Despliegue en entornos con CPU o GPUs modestas: los pesos ONNX INT8 (901 MB) permiten servir el reranker en infraestructura sin GPU, con latencia de decimas de segundo por par, util para APIs de bajo coste.
- Filtrado previo en pipelines de moderacion o deduplicacion semantica: la puntuacion de relevancia puede usarse para descartar candidatos poco relacionados antes de etapas costosas.

## Benchmarks y rendimiento

Datos publicados por el autor (NDCG@10, evaluacion zero-shot sobre 2.498 consultas; `max_length=4096` para modelos de contexto largo y 512 nativo para `mxbai-rerank-large-v1`):

| Modelo | Parametros | Contexto | Idiomas | Sin MS MARCO | BEIR-4 RAG Avg | Mr.TyDi (11 idiomas) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|:---:|---:|---:|---:|---:|
| BM25 | — | infinito | cualquiera | Si | 45,75 | 24,36 | 18,13 | 36,95 |
| mxbai-rerank-large-v1 | 435M | 512 | EN | No | 58,30 | 95,05 | 83,57 | 61,15 |
| BAAI/bge-reranker-v2-m3 | 568M | 8.192 | 100+ | No | 56,19 | 99,73 | 98,00 | 66,72 |
| Qwen3-Reranker-0.6B | 600M | 32K | 100+ | Mixto | 58,64 | 97,99 | 91,72 | 67,62 |
| PrismRerank-Small | 140M | 8.192 | 1.800+ | Si | 55,16 | 98,23 | 97,39 | 62,57 |
| **PrismRerank-Multilingual** | **307M** | **8.192** | **1.800+** | **Si** | **55,05** | **98,37** | **97,91** | **63,30** |
| PrismRerank-Large | 395M | 8.192 | EN+ | Si | 57,71 | 97,16 | 97,09 | 63,57 |

El autor declara ademas una mejora de throughput en GPU de 3,4x frente a Qwen3-Reranker-0.6B y un resultado en TREC-COVID de 77,85 frente a 77,60 de bge-reranker-v2-m3. En ArguAna el modelo obtiene 26,66, por debajo de los rerankers entrenados con MS MARCO, algo que el autor atribuye a la ausencia de ajuste en recuperacion de contraargumentos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6-1,2 GB en FP16/BF16 para los pesos (307M parametros); el repo completo ocupa 2,8 GB incluyendo ONNX.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; A100, H100 o L40S para alto throughput en produccion; RTX 4090 y RTX 3090 sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con cuantizacion.
- Despliegue: transformers (PyTorch), ONNX Runtime (FP32 e INT8), Text Embeddings Inference, y servidores compatibles con endpoints; no requiere vLLM por ser un cross-encoder de clasificacion.
- Latencia: 139 ms por par de 256 tokens en CPU a 4 hilos con ONNX INT8, segun el autor. El throughput en GPU no se detalla numericamente mas alla de la comparacion relativa de 3,4x frente a Qwen3-Reranker-0.6B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso comercial | All-7 Avg (NDCG@10) |
|---|---:|---:|---|---:|---:|
| **PrismRerank-Multilingual** | 307M | 8.192 | Apache-2.0 | Si (sin MS MARCO) | 63,30 |
| BAAI/bge-reranker-v2-m3 | 568M | 8.192 | Apache-2.0 pero entrenado con MS MARCO | Restringido por MS MARCO | 66,72 |
| Qwen3-Reranker-0.6B | 600M | 32K | Apache-2.0 (datos mixtos) | Parcial | 67,62 |
| mxbai-rerank-large-v1 | 435M | 512 | No comercial | No | 61,15 |

PrismRerank-Multilingual ofrece el mejor equilibrio declarado entre cobertura multilingue, contexto largo y seguridad de licencia, aunque queda por debajo en la media global de siete benchmarks frente a bge-reranker-v2-m3 y Qwen3-Reranker-0.6B, que son mas grandes y usan MS MARCO.

## Limitaciones y advertencias

- Rendimiento inferior en ArguAna (26,66) frente a rerankers entrenados con MS MARCO; no es adecuado para recuperacion de contraargumentos sin ajuste adicional.
- Los benchmarks son autoinformados por el autor; no hay verificacion independiente publicada en la informacion disponible.
- Las cifras de "1.800+ idiomas" provienen de la cobertura del vocabulario del backbone, no de una evaluacion exhaustiva; la validacion real se limita a 11 idiomas en Mr.TyDi y 13 en MLDR.
- Riesgo de alucinacion no aplica directamente al ser un modelo de puntuacion, pero sus scores pueden ser poco calibrados fuera de las distribuciones de entrenamiento.
- Sesgos potenciales heredados de los datasets de origen (PubMedQA, MIRACL, etc.) y del modelo profesor Qwen3-Reranker-4B usado en destilacion.
- No es un modelo generativo: no puede sustituir a un LLM en tareas de respuesta, solo reordenar candidatos.
- El repo tiene muy pocas descargas (25) y ningun like en el momento de la consulta, lo que implica escasa validacion por la comunidad.
- La licencia Apache-2.0 cubre los pesos, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo con fines especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-Multilingual
- Demo en CPU (ONNX INT8): https://huggingface.co/spaces/flintglass/PrismRerank-Demo
- PrismRerank-Large: https://huggingface.co/flintglass/PrismRerank-Large
- PrismRerank-Small: https://huggingface.co/flintglass/PrismRerank-Small
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo profesor Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
