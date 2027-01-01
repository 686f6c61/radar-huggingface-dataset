# jeff2air/DeepSeek-V4.1-Flash-1214-FITQ2-2.96bpw

## Resumen
DeepSeek-V4.1-Flash-1214-FITQ2-2.96bpw es un checkpoint cuantizado del modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario jeff2air en la librería hyperflare. Se trata de una cuantización mixta de precisión FITQ 2.0 con un promedio de 2.96 bits por peso (30.917 matrices empaquetadas), optimizada mediante un proceso de "healing" de 60 pasos sobre las escalas de fila (`s_row`, `alpha = 1.0`). El objetivo del checkpoint es ejecutar el modelo completo, incluida la torre de visión y el drafter MTP de 3 capas, residente al 100% en VRAM/UMA en 2× NVIDIA DGX Spark (GB10, sm_121a, TP=2) con concurrencia de 6.

El modelo base es un MoE multimodal (image-text-to-text) desarrollado por DeepSeek, del cual esta ficha no dispone de especificaciones de arquitectura, número parámetros totales/activos ni longitud de contexto más allá de lo inferido indirectamente del checkpoint cuantizado. La relevancia de esta publicación reside en que demuestra que un modelo de gran escala puede desplegarse en hardware de escritorio Blackwell (DGX Spark) con una pérdida de calidad mínima: la perplejidad pasa de 2,1748 a 2,1773 (+0,11%) y el acuerdo Top-1 con el modelo original es del 96,38%.

El repo ocupa 81,3 GB e incluye 58 shards (hasta 4,30 GB cada uno) de los 60 originales; los shards 00059 y 00060 (tablas Engram L1 y L14) se omiten por superar el límite de 50 GB por fichero de Hugging Face y deben enlazarse desde el modelo base. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); transformer con capas routed experts, torre de vision y drafter MTP (DSpark) de 3 capas; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado hasta 16K en el benchmark del autor) |
| Tipos de cuantizacion | FITQ 2.0 (input_major), cuantizacion mixta de 0,50 a 6,00 bpw; promedio 2,96 bpw; activaciones A8 dinamicas por bloque de 128 |
| Idiomas soportados | no disponible (dominio `multilingual` evaluado en el benchmark del autor) |
| Licencia | MIT |
| Formato de pesos | safetensors (58 shards, hasta 4,30 GB cada uno) |

Datos adicionales del cuantizador: 30.917 matrices empaquetadas, sidecar de expertos enrutados en los shards 00004..00050 con slicing nativo para TP=1, 2, 3 y 6 sin repacking (`rot_in_sharded_max=128`). Tamano en disco de los shards incluidos: 236,50 GB (220,25 GiB: 192,83 GiB de pesos GPU de texto + 0,90 GiB de vision exacta + 26,50 GiB de drafter MTP exacto de 3L). Los shards omitidos 00059 y 00060 suman 393,23 GB.

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de DeepSeek que combina una columna vertebral de texto con expertos enrutados, una torre de vision exacta y un drafter de decodificacion especulativa MTP (DSpark) de 3 capas, mas tablas de busqueda Engram en las capas 1 y 14. La cuantizacion FITQ 2.0 aplica codigos por tensor desde `fq0p5` (0,50 bpw) hasta `fq6` (6,00 bpw) con escalas de fila `gamma_H` que preservan la energia; la distribucion de pesos se concentra en `fq3` (40,2% de peso), `fq3p5` (26,2%) y `fq2p5` (17,1%). El proceso de healing de 60 pasos sobre `s_row` con `alpha = 1.0` no anade bytes y finaliza con 0 errores de verificacion. El manifiesto `fitq_manifest.json` se conserva intacto con `weights_sha256 = adf4f8f22ffa998a6663e96f604264e841796bf1fff7e27f099685e705f2646b`.

No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, la composicion del corpus ni el uso de tecnicas de alineacion como RLHF o DPO. La evaluacion de calidad del cuantizador se realizo con `fitq eval` sobre 84 documentos no vistos de 8 dominios (72 de 4K y 12 de 16K, 86.152 tokens puntuados, `batch_size=1`, `--kl-mask auto`, sin solapamiento con la calibracion).

## Capacidades
- Generacion de texto y modelos de lenguaje de gran escala en formato MoE multimodal (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto (torre de vision incluida, 0,90 GiB exactos).
- Decodificacion especulativa mediante drafter MTP de 3 capas (26,50 GiB exactos) para reducir latencia.
- Razonamiento en dominios `structured`, `code`, `stem`, `agentic`, `long_context` (16K), `multilingual`, `chat` y `raw_anchor`, segun la evaluacion publicada.
- Capacidades multilingues inferidas por la existencia de un dominio `multilingual` evaluado, aunque no se detallan los idiomas concretos.
- No se documenta en la informacion disponible el soporte de tool calling, function calling ni agentes multi-paso, aunque el dominio `agentic` se evaluo en el benchmark.
- No se documentan modos de razonamiento (thinking) ni capacidades de audio.

## Casos de uso
- Despliegue en 2× NVIDIA DGX Spark (GB10, sm_121a): el checkpoint esta construido para ejecutarse 100% residente en VRAM/UMA con TP=2 y 6 de concurrencia mediante NVIDIA HyperFlare, lo que permite servir el modelo en nodos de escritorio Blackwell sin GPUs de datacenter.
- Inferencia multimodal en produccion: al incluir la torre de vision exacta y el drafter MTP, puede usarse en pipelines image-text-to-text con decodificacion especulativa para reducir la latencia por token en entornos de baja concurrencia.
- Integracion como backend de HyperFlare: el loader de HyperFlare (PR #932) lee solo los expertos enrutados (shards 00004..00050) de este repo y el resto de pesos directamente del modelo base DeepSeek-V4.1-Flash-1214, por lo que el caso principal es servir el modelo ensemble con pesos FITQ 2.0.
- Uso standalone con FITQ: combinando los 58 shards con las tablas Engram del modelo base (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`), puede emplearse en flujos que requieran el checkpoint cuantizado completo con verificacion criptografica del manifiesto.
- Evaluacion comparativa de cuantizadores: las metricas KL, acuerdo Top-1/Top-5 y delta de perplejidad publicadas permiten usar este checkpoint como referencia para medir calidad de otras cuantizaciones del mismo modelo base.
- Investigacion en tecnicas de compresion: la distribucion de codigos por tensor (fq0p5..fq6) es un ejemplo documentado de cuantizacion mixta guiada por importancia de capas y puede servir de punto de partida para estudiar heuristicas de asignacion de bits.
- Procesamiento de contexto largo hasta 16K: el dominio `long_context` (12 documentos, 10.938 tokens) mantiene un Top-1 del 95,99% y Top-5 del 99,95%, adecuado para tareas de resumen y QA sobre documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K no aparecen). El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo base:

| Metrica | Valor | Base 6 dominios |
|---|---:|---:|
| Domain Geometric Mean KL | 0,00929 | 0,00860 |
| Pooled Forward KL | 0,01279 | — |
| Pooled Reverse KL | 0,01290 | — |
| Top-1 Token Agreement | 96,38% | — |
| Top-5 Token Agreement | 99,95% | — |
| High-Confidence Flips (p >= 0,90) | 3 / 52.704 (0,0057%) | — |
| Perplejidad (Original -> FITQ 2.0) | 2,1748 -> 2,1773 (+0,11%) | — |

Desglose por dominio:

| Dominio | Docs | Tokens puntuados | Forward KL | Reverse KL | Top-1 | Top-5 | HC Flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `structured` | 10 | 5.058 | 0,00376 | 0,00379 | 98,64% | 100,00% | 0 / 4.131 | +0,39% |
| `code` | 10 | 6.668 | 0,00379 | 0,00410 | 98,44% | 99,99% | 0 / 5.578 | +0,09% |
| `stem` | 10 | 17.077 | 0,00594 | 0,00587 | 97,86% | 100,00% | 0 / 12.303 | +0,02% |
| `agentic` | 11 | 8.188 | 0,01027 | 0,01027 | 95,98% | 99,94% | 0 / 4.628 | -0,16% |
| `long_context` (16K) | 12 | 10.938 | 0,01149 | 0,01157 | 95,99% | 99,95% | 0 / 5.579 | +0,32% |
| `multilingual` | 10 | 15.714 | 0,01198 | 0,01204 | 96,70% | 99,98% | 0 / 10.248 | +0,50% |
| `chat` | 11 | 7.580 | 0,01582 | 0,01593 | 94,14% | 99,99% | 0 / 2.587 | +0,08% |
| `raw_anchor` | 10 | 14.929 | 0,02934 | 0,02976 | 94,31% | 99,83% | 3 / 7.650 | -0,25% |

## Requisitos de hardware
- VRAM estimada: el checkpoint incluido ocupa 236,50 GB en disco (220,25 GiB reales: 192,83 GiB de pesos de texto, 0,90 GiB de vision y 26,50 GiB de drafter MTP). El despliegue objetivo requiere memoria agregada de 2× NVIDIA DGX Spark (GB10, UMA) para mantener todo residente con TP=2.
- GPU recomendadas: 2× NVIDIA DGX Spark (GB10, sm_121a) con TP=2 y 6 de concurrencia, segun el autor. No se documentan otras configuraciones.
- No cabe en GPU consumer (RTX 4090 de 24 GB); el propio checkpoint de 236,50 GB mas los 393,23 GB de tablas Engram omitidas exceden con amplitud la memoria de cualquier GPU consumer.
- Opciones de despliegue: NVIDIA HyperFlare con las recetas `hyperflare-blackwell-recipes` (PR #932 y PR #931, que anade rangos de muestreo `temperature`/`top_p`); uso standalone FITQ combinando los 58 shards con las tablas Engram del modelo base. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato de concurrencia es "6" con residencia completa en memoria en 2× DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | sin cuantizar | no disponible | Hugging Face, commit `1589ebaad...` |
| DeepSeek-V4.1-Flash-1214-FITQ2-2.96bpw | no disponible | no disponible (evaluado a 16K) | FITQ 2.0, 2,96 bpw, 236,50 GB | MIT | Hugging Face (este repo) |
| Alternativas de otros cuantizadores (GGUF/AWQ/GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables cuantizados del mismo base en la informacion proporcionada. Frente al modelo base, este checkpoint reduce el volumen en disco a los 58 shards incluidos (236,50 GB) mas las tablas Engram necesarias (393,23 GB), y conserva un Top-1 del 96,38% y un delta de perplejidad de +0,11%.

## Limitaciones y advertencias
- No es un modelo completo standalone: faltan los shards 00059 y 00060 (tablas Engram de las capas 1 y 14, 393,23 GB) por superar el limite de 50 GB por fichero de Hugging Face. Para HyperFlare se cargan desde el modelo base; para uso standalone hay que emparejarlos manualmente con el commit indicado.
- Requiere kernels especificos (`sm_121a` de FITQ 2.0 y HyperFlare) y no se documenta compatibilidad con vLLM, llama.cpp u Ollama; en otras GPU Blackwell genericas puede no funcionar sin recompilacion.
- Licencia MIT declarada en el repo del cuantizador, pero no se dispone de las condiciones de licencia del modelo base DeepSeek-V4.1-Flash-1214: verificar antes de uso comercial.
- Sesgos conocidos: no disponibles. El modelo base y sus datos de entrenamiento no estan documentados en la informacion proporcionada.
- Riesgo de alucinacion: no se publican tasas de alucinacion; los 3 flips de alta confianza (p >= 0,90) en `raw_anchor` indican que la cuantizacion introduce desviaciones minimas pero no nulas.
- Limitaciones de contexto: el autor solo evalua hasta 16K en `long_context`; la longitud de contexto nativa del modelo base no se especifica.
- Idiomas: no se detallan los idiomas soportados; el dominio `multilingual` muestra el mayor aumento de perplejidad (+0,50%) entre los dominios evaluados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin revision comunitaria; el checkpoint se publica el 31 de diciembre de 2026 y no hay historial de uso.
- La cuantizacion a 2,96 bpw promedio reduce precision en tensores con codigos `fq0p5` (0,2% del peso) y `fq0p75` (1,1%): en tareas sensibles a precision numerica (calculos exactos, codigo critico) conviene usar el modelo base o un checkpoint de mayor bpw.

## Enlaces
- Hugging Face (checkpoint): https://huggingface.co/jeff2air/DeepSeek-V4.1-Flash-1214-FITQ2-2.96bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio FITQ: https://github.com/Morrowmake/fitq (FITQ 2.0, v2.0.3)
- Recetas HyperFlare (PR #932): https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/932
- Recetas HyperFlare (PR #931, rangos de sampling): https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/931
