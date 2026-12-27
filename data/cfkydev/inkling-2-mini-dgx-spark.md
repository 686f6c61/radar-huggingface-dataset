# cfkydev/Inkling-2-Mini-DGX-Spark

## Resumen
Inkling-2-Mini-DGX-Spark es un paquete de despliegue (serving stack) publicado por cfkydev para ejecutar el modelo base thinkingmachines/Inkling-2-Mini en hardware NVIDIA DGX Spark (GB10, arquitectura Blackwell SM120/SM121, 2x200GbE RoCE v2). No es un modelo entrenado desde cero: es un fine-tune/empaquetado del modelo base con pesos NVFP4/MXFP8 sin modificar, cache KV en BF16 exacto y una capa de integración para SGLang que incluye decodificación especulativa (DFlash2), parches nativos para MoE en SM121 y una topología configurable en TP=1/EP=1 o TP=2/EP=2.

Su relevancia radica en que ofrece un stack de inferencia verificado para contextos de hasta ~1M tokens sobre hardware de escritorio DGX Spark, con benchmark publicados de throughput, prefill en frío, latencia de primer token (TTFT) y concurrencia hasta C=16. El repositorio pesa 1,5 GB, declara 494.983.424 parámetros y se distribuye bajo licencia Apache 2.0.

La información disponible destaca sobre todo por sus mediciones operativas, no por capacidades de entrenamiento o calidad ML, de las que este repositorio no aporta datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags qwen3; nativo Blackwell SM120/SM121) |
| Parametros totales | 494.983.424 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | ~1M tokens (verificado hasta ~1M en benchmark) |
| Tipos de cuantizacion | NVFP4, MXFP8 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base es thinkingmachines/Inkling-2-Mini, empaquetado aquí con los tags qwen3 e inkling2-loop. El repositorio se describe como un stack de servicio "100% strictly lossless" para SGLang sobre 2 o 1 NVIDIA DGX Spark, manteniendo pesos NVFP4/MXFP8 oficiales sin modificar y cache KV en BF16 exacto.

Los componentes técnicos destacados son: parche nativo MoE para Blackwell SM120/SM121 (GB10, con configuración `128:swap_ab=1,tile_n=32`), comunicación EP=2 sobre 2x200GbE RoCE v2, decodificación especulativa DFlash2, un modo híbrido SAM (`INKLING2_SAM_HYBRID=1`) y seis niveles de esfuerzo de razonamiento configurables mediante `chat_template_kwargs.reasoning_effort` (none, minimal, low, medium, high, xhigh). La fidelidad se valida con NLL y PPL sobre short mix y teacher-forced echo, con 0 valores no finitos.

No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, ni procesos de RLHF/DPO en la información disponible.

## Capacidades
- Generación de texto en inglés con soporte de seis niveles de esfuerzo de razonamiento (`none` a `xhigh`).
- Tool calling y function calling (testado en RigMark Quality: 10/12 en 1x Spark, 11/12 en 2x Spark).
- Razonamiento multi-paso y tareas de edición de repositorios (Verbatim Repo-Edit con SAM + DFlash2, 275.8 tok/s en 2x).
- Contexto largo hasta ~1M tokens con recall verificado (2-Hop Needles: 21/24 en 1x, 22/24 en 2x; recall PASS en SWE-Trace hasta 980K–990K en 2x).
- Replica de modelo con decodificación especulativa (DFlash2) y modo SAM híbrido opt-in.
- Servicio con concurrencia hasta C=16 y escalonamiento multiusuario.
- No se declaran capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso
- Atención al cliente automatizada con conversaciones largas: el modelo soporta ventana de ~1M tokens con recall verificado, lo que permite mantener historiales extensos y documentación contractual en una sola sesión sobre DGX Spark.
- Generación de código en producción: soporta tool calling y razonamiento configurable; puede integrarse en pipelines de CI/CD con DFlash2 para decodificación rápida en lotes y CM con seis niveles de esfuerzo según latencia permitida.
- Edición de repositorios verbatim (SAM): el modo `INKLING2_SAM_HYBRID=1` permite ediciones exactas de código con 275.8 tok/s decode en 2x Spark, útil para agentes de refactorización.
- Procesamiento de trazas SWE largas: prefill en frío de 32K–990K a 1.407–7.609 tok/s según topología y profundidad; adecuado para analizar repositorios completos y logs extensos.
- Asistentes con tool calling en entornos con DGX Spark: el modelo puede atender hasta 16 usuarios concurrentes con 596.7 tok/s agregados en 2x Spark.
- Prototipado local de agentes con contexto muy largo: con 1x Spark (TP=1) se obtiene 1.12M KV pool y 103.9 tok/s decode en creación, suficiente para demos y desarrollo sin clúster.
- Investigación de fidelidad numérica: el stack expone teacher-forced NLL/PPL y métricas de drift para estudios de reproducción exacta en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son de inferencia y calidad operativa:

| Categoría | 1x DGX Spark | 2x DGX Spark |
|---|---:|---:|
| Decode Code (RigMark mediana) | 103.9 tok/s (pico 106.7) | 140.8 tok/s (pico 144.5) |
| Decode Prose | 60.0 tok/s | 86.3 tok/s |
| Decode Struct | 149.4 tok/s | 193.1 tok/s |
| Cold Prefill 8K / 32K / 64K / 128K / 256K | 6.447 / 6.232 / 5.358 / 4.507 / 3.362 tok/s | 7.722 / 7.669 / 7.002 / 6.199 / 5.002 tok/s |
| Warm Replay TTFT 8K→256K | 118→209 ms (hasta 1.25M tok/s @256K) | pre-REHIT 256K: 201.8K tok/s |
| Concurrencia C=1/2/4/8 (RigMark Code) | 72.8 / 100.2 / 158.0 / 227.0 tok/s | 100.9 / 148.1 / 226.1 / 338.1 tok/s |
| Concurrencia C=16 | 376.6 tok/s | 596.7 tok/s |
| RigMark Quality 12 tasks | 10/12 | 11/12 |
| 2-Hop Needles 16K–128K | 21/24 (87.5%) | 22/24 (91.7%) |
| Fidelity Short Mix (29,490 tok) | NLL 1.09535, PPL 2.99 | NLL 1.09539, PPL 2.99 |
| Teacher-Forced Echo (404 tok) | NLL 0.82694, PPL 2.2863 | NLL 0.83204, PPL 2.2980 |

Niveles de razonamiento en 1x: 86.77–100.64 tok/s (`none` a `minimal`); en 2x: 127.47–141.35 tok/s. En contexto ~1M: 1x 1.407,4 tok/s prefill y 14,5 tok/s decode; 2x 2.432,0 tok/s prefill y 16,0 tok/s decode. Recalls verificados: PASS en 31.7K, 62.8K y 351K–390K en ambas topologías; ~1M PASS en 2x y alcanzando el límite de 1.280 tokens de razonamiento en 1x.

## Requisitos de hardware
- VRAM: no disponible de forma explícita; el repo ocupa 1,5 GB de pesos en disco y los benchmarks sugieren memoria unificada GB10 en DGX Spark. Se reportan pools KV de 1.12M (1x) y 2.77M (2x) tokens.
- GPU objetivo: NVIDIA DGX Spark (GB10, Blackwell SM120/SM121). No se reporta compatibilidad con A100, H100 ni RTX 4090.
- Encaje en consumer GPU: no disponible; el stack está optimizado para SM121 y configuración NVFP4/MXFP8.
- Despliegue: SGLang (`serve_2x.sh` para TP=2/EP=2; TP=1/EP=1 en una unidad). Red requerida para 2x: 2x200GbE RoCE v2.
- Latencia: TTFT warm replay 118–209 ms (1x, 8K→256K); 2x TTFT de 7.93 s en C4 escalonado; throughput agregado hasta 596.7 tok/s (2x, C=16).
- Almacenamiento: repositorio de 1,5 GB.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada para este repositorio específico. Los únicos puntos de referencia citados en la model card son stacks internos de terceros (knapcio v2.9.8, Tessera v0.8.0, HC6B, Vade v0.4.0, SparkGLM) con los que se compara en métricas de decode, prefill y concurrencia:

| Referencia | Mejora reportada por este stack |
|---|---|
| knapcio v2.9.8 | 1x Code +5.9% (103.9 vs 98.1); 1x 8K prefill +11.7%; C1/C2/C4 superados |
| Tessera v0.8.0 | 1x Code supera (103.9 vs 103.0) |
| HC6B | 2x Prose +16.5% (86.3 vs 74.1); prefill 2x +26% a +43%; TTFT C4 -2.2 s |
| Vade v0.4.0 TP=2 | 2x C8 +22.4% (338.1 vs 276.3) |

## Limitaciones y advertencias
- Idioma: solo inglés; no se declaran capacidades multilingües.
- Modelo base: Inkling-2-Mini es de thinkingmachines; este repo es un empaquetado/fine-tune de despliegue, no una versión entrenada nueva.
- Hardware restringido: el stack está optimizado para SM120/SM121 (DGX Spark); no hay datos de portabilidad a GPU convencionales ni a CPU.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las condiciones de la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- Riesgo de alucinación: no hay datos de evaluación general del modelo base (no se reportan MMLU/HumanEval/GSM8K); solo métricas operativas y de integración.
- Métricas de calidad limitadas: RigMark Quality solo alcanza 10/12 en 1x y 11/12 en 2x; 2-Hop Needles 87.5%–91.7%, no 100%.
- Contexto ~1M: en 1x se alcanzó el límite de 1.280 tokens de razonamiento y el decode cae a 14,5 tok/s; además, el prefill en frío a 990K tarda ~703 s en 1x y ~403 s en 2x.
- Dependencia de software: requiere SGLang con parches específicos (`patches/inkling2_sm121_sitecustomize.py`), red RoCE v2 para EP=2 y las variables/scripts incluidos (`serve_2x.sh`, `INKLING2_SAM_HYBRID=1`).
- Repositorio poco validado por la comunidad: 135 descargas y 1 like en el momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/cfkydev/Inkling-2-Mini-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- SparkModelBench: https://github.com/Enntity/sparkmodelbench
- Repositorio de parches incluido en el repo: `patches/inkling2_sm121_sitecustomize.py` (ruta local del repo de Hugging Face)
