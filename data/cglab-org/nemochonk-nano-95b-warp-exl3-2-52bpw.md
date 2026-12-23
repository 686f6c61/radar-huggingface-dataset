# cglab-org/NemoChonk-Nano-95B-Warp-EXL3-2.52bpw

## Resumen
NemoChonk-Nano-95B-Warp-EXL3-2.52bpw es una cuantizacion EXL3 de 2.52 bits por peso (31,0 GiB) del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por cglab-org. El modelo base es un transformer disperso (MoE) de Mistral con 95,19B parametros totales y unos 7B activos por token (A7B), orientado a generacion de texto, razonamiento, codigo y tool calling. La cuantizacion emplea asignacion de bits guiada por saliencia por experto, preservando los 512 expertos enrutados de cada capa sin poda.

La relevancia practica es que reduce el checkpoint oficial MXFP4 de 59 GiB a 31 GiB, de modo que cabe en una unica GPU de 48 GB o en maquinas con 64 GB de memoria unificada (DGX Spark, Strix Halo, Apple Silicon M-series). Segun la model card, mantiene o mejora el rendimiento del checkpoint oficial en tool calling (92/100 en TEB Hardmode frente a 91) e instruction following (96,0% en IFEVAL frente a 92,4%), con una fidelidad de pesos global del 97,59% en similitud coseno.

Es un artefacto de cuantizacion para despliegue en produccion, no un modelo nuevo: no incluye el encoder de vision ni el MTP del base, y requiere motores con soporte nativo de EXL3 (WarpGrid, ExLlamaV3, TabbyAPI), no siendo compatible con llama.cpp, vLLM ni SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (disperso, 512 expertos enrutados por capa) |
| Parametros totales | 95,19B (16.070.999.263 parametros de pesos en metadatos del Hub; 95,19B en la model card) |
| Parametros activos | ~7B (sufijo A7B del modelo base) |
| Longitud de contexto | 65.536 tokens (configuracion de serving recomendada) |
| Tipos de cuantizacion | EXL3 trellis mixed-bit, 2,52 bpw de media; `lm_head` 6,0 bpw, atencion/densas 5,0 bpw, capas MoE sensibles 3,5 bpw, expertos 3,0/2,5/2,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors (EXL3 v1.7.5, codebook `mul1`, `out_scales: auto`) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de Mistral (familia Mistral 5) con 95,19B parametros totales y aproximadamente 7B activos por token. La cuantizacion EXL3 v1.7.5 usa codebook `mul1`, `out_scales: auto` y `moe_router_bias_space: score`, con calibracion Hessiana sobre un conjunto propio compuesto al 55% por codigo y contenido tecnico (`nano_coding_cal.safetensors`) para proteger generacion de codigo, razonamiento y trayectorias estructuradas de tool calling.

La asignacion de bits es guiada por saliencia y por experto: `lm_head` a 6,0 bpw, atencion de borde y capas densas a 5,0 bpw, primeras y ultimas 4 capas MoE a 3,5 bpw, y los 512 expertos enrutados por capa en tres niveles (3,0 bpw los de mayor saliencia, 2,5 bpw intermedios, 2,0 bpw suelo), sin expertos a 1,5 bpw ni poda. No hay datos disponibles sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades
- Generacion de texto conversacional y de proposito general en ingles y otros idiomas (idiomas no detallados).
- Razonamiento y matematicas: evaluado en MMLU-Pro (78,0%) y con modo thinking en el harness de evaluacion.
- Generacion de codigo: evaluado en CRUXEval (96,0%) y LCB-150 (62,0% con `n=1` y sin auto-reparacion).
- Tool calling / function calling: 92/100 en TEB Hardmode (109 escenarios), con 200/218 llamadas correctas.
- Instruction following: 96,0% en IFEVAL.
- Soporte de agentes y razonamiento multi-paso mediante tool calling estructurado.
- Capacidades multilingues: no disponibles en detalle.
- Sin vision ni audio: el encoder de vision y el MTP del modelo base se omitieron en esta cuantizacion.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para historiales largos y documentacion de producto, con buen instruction following (96,0% IFEVAL).
- Agentes de tool calling en produccion: con 92/100 en TEB Hardmode, es adecuado para orquestar APIs, consultas a bases de datos y flujos multi-paso donde la fiabilidad de la llamada a funcion es critica.
- Asistente de codigo en IDE o CI/CD: 96,0% en CRUXEval y 62,0% en LCB-150 permiten autocompletado, generacion de tests y revision de codigo; la calibracion al 55% en codigo protege estas tareas.
- Razonamiento tecnico y analisis documental: MMLU-Pro de 78,0% con modo thinking para resumenes tecnicos, extraccion estructurada y preguntas sobre documentacion larga.
- Despliegue en hardware de borde o estacion de trabajo: 31 GiB caben en una GPU de 48 GB o en un DGX Spark de 64 GB de memoria unificada, con 55 tok/s en decodificacion de un usuario y ~137 tok/s agregados con 4 streams.
- Servidor OpenAI-compatible autoalojado: WarpGrid expone `/v1/chat/completions`, lo que permite sustituir APIs comerciales en entornos con requisitos de privacidad o coste.
- Evaluacion comparativa de cuantizaciones: util como referencia de hasta donde se puede comprimir un MoE de 95B manteniendo tool calling e instruction following.

## Benchmarks y rendimiento

Evaluacion head-to-head con el checkpoint oficial MXFP4, mismo motor (WarpGrid) y mismo harness:

| Modelo | Tamano | Weighted Avg | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (n=1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original Nano-95B MXFP4 (512E) | 59,0 GiB | 86,1 | 91/100 (198/218) | 98,0% | 92,4% | 82,0% | 72,0% |
| NemoChonk-Nano-95B-Warp-EXL3-2.52bpw | 31,0 GiB | 83,5 | 92/100 (200/218) | 96,0% | 96,0% | 78,0% | 62,0% |

Fidelidad de pesos frente al checkpoint oficial:

| Tier de tensor | Bits | Similitud coseno | SQNR |
|---|---:|---:|---:|
| `lm_head` | 6,0 bpw | 0,9997 | 31,64 dB |
| Atencion de borde y FFN densa | 5,0 bpw | 0,9992 | 27,76 dB |
| Capas MoE sensibles (primeras y ultimas 4) | 3,5 bpw | 0,9949 | 19,89 dB |
| Expertos enrutados de alta saliencia | 3,0 bpw | 0,9896 | 16,86 dB |
| Expertos enrutados de saliencia media | 2,5 bpw | 0,9797 | 13,95 dB |
| Expertos enrutados frios (suelo) | 2,0 bpw | 0,9598 | 11,03 dB |

Fidelidad global: 97,59% de similitud coseno ponderada por parametros sobre los 95,19B; 99,86% en el backbone no-MoE (5,00B parametros).

Throughput medido en NVIDIA DGX Spark (GB10, WarpGrid CUDA):
- Decodificacion de un usuario (`c=1`): 55,0 tok/s de mediana, pico de 57,0 tok/s.
- Decodificacion concurrente (`c=4`): 34,2 tok/s por stream, ~137 tok/s agregados.
- Tiempo de carga del modelo: ~11 s desde NVMe.

## Requisitos de hardware
- VRAM para inferencia: 31,0 GiB de pesos; con cache KV FP16 y contexto de 65.536 tokens se necesita margen adicional, por lo que se recomienda una GPU de 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: una unica GPU de 48 GB (A6000, L40S, RTX 6000 Ada) o superiores; H100/A100 de 80 GB con holgura. En memoria unificada: DGX Spark (GB10), AMD Strix Halo y Apple Silicon M-series con 64 GB o mas.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090/3090) a 2,52 bpw; si en GPUs profesionales de 48 GB.
- Opciones de despliegue: WarpGrid (CUDA, ROCm, Metal, servidor OpenAI-compatible), ExLlamaV3 (Python, `exllamav3 >= 1.7.5`) y TabbyAPI con backend ExLlamaV3. No es compatible con llama.cpp (solo GGUF), vLLM ni SGLang por el formato EXL3 trellis mixed-bit.
- Latencia y throughput: 55,0 tok/s (mediana) en single-user y ~137 tok/s agregados con 4 streams en DGX Spark; carga en ~11 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Warp-EXL3-2.52bpw | 95,19B totales / ~7B activos (MoE) | 65.536 | Weighted Avg 83,5; TEB 92; IFEVAL 96,0% | mistral-5-ecosystem-open-weight-license | Hugging Face, 31,0 GiB |
| Original Nano-95B MXFP4 | 95,19B totales / ~7B activos (MoE) | no disponible | Weighted Avg 86,1; TEB 91; IFEVAL 92,4% | mistral-5-ecosystem-open-weight-license | Hugging Face, 59,0 GiB |
| Otras cuantizaciones EXL3 del mismo base | 95,19B totales / ~7B activos | no disponible | no disponible | dependiente del autor | no disponible |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion a 2,52 bpw degrada especialmente razonamiento (MMLU-Pro baja de 82,0% a 78,0%) y codigo en un solo intento (LCB-150 baja de 72,0% a 62,0%).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: el contexto maximo recomendado es de 65.536 tokens; los idiomas soportados no se detallan.
- Restricciones de licencia: licencia mistral-5-ecosystem-open-weight-license (etiquetada como `other`); es necesario revisar el `LICENSE.md` antes de uso comercial.
- Compatibilidad: el formato EXL3 trellis mixed-bit no es soportado por llama.cpp, vLLM ni SGLang; solo funciona con WarpGrid, ExLlamaV3 y TabbyAPI.
- Sin vision ni audio: el encoder de vision y el MTP del modelo base se omitieron, por lo que no puede procesar imagenes.
- Requisitos de memoria: no cabe en GPUs consumer de 24 GB; requiere 48 GB o memoria unificada de 64 GB.
- Modelo recien publicado (0 descargas, 0 likes en el Hub), sin validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp-EXL3-2.52bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de evaluacion tool-eval-bench: https://github.com/cglab-PRIVATE/tool-eval-bench (enlace privado en la model card)
- Licencia: LICENSE.md en el repositorio del modelo
- Motor WarpGrid: no disponible (sin URL en la informacion proporcionada)
- ExLlamaV3: no disponible (sin URL en la informacion proporcionada)
