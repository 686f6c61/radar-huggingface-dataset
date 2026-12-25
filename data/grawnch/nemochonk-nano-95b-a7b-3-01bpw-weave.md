# Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave

## Resumen
NemoChonk-Nano-95B-A7B-3.01bpw-Weave es una cuantización de casi pérdida nula (near-lossless) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), publicado por el usuario Grawnch. Se trata de un modelo MoE híbrido de 95.000 millones de parámetros totales con 7.000 millones activos, que combina bloques Gated DeltaProduct (GDP), Sparse MQA y una arquitectura Shortcut MoE de 512 expertos con top-10 enrutamiento y 3 residuos anchos (num_residuals=3). El checkpoint resultante ocupa 40,42 GiB en disco (43 shards safetensors), frente a los 55,15 GiB de la referencia MXFP8+MXFP4, y mantiene una perplejidad prácticamente idéntica al profesor BF16 (dPPL de -0,13 %).

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo de 95B con visión y modo de razonamiento en una única GPU de 40 GB (A100-40GB) o en 48-64 GB de Apple Silicon con un 0 % de offload de expertos, gracias a una mezcla de cuantización QTIP-V3 a 3,01 bpw en los expertos enrutados y un espinazo híbrido SWZ8_G32 a ~8,5 bpw. Incluye además un borrador especulativo empaquetado (IsoWreath-Parallel) y un cabezal MTP de profundidad 3 que elevan el throughput de decodificación hasta 305 tok/s en HTTP en una RTX PRO 6000 Blackwell.

El modelo está pensado para despliegues de inferencia locales o en servidores de gama media con runtime propio (wv_runtime >= v1.5.46), y soporta 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi) con entrada de imagen y texto. Su licencia es la mistral-5-ecosystem-open-weight-license, por lo que conviene revisar los términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: Gated DeltaProduct (GDP) rank-3 Householder + Sparse MQA + Shortcut MoE (512 expertos, top-10) + Wide Residual (num_residuals=3) + MTP de profundidad 3 |
| Parametros totales | 95B (aproximado, segun el nombre del modelo) |
| Parametros activos | 7B |
| Longitud de contexto | No disponible de forma explicita; la model card menciona KV de 8K Q8 y 32K FP8 en los ejemplos de VRAM, y 66K con --kv-offload ram |
| Tipos de cuantizacion | QTIP-V3 (V3_FROB_G256, cb_mode=2, L=16) a 3,0124 bpw en expertos enrutados; SWZ8_G32 (~8,5 bpw) en el espinazo híbrido y en el vision tower; SWZ4_G32 en el borrador IsoWreath-Parallel; BF16 en embeddings y routers |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (43 shards) + directorio isowreath_par/ + JSONs |

## Arquitectura y entrenamiento
El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer híbrido que sustituye parte de la atención clásica por capas Gated DeltaProduct (una variante de atención lineal con estados recurrentes de rango 3 mediante transformaciones de Householder) combinadas con Sparse MQA. El bloque FFN es un Shortcut MoE con 512 expertos y top-10, distribuido en 28 bloques, más FFNs compartidas y densas. La profundidad residual es 3 (Wide Residual), lo que permite que los logits y los routers se mantengan en FP32/BF16 sin pérdida apreciable.

Esta publicación no es un reentrenamiento, sino una cuantización WV-v8.1 del checkpoint base. Los expertos enrutados se comprimen con QTIP-V3 a 3,0124 bpw uniformes (un único slab homogéneo, n_cold=0), mientras que el espinazo (GDP, Sparse MQA, FFNs compartidas y lm_head) se cuantiza con Cholesky-GPTQ SWZ8_G32 a ~8,5 bpw con GEMV Split-K coalescido a 128B. El vision tower también va en SWZ8_G32 y se carga de forma perezosa solo en turnos con imagen. Se incluye un cabezal MTP (multi-token prediction) de profundidad 3 a 3,01 bpw y un borrador especulativo IsoWreath-Parallel de 5 capas SWZ4_G32 con shortlist de 64K ordenada por frecuencia, fijado en L2. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto multimodal: pipeline image-text-to-text, con torre de visión SWZ8_G32 cargada bajo demanda.
- Razonamiento y modo de pensamiento: la model card menciona un modo "think" (etiquetas think) con throughput medido en la RTX PRO 6000.
- Generación de código: se reportan pruebas con python y rust en el benchmark de decodificación especulativa.
- Tool calling / function calling: se menciona explícitamente tool_calls en las mediciones de throughput.
- Razonamiento multi-paso y soporte de agentes: inferido del soporte de tool calls y del modo think, aunque no se detalla en la model card.
- Multilingüe: 12 idiomas declarados (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Decodificación especulativa integrada: IsoWreath-Parallel (auto-descubierto, paridad greedy bit-exacta 5/5) y MTP nativo de profundidad 3.
- Compatibilidad de runtime: CUDA, Vulkan, Metal, Apple Silicon, Blackwell sm_120.

## Casos de uso
- Asistente multimodal en local para estaciones de trabajo con una A100-40GB o una RTX 6000/L40S de 48 GB: el modelo cabe al 100 % en VRAM (37,80 GiB con --embed-in-ram y KV de 8K Q8) y procesa turnos de imagen y texto sin offload de expertos, lo que permite flujos de análisis de documentos o capturas con latencia de decodificación de ~190 tok/s.
- Agente de código en pipelines de CI/CD: el soporte de tool_calls y el modo think, junto con la decodificación especulativa (222-305 tok/s en HTTP según dominio), lo hacen adecuado para agentes que ejecutan herramientas, parchean repositorios y validan tests en python o rust.
- Atención al cliente multilingüe: los 12 idiomas declarados y el contexto extensible (hasta 32K FP8 o 66K con --kv-offload ram) permiten conversaciones multi-turno con historial largo en una única GPU de 48 GB.
- Servicio de inferencia batcheada en servidor: con BS=64 se miden 1.105 tok/s agregados, lo que encaja en un backend de API interna para clasificación, resumen o generación con SLA moderado.
- Despliegue en Apple Silicon (48-64 GB): el runtime soporta Metal y el checkpoint de 40,42 GiB cabe en un Mac Studio o MacBook Pro de gama alta, habilitando asistentes privados sin conexión con visión y tool calling.
- Prototipado de investigación en MoE híbridos: al ser una cuantización near-lossless (dPPL -0,13 % frente al profesor BF16), sirve para reproducir experimentos de razonamiento o evaluación de agentes sin necesitar el checkpoint completo de 55 GiB.
- Evaluación de decodificación especulativa: el borrador IsoWreath-Parallel empaquetado y el MTP de profundidad 3 permiten medir ganancias de throughput (hasta 464 tok/s en nsys con M=8, tau=4,65) en entornos de investigación.

## Benchmarks y rendimiento
Los datos provienen de mediciones directas de los shards safetensors frente a los logits del profesor nativo mistralai/NemoChonk-Nano-95B-A7B-Preview sobre 40.920 posiciones de tokens retenidas (4 dominios core + 6 dominios OOD multilingües, código poliglota y JSON tool-call, con 0 solapamiento de 12-gramas con la calibración).

| Modelo / Tier | Tamano en disco | ALL-10 KLD | CORE-4 KLD | OOD-6 KLD | ALL-10 PPL (dPPL %) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nativo MXFP8-spine + MXFP4-experts (referencia) | 55,15 GiB | 0,007981 | 0,004379 | 0,010382 | 3,8902 (-0,42 %) | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-3.01bpw-Weave (este) | 40,42 GiB | 0,028783 | no disponible | no disponible | 3,9013 (-0,13 %) | 94,50 % | 99,83 % |
| NemoChonk-Nano-95B-A7B-2.25bpw-Weave | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-1.74bpw-Weave | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento medido en RTX PRO 6000 G4 (sm_120a, wv_runtime v1.5.46):
- Prefill (4096 tokens, nsys): 21.471 tok/s (190,8 ms).
- Decode B=1 sin especulación: 187,1 tok/s (nsys) y 191,7-198,3 tok/s en wv-serve.
- Decode B=1 con IsoWreath-Parallel: 207-305 tok/s en HTTP (tool_calls 300-305, think 253-262, python 222-226, rust 206-219, prosa 198-207); 425,8 tok/s (M=4, tau=3,60) y 464,3 tok/s (M=8, tau=4,65) en nsys.
- Throughput batcheado: B=2 356 tok/s, B=4 512 tok/s, B=8 697 tok/s, BS=64 1.105 tok/s agregados (64/64 OK).
- Con 66K de contexto y --kv-offload ram: 171 tok/s con paridad bit-exacta.

## Requisitos de hardware
- VRAM pico en vivo (--embed-in-ram, KV 8K Q8, estados GDP y MTP): 37,80 GiB, con 0 % de offload de expertos.
- VRAM pico con embeddings en VRAM, KV 32K FP8 e IsoWreath-Parallel: 42,9 GiB.
- GPU recomendadas: A100-40GB (cabe completo), RTX 6000 Ada / L40S de 48 GB, RTX PRO 6000 Blackwell (sm_120), y configuraciones 2x24 GB (RTX 3090/4090) con 0 % de offload.
- Apple Silicon: 48-64 GB unificados con backend Metal.
- GPUs consumer: no cabe en una RTX 4090 de 24 GB con este tier; para 24 GB existen los tiers 2.25bpw (29,16 GiB, RTX 5090 de 32 GB) y 1.74bpw (23,0 GiB, RTX 4090/3090) del mismo autor.
- Opciones de despliegue: runtime propio wv_runtime >= v1.5.46 (binarios en Grawnch/wv-runtime-binaries), con soporte CUDA, Vulkan y Metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 190,8 ms para 4096 tokens; decode B=1 de 187-305 tok/s según configuración; hasta 1.105 tok/s agregados con batch 64 en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-3.01bpw-Weave | 95B totales / 7B activos | Hasta 32K FP8 / 66K con offload | PPL 3,9013; Top-1 94,50 %; 207-305 tok/s HTTP | mistral-5-ecosystem-open-weight-license | Hugging Face (Grawnch), 63 descargas |
| NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B / 7B activos | no disponible | no disponible (KLD 4,75x mayor que 3.01bpw según la model card) | mistral-5-ecosystem-open-weight-license | Hugging Face (Grawnch) |
| NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B / 7B activos | no disponible | no disponible (KLD 6,93x mayor que 3.01bpw según la model card) | mistral-5-ecosystem-open-weight-license | Hugging Face (Grawnch) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible | Referencia BF16 (profesor) | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |

No se dispone de datos de benchmarks de modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es obligatorio revisar el archivo LICENSE.md antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Dependencia estricta del runtime: requiere wv_runtime >= v1.5.46; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el modelo es una cuantización, no un ajuste alineado específicamente.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo ni de seguridad.
- Contexto: la longitud máxima no está declarada de forma explícita; las cifras de 8K, 32K y 66K corresponden a configuraciones de KV medidas, no a una ventana nominal garantizada.
- Idiomas: se declaran 12 idiomas, pero no se aportan métricas por idioma; el rendimiento en idiomas distintos del inglés podría degradarse.
- Cuantización agresiva en expertos (3,01 bpw): aunque la KLD es baja (0,028783), el Top-1 del 94,50 % implica un 5,5 % de desacuerdo con el profesor, relevante en tareas sensibles.
- Modo visión: la torre se carga de forma perezosa; en entornos con VRAM muy ajustada puede provocar picos de memoria en turnos con imagen.
- El modelo es una cuantización de terceros (Grawnch), no una publicación oficial de Mistral AI; la reproducibilidad y el soporte dependen del autor.

## Enlaces
- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
- Tier 2.25bpw: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Tier 1.74bpw: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
