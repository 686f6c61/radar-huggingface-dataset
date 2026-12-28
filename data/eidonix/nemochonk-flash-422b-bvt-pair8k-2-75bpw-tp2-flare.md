# eidonix/NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2-FLARE es un checkpoint de inferencia optimizado y empaquetado por el usuario eidonix para el motor FLARE, derivado del modelo base NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2. El nombre tecnico del modelo subyacente, NemoChonk-Flash-422B-A24B-Preview, indica una arquitectura MoE de 422B parametros totales con aproximadamente 24B parametros activos, comprimida mediante BVT v3.3 PAIR8K a 2,75 bits por peso (2.75 bpw) con proteccion de expertos Safe256(max) y capas densas, de atencion, vision y MTP conservadas en BF16 sin reentrenamiento (zero QAD).

La variante FLARE es el nucleo de ejecucion preparado para servir el modelo en un par de GPU NVIDIA RTX PRO 6000 Blackwell (sm_120) con tensor parallelism TP=2 y paralelismo de contexto DCP=2. Incluye grafos CUDA capturados, decodificacion especulativa MTP-5 y soporte de vision Pixtral, con capacidad de servir hasta 1,57 millones de tokens de KV cache en VRAM pura. Es relevante porque muestra una via practica de despliegue de un MoE de 422B en dos GPU de servidor de 96 GB, con metricas de rendimiento y fidelidad frente al modelo original verificadas en vivo.

El repo ocupa 175,1 GB y se distribuye bajo licencia Apache 2.0. La informacion disponible procede exclusivamente de la model card y de los metadatos de Hugging Face; no hay datos sobre composicion del dataset, idiomas soportados ni evaluaciones estandar de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), segun la nomenclatura A24B del modelo base |
| Parametros totales | 422B |
| Parametros activos | 24B (segun nomenclatura A24B del modelo base) |
| Longitud de contexto | no disponible; la KV pool verificada llega a 1.572.864 tokens con MTP-5 y 1.654.784 sin MTP en 2 GPU |
| Tipos de cuantizacion | 2,75 bpw (BVT v3.3 PAIR8K) en expertos; capas densas, atencion, vision y MTP en BF16; GDP en MXFP8, LM head en BF12, draft head en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (formato propietario del motor FLARE/ignition; tamano del repo 175,1 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE de 422B parametros totales y 24B activos (nomenclatura A24B) segun los metadatos del checkpoint base. La model card no detalla el numero de capas, la configuracion de atencion ni el numero de expertos. Se mencionan modulos adicionales: capas de atencion, capas densas y un draft head MTP (multi-token prediction) con anchuras 1, 2, 4, 6, ademas de un componente de vision Pixtral con concurrencia de imagen configurable. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica relevante es la compresion BVT v3.3 PAIR8K a 2,75 bpw con proteccion lossless Safe256(max) de expertos, puesta a cero de filas muertas previa a la transformada Hadamard, plegado de ganancia beta_e y cero QAD (no parece requerir adaptacion por cuantizacion). La exportacion FLARE anade infraestructura de servicio: decodificacion especulativa MTP-5, cuantizacion MXFP8 para GDP, BF12 bit-exacto para la LM head y NVFP4 para el draft head, con 182 grafos CUDA capturados y 0,0 GiB de spill en host.

## Capacidades

- Generacion de texto y razonamiento: la validacion Gate-B supera pruebas de aritmetica (1610), codigo Python (`is_prime(n)`) y razonamiento verbal (problema del bate y la pelota, 0,05 USD).
- Vision: soporte de vision Pixtral con concurrencia de imagen configurable (`--image-concurrency 4`).
- Decodificacion especulativa: MTP-5 con anchuras 1, 2, 4 y 6, con fallback no especulativo (`--mtp-draft-tokens 0`).
- Prefill empaquetado y mixto: `--packed-prefill` y `--mixed-prefill`.
- Servicio de alta concurrencia: perfil verificado con concurrencia 32 y KV pool de 1,57 a 1,65 millones de tokens en VRAM.
- Multilingue: no disponible (no se especifican idiomas).
- Tool calling, agentes, math y vision en profundidad: no disponible (no documentado en la model card).

## Casos de uso

- Servicio de chat de alta concurrencia en produccion: con 1,57 millones de tokens de KV pool en dos GPU y concurrencia 32, el modelo puede mantener muchas sesiones simultaneas con contextos largos sin offload a host.
- Procesamiento de documentos largos con vision: el soporte Pixtral y el prefill de 66K tokens a ~8.780 tok/s permiten extraer informacion de informes extensos con imagenes incrustadas.
- Razonamiento aritmetico y generacion de codigo puntual: las pruebas Gate-B aprobadas y la decodificacion a 152,9 tok/s en C=1 lo hacen adecuado para tareas interactivas de calculo y scripting.
- Despliegue en infraestructura Blackwell de gama media-alta: el perfil `@gb202` con TP=2 y DCP=2 permite servir un 422B MoE en dos RTX PRO 6000 de 96 GB, reduciendo el coste frente a clusters de H100.
- Evaluacion de compresion agresiva: con KL medio de 0,035-0,041 nats y 94,6-94,7% de acuerdo top-1 frente al modelo sin comprimir, sirve para estudiar el impacto de cuantizacion a 2,75 bpw en produccion.
- Despliegue de inferencia de baja latencia con decodificacion especulativa: MTP-5 alcanza 561 tok/s agregados a C=8 (70,1 tok/s por stream), adecuado para APIs interactivas.

## Benchmarks y rendimiento

Datos de rendimiento en vivo (flare v0.7.11, 2× RTX PRO 6000 Blackwell Server Edition, `--verify-weights`):

| Metrica | Resultado |
|---|---|
| Memoria de modelo residente en GPU | 171,6 GiB (85,82 GiB/GPU, 0,0 GiB en host) |
| KV pool en VRAM (MTP-5, C=32) | 1.572.864 tokens |
| KV pool en VRAM (sin MTP, C=32) | 1.654.784 tokens |
| Prefill en frio (prompt unico de 16,6K) | 8.677,1 tok/s |
| Prefill en frio (prompt unico de 66,6K) | 8.779,6 tok/s |
| Decode MTP-5 (C=1) | 152,9 tok/s |
| Decode MTP-5 (C=4) | 381,1 tok/s (95,3 tok/s por stream) |
| Decode MTP-5 (C=8) | 561,0 tok/s (70,1 tok/s por stream) |
| Gate-B Sanity (T=0,0) | 3/3 PASS |

Fidelidad del checkpoint comprimido frente al modelo profesor (sin MTP, 0 drafts especulativos):

| Benchmark | KL medio (nats) | Acuerdo top-1 | Notas |
|---|---:|---:|---|
| EidoCal `eval_dev_384` | 0,03538 | 94,72% | KL prefill 0,02269, OOD 0,03028, p99 0,5875 |
| EidoCal `eval_confirm_1152` | 0,04143 | 94,63% | KL prefill 0,02545, 0 neuronas vivas eliminadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 171,6 GiB de modelo residente en GPU (85,82 GiB por GPU en 2× RTX PRO 6000 de 96 GB), mas 15,5-16,3 GiB de KV cache segun modo, con 0,0 GiB de offload a host.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell Server Edition (sm_120, gb202), con TP=2 y DCP=2. No se documenta soporte para A100, H100 u otras arquitecturas.
- Consumer GPU: no cabe. El peso almacenado es de 163,0 GiB y la memoria residente en GPU es de 171,6 GiB.
- Opciones de despliegue: motor FLARE v0.7.11 o superior (`flare run ...`), con recetas en `eidonix-ai/flare-recipes@fbc0ca68` y kernels en `eidonix-ai/flashinfer@bvt33-pair8k`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 8.677-8.780 tok/s en prompts unicos; decode 152,9 tok/s a C=1, 381,1 tok/s a C=4 y 561,0 tok/s a C=8 con MTP-5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2-FLARE (este) | 422B totales / 24B activos | KV pool de 1,57-1,65M tokens en 2 GPU | Apache 2.0 | Hugging Face, motor FLARE |
| NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2 | 422B totales / 24B activos | no disponible | Apache 2.0 | Hugging Face, checkpoint base |
| Otras alternativas MoE de ~400B | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de referencia de otras familias.

## Limitaciones y advertencias

- Dependencia de hardware y software: el despliegue verificado exige GPU Blackwell (sm_120) y el motor FLARE con las versiones exactas de recetas y kernels indicadas. No hay soporte documentado para otras plataformas.
- Sin validacion en benchmarks estandar: no hay resultados de MMLU, HumanEval ni GSM8K; la calidad solo esta medida por KL y acuerdo top-1 frente al modelo profesor.
- Riesgo de alucinacion: no cuantificado; el uso de decodificacion especulativa MTP-5 puede introducir divergencia adicional respecto a la decodificacion sin drafts.
- Compresion agresiva a 2,75 bpw: aunque el acuerdo top-1 es del 94,6-94,7%, un 5% de divergencia en la distribucion puede afectar a tareas sensibles.
- Idiomas y sesgos: no se documenta la cobertura linguistica ni evaluaciones de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los repositorios de kernels y recetas pueden tener sus propias condiciones que no se detallan en la model card.
- Repositorio con 0 descargas y 0 likes, publicado el 2026-12-28: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2-FLARE
- Modelo base: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-PAIR8K-2.75bpw-TP2
- Recetas FLARE: `eidonix-ai/flare-recipes@fbc0ca68`
- Kernels FlashInfer: `eidonix-ai/flashinfer@bvt33-pair8k` (commit 73581b3f7)
