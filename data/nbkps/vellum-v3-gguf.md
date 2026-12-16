# nbKPS/Vellum-v3-GGUF

## Resumen

Vellum v3 es un ajuste fino (post-entrenamiento) del modelo Thinking Machines Inkling-2-Mini, desarrollado de forma independiente por Kith Precision Services (nbKPS). Se trata de un modelo de arquitectura MoE con 26.976.354.816 parámetros totales en pesos, entrenado de forma nativa en Apple Silicon Metal mediante el framework open source Kith Incubator. Su enfoque principal es el rendimiento en tareas de código, agentes y razonamiento, con especial énfasis en la reducción de la verbosidad del razonamiento y en la fiabilidad de los turnos generados.

La ficha corresponde al repositorio GGUF `nbKPS/Vellum-v3-GGUF`, que distribuye dos cuantizaciones del modelo: una versión MXFP4 (14,0 GiB) y una versión compacta IQ2_M (10,1 GiB). El modelo está diseñado para servirse con el motor Annul, que incluye decodificación especulativa sin modelo borrador (SoloSpec) y compresión de caché KV TQ4, permitiendo contextos de hasta 1M de tokens en GPUs de consumo como la RTX 3090 o en plataformas AMD Strix Halo con memoria unificada.

La relevancia de este lanzamiento radica en su combinación de licencia Apache 2.0, un tamaño que cabe en hardware de consumo (10-14 GiB de pesos) y mejoras verificadas frente a su versión anterior (Vellum-v1) en precisión y concisión del razonamiento, lo que lo hace atractivo para despliegues locales de agentes de código y automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con controladores de bucle recurrentes, 24 capas × 3 pasadas) |
| Parametros totales | 26.976.354.816 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según configuración de Annul con caché KV TQ4) |
| Tipos de cuantizacion | MXFP4, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo se basa en `thinkingmachines/Inkling-2-Mini` y emplea una arquitectura MoE con un esquema recurrente de bucle (`inkling2_loop`, 24 capas con 3 pasadas). El post-entrenamiento se realizó de forma nativa en Apple Silicon Metal con el framework Kith Incubator, aplicando dos técnicas principales: selección on-policy de turnos completos ("quiet-clarity") sobre 207 turnos de entrenamiento y 23 de validación en dominios agentic, coding, reasoning y SWE con tool calls nativos; y OPD (on-policy distillation) con clipping en cero desde Inkwell v2 (902/904) sobre los controladores de bucle nativos (`blk.{6..17}.loop_{msg_query,q/k/v/ffn_ctrl_{forget,gain}}`, escala 0.6) y LoRA en la salida de atención (`blk.{14..23}.attn_output`, r=16, α=32, escala 1.0).

La fusión se realizó en F32 exacto para los 118 tensores afectados, manteniendo los tensores de expertos byte-idénticos en MXFP4 o IQ2_M, sin cambios en runtime, ABI ni kernels entre las builds de Annul para Apple Silicon Catalyst-Metal, AMD Strix Halo Catalyst-AQL y Vulkan/CUDA. El modelo integra además decodificación especulativa sin borrador (SoloSpec) y compresión de caché KV TQ4 como parte de su stack de servicio.

## Capacidades

- Generación de texto con modo de razonamiento (thinking) y control de esfuerzo (`EFFORT=low`).
- Programación y resolución de tareas de software (coding y SWE).
- Razonamiento matemático y científico de alta precisión.
- Soporte nativo de tool calls / function calling.
- Capacidades agénticas y razonamiento multi-paso.
- Razonamiento conciso: p50/p95 de 295/945 caracteres, con reducción del 11,2% en media y del 36,3% en cola máxima frente a Vellum-v1.
- Decodificación especulativa SoloSpec sin modelo borrador y caché KV comprimida TQ4.
- Contexto extensible hasta 1M tokens en configuraciones con Annul.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de código autónomos: el modelo puede ejecutar tareas de SWE multi-paso con tool calls nativos y un razonamiento conciso (p50 de 295 caracteres), lo que reduce el consumo de tokens en bucles agénticos y mejora la tasa de turnos saludables (0,9956).
- Asistentes de programación en local: con 10,1 GiB en IQ2_M cabe en una RTX 3090 de 24 GB y ofrece 80 tok/s en modo thinking, adecuado para autocompletado y revisión de código en estaciones de trabajo sin GPU de datacenter.
- Automatización de razonamiento matemático y científico: los resultados reportados (171/171 en math y 150/150 en science) lo hacen apto para pipelines de verificación y resolución de problemas con salida estructurada (format 738/738).
- Atención al cliente con contexto largo: la ventana de hasta 1M tokens con caché KV TQ4 permite mantener conversaciones multi-turno con historial extenso y documentación adjunta en un solo contexto.
- Despliegue en hardware de consumo y plataformas unificadas: funciona en RTX 3090 (CUDA sm_86), AMD Strix Halo (gfx1151, 128 GB de memoria unificada) y Apple Silicon, con throughput agregado de 249 tok/s en C=8 (RTX 3090) y 191 tok/s en C=16 (Strix Halo).
- Pipelines de CI/CD con verificación de código: su formato de salida consistente (100% en 738/738) y ausencia de truncamientos (0 truncations) permiten integrarlo en comprobaciones automáticas de parches y generación de tests.
- Evaluación de modelos y benchmarking interno: el conjunto `full-904-v6` y la comparativa A/B de 152 jugadas ofrecen una referencia reproducible para medir regresiones en ajustes finos propios.

## Benchmarks y rendimiento

Resultados reportados por el creador en `full-904-v6` (EFFORT=low, TEMP=0.85, TOP_P=1, TOP_K=0, MIN_P=0.05):

| Benchmark | Resultado |
|---|---|
| Full 904-play board | 898/904 (99,34%) |
| Unseen (692/697) | 99,28% |
| Math | 171/171 (100,0%, healthy 0,980) |
| Science | 150/150 (100,0%, healthy 0,996) |
| Coding | 149/150 (99,3%) |
| SWE | 149/150 (99,3%) |
| Reasoning | 148/150 (98,7%) |
| Agentic | 131/133 (98,5%) |
| Tier hard | 60/60 (100,0%) |
| Healthy-turn rate | 0,9956 |
| Format | 738/738 (100,0%) |

Comparativa A/B de 152 jugadas no vistas en Apple Silicon Catalyst-Metal frente a Vellum-v1: 152/152 (100,0%) vs 151/152 (99,3%), con -11,2% de razonamiento medio en coding/SWE/reasoning/agentic (-36,3% en cola máxima) y -33% de desajustes `final≠reasoning` en estrés de hard/math/science.

Throughput medido con SoloSpec sin borrador (pack IQ2_M, TQ4 KV, 1M ctx, Annul main @ b4e42ab):

| Plataforma | C=1 greedy thinking | C=1 direct greedy / sampled | Prefill 2.716 tok | C=4 agg | C=8 agg | C=16 agg |
|---|---|---|---|---|---|---|
| NVIDIA RTX 3090 (24 GB, 8 lanes) | 80,08 tok/s | 68,38 / 67,73 tok/s | 2.392,4 tok/s (1,13 s TTFT) | 125,80 / 112,83 | 249,34 / 243,56 | no disponible |
| AMD Strix Halo (128 GB, 24 lanes) | 38,68 tok/s | 35,49 / 35,49 tok/s | 1.547,4 tok/s (1,75 s TTFT) | no disponible | 130,25 / 133,31 | 191,89 / 191,42 |

## Requisitos de hardware

- VRAM estimada: 14,0 GiB para la cuantización MXFP4 y 10,1 GiB para IQ2_M, más caché KV TQ4 y overhead del runtime.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB GDDR6X, sm_86), AMD Ryzen AI Max+ 395 / Strix Halo (128 GB de memoria unificada, gfx1151) y Apple Silicon (Catalyst-Metal arm64).
- Cabe en GPU de consumo: sí, en RTX 3090 con IQ2_M o MXFP4 y en plataformas con memoria unificada; no se reportan pruebas en GPUs de gama inferior.
- Opciones de despliegue: Annul (`annul_vellum_serve`) con builds Catalyst-CUDA, Catalyst-AQL y Catalyst-Metal; se admite decodificación especulativa SoloSpec opcional y caché KV TQ4. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 1,13 s de TTFT en RTX 3090 y 1,75 s en Strix Halo para 2.716 tokens de prefill; 80,08 tok/s en C=1 (RTX 3090) y 38,68 tok/s (Strix Halo); escalado agregado hasta 249 tok/s (C=8, RTX 3090) y 191 tok/s (C=16, Strix Halo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vellum v3 (este repo) | 26,98B totales (MoE) | hasta 1M (Annul + TQ4) | 898/904 en full-904-v6; 80 tok/s C=1 en RTX 3090 | Apache 2.0 | GGUF en Hugging Face |
| Vellum-v1 | no disponible | no disponible | 151/152 en A/B de 152 jugadas | no disponible | referenciado por el autor |
| Inkwell v2 | no disponible | no disponible | 902/904 (fuente de OPD) | no disponible | referenciado por el autor |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | modelo base en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, salvo los resultados parciales citados por el creador.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se reportan tasas específicas; el creador declara 0 leaks y 0 hurting words en su evaluación, pero no hay datos independientes.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto de 1M tokens depende de la configuración de Annul con caché KV TQ4 y no está garantizado en otros runtimes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un derivado independiente de Inkling 2 Mini y no está avalado por Thinking Machines Lab; conviene revisar la licencia del modelo base.
- Caveats para producción: los benchmarks son reportados por el creador y no verificados de forma independiente; el despliegue recomendado depende de Annul (builds específicas para sm_86, gfx1151 y arm64) y no se documentan alternativas como vLLM, llama.cpp u Ollama; el repositorio tiene 860 descargas y 0 likes, lo que indica adopción limitada y poca validación comunitaria; la cuantización IQ2_M puede degradar la calidad frente a MXFP4 en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Vellum-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Kith Incubator (framework de entrenamiento): https://github.com/Kith-Precision-Services
- Annul (motor de inferencia): https://github.com/Kith-Precision-Services/annul
- Ficha del autor en OnPremModels: https://onpremmodels.com/u/nbkps
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
