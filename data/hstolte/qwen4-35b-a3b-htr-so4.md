# hstolte/Qwen4-35B-A3B-HTR-SO4

## Resumen

Qwen4-35B-A3B-HTR-SO4 es una cuantización de tipo trellis del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hstolte. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token. Esta versión aplica el códec propietario HTR-XDNA-SO4, que combina un backbone cuantizado a 5.000 bits por peso (BPW) con los expertos enrutados a 3.000 BPW, y está diseñada específicamente para inferencia sin GPU sobre NPUs AMD XDNA2 (Strix Halo) y CPUs Zen 5.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización no convencional orientada a hardware de aceleración neuronal integrado en APUs AMD, un nicho poco cubierto por las herramientas estándar (GGUF, AWQ, GPTQ). Por otro lado, el autor publica métricas de rendimiento en vivo sobre hardware concreto: 16,04 GB de pesos activos residentes, 44,2 tok/s en decodificación de un solo usuario y hasta 137,6 tok/s con decodificación especulativa combinada, sin usar VRAM de GPU.

La licencia es Apache 2.0, heredada del modelo base. El repositorio ocupa 70,4 GB e incluye un sidecar de embeddings por capa (PLE) en BF16 sin cuantizar de 40,96 GB que se transmite desde NVMe. La información disponible no incluye detalles sobre la composición del dataset de entrenamiento del modelo base, por lo que varios apartados de esta ficha indican "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención GDN/QSA y MTP nativo; backbone cuantizado SO4-K5.0, expertos SO4-K3.0 |
| Parámetros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones (256 expertos enrutados) |
| Longitud de contexto | no disponible (el modelo base soporta contexto largo; se validan needles RAG de hasta 3.860 tokens en las pruebas del autor) |
| Tipos de cuantización | HTR-XDNA-SO4: backbone a 5.000 BPW (L=11, V=2, S_CB=32), expertos enrutados a 3.000 BPW (L=11, V=4, S_CB=24); PLE en BF16 sin cuantizar |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards propietarios HTR (4 shards MoE de 3,02 GB + 8 shards PLE de 5,12 GB en BF16); no compatible con safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados y 3.000 millones de parámetros activos por token. Esta versión cuantizada preserva la estructura del backbone (164 matrices de atención GDN/QSA, experto compartido, claves y valores PLE de la capa 1 y matrices lm_head de 248.320 entradas de vocabulario) a 5.000 BPW, mientras que los expertos enrutados se comprimen a 3.000 BPW. La cuantización es calibrada (v4) sobre un conjunto de evaluación de seis dominios disjunto, con 196.540 tokens en total.

La innovación técnica principal es el códec HTR-XDNA-SO4, un esquema de cuantización trellis con codebooks por bloque que el autor distribuye junto a un runtime propio (HTR-xdna-server) y un cuantizador (HTR). El modelo incorpora además un borrador de decodificación especulativa MTP nativo (0,37 GB) que permite acelerar la generación sin pérdida de fidelidad (el autor reporta paridad exacta de semillas y determinismo). El PLE (Per-Layer Embedding) se mantiene en BF16 y se transmite desde NVMe mediante io_uring con cola QD=256, con una caché LRU acotada de 2 GiB para filas calientes. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación y refactorización de código, con rendimiento validado en el dominio code_4k (KL de 0,04792 frente a BF16 y top-1 del 93,66%).
- Razonamiento matemático y factual (dominio reasoning_2k con top-1 del 94,83%).
- Recuperación aumentada (RAG) sobre documentos largos, con needles verificados al 100% de exactitud en las pruebas del autor.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Decodificación especulativa nativa mediante MTP, con aceleración de hasta 71,4-73,2 tok/s en un solo usuario.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el autor evalúa el dominio agentic_4k con logs de terminal y JSON, lo que sugiere uso en entornos agénticos.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo mantiene conversaciones con TTFT de 84-135 ms y decodificación de 66-71 tok/s en hardware Strix Halo sin GPU, adecuado para prototipos de chat privados.
- RAG sobre documentación técnica: con needles verificados al 100% y prefill de 1.829,8 tok/s en frío para 3.860 tokens, es viable para consultar manuales y bases de conocimiento extensas.
- Refactorización de código en el editor: las pruebas del autor muestran 131-137 tok/s en flujos de refactorización con solapamiento alto, gracias a la combinación de n-gram y MTP.
- Servidor OpenAI-compatible autoalojado: el runtime HTR-xdna-server expone una API compatible con OpenAI, lo que permite sustituir endpoints en aplicaciones existentes sin reescribir la integración.
- Atención al cliente automatizada en hardware de bajo consumo: al no requerir VRAM de GPU y usar 16,25 GiB de RAM del sistema, se puede desplegar en mini-PC con APU AMD.
- Procesamiento por lotes en CPU/NPU: con B=4 y B=8 alcanza 141,4 y 228,2 tok/s respectivamente, útil para clasificación o resumen de documentos en lote.
- Evaluación de cuantizaciones: sirve como referencia para investigadores que comparan esquemas de cuantización trellis frente a GGUF o AWQ en términos de KL y top-1.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al checkpoint BF16 de referencia con KL sobre el vocabulario completo (248.320 entradas) y métricas de rendimiento en vivo sobre NPU AMD XDNA2.

| Dominio | Tokens | PPL BF16 | KL RTN K3 | KL K5bb+K3moe | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| reasoning_2k | 32.752 | 1,955 | 0,12392 | 0,04254 | 94,83% | 99,73% |
| code_4k | 32.760 | 2,587 | 0,12991 | 0,04792 | 93,66% | 99,56% |
| long_doc_8k | 32.764 | 3,504 | 0,17569 | 0,06573 | 92,07% | 99,50% |
| factual_2k | 32.752 | 9,502 | 0,27598 | 0,09528 | 87,26% | 98,87% |
| multilingual_2k | 32.752 | 19,136 | 0,37527 | 0,15874 | 82,71% | 98,06% |
| agentic_4k | 32.760 | 34,859 | 0,93722 | 0,53671 | 80,88% | 94,61% |
| Media 5 dominios | 163.780 | — | 0,21615 | 0,08204 | 90,11% | 99,14% |
| Global 6 dominios | 196.540 | 6,946 | 0,33634 | 0,15782 | 88,57% | 98,39% |

Rendimiento en vivo (NPU XDNA2 de 32 núcleos + CPU Zen 5, sin GPU):

| Métrica | Valor |
|---|---|
| Prefill PF512 / PF2048 / PF3584 | 1.466 / 1.828 / 1.876 tok/s |
| Decodificación B=1 (base) | 44,2 tok/s (22,64 ms/token) |
| Decodificación MTP especulativa K=3 | 71,4-73,2 tok/s |
| N-gram + MTP combinados (B=1) | 131,1-137,6 tok/s |
| B=2 / B=4 / B=8 | 77,5 / 141,4 / 228,2 tok/s |
| B=4 MTP por lotes (K=1) | 171,9 tok/s (134,2 tok/s vía HTTP) |
| Pesos activos residentes | 16,04 GB (14,94 GiB) |
| RAM total en uso (PSS) | 16,25 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de GPU: 0 GB; el modelo está diseñado para ejecutarse sin GPU (se recomienda ocultar los dispositivos ROCm/CUDA con variables de entorno).
- RAM del sistema: aproximadamente 16,25 GiB en uso (PSS) con el modelo cargado, más una caché LRU de 2 GiB para el PLE.
- Almacenamiento: 57 GB de descarga autocontenida, o 70,4 GB de repositorio completo; se requiere NVMe para el streaming del PLE en BF16 (40,96 GB en 8 shards).
- Hardware objetivo: APU AMD Strix Halo con NPU XDNA2 de 32 núcleos (AIE2P) y CPU Zen 5 de 16 núcleos con AVX-512 (vpermi2b).
- GPU recomendadas: no aplica; el modelo no usa GPU. Para el modelo base sin cuantizar se necesitarían GPUs de centro de datos (A100, H100), pero no es el caso de esta versión.
- ¿Cabe en GPU de consumo? No aplica; cabe en un mini-PC con APU Strix Halo.
- Opciones de despliegue: exclusivamente el runtime HTR-xdna-server (motor en C qwen4_so4_engine.c, módulo PLE qwen4_ple_ssd.c y servidor OpenAI-compatible qwen4_server.py). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 84-135 ms en chat multi-turno; 44,2 tok/s base y hasta 228,2 tok/s con B=8.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Hardware |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-HTR-SO4 | 35B | 3B | no disponible | Apache 2.0 | HTR propietario | NPU XDNA2 + CPU |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors BF16 | GPU |
| Cuantizaciones GGUF del base | 35B | 3B | no disponible | Apache 2.0 | GGUF | CPU/GPU |
| Cuantizaciones AWQ/GPTQ del base | 35B | 3B | no disponible | Apache 2.0 | safetensors | GPU |

La comparativa directa con alternativas de la misma categoría (mismo tamaño o misma tarea) no está disponible en la información proporcionada más allá del modelo base. La diferencia clave frente a GGUF y AWQ es el soporte de NPU XDNA2 y la ausencia total de GPU, a costa de un formato y runtime propietarios.

## Limitaciones y advertencias

- El formato de pesos es propietario (HTR) y solo funciona con el runtime HTR-xdna-server; no hay compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- Requiere hardware AMD XDNA2 (Strix Halo) y CPU Zen 5 con AVX-512; no se ha validado en otras plataformas según la información disponible.
- El sidecar PLE en BF16 ocupa 40,96 GB y requiere NVMe con io_uring; sin almacenamiento rápido el rendimiento se degrada.
- La cuantización introduce pérdida de fidelidad: KL global de 0,15782 frente a BF16 y top-1 del 80,88% en el dominio agentic_4k, el más afectado.
- El dominio agentic_4k (logs de terminal y JSON) muestra la mayor degradación (PPL de 29,507 frente a 34,859 en BF16), lo que puede afectar a flujos agénticos sensibles.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: inglés, chino y multilingüe; el rendimiento en castellano no está validado (la evaluación multilingüe muestra top-1 del 82,71%, el más bajo de los dominios estándar).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el runtime ni sobre el códec.
- El repositorio tiene 0 likes y 207 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/HTR-xdna-server
- Cuantizador y especificación del códec: https://github.com/HawgAuto/HTR
- Documentación del códec SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoints NPU hermanos: https://huggingface.co/hstolte/Inkling-2-Mini-HTR-SO4
- Checkpoints NPU hermanos: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoints NPU hermanos: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Checkpoints NPU hermanos: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
