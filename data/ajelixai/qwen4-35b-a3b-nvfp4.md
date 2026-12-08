# AjelixAI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion post-entrenamiento de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el equipo de Ajelix. El checkpoint asigna a cada bloque arquitectonico la precision mas baja que preserva la exactitud sobre los Tensor Cores de NVIDIA Blackwell, en lugar de aplicar una cuantizacion uniforme de 4 bits a todos los componentes sensibles. El resultado es un checkpoint de 42,49 GiB, aproximadamente un 60 % mas pequeno que el BF16 original (~106 GB), con los pesos residentes en GPU reducidos a 23,41 GiB en disco.

El modelo base es un transformer hibrido de 40 capas que intercala 30 capas de atencion lineal Gated DeltaNet con 10 capas de Qwen Sparse Attention (QSA), con 256 expertos MoE enrutados (top-8 activos) mas un experto compartido por capa. Incorpora ademas una tabla de embeddings N-gram Per-Layer Embedding (PLE) de 20B parametros en la capa 1, un encoder de vision de 27 bloques y una cabeza de prediccion multi-token (MTP). La cuantizacion aisla la tabla PLE en shards FP8 dedicados para permitir su offload a SSD NVMe sin consumo de VRAM.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue completo en una sola GPU Blackwell: con offload de la tabla PLE a disco, el modelo cabe en una RTX PRO 6000 Blackwell de 96 GB con una reserva de KV cache FP8 de entre 5,0 y 5,9 millones de tokens, lo que equivale a entre 4,8 y 5,6 veces el contexto completo de 1.048.576 tokens. El checkpoint esta pensado para inferencia con vLLM sobre hardware sm_120/sm_100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), MoE con 256 expertos enrutados (top-8) + 1 experto compartido por capa, 4-stream hyper-connections, tabla PLE N-gram de 128 shards, encoder de vision de 27 bloques, cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3B (segun denominacion A3B del modelo base); no disponible el desglose exacto en la informacion proporcionada |
| Longitud de contexto | 1.048.576 tokens (contexto completo); la KV cache FP8 permite entre 5,0 y 5,9 millones de tokens en una GPU de 96 GB |
| Tipos de cuantizacion | NVFP4 (E2M1) en expertos MoE enrutados; MXFP8 (E4M3) en proyecciones de atencion; FP8 (E4M3) en KV cache e indexers; FP8 (float8_e4m3fn) en tabla PLE; BF16 en modulos criticos (routers, expertos compartidos, hyper-connections, vision, MTP, embed_tokens, lm_head) |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas; el corpus de calibracion incluye razonamiento multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards), cuantizacion generada con NVIDIA ModelOpt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atencion en una estructura de 40 capas con patron 10 x [3 GDN + 1 QSA]: treinta capas de Gated DeltaNet (atencion lineal con estado recurrente) y diez capas de Qwen Sparse Attention. Cada capa contiene 256 expertos MoE enrutados con top-8 activos mas un experto compartido, y el modelo usa 4-stream hyper-connections. En la capa 1 se situa una tabla PLE N-gram de 20B parametros distribuida en 128 shards, que funciona como memoria de asociaciones n-grama. Se anaden un encoder de vision de 27 bloques (lo que habilita la pipeline image-text-to-text) y una cabeza MTP para decodificacion especulativa.

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA Model Optimizer sobre GPUs RTX PRO 6000 Blackwell (sm_120, CUDA 13.x). La calibracion usa propagacion de activaciones capa a capa (QDQ layerwise) con calibracion de pesos local_hessian y fp8_scale_sweep en las 40 capas (20.840 de 20.840 cuantizadores calibrados, cero escalas no finitas). El corpus de calibracion son 512 x 2.048 = 1.048.576 tokens empaquetados sin relleno, formateados con la plantilla nativa de chat/razonamiento de Qwen4 y compuestos por seis dominios publicos: ingenieria de software (Nemotron-SFT-SWE-v2), programacion competitiva (Nemotron-Competitive-Programming-v1), matematicas con cadena de pensamiento (Nemotron-Math-v2), razonamiento cientifico STEM (Nemotron-Science-v1), razonamiento multilingue (Nemotron-SFT-Multilingual-v1) e instrucciones generales (UltraChat-200k). Antes de la calibracion capa a capa, el embedding PLE de la capa 1 se cuantizo en su lugar a la rejilla FP8-E4M3 exacta (amax / 448,0) para que las capas posteriores se calibraran contra salidas PLE ya cuantizadas. La asignacion de precision es selectiva: NVFP4 con micro-bloques FP8 E4M3 (block_size=16) y escala global FP32 por tensor para los expertos enrutados; MXFP8 con exponente compartido E8M0 (block_size=32) para las 130 proyecciones lineales de atencion; FP8 estatico calibrado por tensor para la KV cache e indexers; y BF16 sin cuantizar para routers, expertos compartidos, hyper-connections, conv1d e in_proj de GDN, indexers QSA, proyecciones PLE, embed_tokens, lm_head, vision y MTP.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision de 27 bloques, que se mantiene en BF16 sin cuantizar.
- Razonamiento matematico y cientifico: el corpus de calibracion incluye matematicas con cadena de pensamiento y razonamiento STEM, y la plantilla nativa de chat incorpora modo de razonamiento.
- Generacion de codigo e ingenieria de software: calibrado especificamente sobre dominios de SWE y programacion competitiva.
- Razonamiento multilingue, segun el corpus de calibracion Nemotron-SFT-Multilingual-v1.
- Decodificacion especulativa mediante la cabeza MTP (multi-token prediction) integrada en el checkpoint.
- Capacidad MoE con 256 expertos enrutados, top-8 activos, lo que reduce el coste de computo por token frente a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (la model card no lo detalla explicitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en una sola GPU Blackwell: con offload de la tabla PLE a SSD NVMe (`--engram-config '{"disk_offload": true}'`) el modelo ocupa 22,00 GiB de VRAM sin MTP o 23,73 GiB con MTP BF16, lo que permite servirlo en una unica RTX PRO 6000 de 96 GB y dedicar el resto a KV cache FP8.
- Atencion al cliente con contexto largo: la reserva de 5,0 a 5,9 millones de tokens de KV cache FP8 permite mantener conversaciones multi-turno muy extensas o concatenar historiales completos de cliente sin truncar, algo inviable en modelos con ventanas de 32K o 128K.
- Procesamiento de documentos largos con vision: al aceptar entrada image-text-to-text, puede extraer y razonar sobre contenido de PDFs escaneados, facturas o informes combinando el encoder de vision con el contexto de un millon de tokens.
- Generacion de codigo en produccion: el checkpoint esta calibrado sobre SWE y programacion competitiva; su throughput de 4.764 tok/s a concurrencia 128 y 2.809 tok/s a concurrencia 32 con FlashInfer + MTP=2 lo hace adecuado para autocompletado o generacion de tests en pipelines de CI/CD.
- Servicio de razonamiento matematico y STEM a escala: el modo de razonamiento con cadena de pensamiento y la calibracion sobre Nemotron-Math-v2 y Nemotron-Science-v1 permiten desplegar tutoria o verificacion de problemas con latencia controlada (256,8 tok/s en decodificacion single-stream).
- Prefill masivo por lotes: con `--moe-backend b12x` sin MTP alcanza 26.835 tok/s en prefill por lotes de 8 x 8K y 25.258 tok/s en un unico prompt de 32K, util para indexado, resumen o clasificacion de grandes volumenes de texto.
- Inferencia con offload de pesos a RAM fijada: alternativamente al SSD, la tabla PLE de 19,07 GiB en FP8 puede residir en RAM del host fijada (pinned), lo que reduce el coste de hardware a cambio de mayor latencia de acceso.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los unicos datos numericos disponibles son de rendimiento de inferencia en una RTX PRO 6000 Blackwell con TP=1 y PLE en SSD:

| Metrica | Configuracion | Valor |
|---|---|---|
| Decodificacion, concurrencia 1 | FlashInfer + MTP=2 + Autotune | 256,8 tok/s de media (264,2 tok/s pico) |
| Decodificacion, concurrencia 32 | FlashInfer + MTP=2 + Autotune | 2.809 tok/s |
| Decodificacion, concurrencia 128 | FlashInfer + MTP=2 + Autotune | 4.764 tok/s |
| Prefill por lotes 8 x 8K | moe-backend b12x, sin MTP | 26.835 tok/s |
| Prefill prompt unico 32K | moe-backend b12x, sin MTP | 25.258 tok/s |
| Decodificacion, concurrencia 1 | moe-backend b12x, sin MTP | 194,9 tok/s |
| Decodificacion, concurrencia 128 | moe-backend b12x, sin MTP | 4.600 tok/s |
| KV cache maxima | moe-backend b12x, sin MTP | 5,92 M tokens |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,00 GiB de pesos en GPU sin MTP y 23,73 GiB con MTP BF16, con la tabla PLE (19,07 GiB en FP8) offloaded a SSD NVMe o a RAM fijada del host.
- Checkpoint completo en disco: 42,49 GiB repartidos en 7 shards safetensors; el shard de pesos residentes en GPU suma 23,41 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, sm_120) es la plataforma verificada; el checkpoint esta generado para sm_120/sm_100, por lo que requiere GPUs Blackwell (o arquitecturas compatibles con NVFP4 y MXFP8 en Tensor Cores).
- Cabe en GPU de consumo: no disponible como dato verificado; el modelo esta cuantizado especificamente para Tensor Cores Blackwell y el autor no documenta ejecucion en GPUs consumer.
- Opciones de despliegue: vLLM es el motor verificado (con FlashInfer, autotune, `--moe-backend b12x` y configuracion de offload PLE); soporte en llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: ver tabla de benchmarks; en single-stream la decodificacion ronda 195-264 tok/s segun configuracion, y el prefill alcanza 25.000-27.000 tok/s en prompts de 8K-32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales, ~3B activos | 1.048.576 tokens | NVFP4 + MXFP8 + FP8 + BF16 mixta | Apache 2.0 | Hugging Face, 100 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,8B totales, ~3B activos | 1.048.576 tokens | BF16 (~106 GB) | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria, por lo que la comparativa se limita al modelo base frente a su version cuantizada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad tras la cuantizacion; el autor documenta el proceso de calibracion, pero no cuantifica la perdida de exactitud frente al BF16 original.
- La cuantizacion NVFP4/MXFP8 esta ligada a Tensor Cores Blackwell (sm_120/sm_100); en GPUs Ampere, Ada o Hopper no se puede ejecutar con las mismas optimizaciones y el checkpoint no esta pensado para ellas.
- El offload de la tabla PLE a SSD NVMe introduce dependencia de la latencia y el ancho de banda del almacenamiento; el rendimiento medido asume esa configuracion concreta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, el modo de razonamiento puede producir cadenas de pensamiento plausibles pero incorrectas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el corpus de calibracion procede de datasets publicos (Nemotron y UltraChat) cuyos sesgos no se detallan.
- Idiomas soportados: no disponible; la calibracion incluye datos multilingues, pero no se especifica la cobertura por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.
- El repositorio tiene 100 descargas y 1 like, por lo que la validacion por parte de la comunidad es minima; conviene verificar el comportamiento en el caso de uso propio antes de desplegar.
- Soporte de tool calling y de agentes no documentado en la model card; no debe asumirse su disponibilidad sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AjelixAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor (Ajelix): https://ajelix.com
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer (referenciado como `NVIDIA/Model-Optimizer` en la model card)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
