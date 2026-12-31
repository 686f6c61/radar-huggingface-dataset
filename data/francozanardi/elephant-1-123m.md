# francozanardi/elephant-1-123m

## Resumen

Elephant-1 123M es un modelo de lenguaje de 123,5 millones de parámetros desarrollado por francozanardi y publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo diferencial es una ventana de contexto validada de 1.048.576 tokens (1M) con un coste de caché KV de solo 512 bytes por token en bf16 (513,1 MiB medidos a 1M de tokens), entre 24 y 64 veces menor que el de modelos pequeños con GQA o arquitecturas híbridas estándar. Se entrenó desde cero con un presupuesto de preentrenamiento de solo 8.000 millones de tokens, entre 250 y 4.500 veces menos que SmolLM2-135M, LFM2.5-350M o Qwen3.5-0.8B.

El modelo está orientado a memoria de contexto largo, recuperación de información (retrieval) y extracción estructurada guiada por esquemas, no a conocimiento general ni a razonamiento complejo. Emplea una arquitectura híbrida denominada Deep KV-Share, con 12 capas, dimensión 768 y 6 cabezas de atención de 128 dimensiones, en la que una única capa escribe una cabeza KV NoPE de 1×128 que otras capas leen posteriormente. Incluye exportaciones ONNX verificadas (INT8 y FP16) y una demo ejecutable en navegador con WebGPU y respaldo en CPU.

Su relevancia actual radica en que demuestra que es posible alcanzar un contexto de 1M tokens con calidad competitiva en tareas NIAH y RULER con un modelo de 123,5M de parámetros y un presupuesto de entrenamiento muy reducido, lo que lo hace desplegable en hardware de consumo y en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Deep KV-Share, 12 capas, d=768, 6 cabezas Q × 128 |
| Parametros totales | 123.518.976 (~85M no pertenecientes a embeddings; vocabulario GPT-2 BPE de 50.257) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (validada) |
| Tipos de cuantizacion | ONNX INT8 dinámico (168,5 MB), ONNX FP16 (309,4 MB), safetensors en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (q8 y fp16) |

## Arquitectura y entrenamiento

Elephant-1 es un transformer de 12 capas con dimensión 768 y 6 cabezas de consulta de 128 dimensiones. La innovación central es Deep KV-Share: la capa L06 escribe una única cabeza KV NoPE de 1×128 (512 bytes por token en bf16) en un par KV global (`past_k_gl`, `past_v_gl`), y las capas L08 y L11 leen esa misma caché. El resto de capas combina ventanas deslizantes SW(256), memoria multicapa MC(4), capas MLP y lecturas globales GL_READ. Esta disposición reduce el coste de caché creciente a 512 bytes por token (513,1 MiB medidos a 1M de tokens). Por encima de 32k tokens, la técnica HyPE aplica un escalado logarítmico de consultas (beta=0,30, base_len=16.384) para evitar la dilución de entropía en softmax sin añadir parámetros.

El preentrenamiento se realizó desde cero con 8.000 millones de tokens. La model card no detalla la composición del dataset ni si se aplicaron fases de RLHF o DPO. El repositorio incluye exportaciones ONNX verificadas con paridad numérica: q8 (cuantización dinámica INT8) y fp16 (pesos FP16 con norma, RoPE y HyPE en FP32). El grafo ONNX expone un único par KV global creciente y búferes fijos O(1) para SW(256) y MC(4). El modelo incorpora prefill troceado (chunked prefill) y telemetría de caché KV en `generate_long`, con chunk_size configurable (16.384 en el ejemplo de la model card).

## Capacidades

- Generación de texto en inglés con contexto extremadamente largo (hasta 1.048.576 tokens).
- Recuperación de agujas en pajar (NIAH) con alta precisión: 100,0% en niah_single_1 y 88,12% de media en 4-NIAH a 1M de tokens.
- Razonamiento sobre documentos largos en tareas RULER (63,75% a 4k y 61,84% a 16k en la versión 13/13) con plantillas originales del benchmark.
- Extracción estructurada guiada por esquemas: F1 de 34,2% en modo libre y 59,7% con restricciones de gramática (XGrammar) en conversión documento→JSON a 128k.
- Decodificación con caché KV comprimida (512 bytes/token), lo que permite manejar contextos de 1M con memoria reducida.
- Exportaciones ONNX para despliegue en navegador con WebGPU y respaldo WASM/CPU.
- Decodificación especulativa: no disponible.

## Casos de uso

- Recuperación de información en corpus extensos: el modelo localiza datos concretos dentro de documentos de hasta 1M tokens con una aguja por consulta, gracias a su ventana validada y a la precisión de 100,0% en niah_single_1 a 1M.
- Extracción estructurada de documentos largos: convertir documentos de 32k–128k tokens a JSON mediante XGrammar, escenario donde el modelo obtiene 59,7% de F1 y supera a modelos más grandes en ese rango de longitud.
- Analítica de registros (logs) y trazas: procesar ficheros de trazas de cientos de miles de tokens para extraer campos clave, aprovechando la caché KV de 512 bytes por token que permite mantener el contexto completo en memoria reducida.
- Búsqueda de agujas múltiples en contratos o expedientes: localizar varias claves simultáneamente (niah_multikey_1 con 95,0% a 1M) en documentos legales o administrativos.
- Aplicaciones en el navegador: inferencia local con WebGPU menggunakan el export ONNX INT8 de 168,5 MB, adecuada para herramientas web que necesitan análisis de texto largo sin enviar datos a servidores.
- Indexación y perfilado de dataset en pipelines de datos: escanear documentos extensos para etiquetar o validar campos con una ventana de 1M y un modelo pequeño desplegable en una sola GPU de consumo.
- Evaluación de memoria de contexto en investigación: servir como referencia reproducible para estudiar extrapolación de contexto con un presupuesto de entrenamiento de 8B tokens.

## Benchmarks y rendimiento

Tabla de extrapolación 4k → 1.048.576 tokens (lm-eval 0.4.13, N por tarea indicado; hasta 32k con beta=0, desde 64k con HyPE beta=0,30 y base_len=16.384):

| Longitud | N/tarea | s1 | s2 | mk1 | mv | 4-NIAH medio | Caché KV |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4k | 100 | 100,0% | 100,0% | 94,0% | 64,75% | 89,69% | 2,0 MiB |
| 16k | 100 | 100,0% | 100,0% | 97,0% | 61,50% | 89,63% | 8,0 MiB |
| 32k | 50 | 96,0% | 94,0% | 90,0% | 57,00% | 84,25% | 16,0 MiB |
| 64k | 50 | 94,0% | 94,0% | 94,0% | 59,50% | 85,38% | 32,0 MiB |
| 128k | 50 | 94,0% | 98,0% | 92,0% | 62,50% | 86,62% | 64,0 MiB |
| 256k | 30 | 96,7% | 96,7% | 100,0% | 63,33% | 89,17% | 128,0 MiB |
| 512k | 20 | 100,0% | 95,0% | 95,0% | 61,25% | 87,81% | 256,0 MiB |
| 1M (1.048.576) | 20 | 100,0% | 95,0% | 95,0% | 62,50% | 88,12% | 513,1 MiB |

Comparativa con modelos pequeños open source (fuente: model card, medido con lm-eval 0.4.13):

| Modelo | Parámetros | Preentrenamiento | 6-BM Lang | RULER 13/13 @4k | RULER 13/13 @16k | RULER 4-NIAH @128k | Doc→JSON @128k F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Elephant-1 | 123,5M | 8B | 42,42% | 63,75% | 61,84% | 86,62% | 34,2% libre / 59,7% XGR |
| SmolLM2-135M | 134,5M | 2T (250×) | 50,05% | 38,86% | OOC (>8k) | OOC | — |
| LFM2.5-350M | 354,5M | 28T (3.500×) | 47,84% | 56,52% | 51,24% | OOC (>32k) | OOC (8,8% @8k) |
| Qwen3.5-0.8B (Base/Chat) | 853,0M | >36T (>4.500×) | 58,11% | 84,88% | 75,48% | 84,38% | 24,9% |

## Requisitos de hardware

- VRAM para inferencia: no hay cifras publicadas por cuantización, pero con 123,5M de parámetros el peso en bf16 ocupa aproximadamente 247 MB (repo de 0,7 GB con ONNX incluidos), más la caché KV de 512 bytes por token: 2,0 MiB a 4k, 32,0 MiB a 64k, 128,0 MiB a 256k y 513,1 MiB a 1M.
- GPU recomendadas: no disponible en la documentación; por el tamaño del modelo cabe en GPU de consumo como RTX 4090 o similares, y en GPUs de centro de datos (A100, H100) sin necesidad de tensor parallelism.
- Encaje en GPU de consumo: sí, por tamaño de pesos y caché KV (menos de 1 GB de caché acumulada a 1M en bf16). El ejecutable ONNX INT8 de 168,5 MB permite además despliegue en navegador con WebGPU y respaldo WASM/CPU.
- Opciones de despliegue: PyTorch con `transformers` (dtype bfloat16 y `trust_remote_code=True`), exportaciones ONNX (q8 y fp16) para WebGPU y CPU, y `generate_long` con chunked prefill. vLLM, llama.cpp, Ollama y TGI no aparecen mencionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 4-NIAH @128k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Elephant-1 | 123,5M | 1.048.576 | 86,62% | Apache 2.0 | Hugging Face, ONNX, demo web |
| SmolLM2-135M | 134,5M | fuera de contexto (>8k) | fuera de contexto | no reflejada en la información | modelo OSS |
| LFM2.5-350M | 354,5M | fuera de contexto (>32k) | fuera de contexto | no reflejada en la información | modelo OSS |
| Qwen3.5-0.8B (Base/Chat) | 853,0M | hasta 128k evaluado | 84,38% | no reflejada en la información | modelo OSS |

## Limitaciones y advertencias

- No es un chatbot general: con 8B tokens de preentrenamiento y 123,5M de parámetros, su conocimiento del mundo es limitado; la model card desaconseja usarlo para tareas como MMLU-Pro o GSM8K.
- Razonamiento complejo y tareas RULER de salto múltiple: `ruler_vt` (variable tracking) obtiene solo 3,0% y el QA multi-hop de contexto largo queda en 14–22%, lo que refleja limitaciones de escala y de presupuesto de entrenamiento.
- Esquemas JSON cortos y muy anidados en zero-shot (`$defs/$ref`): sin restricciones de gramática, modelos mucho más grandes como Qwen3.5-0.8B y LFM2.5-350M obtienen mejores resultados a longitudes cortas; Elephant-1 solo destaca entre 32k y 128k, especialmente con XGrammar.
- Idiomas: únicamente inglés; no se documentan capacidades multilingües.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; el bajo presupuesto de preentrenamiento aumenta el riesgo en preguntas de conocimiento general fuera del contexto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y redistribución.
- En producción, el contexto largo requiere HyPE (beta=0,30, base_len=16.384) por encima de 32k y chunked prefill (chunk_size=16.384 en el ejemplo) para gestionar correctamente la extrapolación y la memoria.

## Enlaces

- Hugging Face: https://huggingface.co/francozanardi/elephant-1-123m
- Repositorio con código, informe técnico y benchmarks brutos: https://github.com/francozanardi/elephant
- Demo en navegador (WebGPU y CPU): https://francozanardi.github.io/elephant/
- Benchmark RULER (referenciado en la model card): https://github.com/NVIDIA/RULER
- Herramienta de evaluación (referenciada en la model card): https://github.com/EleutherAI/lm-evaluation-harness
