# mxfp0/Swift-Qwen4-35B-A3B-NVFP4-MXFP8

## Resumen

Swift-Qwen4-35B-A3B-NVFP4-MXFP8 es un checkpoint cuantizado y "pre-empaquetado" que fusiona dos modelos base: nvidia/Qwen4-35B-NVFP4 (cuantizacion NVFP4 oficial de NVIDIA con ModelOpt) y ukisai/Swift-Qwen4-35B-A3B (un fine-tune orientado a reducir tokens de razonamiento con `reasoning_effort="xhigh"`). Lo publica el usuario mxfp0 en Hugging Face bajo licencia Apache 2.0 y esta pensado para inferencia en una unica GPU Blackwell (RTX 5090, SM120/SM121/SM100) usando el runtime NVIDIA Hyperflare (`flare`).

El modelo es un MoE de Qwen4 con 35B parametros totales y 3B activos (denominacion A3B), con torre de vision y pipeline `image-text-to-text`. La construccion conserva intactos los expertos enrutados, routers, expertos compartidos, hyperconnections, tabla PLE FP8, torre de vision, embeddings y `lm_head` del checkpoint de NVIDIA (124.008 tensores verificados byte a byte), mientras que 130 proyecciones de atencion GDN y QSA (capas 0 a 39) provienen del fine-tune Swift y se cuantizan a MXFP8 (E4M3 con `weight_scale` E8M0 por bloques de 32) mediante calibracion Hessian/GPTQ y refinamiento `ExactLeftNull`.

Su relevancia radica en que combina la calidad de los expertos NVFP4 de NVIDIA con la reduccion de tokens de Swift y una atencion MXFP8 pre-empaquetada, logrando en una sola RTX 5090 de 32 GB mas de 33K tok/s de prefill a 32K, 990.272 tokens de KV en NVFP4 y decodificacion de hasta 1.553 tok/s agregados con concurrencia C=8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion hibrida GDN y QSA, hyperconnections, PLE FP8 y torre de vision |
| Parametros totales | 35B (denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (denominacion A3B; recuento no verificado) |
| Longitud de contexto | Hasta 900K tokens verificados en recuperacion exacta (KV NVFP4 de 990.272 tokens en 32 GB) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, routers, expertos compartidos, KV cache) y MXFP8 (130 proyecciones de atencion GDN/QSA, E4M3 + E8M0 block-32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 45,7 GB; incluye tabla PLE de 20,5 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con atencion hibrida que combina capas GDN (Gated DeltaNet) y QSA (atención lineal/estado-espacio) en las 40 capas, junto con hyperconnections, una tabla PLE (Per-Layer Embedding) en FP8 y una torre de vision para entradas imagen-texto. Los expertos enrutados, routers, expertos compartidos y `lm_head` proceden sin modificaciones de nvidia/Qwen4-35B-NVFP4, cuantizados por NVIDIA con ModelOpt en W4A4 (NVFP4).

Las 130 proyecciones de atencion (capas 0 a 39) se sustituyen por los pesos del fine-tune ukisai/Swift-Qwen4-35B-A3B y se cuantizan a MXFP8 mediante dos etapas: una calibracion Hessian/GPTQ-MXFP8 sobre las 130 matrices en las 40 capas (que reduce el SSE de proyeccion en held-out un 51,3% frente a round-to-nearest MXFP8) y un refinamiento `ExactLeftNull` monotono de 1 coordenada por columna (`gamma=20`, `rank=16`, `narrow_rank=4` en `L39.k_proj`/`L39.v_proj` de 512 filas) aplicado a 13 proyecciones de steering en las capas 36 a 39, que reduce el error de steering por singular values izquierdos (`eL_dW`) entre un 57,7% y un 86,0% con error de round-trip MXFP8 de `0.0e+00`. El export verificado con Hyperflare stock produce 42/42 ficheros de pesos compilados bit-identicos (SHA-256 exacto en las 40 capas, `misc.safetensors` y la tabla PLE de 20,5 GB) frente al build `AMX_WIDE_ELN20`. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y modo de pensamiento con `reasoning_effort="xhigh"` nativo del fine-tune Swift.
- Razonamiento cientifico y de sentido comun (GPQA Diamond, GSM8K) y matematicas.
- Generacion y evaluacion de codigo (CUDA, Rust, JSON estricto) y tool calling / function calling estricto (6/6 en `strict_tools.py` con `xhigh` y con `off`).
- Comportamiento de agente multi-turno: evaluacion de coding-agent con 30 turnos sobre `vllm/v1` a 8K, 32K y 100K de contexto.
- Capacidades de vision: pipeline `image-text-to-text` con torre de vision heredada del checkpoint de NVIDIA; las evaluaciones de rendimiento se ejecutan con vision activada.
- Recuperacion de aguja en contexto largo: 9/9 exacta entre 32K y 254K, y exacta a 500K, 750K y 900K.
- Multilingue: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Razonamiento cientifico de alta exigencia en local: el modelo alcanza 87,63% en GPQA Diamond (dev seeds 0/1) y 85,86% en seeds de confirmacion, por lo que puede usarse para asistencia en preguntas de nivel doctorado sin salir de una unica RTX 5090.
- Agente de programacion multi-turno: con 449 tok/s agrupados en 30 turnos y ventana de 100K, es adecuado para integrarse en un bucle de edicion de codigo con tool calling estricto y salida JSON validada.
- Atencion al cliente o analisis documental de contexto muy largo: la KV cache NVFP4 de 990.272 tokens y la recuperacion exacta hasta 900K permiten procesar contratos, expedientes o repositorios completos en una sola pasada.
- Inferencia de bajo coste en produccion con concurrencia: a C=8 el modelo entrega 1.553 tok/s agregados con TTFT p50 de 0,111 s, suficiente para servir varios usuarios simultaneos en una GPU consumer.
- Evaluacion de calidad de cuantizacion: util como referencia para comparar NVFP4 frente a MXFP8 en proyecciones de atencion, con PPL full-vocab de 2,9849 frente a 2,9630 del checkpoint Swift de referencia.
- Procesamiento multimodal imagen-texto: la torre de vision integrada permite tareas de descripcion, extraccion de informacion de imagenes y preguntas sobre capturas combinadas con contexto textual largo.
- Prototipado de agentes con razonamiento controlado: el parametro `reasoning_effort="xhigh"` reduce el consumo de tokens (5.199,7 de media en GPQA frente a 7.834,7 del checkpoint NVIDIA) manteniendo precision, lo que abarata el coste por consulta.

## Benchmarks y rendimiento

| Benchmark | NVIDIA NVFP4 (`NX`) | Swift W4A16 (`SX`) | Este checkpoint (`AMX_WIDE_ELN20`) |
|---|---:|---:|---:|
| GPQA Diamond dev seeds 0/1 (n=396) | 88,13% (349/396) | 87,12% (345/396) | 87,63% (347/396) |
| GPQA Diamond confirmation seeds 2/3 (n=396) | no disponible | no disponible | 85,86% (340/396) |
| GPQA Diamond pooled 4-seed (n=792) | no disponible | no disponible | 86,74% (687/792) |
| GPQA tokens medios / mediana (dev) | 7.834,7 / 1.514,5 | 4.983,9 / 1.082,5 | 5.199,7 / 1.059,5 |
| IFBench `prompt_loose_accuracy` (n=600) | 51,33% (308/600) | 51,50% (309/600) | 53,17% (319/600) |
| IFBench `prompt_strict_accuracy` (n=600) | 43,33% (260/600) | 42,17% (253/600) | 44,33% (266/600) |
| IFBench tokens medios / mediana | 10.582 / 3.972,5 | 6.984 / 3.040 | 6.827,2 / 3.257,5 |
| PPL full-vocab exacta (60 pasajes, 7.680 pos) | 3,0339 (+2,39% vs SX) | 2,9630 (ref) | 2,9849 (+0,74% vs SX) |
| GSM8K-200 (C=8, `xhigh`) | no disponible | no disponible | 199/200 (99,5%) en 27,2 s |
| Eval determinista de tool y codigo estatico | no disponible | no disponible | 9/10 (5/5 tool calls, JSON estricto, CUDA/Rust/VRAM) |
| Function calls estrictos (`strict_tools.py`) | no disponible | no disponible | 6/6 (`xhigh`) y 6/6 (`off`) |
| Smoke y recuperacion de aguja | no disponible | no disponible | 7/7 smoke; 9/9 exacta (32K–254K) y exacta a 500K/750K/900K |

Rendimiento en una unica RTX 5090 (32 GB) con Hyperflare stock, KV NVFP4, DFlash2 y C=8:

| Carga de trabajo | Resultado |
|---|---|
| Prefill en frio (16K / 32K / 131K / 254K) | 32.678 / 33.231 / 31.329 / 28.561 tok/s (0,99 s a 32K; 4,18 s a 131K; 8,90 s a 254K) |
| Decodificacion single-stream T=1 (prosa / codigo / razonamiento) | 355 / 510 / 855 tok/s (5,82–6,26 ms/paso) |
| Decodificacion single-stream T=0 (prosa / codigo / razonamiento) | 374 / 533 / 902 tok/s (5,86–6,27 ms/paso) |
| Decodificacion concurrente (C = 1 / 2 / 4 / 8) | 335 / 595 / 922 / 1.553 tok/s agregados (TTFT p50 de 0,111 s a C=8) |
| Decodificacion de coding-agent (8K / 32K / 100K, 30 turnos) | 515 / 443 / 412 tok/s (449 tok/s agrupados) |
| Decodificacion segun profundidad de contexto (1K a 500K, thinking off) | 294 / 297 / 312 / 305 / 280 / 215 tok/s |
| Memoria GPU y pool KV | 32.002 / 32.607 MiB planos, 990.272 tokens KV NVFP4 (15.473 paginas, 77 slots de snapshot) |

No se ejecutaron Terminal-Bench 2.1 completo, SciCode, AA-LCR completo ni MMMU-Pro completo.

## Requisitos de hardware

- VRAM: el checkpoint esta disenado para una unica GPU de 32 GB (RTX 5090); en las pruebas ocupa 32.002–32.607 MiB con KV NVFP4 de 990.272 tokens y vision activada, sin OOM.
- GPU recomendadas: Blackwell con SM120/SM121/SM100 (RTX 5090 y aceleradores Blackwell de datacenter). El modelo depende de instrucciones NVFP4 y MXFP8, por lo que no es ejecutable en arquitecturas anteriores (Ampere, Ada, Hopper) sin conversion previa.
- Consumer GPU: si, cabe en una RTX 5090 de 32 GB; no cabe en GPUs consumer de 24 GB o menos con esta configuracion.
- Despliegue: runtime NVIDIA Hyperflare (`flare`) para el export pre-empaquetado; el autor menciona otros runtimes MXFP8/NVFP4 y `vllm/v1` para el bucle de coding-agent. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 31.329 tok/s a 131K y decodificacion de 855–902 tok/s en razonamiento single-stream; 1.553 tok/s agregados con C=8 y TTFT p50 de 0,111 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4-MXFP8 (este) | 35B totales / 3B activos | Hasta 900K verificados | GPQA 87,63% dev; IFBench loose 53,17%; PPL 2,9849 | Apache 2.0 | Hugging Face (mxfp0) |
| nvidia/Qwen4-35B-NVFP4 | 35B totales / 3B activos | no disponible | GPQA 88,13%; IFBench loose 51,33%; PPL 3,0339 | no disponible en la informacion | Hugging Face (nvidia) |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | GPQA 87,12%; IFBench loose 51,50%; PPL 2,9630 | no disponible en la informacion | Hugging Face (ukisai) |

## Limitaciones y advertencias

- Dependencia de hardware Blackwell: NVFP4 y MXFP8 requieren SM100/SM120/SM121; no hay pesos alternativos en el repo para GPUs anteriores.
- El recuento de parametros (35B totales, 3B activos) procede de la denominacion del modelo y no esta verificado; no se debe inferir VRAM a partir de el.
- El checkpoint es una fusion experimental con 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria independiente.
- Las evaluaciones se hicieron con prompts sin modificar, `reasoning_effort="xhigh"` y sin seleccion de respuestas, pero sobre un conjunto limitado de benchmarks; faltan Terminal-Bench 2.1, SciCode, AA-LCR y MMMU-Pro completos.
- El uso de `reasoning_effort="xhigh"` es necesario para reproducir los resultados; con otros valores el comportamiento y el consumo de tokens cambian.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de lenguaje, requiere verificacion en dominios sensibles.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla del ingles de las evaluaciones.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base (nvidia/Qwen4-35B-NVFP4 y ukisai/Swift-Qwen4-35B-A3B) tienen licencias no detalladas en la informacion disponible y deben verificarse antes de produccion.
- El repo ocupa 45,7 GB, con una tabla PLE de 20,5 GB, lo que exige almacenamiento y ancho de banda considerables.
- La verificacion bit-exacta se realizo contra un build concreto (`AMX_WIDE_ELN20`) y Hyperflare stock; otros runtimes pueden no reproducir el mismo comportamiento numerico.

## Enlaces

- Hugging Face: https://huggingface.co/mxfp0/Swift-Qwen4-35B-A3B-NVFP4-MXFP8
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint intermedio citado: AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 (revision `d2c6c8247b3f24f76fe19ed5aec0163b42a4b06b`)
- Repositorio de evaluacion citado: NVIDIA/Model-Optimizer (receta IFBench bajo `nemo-skills:26.03`)
- Script de regrade citado: AllenAI `regrade.py`
- Paper, blog o demo adicionales: no disponible
