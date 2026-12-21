# ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia precompilado y firmado criptográficamente para el modelo DeepSeek-V4.1-Flash-1214, publicado por ember-inference-engine. No es un modelo entrenado desde cero, sino un artefacto de despliegue optimizado para un hardware muy concreto: cuatro GPU NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB, PCIe Gen4 ×16 sin NVLink). El paquete se sirve con Ember v0.3.1, un binario Rust autónomo bajo licencia Apache-2.0 que no requiere Python, PyTorch ni NCCL en tiempo de servicio.

El modelo base es un transformer MoE con atención MLA (Multi-head Latent Attention), del que este paquete ofrece una cuantización de 8 bits con expertos MXFP4/NVFP4. La propuesta técnica combina cuatro regímenes de ejecución sobre un mismo footprint residente de expertos enrutados (67,2 GiB por rank, 96 de 384 expertos NVFP4 por GPU) y una tabla Engram deduplicada en host (~188,8 GiB compartidos entre las cuatro GPU): modo estrecho (TP4-Attention + EP4-local MoE), modo ancho (DP4-EP4 hasta C1024), prefill y decode con contexto paralelo (CP4) y decodificación especulativa MTP-5 con autómata de sufijos (SA-16).

Su relevancia radica en que demuestra cómo servir un modelo MoE grande en cuatro aceleradores de consumo profesional sin NVLink, con escalado Narrow→Wide sin copia (0,00 ms / 0 B) y consolidación Wide→Narrow entre 0,42 y 2,79 ms mediante cuMemcpyPeerAsync sobre PCIe Gen4 ×16, además de un pool de KV de 115,3 millones de tokens vivos repartidos entre VRAM y memoria host NUMA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention); DeepSeek-V4.1 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se citan pruebas NIAH de 128k a 768k en prefill MXFP4) |
| Tipos de cuantizacion | 8-bit; expertos MXFP4/NVFP4 (W4A4 MXFP4 en prefill); dispatch mxfp8 y combine bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (paquete FLARE firmado con publisher.json) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura Mixture-of-Experts con atención MLA, según las etiquetas del repositorio (deepseek_v41, moe, mla). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la model card.

La innovación de este paquete reside en la capa de inferencia, no en el entrenamiento. Ember v0.3.1 implementa cuatro regímenes sobre el mismo footprint residente: Narrow Mode (TP4-Attention + EP4-local MoE, sin All-to-All EP, con AllReduce TP en BF16 sin pérdida) para flotas C1–C32; Wide Mode (DP4-EP4 hasta C1024, con cuatro pools KV MLA independientes, PCIeEpAllToAll en CuTe-DSL SM120a, solapamiento HeteroMain de prefill y decode con ep_hetero_recv_tokens = 8192, y KV en CUDA VMM de dos niveles: 372.762 tokens en VRAM más 527.821 en host NUMA); CP4 para prefill de contexto largo y decode con KV fragmentado sin replicación; y decodificación especulativa MTP-5 + SA-16 con máscaras de gramática empaquetadas, en dos fases causales (packed-proposal y packed-verify) de hasta 16 tokens por paso, con preservación exacta de la distribución objetivo a cualquier temperatura T ≥ 0.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214 (capacidades específicas de código, matemáticas o visión no detalladas en la información disponible).
- Pipeline declarado image-text-to-text, lo que indica soporte de entrada de imagen y texto, aunque la model card no detalla el funcionamiento.
- Decodificación especulativa MTP-5 + SA-16 con verificación exacta de la distribución objetivo.
- Máscaras de gramática empaquetadas para generación restringida.
- Servicio mediante API HTTP compatible con OpenAI, Anthropic y Ollama en el puerto 8000.
- Modo de contexto paralelo (CP4) para prefill y decode de contexto largo con KV fragmentado.
- Escalado dinámico Narrow↔Wide sin copia y con consolidación en milisegundos.
- Pool KV de dos niveles (VRAM + host NUMA) con 115,3 millones de tokens vivos en un host de 512 GiB.
- Ejecución de flotas de agentes de código autónomos en contenedores Docker (harnesses DSH, Pi y omp) con tool calls, edición de ficheros y ejecución de tests.
- WebUI opcional "Live Mission Control" en Python 3 stdlib.

## Casos de uso

- Flotas de agentes de código autónomos: el paquete está validado con harnesses reales (DSH, Pi, omp) ejecutando subagentes multi-turno, ediciones de ficheros, tool calls y tests en contenedores Docker. En DSH con 16–17 celdas se midieron 308–796 peticiones HTTP 200, con 95,1–98,4 % de tokens de prompt en caché y TTFT p50 de 0,13–0,73 s.
- Servicio interactivo de un solo usuario o equipo pequeño: el Narrow Mode (TP4-Attention + EP4-local MoE, sin All-to-All EP) minimiza la latencia para flotas C1–C32 y permite throughput de decode de 843–1.076 tok/s agregados en las pruebas de swarm.
- Atención al cliente o chat multi-turno de alta concurrencia: el Wide Mode DP4-EP4 soporta hasta C1024 (256 por rank × 4) con cuatro pools KV MLA independientes, adecuado para muchas sesiones simultáneas con contexto largo.
- Procesamiento de documentos extensos y RAG: el modo CP4 reparte el prefill de contexto largo y el decode con KV fragmentado entre las cuatro GPU sin replicar KV; las pruebas NIAH reportan paridad 128/128 en rangos de 128k a 768k con prefill W4A4 MXFP4.
- Generación estructurada y salidas con formato fijo: las máscaras de gramática empaquetadas permiten restringir la salida a JSON, esquemas o gramáticas concretas, útil en extracción de datos y pipelines de integración.
- Despliegue en infraestructura sin NVLink: el paquete está diseñado para cuatro RTX PRO 6000 Blackwell conectadas por PCIe Gen4 ×16 con P2P, con All-to-All en mxfp8 y consolidación Wide→Narrow en 0,42–2,79 ms, lo que permite entornos de servidor con topología PCIe convencional.
- Evaluación e investigación de técnicas de inferencia: al ser un paquete firmado con benchmarks reproducibles (SHA-256 del carrier y del runtime), sirve como referencia para estudiar DP/EP, context parallelism y decodificación especulativa sobre Blackwell SM120a.

## Benchmarks y rendimiento

Los datos disponibles corresponden a benchmarks de sistema (no de calidad del modelo) medidos en 4× RTX PRO 6000 Blackwell, PCIe Gen4 ×16, con límite de potencia de 325 W por tarjeta y runtime Ember v0.3.1.

| Carga de swarm | Peticiones HTTP 200 | Tokens de prompt (caché %) | Prefill / Decode (tok/s) | TTFT p50 / p95 (s) | Decode por petición p50 | Errores |
|---|---:|---:|---:|---:|---:|---:|
| DSH 16–17 celdas (coding interactivo) | 308 – 796 | 62,0M – 108,5M (95,1–98,4 %) | 4.013 – 9.058 / 843 – 1.076 | 0,13 – 0,73 / 0,44 – 2,72 | 73,9 – 188,4 tok/s | 0 / 0 |
| Pi 96 celdas (13,3 min) | 2.177 | 17 (dato truncado en la información disponible) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU: 4× NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB cada una) con P2P por PCIe habilitado y PCIe Gen4 ×16; no se requiere NVLink.
- Driver: NVIDIA ≥ 570 (driver CUDA 13.x). El binario carga dinámicamente solo libcuda.so.1.
- Memoria host: mínimo 256 GB de RAM; se recomienda 512 GB para la tabla Engram compartida en host (~188,8 GiB) y el KV cache VMM de dos niveles en host NUMA.
- Footprint por GPU: 67,2 GiB por rank de expertos enrutados EP4 (96 de 384 expertos NVFP4 por GPU).
- Sistema: Linux x86-64 con glibc ≥ 2.35 (el binario requiere hasta GLIBC_2.34); Ubuntu 22.04 o superior.
- Tamaño del repositorio: 851,2 GB.
- Despliegue: binario Rust autónomo Ember v0.3.1 (tarball de 16 MB) o imagen Docker comprimida de ~48 MB (ghcr.io/ember-inference-engine/ember:v0.3.1). No requiere Python, PyTorch, NCCL ni CUDA toolkit en tiempo de servicio.
- Opciones adicionales: WebUI Live Mission Control con Python 3 stdlib (sin pip).
- No cabe en GPU de consumo (RTX 4090 u similares): el requisito mínimo son cuatro tarjetas de 96 GB.
- Latencia y throughput: TTFT p50 de 0,13–0,73 s y decode por petición p50 de 73,9–188,4 tok/s en las cargas de swarm medidas a 325 W por tarjeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE (este paquete) | no disponible | no disponible (NIAH hasta 768k) | Benchmarks de sistema en 4× RTX PRO 6000 Blackwell; sin benchmarks de calidad publicados | MIT | Hugging Face (79 descargas, 1 like) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base_model) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la única referencia directa es el modelo base del que deriva este paquete.

## Limitaciones y advertencias

- El paquete está acoplado a un hardware muy específico: 4× RTX PRO 6000 Blackwell SM120a con PCIe P2P. No es portable a otras GPU ni a configuraciones sin P2P.
- Requiere un host con al menos 256 GB de RAM (512 GB recomendados); el KV de dos niveles y la tabla Engram en host dependen de esa memoria.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en la documentación disponible.
- Los benchmarks publicados miden rendimiento de sistema (throughput, TTFT, caché), no calidad de las respuestas; no hay resultados de MMLU, HumanEval, GSM8K ni similares.
- La licencia del paquete es MIT, pero la del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- El campo de idiomas figura como "no disponibles"; no se garantiza soporte multilingüe más allá de lo que ofrezca el modelo base.
- El paquete se sirve con Ember v0.3.1, un runtime propietario del ecosistema ember-inference-engine; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está indicada (aunque la API HTTP expuesta es compatible con OpenAI, Anthropic y Ollama).
- La decodificación especulativa MTP-5 + SA-16 solo preserva exactamente la distribución objetivo si se usa el camino packed-verify; cualquier integración externa debe respetar ese contrato.
- Los datos de benchmark de la carga Pi 96 celdas están truncados en la información disponible (solo consta el número de peticiones y la duración).

## Enlaces

- Hugging Face: https://huggingface.co/ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release Ember v0.3.1: https://github.com/ember-inference-engine/ember/releases/tag/v0.3.1
- Tarball Ember v0.3.1: https://github.com/ember-inference-engine/ember/releases/download/v0.3.1/ember-v0.3.1-linux-x86_64.tar.gz
- Sumas de verificación: https://github.com/ember-inference-engine/ember/releases/download/v0.3.1/SHA256SUMS
- Imagen Docker: ghcr.io/ember-inference-engine/ember:v0.3.1
- Paquete anterior (tag v1-dec14-flare): https://huggingface.co/ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE/tree/v1-dec14-flare
