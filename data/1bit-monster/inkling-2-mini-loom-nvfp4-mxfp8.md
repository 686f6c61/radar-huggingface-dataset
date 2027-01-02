# 1bit-MONSTER/Inkling-2-Mini-loom-NVFP4-MXFP8

## Resumen

Inkling-2-Mini-loom-NVFP4-MXFP8 es una recard de formato y kernels, publicada por el usuario 1bit-MONSTER, del modelo base Inkling-2-Mini de Thinking Machines (Apache-2.0) en su versión GGUF de Unslo`th. El modelo original es un transformer con mezcla de expertos (MoE) enrutados que combina expertos cuantizados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), permitiendo ejecución con kernels nativos de precisión de 4 y 8 bits.

La contribución principal de esta recard no es un nuevo entrenamiento, sino la disp onibilidad de los expertos enrutados de las capas 20-23 en el formato exacto publicado por Thinking Machines (MXFP8), byte a byte idéntico, en lugar de la recuantización Q8_0 de Unslo`th, junto con kernels NVFP4/MXFP8 generados para la plataforma Loom sobre GPU AMD Strix Halo (gfx1151). Incluye además especificación de decodificación especulativa mediante el drafter DSpark (profundidad de borrador 3) y un conjunto de ficheros de bloqueo (`model.json.lock`) con revisiones y hashes sha256.

El modelo resuelve el problema de ejecutar un modelo MoE cuantizado en hardware AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S, XDNA 2 NPU) con precisión mixta nativa, obteniendo ~91 tok/s de decodificación y ~2,09k tok/s de prefill a 16k de contexto, con una divergencia KL media frente a la referencia de 0,004583 ± 0,000189. Es relevante porque demuestra que es posible conservar la cuantización original del autor del modelo sin pérdida medible apreciable en kernels propietarios/abiertos de AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados; implementación sobre engine Loom para AMD (gfx1151) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (arquitectura MoE, número de expertos por token no publicado en la card) |
| Longitud de contexto | 16k+ soportados (medido a 16k de prefill; ventana máxima no especificada) |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), GGUF UD-Q4_K_XL (pesos base de Unslo`th), Q8_0 (drafter DSpark) |
| Idiomas soportados | No disponible (la card original de Thinking Machines puede declarar idiomas; esta recard no lo indica) |
| Licencia | Apache-2.0 (sujeto a Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | Kernel Loom + GGUF UD-Q4_K_XL (fuente Unslo`th) + MXFP8 (subset de expertos) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) desarrollado por Thinking Machines. Su arquitectura incluye expertos enrutados (routed experts) en distintas capas, con un vocabulario de 200.058 tokens (según la reference KLD medida con `llama-perplexity --kl-divergence -c 512 -b 2048` sobre 4.080 posiciones). La recard no detalla número de capas, dimensión oculta, número de expertos, ni datos de entrenamiento (tokens, corpus, RLHF/DPO). No hay información sobre alineación o desalineación; simplemente se trata de una redistribución con kernels específicos.

El detalle técnico único destacable es el uso de decodificación especulativa mediante un drafter DSpark (Q8_0, profundidad de borrador 3) y kernels de decodificación, prefill y gate/up/down de la MoE que operan en NVFP4 y MXFP8 nativos sobre Loom. Las capas 20-23 conservan los tensores MXFP8 exactos de Thinking Machines (16 tensores), y las capas 0-19 conservan NVFP4 byte a byte desde el GGUF original. La verificación se hizo con GGUFs equivalentes en pesos (capas 20-23 reescritas como BF16), obteniendo 6/6 en respuestas conocidas, 8/8 en la regla de desempate y KLD media de 0,004583 ± 0,000189 con top-1 de 97,99 ± 0,22 %, frente a 0,004571 / 98,02 % del recard principal.

## Capacidades

- Generación de texto en modo solo-texto (la card indica explícitamente "text-only").
- Decodificación especulativa para acelerar la generación en entornos con recursos limitados (drafter DSpark con profundidad 3).
- Inferencia a partir de GGUF UD-Q4_K_XL con arquitectura MoE cuantizada a 4/8 bits nativos en GPU AMD.
- Ejecución sobre Loom (engine `hrx-loom 0.3.0`) en gfx1151 (AMD Strix Halo), con kernels nativos NVFP4/MXFP8 para gate/up/down.
- Capacidades de prefill y decode de larga duración: mediciones con contexto de 16k.
- Compatibilidad con la API de huella (fingerprint) de `llama-perplexity` para validación KLD frente a referencia f32.
- No hay indicación de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de calidad de cuantizaciones mixtas en producción: esta recard permite comparar directamente el impacto de NVFP4 en capas 0-19 y MXFP8 en capas 20-23 frente a una referencia f32, usando los valores KLD y top-1 publicados como control de regresión en un pipeline de CI que reconstruya pesos equivalentes.
- Despliegue local en AMD Strix Halo (Ryzen AI MAX+ 395): un desarrollador puede ejecutar el modelo con ~2,09k tok/s de prefill y ~91 tok/s de decode a 16k mediante `hrx-loom 0.3.0`, utilizando el drafter DSpark para mantener la latencia por debajo de umbrales interactivos.
- Prototipado de asistentes conversacionales en equipos sin GPU NVIDIA: el recard, junto con la guía de Strix Halo (`1bit.gg/strix-halo.html`), permite montar un servidor OpenAI-compatible o CLI local con `llama.cpp`/Loom sin depender de CUDA.
- Investigación en cuantización de MoE: los tensores MXFP8 byte-idénticos de las capas 20-23 y los NVFP4 del GGUF constituyen un caso de estudio reproducible para medir cuánto se pierde al recuantizar (Q8_0 de Unslo`th) frente a preservar el formato publicado.
- Validación de motores (engine): el `model.json.lock` con revisiones, tamaños y sha256 permite ejecutar pruebas de reproducibilidad del motor Loom (`github.com/1bit-MONSTER/engine`) y comparar contra el recard principal bajo el mismo criterio (KLD con `llama-perplexity` en CPU x86-64).
- Integración de prefill rápido para documentos largos: con 16k de contexto y ~2k tok/s de prefill se puede procesar un documento técnico completo antes de responder, útil en resúmenes, extracción de información y QA sobre specs.
- Telemetría de modelos locales: los datos de rendimiento (tok/s, KLD, top-1) publicados en `1bit.gg/models.html` y en las notas semanales permiten construir informes comparativos de throughput entre recards alternativas (mainline vs. NVFP4/MXFP8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Se incluyen, sin embargo, métricas internas de calidad y rendimiento:

| Metrica | Inkling-2-Mini-loom-NVFP4-MXFP8 | Inkling-2-Mini-loom (mainline r8) |
|---|---|---|
| KLD media vs. referencia f32 | 0,004583 ± 0,000189 | 0,004571 |
| Top-1 match vs. referencia | 97,99 ± 0,22 % | 98,02 % |
| Decode (16k prefill) | 90,7-91,1 tok/s | igual al mainline |
| Prefill 16k | 2.085-2.094 tok/s | igual al mainline |
| Near-tie rule | 8/8 | no disponible |
| Known answers | 6/6 | no disponible |

El protocolo de medición es `llama-perplexity --kl-divergence-base ref-mini-f32factors-512x16.kld --kl-divergence -c 512 -b 2048 -t 12` sobre x86-64 CPU, 16 chunks de 512 tokens (4.080 posiciones puntuadas), vocabulario completo de 200.058 tokens. La referencia f32 tiene sha256 `b9c2ddf518f9782c3edf3fab4fc193c124267fb9f7093c3289a51f5bfa6e4e60`. El entorno de las métricas tok/s es `strixhalo (gfx1151), hrx-loom 0.3.0`.

## Requisitos de hardware

- VRAM estimada: no disponible en la card; depende del tamaño del GGUF UD-Q4_K_XL y del drafter Q8_0. Un MoE cuantizado a ~4 bits en media y 200.058 tokens de vocabulario requiere cálculo aparte (no confirmado aquí).
- GPU objetivo: AMD Strix Halo (iGPU Radeon 8060S, gfx1151) dentro del Ryzen AI MAX+ 395, con XDNA 2 NPU. La card está centrada en esta plataforma.
- GPU NVIDIA no soportada explícitamente: aunque incluye kernels NVFP4/MXFP8, la recard no declara compatibilidad verificada con CUDA/GPUs NVIDIA.
- Memoria del host: se recomienda configuración del Ryzen AI MAX+ 395 con memoria unificada (documentación en `1bit.gg/strix-halo.html`, no detallada aquí).
- Opciones de despliegue: `hrx-loom 0.3.0` (engine propia), `llama.cpp`-compatible para GGUF base, y el engine de `github.com/1bit-MONSTER/engine` (Apache-2.0).
- Latencia y throughput: decode 90,7-91,1 tok/s y prefill 16k 2.085-2.094 tok/s con el drafter DSpark activado en x86-64 CPU + iGPU.
- Repo: 0.0 GB en Hugging Face, porque los pesos no están en esta card; se enlazan desde `unsloth/Inkling-2-Mini-GGUF @8078d149` y `1bit-MONSTER/Inkling-2-Mini-MXFP8-experts @a9955ddd`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-loom-NVFP4-MXFP8 | No disponible (MoE) | 16k+ | KLD 0,004583; top-1 97,99 %; 91 tok/s decode | Apache-2.0 (+ AU Policy) | Recard en HF, pesos en repos separados |
| Inkling-2-Mini-loom (mainline r8) | No disponible (MoE) | 16k+ | KLD 0,004571; top-1 98,02 % | Apache-2.0 | HF (`1bit-MONSTER/Inkling-2-Mini-loom`) |
| Inkling-2-Mini (Thinking Machines, original) | No disponible (MoE) | No disponible | Referencia f32 | Apache-2.0 | `thinkingmachines/Inkling-2-Mini` |
| Inkling-2-Mini-GGUF (Unslo`th) | No disponible (MoE) | No disponible | Q8_0 en capas 20-23 | Apache-2.0/otros | `unsloth/Inkling-2-Mini-GGUF` |

Las comparaciones con modelos de otros proveedores (Llama, Qwen, etc.) no están disponibles en la información suministrada; no se realizan inferencias sobre ellos.

## Limitaciones y advertencias

- La card es solo-texto: no soporta visión, audio ni otras modalidades.
- No se declaran capacidades de tool calling, function calling ni uso en agentes; no debe asumirse compatibilidad con APIs de herramientas estándar.
- Sesgos conocidos: no se documentan en la información disponible; conviene derivar la evaluación de la card original de Thinking Machines.
- Riesgo de alucinación: no cuantificado en la card (no hay datos tipo TruthfulQA/HalluEval); depende del modelo base.
- Restricciones de licencia: Apache-2.0 más la Model Acceptable Use Policy de Thinking Machines (`thinkingmachines.ai/model-acceptable-use-policy`), a la que está sujeto el uso. Debe revisarse antes de uso comercial en productos derivados.
- Fiabilidad de las mediciones KLD: se obtuvieron sobre GGUFs equivalentes en pesos con capas 20-23 reescritas a BF16 (valor al que decodifica MXFP8), no sobre el modelo exacto de esta recard; pequeñas desviaciones son esperables.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta; el modelo tiene muy poca validación comunitaria y la fecha de actualización es 2026-12-28, con repositorios de pesos externos. No es un artefacto autocontenido.
- Requiere revisiones fijadas (`model.json.lock` con sha256): si los repos externos cambian de revisión, la reproducibilidad depende de re-descargar las revisiones exactas.
- El pipeline de inferencia (`loom-serve`) y los kernels NVFP4/MXFP8 son propios de 1bit-MONSTER; no se garantiza compatibilidad con `vLLM`, `TGI` ni otras runtimes estándar.
- No se indica longitud máxima de contexto oficial ni comportamiento más allá de 16k.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom-NVFP4-MXFP8
- Recard principal (r8): https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Pesos GGUF base (Unslo`th): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de benchmark: https://1bit.gg/bench.html
- Notas semanales (HF Spaces): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Código del engine: https://github.com/1bit-MONSTER/engine
- Issue de comparación (engine#3158): https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue de tabla completa de brazos (engine#3333): https://github.com/1bit-MONSTER/engine/issues/3333#issuecomment-7094765005 y https://github.com/1bit-MONSTER/engine/issues/3333#issuecomment-7097237085
- Política de uso aceptable del modelo: https://thinkingmachines.ai/model-acceptable-use-policy/
