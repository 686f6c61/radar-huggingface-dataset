# local-inference-lab/bge-reranker-v2-m3-FLARE

## Resumen

bge-reranker-v2-m3-FLARE es una compilación optimizada del cross-encoder multilingüe BAAI/bge-reranker-v2-m3, publicada por local-inference-lab bajo licencia Apache 2.0. El modelo original es un XLM-RoBERTa-Large de 24 capas (hidden=1024, 16 cabezas, intermedio=4096, vocabulario=250.002) especializado en reordenar documentos por relevancia frente a una consulta, con una ventana de hasta 8.192 tokens por par query-documento.

La contribución de esta variante es empaquetar los pesos originales sin pérdida (100 % BF16) en un núcleo `GraphOperation::ENCODE` de HyperFlare para GPU Blackwell SM120, eliminando el estado KV y la sobrecarga del runtime Python. El resultado es un servidor compatible con los endpoints `POST /v1/rerank` y `POST /rerank` de Cohere y vLLM que ocupa 1,55 GiB de VRAM y alcanza hasta 473.013 tokens por segundo en una RTX PRO 6000 Blackwell.

Es relevante ahora porque demuestra que un reranker denso de calidad de producción puede servirse con latencia de milisegundos y huella mínima en una única GPU, lo que facilita pipelines RAG end-to-end (junto al embedder companion bge-m3-FLARE) sin sacrificar precisión frente a PyTorch BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder XLM-RoBERTa-Large (24 capas, hidden 1024, 16 cabezas, intermediate 4096) con cabeza de clasificación fusionada y sigmoide en FP32 |
| Parámetros totales | no disponible (checkpoint base de XLM-RoBERTa-Large; el repo pesa 1,2 GB en BF16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens; `packed_tokens <= 16.384`; concurrencia máxima 64 |
| Tipos de cuantización | BF16 sin pérdida (build `gb202` publicado); rebuild opcional `--online-mxfp8` (Pearson 0,99992, 1,29 GiB) |
| Idiomas soportados | no disponible (etiquetas y ficha sin lista explícita; el modelo base es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Payloads firmados específicos de Flare para SM120 (no se documentan safetensors ni GGUF en la ficha) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa-Large con 24 capas, dimensión oculta 1024, 16 cabezas de atención, capa intermedia de 4096 y vocabulario de 250.002 tokens. Sobre el encoder se aplica una cabeza de clasificación que produce una única puntuación por par query-documento mediante `sigmoid(out_proj(tanh(dense(cls))))`, calculada en un kernel CuTe-DSL en FP32 con memoria compartida (unos 18 µs para N=64) y capturada dentro de CUDA graphs. El formato de entrada replica exactamente el framing de Hugging Face (`<s> query </s></s> doc </s>`), gestionado de forma declarativa por `EncodeFrontendContract`.

No se publican datos sobre el entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO): la información disponible no lo detalla. La innovación de esta variante es de despliegue: un runtime sin estado KV (0 páginas KV, 0 filas de estado de continuación), 21 buckets de CUDA graph que cubren desde N=1 hasta N=64, y cuatro payloads firmados. La ficha reporta paridad verificada con PyTorch BF16 sobre 13 pares (incluido un documento de ~4.000 tokens): correlación de Pearson 0,99998, Spearman 0,9945, MAE 0,00060 y top-3 idéntico.

## Capacidades

- Reordenación (reranking) de documentos por relevancia frente a una consulta, con puntuación sigmoide en el rango [0, 1].
- Cross-encoder de pares query-documento en modo stateless, sin caché KV.
- Ventana de hasta 8.192 tokens por par, apta para documentos largos y fragmentos RAG extensos.
- Capacidad multilingüe heredada del modelo base XLM-RoBERTa-Large (la ficha no enumera los idiomas concretos).
- Cabecera de clasificación fusionada en FP32 dentro del propio grafo CUDA.
- Servicio HTTP con API compatible con Cohere y vLLM: `POST /v1/rerank` y `POST /rerank`.
- Empaquetado por lotes automático con 21 buckets de CUDA graph (N=1 a N=64).
- Integración con el embedder companion `local-inference-lab/bge-m3-FLARE` para un stack RAG nativo end-to-end.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reordenación en pipelines RAG: tras recuperar candidates con un retriever denso o BM25, se envían los N documentos al endpoint `/v1/rerank` para reordenarlos por la probabilidad de relevancia; el límite de 8.192 tokens permite pasar fragmentos largos sin trocearlos y las latencias de ~13 ms para N=20 son compatibles con búsqueda interactiva.
- Búsqueda semántica de baja latencia: con 2,01 ms de latencia para N=1 (149k tok/s) sobre HTTP, el modelo puede emplearse en autocompletado o búsqueda empresarial con requisitos interactivos estrictos.
- Stack RAG completo empaquetado en una sola GPU: combinado con `bge-m3-FLARE` (embeddings) sobre el mismo runtime Flare, los dos componentes ocupan ~3,1 GiB de VRAM totales, lo que permite desplegar un pipeline de recuperación y reranking en una única tarjeta Blackwell.
- Clasificación de relevancia de documentación técnica o código: la paridad frente a PyTorch BF16 (Pearson 0,99998, MAE 0,00060) mantiene el ranking idéntico en código, multilingüe y documentos de ~4.000 tokens, escenario habitual en asistentes de documentación.
- Reordenación de respuesta a gran concurrencia: con `max_concurrency = 64` y hasta 473.013 tok/s en C=8 × N=64, puede atender servicios multi-tenant donde varios usuarios envían lotes de documentos simultáneamente.
- Filtrado de candidatos en motores de búsqueda o bases documentales: dada su salida en [0, 1], el score permite aplicar un umbral para descartar documentos irrelevantes antes de pasarlos a un modelo generador, reduciendo coste y alucinaciones.

## Benchmarks y rendimiento

Datos medidos por HTTP (`POST /v1/rerank`, ~300 tokens/pair) en una NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB), frente a PyTorch BF16:

| Variante | VRAM residente | Paridad vs PyTorch BF16 (13 pares, incl. doc 4K) | Latencia N=1 | Rerank RAG N=20 | Lote N=64 | Pico C=8 × N=64 |
|---|---:|---|---:|---:|---:|---:|
| Lossless BF16 (`gb202`, publicada) | 1,55 GiB | Pearson 0,99998, Spearman 0,9945, MAE 0,00060, top-3 exacto | 2,01 ms (149k tok/s) | 13,00 ms (462k tok/s) | 44,25 ms (434k tok/s) | 473.013 tok/s (24,6 req/s) |
| `--online-mxfp8` (rebuild opcional) | 1,29 GiB | Pearson 0,99992, Spearman 0,9890, MAE 0,00158, top-3 exacto | 1,83 ms (164k tok/s) | 9,96 ms (603k tok/s) | 30,49 ms (630k tok/s) | 693.920 tok/s (36,1 req/s) |

Suite FLARE SM120 de recuperación (build BF16 sin pérdida):

| Modelo | Tarea / endpoint | Licencia | VRAM | Paridad vs PyTorch BF16 | Latencia BS=1 | Pico C=8 × 64 |
|---|---|---|---:|---|---:|---:|
| bge-m3-FLARE | Embeddings densos (`/v1/embeddings`) | MIT | 1,53 GiB | cos 0,99990 (0,99970 @ 4K) | 2,27 ms | 445.411 tok/s |
| bge-reranker-v2-m3-FLARE | Cross-encoder rerank (`/v1/rerank`, `/rerank`) | Apache 2.0 | 1,55 GiB | Pearson 0,99998, MAE 0,00060 | 2,01 ms | 473.013 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM necesaria: 1,55 GiB para el build BF16 (1,13 GiB de pesos + 0,43 GiB de scratch compartido, 21 CUDA graphs y 4 payloads firmados); 1,29 GiB para el rebuild opcional con MXFP8 en línea.
- GPU soportadas: los kernels están compilados específicamente para arquitectura NVIDIA Blackwell SM120 (la validación se hizo en RTX PRO 6000 Blackwell de 96 GB). No se documenta soporte para A100, H100, RTX 4090 ni otras arquitecturas.
- Contexto máximo: 8.192 tokens por par; `packed_tokens <= 16.384`; concurrencia máxima 64.
- Cabe en GPU consumer: no disponible en la información proporcionada; la variante SM120 es una tarjeta profesional/datacenter Blackwell, no se mencionan consumidores compatibles.
- Despliegue: HyperFlare con `GraphOperation::ENCODE` y la corrección `EncodeRuntime::wait()` (PR NVIDIA/hyperflare-inference#1563, posterior a v0.8.0 / nightly). Se ofrecen CLI nativa (`flare run local-inference-lab/bge-reranker-v2-m3-FLARE --port 8081`) y un contenedor Docker `ghcr.io/local-inference-lab/flare:nightly`.
- Latencia y throughput: 2,01 ms en N=1 (149k tok/s), 13,00 ms en N=20 (462k tok/s), 44,25 ms en N=64 (434k tok/s) y pico de 473.013 tok/s en concurrencia C=8 × N=64. El head fusionado en FP32 consume ~18 µs para N=64.
- No se documentan opciones de despliegue basadas en vLLM, llama.cpp, Ollama ni TGI; solo el runtime HyperFlare y el servidor HTTP compatible a nivel de API.

## Comparativa con modelos similares

| Modelo | Arquitectura / tipo | Contexto | Licencia | VRAM | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|---|
| bge-reranker-v2-m3-FLARE (esta variante) | Cross-encoder XLM-RoBERTa-Large, BF16 SM120 | 8.192 tokens | Apache 2.0 | 1,55 GiB | Pearson 0,99998 vs PyTorch BF16; 473k tok/s en RTX PRO 6000 | Hugging Face y runtime HyperFlare |
| BAAI/bge-reranker-v2-m3 | Cross-encoder XLM-RoBERTa-Large, BF16 original | no detallado en la ficha | Apache 2.0 | no disponible | Referencia de paridad (Sin datos de throughput en esta ficha) | Hugging Face |
| local-inference-lab/bge-m3-FLARE | Embedder denso, BF16 SM120 | no disponible | MIT | 1,53 GiB | cos 0,99990 vs PyTorch BF16; 445k tok/s | Hugging Face |

No hay datos de otros rerankers estándar (Cohere Rerank, mxbai-rerank, jina-reranker) en la información proporcionada; no es posible comparar rendimiento frente a ellos con cifras.

## Limitaciones y advertencias

- El modelo es un cross-encoder de clasificación de pares: no genera texto, no soporta prompts de sistema, tool calling ni razonamiento multi-paso.
- Dependencia de hardware muy específica: los kernels están compilados para SM120 (Blackwell gb202); no se documenta su funcionamiento en generaciones anteriores (Ampere, Hopper, Ada) ni en GPU de consumidor.
- Requiere una versión de HyperFlare posterior a v0.8.0 (con la corrección en NVIDIA/hyperflare-inference#1563); versiones anteriores no cargarán correctamente el núcleo de codificación.
- Longitud máxima de 8.192 tokens por par; los documentos más largos deben truncarse o particionarse, con posible pérdida de contexto relevante.
- La lista de idiomas soportados no está publicada en la ficha; la multilingüicidad se hereda del modelo base pero no se detalla su cobertura ni calidad por idioma.
- No se han publicado métricas de benchmarks estándar (MTEB, BEIR, etc.); la paridad se ha verificado solo frente a PyTorch BF16 en 13 pares de prueba, lo que no garantiza comportamiento equivalente en dominios muy especializados.
- Riesgo de sesgo y de falsos positivos en la puntuación sigmoide: al ser un clasificador, la calibración depende del dominio y no se documentan análisis de robustez frente a consultas adversariales o ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue está limitado por la disponibilidad del runtime HyperFlare y de hardware SM120.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/bge-reranker-v2-m3-FLARE
- Modelo base BAAI/bge-reranker-v2-m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Embedder companion bge-m3-FLARE: https://huggingface.co/local-inference-lab/bge-m3-FLARE
- PR NVIDIA/hyperflare-inference#1563: https://github.com/NVIDIA/hyperflare-inference/pull/1563
- Imagen Docker: ghcr.io/local-inference-lab/flare:nightly
