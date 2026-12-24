# hxyulin/DeepSeek-V4.1-Flash-T16-108G

## Resumen

DeepSeek-V4.1-Flash-T16-108G es una cuantizacion extrema del modelo DeepSeek-V4.1-Flash-1017 (748B parametros totales, arquitectura MoE con 40 capas, 384 expertos enrutados por capa y top-6 activos), publicada por el usuario hxyulin. El checkpoint pesa 107,33 GiB en disco (105,7 GiB en memoria cableada) y esta disenado especificamente para caber en Macs Apple Silicon con 128 GiB de memoria unificada sin ajustes de `sysctl`, dejando espacio para contextos de 512K a 2M tokens.

El modelo aplica una cuantizacion de tipo trellis gaussiano de 12 estados (S=12, 4096 estados) con codebook de CDF gaussiana en espacio rotado por Hadamard H_256, escalas de 1 byte UE4M4 por cada 256 pesos y un promedio efectivo de 1,59 bits por peso (bpw) en las capas MoE. Incluye un drafter MTP DSpark integrado de 3,11 GiB para decodificacion especulativa, y una correccion analitica de varianza de salida sin coste adicional en bits.

Su relevancia actual radica en que demuestra que un modelo MoE de 748B parametros puede servirse en hardware de consumo (un solo Mac de 128 GiB o una RTX 5090 de 32 GB combinada con 128 GB de DDR5) con una degradacion medible y acotada: delta PPL de +0,5801 y Top-1 del 86,50% frente al checkpoint de referencia NVFP4 de 301 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (40 capas, 384 expertos enrutados por capa, top-6), cuantizacion trellis gaussiano S=12 |
| Parametros totales | 748B (modelo base); checkpoint cuantizado de 107,33 GiB en disco |
| Parametros activos | top-6 de 384 expertos por capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 512K a 2M tokens segun configuracion de cache KV (1M tokens ocupa ~1,52 GiB de cache) |
| Tipos de cuantizacion | Trellis gaussiano T16 S=12 (1,59 bpw efectivos en MoE), escalas UE4M4, embed INT8, capas densas L2..38 en NVFP4, lm_head NVFP4 nativo |
| Idiomas soportados | no disponible (la model card menciona evaluacion en code, math, prose, JSON y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (46 shards, libreria trellis) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa, con top-6 activos por token. Esta version aplica una cuantizacion trellis de 12 bits con 4.096 estados (S=12) y codebook de CDF gaussiana, operando en espacio rotado por Hadamard H_256 con `group_shift=8` y una escala UE4M4 de 1 byte por cada 256 pesos. El esquema es 100% data-free (sin calibracion): no usa datos de calibracion ni destilacion de escalas, lo que segun el autor evita sesgo de sobreajuste en dominios fuera de distribucion.

Incluye dos innovaciones tecnicas destacadas: un warmup circular de 32 pasos y cierre de costura de 48 pasos para eliminar artefactos de wrap-around en bloques de 256 pesos, y una correccion analitica de ganancia de salida (`data-free-var`) que reescala cada proyeccion cuantizada por g = sqrt(||W||_F^2 / <Q, W>), reduciendo el delta PPL de 40 capas un 74,7% frente al redondeo directo y sin coste en bits. Ademas, incorpora un drafter MTP DSpark T16-K3 de 3,11 GiB para decodificacion especulativa, con Top-1 del 86,50% y Top-5 del 96,09%. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en dominios de codigo, matematicas, prosa, JSON y chino (segun las evaluaciones del autor).
- Razonamiento multi-paso y generacion de codigo (capacidades heredadas del modelo base DeepSeek-V4.1-Flash).
- Decodificacion especulativa nativa mediante el drafter MTP DSpark integrado, con incremento de throughput del 13-15% frente al drafter NVFP4 de 7,36 GiB.
- Contexto largo: de 512K a 2M tokens con cache KV NVFP4 e indexer cache INT8 simetrico (1,52-2,33 KiB por token en las 40 capas).
- Servido hibrido GPU+RAM con cache de expertos SLRU/LFU en Metal y prefetcher asincrono NVMe.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Servido local en Mac de 128 GiB: el checkpoint cabe en memoria unificada sin `sysctl` y permite ejecutar un MoE de 748B con contexto de 1M tokens (~1,52 GiB de cache KV) en un equipo de escritorio.
- Servido hibrido en PC con RTX 5090 de 32 GB y 128 GB de DDR5: la cache de expertos en VRAM (13,38-17,72 GiB) combinada con prefetch NVMe permite servir el modelo completo sin swap del sistema operativo.
- Contextos documentales muy largos: con 512K-2M tokens en memoria se pueden procesar libros completos, bases de codigo extensas o historiales largos en una sola pasada, util para analisis de repositorios y resumen de documentacion tecnica.
- Generacion de codigo y JSON estructurado: el modelo base y las evaluaciones en JSON/code lo hacen adecuado para pipelines de extraccion estructurada y asistencia de programacion en local.
- Despliegue en servidores de una sola GPU de 96-141 GB (RTX PRO 6000, H200): el formato permite servir el modelo en un unico acelerador sin infraestructura multi-GPU.
- Evaluacion e investigacion de cuantizacion extrema: el checkpoint sirve como referencia reproducible de cuantizacion trellis data-free a 1,59 bpw, con metricas end-to-end de 40 capas publicadas para comparar tecnicas.
- Asistencia multilingue en chino e ingles: la model card reporta evaluacion en chino y prosa, adecuado para tareas bilingues en local.

## Benchmarks y rendimiento

Evaluaciones end-to-end de 40 capas sobre corpus fuera de distribucion (512 tokens), frente a la referencia NVFP4 de 301 GiB:

| Variante | Disco (GiB) | MoE bpw | PPL OOD | Delta PPL | Mean KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 referencia | 301,00 | 4,500 | 2,8564 | +0,0000 | 0,0000 | 100,00% | 100,00% |
| t16-225gib-asym (S=10) | 220,60 | 3,160 | 2,9246 | +0,1256 | 0,0503 | 94,5% | 99,8% |
| t16-167g-knapsack (S=10) | 166,80 | 2,340 | 2,8602 | +0,0612 | 0,0980 | 91,4% | 99,2% |
| t16-120g-s12 (T16-120G) | 120,58 | 1,733 | 3,0158 | +0,1594 | 0,1484 | 88,45% | 97,85% |
| t16-120g (S=10) | 120,77 | 1,704 | 2,9991 | +0,2001 | 0,1628 | 88,85% | 98,24% |
| t16-137g-knapsack (S=10) | 137,00 | 1,900 | 3,0548 | +0,2558 | 0,1242 | 91,4% | 99,4% |
| t16-102g-mac-s12-v2 (este repo) | 107,7 | 1,587 | 3,4366 | +0,5801 | 0,2282 | 86,50% | 96,09% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de fidelidad de cuantizacion frente a la referencia NVFP4.

## Requisitos de hardware

- VRAM/ memoria unificada: 105,7 GiB cableados en Mac Apple Silicon de 128 GiB (limite de 107,52 GiB sin `sysctl`); en servidores, el checkpoint de 107,33 GiB requiere una GPU de 96-141 GB o configuracion hibrida.
- GPU recomendadas: RTX 5090 de 32 GB combinada con 128 GB de DDR5 (cache de expertos en VRAM de 13,38-17,72 GiB), RTX PRO 6000, H200, Apple M5 Max / M3-M5 Ultra.
- Consumer GPU: no cabe integro en ninguna GPU de consumo; si cabe en Mac de 128 GiB (hardware de consumo de gama alta) y de forma hibrida en RTX 5090 + RAM.
- Despliegue: Laminar y Siphon Engine del autor; en el repositorio no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; la decodificacion especulativa con el drafter DSpark reporta un 13-15% mas de velocidad que con el drafter NVFP4 de 7,36 GiB. El prefetch NVMe alcanza 7,3-8,8 GB/s.

## Comparativa con modelos similares

| Modelo | Parametros | Disco | Contexto | Licencia | Calidad de cuantizacion |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-T16-108G (este) | 748B (MoE) | 107,33 GiB | 512K-2M | MIT | Delta PPL +0,5801, Top-1 86,50% |
| DeepSeek-V4.1-Flash-T16-120G | 748B (MoE) | 120,58 GiB | 512K-2M | MIT | Delta PPL +0,1594, Top-1 88,45% |
| DeepSeek-V4.1-Flash NVFP4 referencia | 748B (MoE) | 301,00 GiB | no disponible | MIT (base) | Referencia (100%) |
| DeepSeek-V4.1-Flash-T16-137G | 748B (MoE) | 137,00 GiB | no disponible | MIT (base) | Delta PPL +0,2558, Top-1 91,4% |

Alternativas de otros autores para el mismo modelo base: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,59 bpw introduce una degradacion significativa: delta PPL de +0,5801 y reduccion de Top-1 del 100% al 86,50% frente a la referencia NVFP4; el autor recomienda la variante T16-120G para mayor calidad.
- El modelo no ha sido calibrado con datos, por lo que el comportamiento en dominios muy especializados puede degradarse de forma no prevista.
- Riesgo de alucinacion inherente al modelo base y amplificado por la cuantizacion; no se han publicado evaluaciones de seguridad ni de sesgos.
- Dimensiones de contexto muy largas dependen de la implementacion del runtime (indexer cache INT8, cache KV NVFP4); no se garantiza el rendimiento correcto en runtimes distintos de Laminar/Siphon.
- La licencia MIT es permisiva para uso comercial, pero hereda cualquier restriccion del modelo base DeepSeek-V4.1-Flash-1017.
- No hay datos publicados sobre idiomas soportados, tool calling ni soporte de agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de runtime es propio del autor y puede carecer de mantenimiento a largo plazo.
- Hardware muy especifico: requiere Mac de 128 GiB o configuraciones hibridas con mucha RAM; en GPUs de consumo unicamente no es viable.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/DeepSeek-V4.1-Flash-T16-108G
- Repositorio companion T16-120G: https://huggingface.co/hxyulin/DeepSeek-V4.1-Flash-T16-120G
- Laminar: https://github.com/hxyulin/laminar
- Siphon Engine: https://github.com/hxyulin/siphon-engine
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (referencia en la model card, sin enlace directo disponible)
