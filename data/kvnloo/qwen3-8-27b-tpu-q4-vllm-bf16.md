# kvnloo/Qwen3.8-27B-TPU-Q4-vLLM-BF16

## Resumen

`kvnloo/Qwen3.8-27B-TPU-Q4-vLLM-BF16` es una cuantizacion GPTQ de 4 bits publicada por el usuario kvnloo sobre el modelo base `Qwen/Qwen3.8-27B`. La release se presenta como una cuantizacion optimizada para TPU con receta GPTQ-affine Q4 g64 aplicada a los 400/400 lineales de `language_model`, con descompresion `bf16(q*s+b)` bit-exacta verificada en MLX 0.32.5 y pesos `model.visual.*` copiados literalmente para permitir un reemplazo directo en vLLM sin deriva.

El objetivo declarado es ofrecer una version de bajo coste de memoria del modelo base (repo de 54,7 GB, empaquetado MLX de 17,53 GiB) manteniendo una evaluacion media de 86,79 % (lenient) y 85,72 % (strict) en cuatro benchmarks, con una perdida de 1,05 puntos porcentuales frente al BF16 de referencia. La calibracion se realizo con un corpus v2_med_corpus (clinico, medwiki, general, codigo y matematicas) y se certifica un aislamiento estricto respecto a datos de competicion.

Es relevante ahora porque demuestra una receta reproducible de cuantizacion TPU con verificacion de fidelidad numerica (KL, top-1, perplejidad) y trazabilidad de checksums, aunque la informacion publicada sobre el modelo base en esta ficha es limitada y la model card no detalla arquitectura, contexto ni capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.8-27B; la model card no detalla arquitectura) |
| Parametros totales | No disponible (el ID sugiere 27B, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ-affine Q4 g64 (4 bits, group size 64); descompresion bf16 en MLX; empaquetado MLX de 17,53 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria MLX); repo de 54,7 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base `Qwen/Qwen3.8-27B`, por lo que no se dispone de datos sobre tipo de transformer, numero de capas, atencion o innovaciones como decodificacion especulativa. Lo que si se documenta es el proceso de cuantizacion: una receta GPTQ-affine Q4 con group size 64 aplicada en 4 chips TPU con sharding, cubriendo 400/400 lineales de `language_model` sin errores de memoria (0 OOMs). La descompresion se valida como bit-exacta en MLX 0.32.5 en una sola ronda con `bf16(q*s+b)`, y los pesos `model.visual.*` se preservan literalmente para evitar deriva al sustituir el modelo en vLLM.

La calibracion emplea el corpus `v2_med_corpus`, compuesto por datos clinicos, medwiki, generales, codigo y matematicas, con separacion de fuente (source-disjoint) y sin datos de lockbox ni de competicion. La release se certifica como estrictamente air-gapped respecto a cualquier dato de competicion, usando solo benchmarks publicos y corpus de calibracion con licencia. Se incluyen checksums SHA-256 por archivo, `quant_inventory.json` y recibos de restauracion independientes en `release_manifest.json`.

## Capacidades

- Generacion de texto: capacidad inferida del modelo base Qwen3.8-27B, no detallada en la model card.
- Razonamiento y matematicas: la calibracion incluye corpus de matematicas y la evaluacion reporta resultados en cuatro benchmarks, pero no se especifican las tareas concretas.
- Codigo: el corpus de calibracion incluye datos de codigo; no se detalla soporte de tool calling ni function calling.
- Vision: la receta preserva `model.visual.*`, lo que indica que el modelo base tiene componentes visuales, aunque la model card no describe capacidades multimodales.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en vLLM con reemplazo directo: la release esta disenada como drop-in para vLLM gracias a la descompresion bit-exacta y a la preservacion literal de `model.visual.*`, lo que permite sustituir el BF16 por la version Q4 sin cambios en el pipeline de inferencia.
- Inferencia con restriccion de memoria: el empaquetado MLX de 17,53 GiB frente a los 54,7 GB del repo permite ejecutar el modelo en entornos con VRAM limitada, manteniendo una perdida de 1,05 pp frente al BF16.
- Evaluacion reproducible de cuantizaciones: los recibos de evaluacion (KL, top-1, perplejidad, promedios de cuatro benchmarks) y los checksums SHA-256 permiten auditar la fidelidad de la cuantizacion en un pipeline de validacion.
- Entornos air-gapped y con requisitos de cumplimiento: la certificacion de aislamiento respecto a datos de competicion y el uso de corpus con licencia facilitan el uso en organizaciones que exigen trazabilidad de datos de calibracion.
- Investigacion en cuantizacion TPU: la receta de 4 chips con sharding y GPTQ-affine Q4 g64 sirve como referencia reproducible para experimentos de cuantizacion en TPU.
- Aplicaciones clinicas o medicas: el corpus de calibracion incluye datos clinicos y medwiki, lo que orienta el ajuste hacia dominios sanitarios, aunque no se documentan evaluaciones especificas de ese dominio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| eval_4bench_lenient_avg_pct | 86,79 |
| eval_4bench_strict_avg_pct | 85,72 |
| eval_4bench_vs_bf16_pp | -1,05 |
| gate0_max_abs_dlogit | 0,001029 |
| gate0_top1 | 1,0 |
| mlx_packed_gib | 17,53 |
| search_a_kl | 0,02328 |
| search_a_kl_vs_rtn_pct | -35,8 |
| search_a_ppl | 4,338 |
| search_a_rtn_kl | 0,03629 |
| search_a_top1 | 0,9471 |
| search_b_kl | 0,02294 |
| search_b_kl_vs_rtn_pct | -32,5 |
| search_b_ppl | 4,277 |
| search_b_rtn_kl | 0,03397 |
| search_b_top1 | 0,9491 |
| teacher_search_a_ppl | 4,281 |

No se detallan los nombres de los cuatro benchmarks ni resultados por tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el empaquetado MLX ocupa 17,53 GiB y el repo 54,7 GB, pero no se indica la VRAM necesaria para inferencia en vLLM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (objetivo declarado, con reemplazo directo del BF16) y MLX 0.32.5 (descompresion verificada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Hardware de cuantizacion: 4 chips TPU con sharding para la receta GPTQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kvnloo/Qwen3.8-27B-TPU-Q4-vLLM-BF16 | No disponible (ID sugiere 27B) | No disponible | 86,79 % lenient / 85,72 % strict en 4 benchmarks | Apache-2.0 | Hugging Face, 5 descargas |
| Qwen/Qwen3.8-27B (BF16, modelo base) | No disponible | No disponible | Referencia: +1,05 pp sobre la version Q4 | Apache-2.0 | Hugging Face |
| Versiones RTN de la misma receta | No disponible | No disponible | KL entre 32,5 % y 35,8 % peor que la version GPTQ | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni capacidades del modelo base, por lo que no se puede evaluar su idoneidad para tareas concretas solo con esta ficha.
- La cuantizacion introduce una perdida medible de 1,05 pp frente al BF16 en los cuatro benchmarks evaluados; en tareas sensibles a precision puede ser mayor.
- El modelo base tiene componentes visuales (`model.visual.*`), pero no se describe su comportamiento ni se han evaluado tareas multimodales.
- El recuento de parametros del ID no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los corpus de calibracion pueden tener condiciones adicionales no detalladas.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado analisis al respecto.
- La release tiene solo 5 descargas y 0 likes, sin validacion independiente de la comunidad.
- La fecha de creacion (2026-12-14) y el nombre del modelo base no se pueden contrastar con fuentes externas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kvnloo/Qwen3.8-27B-TPU-Q4-vLLM-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
