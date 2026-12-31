# jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Mistral AI (base `mistralai/NemoChonk-Nano-95B-A7B-Preview`) y redistribuido en cuantizaciones GGUF por el usuario jdziat. Se trata de un modelo MoE híbrido de 95.192.439.439 parámetros totales con aproximadamente 6.700 millones de parámetros activos (denominación A7B), por lo que el coste computacional por token se corresponde con el de un modelo de ~7B pese a su tamaño total.

El modelo está post-entrenado específicamente para tareas agenticas de ingeniería de software y programación de horizonte largo, con una ventana de contexto nativa declarada de 1 millón de tokens. La relevancia de esta publicación radica en que jdziat ofrece variantes cuantizadas de precisión sub-3 bits (QTIP2 de 28 GiB y GSQ-RCO de 26 GiB) que, según la model card, permiten ejecutar el modelo completo en una única GPU de 32 GB sin descarga parcial de expertos MoE, junto con proyectores de visión Pixtral y borradores MTP para decodificación especulativa.

La distribución requiere el runtime Newt: según el autor, llama.cpp de upstream no soporta la arquitectura `nemochonk`, ni QTIP 2-bit, ni FLUTE-4b, ni AllPQ4_1, ni el borrador MTP hermano. El repositorio ocupa 840,5 GB e incluye múltiples variantes de cuantización, proyectores de visión y borradores de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 32 capas Gated Delta Product + 8 capas sparse MQA+DSA, Latent MoE de 512 expertos, con MTP (multi-token prediction) |
| Parametros totales | 95.192.439.439 (~95,19B) |
| Parametros activos | ~6,7B (A7B) |
| Longitud de contexto | 1.000.000 tokens nativos (según model card); validaciones en 32K por slot |
| Tipos de cuantizacion | QTIP2-28G, GSQ-RCO-26G (IQ2_XXS), MXFP4, AllPQ4_1, PQ4_1, Q4_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF (shards; MXFP4 en 2 shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos tipos de capas: 32 capas basadas en Gated Delta Product (mecanismo de atención recurrente/lineal de la familia Gated DeltaNet) y 8 capas de atención dispersa MQA+DSA, combinadas con una capa Latent MoE de 512 expertos y un módulo MTP para predicción multi-token y decodificación especulativa. El modelo base es un post-entrenamiento de Mistral AI orientado a SWE agentico y programación de horizonte largo, con ventana de contexto nativa de 1M tokens.

Sobre el modelo base, jdziat aplica un pipeline de cuantización y "curación" específico: cuantización QTIP de 2 bits con ponderación Hessiana para la parte MoE, selección FLUTE-4b de capas "hero" (capas 0, 1, 38 y 39) más expertos compartidos y GDN, imatrix 3D por experto (`quantize-gsq` con 9,55M filas mejoradas mediante error-feedback por bloques) y ciclos de curación KL Top-64 (120 pasos en la variante QTIP, 80 pasos en 4x MI325X DP para la variante GSQ-RCO). La variante insignia MXFP4 se obtuvo con TIES/WiSE-FT por capas en fase A y RLVR con OPDVR+ICEPOP+SimKO en fase D, con control de canary sin degradación. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO).

## Capacidades

- Generación de texto en inglés con razonamiento de horizonte largo y contexto extendido (hasta 1M tokens nativos).
- Generación y edición de código en varios lenguajes: las validaciones del autor cubren Python, Rust, Go, JavaScript y Bash.
- Capacidades agenticas de ingeniería de software: resolución de tareas multi-paso con uso válido de herramientas (la variante QTIP2 reporta 100,0% de JSON de herramientas válido en Agent SWE-20).
- Tool calling y function calling.
- Multimodalidad imagen-texto-a-texto mediante proyectores Pixtral (`mmproj-BF16` y `mmproj-Q8_0`): OCR de PNG, extracción de gráficos y razonamiento sobre diagramas de arquitectura, según la model card.
- Decodificación especulativa mediante borradores MTP (`MTP-Aligned-BF16-MXFP4.gguf` y `MTP-QuantAligned-BF16-MXFP4.gguf`).
- Modo de razonamiento: la model card no detalla etiquetas think ni un modo thinking explícito; no disponible.
- Soporte de audio: no disponible.

## Casos de uso

- Resolución automatizada de incidencias de software (SWE agentico): ejecutar un agente que lee un repositorio, localiza el fallo y genera un parche en Python, Rust, Go o JavaScript. La variante QTIP2-28G reporta 100,0% en Agent SWE-20 (20/20) dentro de una única GPU de 32 GB, lo que permite mantener el bucle del agente en local sin descarga de expertos.
- Asistentes de programación en IDE con contexto de repositorio: la ventana nativa de 1M tokens permite cargar árboles de proyecto y ficheros completos, y la cuantización de 26–28 GiB hace viable el despliegue en estaciones de trabajo con 32 GB de VRAM.
- Revisión de código y generación de pruebas en pipelines de CI/CD: servir el modelo con el runtime Newt y la variante GSQ-RCO-26G (4.295 t/s de prefill y 135,5 t/s de decode en KILN, según el autor) para tareas de generación de tests y corrección de estilo sobre diffs.
- Extracción de información de documentos escaneados: con `mmproj-Q8_0` (1,70 GiB), realizar OCR y extracción estructurada de tablas y gráficos de informes o facturas, integrando el modelo en un pipeline de ingesta documental en inglés.
- Razonamiento sobre diagramas técnicos: interpretar diagramas de arquitectura de sistemas y generar descripciones o documentación a partir de imágenes, validado por el autor en combinaciones MXFP4+mmproj-BF16 y GSQ-RCO-26G+mmproj-Q8_0.
- Agentes multi-paso con llamadas a herramientas: construir flujos que consulten APIs y ejecuten comandos mediante tool calling con JSON válido (100,0% reportado en la variante QTIP2), lo que reduce fallos de parseo en orquestadores.
- Evaluación y benchmarking local de cuantizaciones: el repo reúne variantes IQ2_XXS, QTIP2, MXFP4, Q6_K y Q8_0, lo que permite comparar calidad (MATH-500, LiveCodeBench) frente a footprint en memoria en una misma máquina.

## Benchmarks y rendimiento

Datos publicados en la model card de la redistribución (no son mediciones independientes):

| Variante | Agent SWE-20 | LiveCodeBench v6 | MATH-500 | HumanEval / HE+ | PPL WikiText-2 |
|---|---|---|---|---|---|
| QTIP2-28G-Healed-RLVR (28,25 GiB) | 100,0% (20/20) | 76,7% (46/60; 32K por slot) | 87,0% | no disponible | 7,536 |
| GSQ-RCO-26G-RLVR (27,32 GiB, IQ2_XXS) | 75,0% (15/20) | no disponible | 86,0% | no disponible | 1,483 (eval_ppl) |
| v3-AllPQ4_1-Full (no curado) | no disponible | 70,0% | no disponible | no disponible | no disponible |
| Flagship MXFP4 v3 (54,02 GiB) | 95–100% | 81,1% (142/175) / 86,7% (60 problemas) | 89,0% | 90,9% / 85,4% | 6,6967 |
| Referencia ISTA-DASLab IQ2_XXS | 45% | no disponible | 84% | no disponible | no disponible |
| Modelo base Mistral | 35% | no disponible | no disponible | no disponible | no disponible |

Rendimiento de decodificación declarado en KILN sin ROCm:

| Variante | Prefill | Decode |
|---|---|---|
| QTIP2-28G | 2.181,8 t/s | 95,06 t/s |
| GSQ-RCO-26G | 4.294,9 t/s | 135,48 t/s |
| Flagship MXFP4 v3 | 4.880,1 t/s | 139,14 t/s |

Especificidad de los borradores MTP (evaluada frente a objetivos concretos):

| Borrador | Top-1 | Top-5 | NLL | Aceptación en vivo |
|---|---|---|---|---|
| MTP-Aligned-BF16-MXFP4 (objetivo Master) | 66,81% (+10,95 pp vs Base MTP) | 87,71% (+9,02 pp) | 1,4498 | 125,2 t/s en ROCm |
| MTP-QuantAligned-BF16-MXFP4 (objetivo GSQ-RCO-26G) | 68,43% (+10,67 pp) | 88,78% (+8,58 pp) | 1,3867 | 51,8% de aceptación |

## Requisitos de hardware

- Variante QTIP2-28G-Healed-RLVR: 28,25 GiB de disco, 28,07 GB en GPU; cabe completa en una GPU de 32 GB (R9700 o RTX 5090 según la model card) sin descarga parcial de expertos MoE.
- Variante GSQ-RCO-26G-RLVR: 27,32 GiB; también cabe en 32 GB de VRAM.
- Variante Flagship MXFP4 v3: 54,02 GiB en dos shards; requiere 64–96 GB de GPU o memoria unificada (el autor menciona Strix Halo con 128 GB).
- Variantes Q6_K (72,84 GiB) y Q8_0 (94,29 GiB, marcadas v1): requieren 96–128 GB o más, en servidor o memoria unificada.
- Add-ons: `mmproj-BF16` 3,14 GiB, `mmproj-Q8_0` 1,70 GiB, borradores MTP 4,76 GiB cada uno; se suman al cómputo del footprint de VRAM.
- Runtime obligatorio: última versión de Newt (releases en GitHub del autor). llama.cpp de upstream no soporta la arquitectura `nemochonk`, QTIP 2-bit, FLUTE-4b, AllPQ4_1 ni el borrador MTP hermano.
- Throughput declarado: entre 95 y 139 t/s de decode según variante en KILN; el autor reporta mejoras de entre 29,5% y 7,21x en prefill y 13,5%–33% en decode frente a ROCm HIP, aunque no se detalla la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF QTIP2-28G) | 95,19B totales / ~6,7B activos | 1M nativo; 32K por slot validados | SWE-20 100%, LCB v6 76,7%, MATH-500 87,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (jdziat) |
| NemoChonk-Nano-95B-A7B-Preview (GGUF GSQ-RCO-26G, IQ2_XXS) | 95,19B / ~6,7B | ídem | SWE-20 75%, MATH-500 86,0% | ídem | Hugging Face (jdziat) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,19B / ~6,7B | 1M nativo | SWE-20 35% (según el autor de la cuantización) | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |
| ISTA-DASLab IQ2_XXS (mismo modelo base) | 95,19B / ~6,7B | ídem | SWE-20 45%, MATH-500 84% | no disponible | no disponible |

No se dispone de datos para comparar con alternativas de otros fabricantes de tamaño similar; no disponible.

## Limitaciones y advertencias

- El idioma soportado es exclusivamente inglés: el uso en otros idiomas, incluido el español, no está validado.
- Todos los benchmarks provienen de la model card del autor de la cuantización, no de una evaluación independiente, y las cifras de SWE-20 se obtienen sobre un conjunto de 20 tareas, lo que implica alta varianza estadística.
- Requiere el runtime Newt; la model card advierte de que llama.cpp de upstream no carga estas variantes, lo que limita la portabilidad a ecosistemas estándar (vLLM, Ollama, TGI).
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones propias (etiquetada como `other`); deben revisarse antes de uso comercial y redistribución.
- Al ser cuantizaciones sub-3 bits, existe degradación documentada frente al modelo insignia MXFP4 (por ejemplo, MATH-500 87,0% frente a 89,0%, y LCB v6 76,7% frente a 81,1%).
- Los datos de SWE-20 con la variante GSQ-RCO-26G fueron obtenidos en condiciones de evaluación distintas (model card no especifica el clamp de contexto); las cifras de LiveCodeBench v6 varían según la ventana por slot (68,3% con 8K frente a 76,7% con 32K).
- Riesgo de alucinación inherente a modelos de este tipo; no se han publicado tasas de error por campos ni auditorías de sesgos.
- No se documentan los datos de entrenamiento del modelo base (composición, tokens, alineación), por lo que no puede evaluarse el riesgo de contaminación en benchmarks.
- La model card no detalla reproducibilidad de las cifras de MTP ni el tamaño exacto de KV cache por configuración de contexto; no disponible.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Newt (releases): https://github.com/jdziat/newt
- Repositorio Newt (código): https://github.com/jdziat/newt
- Licencia (LICENSE.md en el repo): https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF/blob/main/LICENSE.md
- Assets de benchmarks y hardware fit: https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF/tree/main/assets
