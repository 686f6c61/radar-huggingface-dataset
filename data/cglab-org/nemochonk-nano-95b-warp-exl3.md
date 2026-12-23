# cglab-org/NemoChonk-Nano-95B-Warp-EXL3

## Resumen

NemoChonk-Nano-95B-Warp-EXL3 es una cuantizacion mixta por experto del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por cglab-org. El checkpoint original tiene 95B parametros totales con 7B activos por token, y esta version lo comprime a 31,0 GiB (2,52 bits por peso de media) mediante EXL3 v1.7.5 con codebook `mul1` y asignacion de bits guiada por saliencia, conservando los 512 expertos enrutados de cada capa sin poda.

La relevancia practica es inmediata: reduce casi a la mitad el tamano del checkpoint oficial MXFP4 (59 GiB) y permite ejecutar un MoE de 95B en una sola GPU de 48 GB o en equipos con 64 GB de memoria unificada (DGX Spark, Strix Halo, Apple Silicon M-series). Segun la model card, mantiene o mejora el rendimiento del checkpoint oficial en tool calling (92/100 en TEB Hardmode frente a 91) e instruction following (96,0% en IFEVAL frente a 92,4%), con una perdida moderada en codigo (LCB-150: 62,0% frente a 72,0%).

El modelo es solo texto: se omiten el codificador de vision y el MTP del checkpoint base para ajustar el uso de VRAM. La licencia es la Mistral 5 Ecosystem Open Weight License, gestionada como `other` en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 512 expertos enrutados por capa; cuantizacion EXL3 trellis `mul1` |
| Parametros totales | 95B (modelo base); 16.070.999.263 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 65.536 tokens (configuracion de servido `--max-seq-len 65536`) |
| Tipos de cuantizacion | EXL3 mixta por experto a ~2,52 bpw: `lm_head` 6,0 bpw; capas densas y de atencion de borde 5,0 bpw; primeras y ultimas 4 capas MoE 3,5 bpw; expertos enrutados en tres niveles 3,0 / 2,5 / 2,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other` en el Hub) |
| Formato de pesos | safetensors con cuantizacion EXL3 (no compatible con GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Mistral 5 con 95B parametros totales y 7B activos por token, con 512 expertos enrutados por capa. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos proceden integramente del checkpoint original de Mistral, sin reutilizacion de pesos de terceros ni poda de expertos.

El proceso de cuantizacion usa EXL3 v1.7.5 con codebook `mul1`, `out_scales: auto` y `moe_router_bias_space: score`. La calibracion de Hessian se realizo con un conjunto propio compuesto al 55% por codigo y contenido tecnico (`nano_coding_cal.safetensors`), orientado a preservar generacion de codigo, razonamiento y trayectorias estructuradas de tool calling. La asignacion de bits es guiada por saliencia y por experto, con un suelo de 2,0 bpw y sin expertos a 1,5 bpw. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en contexto largo (hasta 65.536 tokens).
- Razonamiento: evaluado en MMLU-Pro con modo de razonamiento (`--eval-thinking`).
- Generacion de codigo: evaluada en LCB-150 y CRUXEval.
- Tool calling y function calling: evaluado en `tool-eval-bench` v3.3.1 Hardmode con 109 escenarios, con resultado de 92/100.
- Seguimiento de instrucciones: 96,0% en IFEVAL.
- Capacidades de agente y razonamiento multi-paso derivadas del soporte de tool calling y del formato de trayectorias estructuradas usado en la calibracion.
- Capacidades multilingues: no disponible.
- Modo de razonamiento tipo think: la evaluacion se ejecuto con `--eval-thinking`, lo que indica soporte de etiquetas think en el modelo base.
- Vision y audio: no soportados; el codificador de vision del checkpoint base se omite deliberadamente en esta cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: con 65.536 tokens de contexto y 96,0% en IFEVAL, el modelo puede mantener conversaciones multi-turno largas con historial extenso y seguir instrucciones de politica de negocio de forma consistente.
- Agentes de automatizacion con herramientas: el 92/100 en TEB Hardmode lo hace adecuado para agentes que encadenan llamadas a APIs, interpretan resultados y deciden el siguiente paso en flujos multi-paso.
- Asistente de codigo en IDE o pipelines de integracion continua: soporta generacion de codigo y trayectorias estructuradas; su rendimiento en LCB-150 (62,0%) es inferior al checkpoint oficial, por lo que encaja mejor en tareas asistidas con revision humana que en generacion autonoma de codigo complejo.
- Despliegue en hardware de gama alta para consumo: al ocupar 31,0 GiB, cabe en una GPU de 48 GB o en un DGX Spark de 64 GB de memoria unificada, lo que permite servir un MoE de 95B en equipos de escritorio o nodos pequenos.
- Procesamiento de documentos tecnicos largos: el contexto de 65.536 tokens permite analizar informes, especificaciones o bases de codigo extensas en una sola pasada sin troceado agresivo.
- Servicio concurrente de bajo coste: con 34,2 tok/s por stream a concurrencia 4 (unos 137 tok/s agregados en DGX Spark), es viable para cargas de varios usuarios simultaneos en un unico nodo.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de cuantizacion mixta por experto guiada por saliencia frente al MXFP4 oficial.

## Benchmarks y rendimiento

Evaluacion head-to-head con el mismo motor (WarpGrid) y el mismo harness. La media ponderada se calcula como 35% codigo (20% LCB-150 + 15% CRUXEval), 30% tool calling (TEB), 25% razonamiento (MMLU-Pro) y 10% instruction following (IFEVAL).

| Modelo | Tamano | Media ponderada | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (n=1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original Nano-95B MXFP4 (512E) | 59,0 GiB | 86,1 | 91/100 (198/218) | 98,0% | 92,4% | 82,0% | 72,0% |
| NemoChonk-Nano-95B-Warp-EXL3 (este) | 31,0 GiB | 83,5 | 92/100 (200/218) | 96,0% | 96,0% | 78,0% | 62,0% |
| Nano-95B REAP-384E MXFP4 | 44,0 GiB | 81,9 | 89/100 (195/218) | 98,0% | 90,0% | 70,0% | 70,0% |
| turboderp sc_2.60bpw EXL3 (512E) | 31,8 GiB | no disponible | 58,0% en 50/109 (interrumpido) | no disponible | no disponible | no disponible | no disponible |

Rendimiento medido en NVIDIA DGX Spark (GB10, WarpGrid CUDA):

| Metrica | Valor |
|---|---|
| Decodificacion un usuario (c=1) | 55,0 tok/s mediana, 57,0 tok/s pico |
| Decodificacion concurrente (c=4) | 34,2 tok/s por stream, ~137 tok/s agregados |
| Tiempo de carga | ~11 s desde NVMe |

## Requisitos de hardware

- VRAM estimada: 31,0 GiB de pesos; con cache KV FP16 y contexto de 65.536 tokens, el consumo total supera los 32 GB, por lo que se recomienda un minimo de 48 GB.
- GPU recomendadas: una sola GPU de 48 GB (A6000, L40S, RTX 6000 Ada), H100 o A100 de 80 GB, o equipos de memoria unificada de 64 GB como DGX Spark (GB10), Strix Halo o Apple Silicon M-series.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB con contexto largo; el checkpoint oficial MXFP4 de 59 GiB tampoco cabe.
- Opciones de despliegue: WarpGrid (CUDA, ROCm y Metal, con servidor compatible con OpenAI), ExLlamaV3 (Python, `exllamav3 >= 1.7.5`) y TabbyAPI con backend ExLlamaV3. No es compatible de forma nativa con llama.cpp (solo GGUF), vLLM ni SGLang.
- Latencia y throughput: 55,0 tok/s en decodificacion de un usuario y 137 tok/s agregados con concurrencia 4 en DGX Spark; carga del modelo en unos 11 s desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Warp-EXL3 | 95B totales / 7B activos | 65.536 | EXL3 mixto, 31,0 GiB | Media ponderada 83,5; TEB 92/100; IFEVAL 96,0% | Mistral 5 Ecosystem Open Weight |
| Nano-95B MXFP4 oficial | 95B totales / 7B activos | no disponible | MXFP4, 59,0 GiB | Media ponderada 86,1; TEB 91/100; IFEVAL 92,4% | Mistral 5 Ecosystem Open Weight |
| Nano-95B REAP-384E MXFP4 | 95B totales / 7B activos (384 expertos) | no disponible | MXFP4, 44,0 GiB | Media ponderada 81,9; TEB 89/100; IFEVAL 90,0% | Mistral 5 Ecosystem Open Weight |
| turboderp sc_2.60bpw EXL3 | 95B totales / 7B activos | no disponible | EXL3, 31,8 GiB | 58,0% en 50/109 escenarios TEB (interrumpido) | Mistral 5 Ecosystem Open Weight |

Frente al checkpoint oficial, esta cuantizacion sacrifica 2,6 puntos de media ponderada, concentrados en codigo y razonamiento, a cambio de reducir el tamano un 47% y mejorar tool calling e instruction following. Frente a la variante REAP-384E, que poda expertos, mantiene los 512 expertos y obtiene mejor media ponderada con menor tamano.

## Limitaciones y advertencias

- Perdida medible en generacion de codigo: LCB-150 cae de 72,0% a 62,0% y CRUXEval de 98,0% a 96,0% respecto al MXFP4 oficial; tambien baja MMLU-Pro de 82,0% a 78,0%.
- Solo texto: sin codificador de vision ni MTP; no admite entradas de imagen ni audio.
- Compatibilidad restringida: el formato EXL3 trellis `mul1` con bits mixtos por experto no funciona en llama.cpp, vLLM ni SGLang; obliga a usar WarpGrid, ExLlamaV3 o TabbyAPI.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de tasas de alucinacion; el descenso en MMLU-Pro sugiere mayor probabilidad de errores en razonamiento complejo.
- Idiomas: no se especifica la cobertura linguistica; no hay datos de rendimiento multilingue.
- Licencia: Mistral 5 Ecosystem Open Weight License, con condiciones que deben revisarse antes de uso comercial; no es una licencia permisiva estandar.
- Sesgos: no se ha publicado informacion sobre sesgos del modelo base ni de la cuantizacion.
- Reproducibilidad: los benchmarks se obtuvieron con un harness propio (`tool-eval-bench` v3.3.1, repositorio privado) y ajustes de muestreo concretos (temperatura 1,0, top-p 1,0, min-p 0,005); los resultados pueden variar con otra configuracion.
- Adopcion temprana: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint se publico en diciembre de 2026; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Harness de evaluacion de tool calling (repositorio privado): https://github.com/cglab-PRIVATE/tool-eval-bench
