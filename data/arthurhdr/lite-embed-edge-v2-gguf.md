# arthurhdr/lite-embed-edge-v2-GGUF

## Resumen

`lite-embed-edge-v2-GGUF` es la suite oficial de cuantizaciones GGUF del modelo de embeddings `arthurhdr/lite-embed-edge-v2`, un encoder XLM-RoBERTa de 27,78 M de parámetros publicado por el usuario arthurhdr bajo licencia Apache-2.0. El modelo está pensado para generación de embeddings de frases (pipeline `sentence-similarity` / `feature-extraction`) en portugués e inglés, con vectores nativos de 384 dimensiones y soporte Matryoshka (MRL) para truncar a 256, 128 o 64 dimensiones.

El problema que resuelve es el de la búsqueda semántica y la recuperación de información en dispositivos con recursos limitados (edge, portátiles, contenedores pequeños, Raspberry Pi y similares): la variante Q4_K_M ocupa 22,22 MiB en disco y el autor reporta una puntuación de 68,97 en su evaluación externa MTEB v2 de 14 subconjuntos, frente a 68,78 de `intfloat/multilingual-e5-small`, que pesa 470 MiB. Es relevante ahora porque combina un encoder multilingüe pt/en muy compacto con cuantización entrenada mediante QAT (Block-32 INT4), de modo que la versión Q4_0 (19,35 MiB) mantiene 68,74 puntos pese a su reducido tamaño.

El checkpoint se deriva de `arthurhdr/lite-embed-edge-v2` y declara como modelos base relacionados `BAAI/bge-m3`, `Qwen/Qwen3-Embedding-0.6B` e `intfloat/multilingual-e5-small`. El repositorio incluye además manifiestos con checksums SHA-256 y auditorías de 95 sondas en `gguf_manifest.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLMRobertaModel), mean pooling y normalización L2 |
| Parametros totales | 27.782.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q4_0 (GGUF) |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors y ONNX FP32 en el modelo base, no en este repo) |
| Dimension de embedding | 384 nativa; MRL a 256, 128 y 64 |
| Tamano en disco | 54,08 MiB (F16), 29,47 MiB (Q8_0), 22,22 MiB (Q4_K_M), 19,35 MiB (Q4_0) |
| Librerias compatibles | llama.cpp, Ollama, LM Studio |
| Tarea | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa (`XLMRobertaModel`) con `hidden_size=384`, pooling por media y normalización L2 de la salida. Incorpora Matryoshka Representation Learning con dimensiones truncables a 64, 128, 256 y 384; el truncado se realiza en cliente tomando los primeros `d` componentes y renormalizando (`v[:d] / max(||v[:d]||_2, 1e-12)`). El tokenizador es Unigram (`sentencepiece.bpe.model`) y el autor declara paridad exacta de token-IDs al 100 % entre `llama.cpp` y el `tokenizer.json` de Hugging Face, incluidos diacríticos portugueses.

El entrenamiento incluye cuantización consciente de cuantización (QAT) con `FakeQuantBlock4BitSTE` y `block_size=32`, lo que explica que la rejilla de Q4_0 (bloques de 32) coincida con el entrenamiento y que el modelo cuantizado Q4_0 conserve casi toda la precisión. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO (en un modelo de embeddings no son habituales).

## Capacidades

- Generación de embeddings de frases y documentos con normalización L2 y pooling por media.
- Similitud semántica y recuperación de información en portugués e inglés.
- Matryoshka Representation Learning: truncado de 384 a 256, 128 o 64 dimensiones con pérdida mínima reportada (-0,92 a -1,13 puntos MTEB en Q4_K_M).
- Convención de prompts estilo E5: prefijo `"query: "` para consultas y `"passage: "` para pasajes.
- Compatible con endpoints OpenAI `/v1/embeddings` mediante `llama-server` y con la API `/api/embed` de Ollama.
- No es un modelo generativo: no hace chat, no soporta tool calling ni agentes, no tiene modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica en aplicaciones de escritorio o móviles: con 19-22 MiB de modelo y un pico de RSS de 65-71 MiB, puede embeberse en instaladores y ejecutar búsqueda por significado sin conexión.
- Recuperación documental bilingüe pt↔EN: los 87,29 puntos reportados en los subconjuntos XL PT↔EN lo hacen apto para búsqueda cruzada entre consultas en portugués y documentos en inglés.
- RAG en dispositivos edge: el tamaño y la API compatible con OpenAI permiten levantar un servidor de embeddings local con `llama-server --embedding` integrado en un pipeline ligero.
- Deduplicación de contenidos y detección de duplicados: similitud coseno sobre embeddings de 128 dimensiones (MRL) para ahorrar memoria en índices vectoriales.
- Clasificación de textos y filtrado de spam: embeddings como características de entrada en clasificadores ligeros con la convención `query:`/`passage:`.
- Indexación de catálogos y motores de búsqueda de bajo coste: el truncado a 64 dimensiones reduce el almacenamiento a una cuarta parte con una caída de 4,8-4,9 puntos MTEB frente a 384d.
- Evaluación y benchmarking local: al incluir manifiesto con checksums SHA-256 y auditorías, sirve como referencia reproducible para validar cuantizaciones GGUF.

## Benchmarks y rendimiento

Datos reportados por el autor en su evaluación MTEB v2 (14 subconjuntos oficiales PT/EN/XL/BEIR, `mteb==2.28.16`):

| Modelo / cuantización | Disco | PT Avg (6) | XL PT↔EN (2) | EN BEIR (3) | Overall (14) | MTEB 128d MRL |
|---|---|---|---|---|---|---|
| lite-embed-edge-v2 F16 | 54,08 MiB | 71,73 | 87,29 | 46,32 | 69,04 | 67,91 |
| lite-embed-edge-v2 Q8_0 | 29,47 MiB | 71,67 | 87,21 | no disponible | 69,01 | 67,90 |
| lite-embed-edge-v2 Q4_K_M | 22,22 MiB | no disponible | no disponible | no disponible | 68,97 | 68,05 |
| lite-embed-edge-v2 Q4_0 | 19,35 MiB | no disponible | no disponible | no disponible | 68,74 | 67,64 |
| multilingual-e5-small (referencia) | 470 MiB | no disponible | no disponible | no disponible | 68,78 | no disponible |
| ibm-granite/granite-embedding-107m-multilingual (referencia) | 217,6 MiB | no disponible | no disponible | no disponible | no disponible | 67,26 |
| paraphrase-multilingual-MiniLM-L12-v2 (referencia) | 476,4 MiB | no disponible | no disponible | no disponible | no disponible | 62,27 (64d) |

Otras métricas reportadas: `mean_cosine` frente a ONNX FP32 de 0,998161 (F16), 0,997853 (Q8_0), 0,994488 (Q4_K_M) y 0,977307 (Q4_0); pico de RSS con 1 hilo de 93,7/71,2/65,2/70,7 MiB; latencia p50 en caliente con 1 hilo de 27,4/22,0/24,5/18,7 ms; retención interna de 720 muestras del 95,02/95,04/95,08/95,22 %. Q4_0 obtiene la puntuación más alta en `NanoMSMARCO_pt` (55,48). No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MiB para inferencia; el pico de RSS con un hilo reportado es de 65,2 MiB (Q4_K_M) a 93,7 MiB (F16).
- GPU recomendadas: no requiere GPU; puede ejecutarse íntegramente en CPU x86 o ARM. En caso de acelerar, cualquier GPU consumer (GTX/RTX) o acelerador es suficiente por el tamaño del modelo.
- Cabe en cualquier GPU consumer, e incluso en dispositivos sin GPU (Raspberry Pi, móviles con llama.cpp o vía servicios embebidos).
- Opciones de despliegue: `llama-server --embedding --pooling mean --embd-normalize 2`, Ollama (`ollama pull hf.co/arthurhdr/lite-embed-edge-v2-GGUF:Q4_K_M`), LM Studio y llama.cpp CLI.
- Latencia y throughput: p50 en caliente con 1 hilo de 18,7 ms (Q4_0), 22,0 ms (Q8_0), 24,5 ms (Q4_K_M) y 27,4 ms (F16). No se reporta throughput batching.

## Comparativa con modelos similares

| Modelo | Parametros | Disco | Contexto | MTEB-14 (384d) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lite-embed-edge-v2-GGUF Q4_K_M | 27,8 M | 22,22 MiB | no disponible | 68,97 | Apache-2.0 | GGUF en HF, Ollama, llama.cpp |
| intfloat/multilingual-e5-small | no disponible | 470 MiB | no disponible | 68,78 | MIT (referencia) | Safetensors/ONNX en HF |
| ibm-granite/granite-embedding-107m-multilingual | 107 M | 217,6 MiB | no disponible | 67,26 (128d MRL) | Apache-2.0 (referencia) | HF |
| paraphrase-multilingual-MiniLM-L12-v2 | 117,6 M (referencia) | 476,4 MiB | no disponible | 62,27 (64d) | Apache-2.0 (referencia) | HF |

El modelo destaca por tamaño (21,2 veces menor que e5-small según el autor) y mantiene ventaja incluso truncado a 128d frente a Granite 107m y MiniLM. No se dispone de comparativa directa frente a otros encoders multilingües más recientes.

## Limitaciones y advertencias

- Solo portugués e inglés declarados: la calidad en otros idiomas, incluido el castellano, no está verificada ni reportada.
- No es un modelo generativo: no responde a instrucciones, no genera texto y no soporta razonamiento, agentes ni tool calling.
- Los benchmarks MTEB son evaluaciones propias del autor (14 subconjuntos, `mteb==2.28.16`); conviene reproducirlas antes de adoptar el modelo en producción.
- La convención de prefijos `query:` / `passage:` es necesaria para obtener el rendimiento reportado; su omisión degrada la precisión en recuperación y STS.
- La cuantización Q4_0 pierde más similitud coseno bruta frente a FP32 (0,977) que Q4_K_M (0,994), aunque la métrica MTEB apenas cambia; en dominios muy sensibles a la precisión numérica, usar Q8_0 o F16.
- El truncado MRL requiere renormalización L2 tras cortar la dimensión; olvidarlo distorsiona las similitudes coseno.
- La información sobre longitud de contexto y datos de entrenamiento no está disponible, lo que dificulta estimar el comportamiento con documentos muy largos.
- Licencia Apache-2.0: permite uso comercial sin restricciones especiales, pero exige mantener avisos de licencia y atribución.

## Enlaces

- Repositorio GGUF: https://huggingface.co/arthurhdr/lite-embed-edge-v2-GGUF
- Modelo base: https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Modelo base relacionado: https://huggingface.co/BAAI/bge-m3
- Modelo base relacionado: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo base relacionado: https://huggingface.co/intfloat/multilingual-e5-small
- Comparativa referenciada: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Tarea MTEB: https://github.com/embeddings-benchmark/mteb
- llama.cpp: https://github.com/ggml-org/llama.cpp
