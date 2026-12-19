# hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090

## Resumen

NemoChonk-Nano-95B-A7B-Siphon-5090 es una cuantizacion agresiva del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hxyulin. Su objetivo es ejecutar el modelo completo de 95B parametros (7B activos) junto con un drafter especulativo MTP de 3 tokens y una cache KV de 128K dentro de una unica GPU consumer de 32 GB (RTX 5090), con un peso en disco de 30,95 GiB y una huella en VRAM de 29,45 GiB.

La cuantizacion es completamente data-free: los codebooks AbsVQ se entrenan solo con ruido gaussiano sintetico, sin tokens de calibracion ni imatrix. Combina AbsVQ-4D-256 y AbsVQ-8D-16 tras transformada de Walsh-Hadamard para las matrices MoE enrutadas, INT8 simetrico por fila para las proyecciones densas, MXFP4 nativo para las dos capas W1 mas sensibles y cache KV en NVFP4. El autor reporta 125-181 tok/s en RTX 5090 y una tasa de coincidencia Top-1 out-of-distribution del 93,70%.

Es relevante porque demuestra que un MoE de 95B puede desplegarse en hardware consumer con perdida de calidad medida y verificada, algo que abre la puerta a inferencia local de modelos de gran escala sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Mistral 5, con no linealidad clamped ReLU² en expertos) |
| Parametros totales | 95B (32.006.040.031 parametros en el repo) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | 128K tokens (verificado en vivo con cache KV NVFP4) |
| Tipos de cuantizacion | AbsVQ-4D-256, AbsVQ-8D-16, AbsVQ-8D-256, INT8 simetrico por fila, MXFP4 nativo, NVFP4 para KV cache, BF16 para embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, 30,95 GiB total) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral 5 con 28 bloques MoE enrutados y una no linealidad clamped ReLU² en los expertos, mas proyecciones densas (GDP, DSA, Shared MoE, lm_head) y un drafter MTP de 3 tokens incluido. La cuantizacion no modifica la arquitectura, solo los pesos.

La receta de cuantizacion (`5090-maxq-p4-g256`) se basa en un analisis de sensibilidad por bloques que revelo una asimetria de 4,6x entre W1 (up-projection) y W2 (down-projection): todas las matrices MoE mas sensibles son W1. Por eso se asignan precisiones distintas: W1 de los bloques 13 y 14 en MXFP4 nativo (4,25 bpw), W1 restantes en AbsVQ-4D-256 (3,0625 bpw), W2 en AbsVQ-8D-16 (1,5625 bpw), proyecciones densas en INT8 (8 bpw), drafter MTP en INT8 + AbsVQ-8D-256/8D-16, embeddings en BF16 (host-pinned en GPUs de 36 GB o menos) y cache KV en NVFP4 bloque-16 con indexer BF16. La precision efectiva media es de aproximadamente 2,54 bpw. No se reporta informacion sobre datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no confirmados).
- Razonamiento multi-paso y generacion de codigo (el autor muestra ejemplos con codigo Rust).
- Decodificacion especulativa con drafter MTP de 3 tokens integrado, con paridad bit-identica al 100% respecto a la decodificacion plana.
- Contexto largo de hasta 128K tokens con cache KV NVFP4 verificado en vivo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia local de un MoE de 95B en una RTX 5090: el modelo cabe en 29,45 GiB de VRAM con 128K de contexto, lo que permite ejecutar un modelo de gran escala en una estacion de trabajo consumer sin GPU de datacenter.
- Generacion de codigo asistida en local: el autor reporta 181 tok/s en generacion de codigo Rust con MTP y 128K de contexto, adecuado para autocompletado y refactorizacion en IDE sin enviar codigo a la nube.
- Razonamiento con contexto largo: la cache KV NVFP4 de 128K ocupa solo 0,72 GiB, lo que permite analizar documentos extensos o repositorios completos en una sola pasada.
- Despliegue en Apple Silicon de 128 GB: la variante Metal alcanza 51,89 tok/s con MTP en un M5 Max, util para desarrollo en portatiles de gama alta.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para estudiar el impacto de AbsVQ, Hadamard y NVFP4 en calidad OOD (93,70% Top-1, KL medio 0,0486).
- Prototipado de agentes con decodificacion especulativa: el drafter MTP integrado con paridad bit-identica permite medir el impacto real de la especulacion en latencia sin cambiar la salida.
- Servicio de chat multi-turno con contexto largo en una sola GPU: 125 tok/s en decodificacion plana y 29,45 GiB de VRAM dejan margen para batching pequeno en una RTX 5090.

## Benchmarks y rendimiento

| Hardware | Modo y contexto | Carga en frio | Throughput | Aceptacion MTP | Paridad |
|---|---|---:|---:|---:|---|
| RTX 5090 (32 GB, sm_120a) | Plano (29,45 GiB VRAM, limite 8K) | 1,97 s | 125,49 tok/s | — | Referencia |
| RTX 5090 (32 GB, sm_120a) | MTP 3 tokens (prosa/razonamiento, 128 tok) | 1,97 s | 144,79 tok/s (1,15x) | 39,1% (2,15 tok/ronda) | 100% bit-identica |
| RTX 5090 (32 GB, sm_120a) | MTP 3 tokens (128K KV NVFP4, codigo Rust) | 1,93 s | 180,96 tok/s | 58,2% (2,62 tok/ronda) | 128K verificado en vivo |
| RTX 5090 (32 GB, sm_120a) | MTP 3 tokens (128K KV NVFP4, 256 tok) | 1,94 s | 143,54 tok/s | 38,9% (2,16 tok/ronda) | 128K verificado en vivo |
| Apple M5 Max (128 GB Metal) | Plano (30,95 GiB unificada) | 5,33 s | 27,71 tok/s | — | Referencia |
| Apple M5 Max (128 GB Metal) | MTP 3 tokens | 5,33 s | 51,89 tok/s (1,87x) | 77,8% (3,10 tok/ronda) | 100% bit-identica |

Metricas de calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Coincidencia Top-1 OOD | 93,70% |
| KL medio OOD (receta final) | 0,0486 |
| Comparativa AbsVQ-4D-256 vs QTIP-3.06 (KL OOD) | 0,0328 vs 0,0999 (3,0x mejor) |
| Paridad greedy 32 tokens vs NVFP4 sin perdida | 32/32 identicos (100%) |
| SQNR del repack MXFP4 a NVFP4 de referencia | 132,8 dB |

## Requisitos de hardware

- VRAM estimada: 29,45 GiB para pesos (incluido MTP) en RTX 5090; 30,95 GiB en disco en 8 shards; embeddings de 1,50 GiB se fijan automaticamente en RAM host en GPUs de 36 GB o menos.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, sm_120a) es el objetivo principal; Apple M5 Max (128 GB) soportado via Metal. El autor menciona una variante NVFP4 de 58,39 GiB para Macs de 64-128 GB, RTX PRO 6000, H100 o 2x5090.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB. No cabe en GPUs de 24 GB.
- Opciones de despliegue: motor Siphon (libreria `siphon`, kernels CUDA sm_120a/sm_89 y Metal MSL 3.1 compilados desde Laminar `stdlib/mistral5.lam`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 125,49 tok/s en plano y 180,96 tok/s con MTP en RTX 5090; 27,71 tok/s en plano y 51,89 tok/s con MTP en M5 Max. Carga en frio de 1,93-1,97 s en RTX 5090 y 5,33 s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Siphon-5090 | 95B totales / 7B activos | 128K | 125-181 tok/s en RTX 5090 | Apache 2.0 | Hugging Face (repo hxyulin) |
| NemoChonk-Nano-95B-A7B-NVFP4 | 95B totales / 7B activos | no disponible | no disponible (58,39 GiB, SQNR 132,8 dB) | Apache 2.0 | Hugging Face (repo hxyulin) |
| NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face (mistralai) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 2,54 bpw medios introduce perdida respecto al modelo original (KL medio OOD de 0,0486).
- Limitaciones de contexto o idioma: el contexto maximo verificado es 128K con cache KV NVFP4; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview no se detalla en la informacion disponible y debe verificarse antes de produccion.
- Caveats para produccion: el modelo depende del motor Siphon y de kernels CUDA sm_120a/sm_89 o Metal, sin soporte documentado en vLLM, llama.cpp, Ollama o TGI. El repo tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad. Los embeddings se fijan en RAM host en GPUs de 36 GB o menos, lo que anade latencia de acceso. La cuantizacion es data-free, lo que evita sesgo de calibracion pero no garantiza calidad uniforme en todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante NVFP4 de referencia: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-NVFP4
- Motor Siphon: https://github.com/hxyulin/siphon-engine
- Laminar (kernels): https://github.com/hxyulin/laminar
- Kernels Mistral 5 en Laminar: https://github.com/hxyulin/laminar/blob/main/stdlib/mistral5.lam
