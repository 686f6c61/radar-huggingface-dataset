# Grawnch/Qwen4-35B-A3B-3.51bpw-Weave

## Resumen

Qwen4-35B-A3B-3.51bpw-Weave (denominado WV-v8.2 Slip-Knot) es una cuantización elástica multimodal desarrollada por Grawnch sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 56,82B parámetros totales (20,5B en tabla Per-Layer Embedding y torre de visión de 27 bloques) según la model card. La cuantización utiliza precisión dual variable (1,51 bits para Slab A + 2,00 bits para Slab B en pesos MoE enrutados), con un total de 3,51 bits por peso medio (bpw) en la parte enrutada y ~3,83 bpw mezclado en las 40 capas completas.

El modelo está diseñado para resolver el reto de desplegar un MoE multimodal de gran tamaño en GPUs con VRAM limitada (8-24 GB+), mediante un mecanismo de "cinchado" elástico que retiene Slab A en memoria y carga dinámicamente Slab B según la puerta Learned Cinch Gate de 160 KB y una caché GPU LRU. Incluye un borrador especulativo DFlash2 SWZ4 integrado y soporte de vision, manteniendo paridad exacta en decodificación greedy M=1.

Es relevante por su capacidad de ofrecer un único checkpoint escalable desde 8 GB a 24+ GB de VRAM con degradación de calidad gradual (KLD 0,07146 a 0,34845 en mixto all-10), manteniendo rendimiento en tareas multilingües y VQA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención GDN/QSA, torre de visión de 27 bloques, tabla PLE Per-Layer Embedding |
| Parámetros totales | 56,82B (incluyendo 20,5B en PLE y torre de visión) |
| Parámetros activos | A3B (3B activos, inferido de nomenclatura) |
| Longitud de contexto | 32.768 tokens (configuración --max-seq 32768 en benchmarks) |
| Tipos de cuantización | Dual-Slab variable 1,51 + 2,00 bpw MoE (3,51 bpw enrutado); SWZ8 en spine denso, torre de visión y lm_head; SWZ4 en borrador especulativo DFlash2; PLE en ple_q8_0 con amax_lut4; NVFP4 alternativo para spine |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33,8 GB en repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con 56,82B parámetros totales y aproximadamente 3B activos por token, según se deduce del nombre. Incluye atención GDN y QSA en el spine denso, tabla Per-Layer Embedding de 20,5B parámetros para codificación posicional/embebido y una torre de visión de 27 bloques para procesamiento multimodal. La información disponible no detalla el volumen de tokens de entrenamiento ni si se aplicó RLHF/DPO.

La cuantización WV-v8.2 Slip-Knot introduce varias innovaciones: Slab A a 1,51 bpw y Slab B a 2,00 bpw en pesos MoE enrutados con cuantizador QTIP-V3 Dual-Slab; spine denso completo en SWZ8 (GDN, QSA, expertos compartidos y lm_head); torre de visión en SWZ8; PLE en formato q8_0 con mmap zero-copy; y Learned Cinch Gate de 160 KB distribuida en 40 capas que decide dinámicamente qué expertos cargar. Se incluye borrador especulativo DFlash2 SWZ4 con decodificación especulativa que logra 377,5 tok/s con 2,98 aceptación media.

## Capacidades

- Generación de texto y razonamiento multilingüe (según suite OOD-6 de la model card).
- Capacidades de visión nativas: VQA, image-text-to-text (pipeline_tag image-text-to-text).
- Generación y razonamiento de código (validado en bloque polyglot code de OOD-6).
- Tool calling verificado: 8/8 en modo headless con prefix-cache.
- Decodificación especulativa con borrador DFlash2 SWZ4 con paridad greedy exacta frente a M=1.
- ModoThinking: la model card no menciona etiquetas think; capacidad no disponible.
- Soporte multimodal imagen-texto con torre de visión de 27 bloques.
- Elasticidad VRAM configurable (8, 12, 16, 24+ GB).

## Casos de uso

- Atención al cliente multimodal multilingüe: el modelo gestiona conversaciones de múltiples turnos con 32K tokens de contexto y entrada de imágenes (capturas, documentos), ejecutable en GPU de 16 GB con calidad cinchada.
- Análisis de documentos e imágenes: clasificación y extracción de información de capturas o facturas mediante la torre de visión SWZ8 y VQA nativo.
- Despliegue en estaciones de trabajo con 8-12 GB VRAM: viable en RTX 3080/4070 para prototipado y aplicaciones interactivas con 94,3 tok/s (8 GB) o 134,5 tok/s (12 GB).
- Inferencia de alto rendimiento en GPU profesional: 374,9 tok/s en RTX PRO 6000 Blackwell con --vram-budget-gb 24, adecuado para servicios de generación con latencia baja.
- Agentes y tool calling: validado 8/8 en modo headless con prefix-cache; útil para asistentes que invocan APIs y razonamiento multistep.
- Razonamiento sobre código en pipelines: bloque polyglot code en OOD-6; adecuado para CI/CD con generación y revisión de código.
- Investigación en cuantización extrema: referencia para estudiar el trade-off KLD vs VRAM en cuantización dual-slab con cinchado aprendido.

## Benchmarks y rendimiento

Quality vs Native BF16 Teacher (10-Domain Blind Suite):

| Modo | Slab-B rate | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | p95 |
|---|---:|---:|---:|---:|---:|
| Full 3,51 bpw (tau=0.0) | 100,0% | 0,07146 | 0,06659 | 0,07876 | 0,2905 |
| Light Cinch (tau=0.3827) | 77,9% | 0,08600 | 0,07928 | 0,09606 | 0,3557 |
| Static Cinch (tau=0.7383) | 28,9% | 0,15820 | 0,14183 | 0,18222 | 0,6749 |
| Learned Cinch Gate (delta=-0.0625) | 29,2% | 0,14973 | 0,1370 | 0,16856 | 0,6258 |
| Learned Cinch Gate (delta=+0.50) | 42,9% | 0,12283 | 0,11428 | 0,13566 | 0,5167 |
| Learned Cinch Gate (delta=+1.00) | 60,1% | 0,09886 | 0,09219 | 0,10888 | 0,4093 |
| Slab A only (1,51 bpw) | 0,0% | 0,34845 | 0,31351 | 0,40085 | 1,4712 |

Rendimiento y VRAM (RTX PRO 6000 Blackwell, wv_runtime >= v2.0.1, --max-seq 32768):

| Perfil | Peak VRAM | Decode | Prefill 4K | ms/round | Mean Accept |
|---|---:|---:|---:|---:|---:|
| full_tau0_spec | 35,38 GiB | 377,5 tok/s | 23.470 tok/s | 7,78 | 2,980 |
| full_nospec (M=1) | 33,99 GiB | 254,2 tok/s | 23.517 tok/s | 3,93 | 1,000 |
| cap24 | 22,33 GiB | 374,9 tok/s | 20.733 tok/s | 7,84 | 2,980 |
| cap16 | 15,83 GiB | 157,6 tok/s | 6.459 tok/s | 17,97 | 2,817 |
| cap12 | 12,06 GiB | 134,5 tok/s | 5.019 tok/s | 21,13 | 2,817 |
| cap8 | 7,80 GiB | 94,3 tok/s | 1.085 tok/s | 10,61 | 1,000 |

Top-1 en ruta Learned Cinch Gate a 29% Slab-B: 86,61% vs 86,18% base.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 7,80 GiB (8 GB), 12,06 GiB (12 GB), 15,83 GiB (16 GB), 22,33 GiB (24 GB), 33,99-35,38 GiB sin límite para calidad total.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm120, CUDA) es la referencia con benchmarks. GPUs Blackwell con sm120 son el target declarado. Otras GPUs NVIDIA CUDA son presumiblemente compatibles pero no hay datos verificados.
- GPU consumer: cabe en GPUs de 8-16 GB (perfil cap8/cap12/cap16). No se indican modelos específicos como RTX 4090 o 3090.
- Despliegue: runtime propio wv-serve (wv_runtime >= v2.0.1) con pip install desde Grawnch/wv-runtime-binaries. No se mencionan soporte vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 374,9 tok/s en cap24; 254,2 tok/s M=1 bruto; prefill 4K de 5.019 a 23.517 tok/s según perfil.
- Requiere mmap de PLE para gestión de memoria y flag --slipknot-elastic auto para modo dinámico.
- El repo completo pesa 33,8 GB en safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Inferencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3.51bpw-Weave | 56,82B (3B activos) | 32.768 | Apache 2.0 | safetensors custom | wv-serve |
| Qwen4-35B-A3B-3.51bpw-NVFP4-Weave | 56,82B (3B activos) | 32.768 | Apache 2.0 | safetensors custom | wv-serve |
| Qwen/Qwen4-35B-A3B (base) | 56,82B (3B activos) | No disponible | Apache 2.0 | no disponible en esta ficha | no disponible |

El NVFP4-Weave de Grawnch es una alternativa centrada en spine NVFP4 con 102,6-126,5 tok/s en 8 GB y 182,2 tok/s en 16 GB.

## Limitaciones y advertencias

- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad absoluta: los KLD frente al teacher BF16 son medidos, no equivalentes exactos (0,07146 en modo completo).
- Sesgos y alucinaciones heredados de Qwen4-35B-A3B, no mitigados por cuantización; la model card no documenta sesgos conocidos.
- Idiomas soportados no declarados explícitamente; hay suite OOD-6 multilingual pero sin listado completo.
- La model card señala que el 3,51 bpw se refiere a pesos MoE enrutados; las 40 capas completas son ~3,83 bpw con spine SWZ8, lo que puede confundir a quien busque la cifra exacta.
- La cuantización extrema (Slab A a 1,51 bpw sin Slab B) degrada calidad significativamente: KLD 0,34845 en ALL-10, no recomendada para producción de calidad.
- La decodificación especulativa exige borrador DFlash2 SWZ4 integrado, lo que añade ~1,4 GiB sobre full_nospec (35,38 vs 33,99 GiB).
- Dependencia de un runtime propietario wv_runtime (>= v2.0.1) no estándar; no hay soporte descrito para vLLM, llama.cpp ni Ollama, lo que limita portabilidad.
- Los benchmarks se reportan solo en RTX PRO 6000 Blackwell sm120; el rendimiento en otras GPUs no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo fue creado y actualizado el mismo día (2026-12-29), por lo que no hay validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
- Alternativa NVFP4: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-NVFP4-Weave
- Papers, blogs y demos: no disponible
