# AQ-MedAI/LingSante-3.1-flash-MXFP4-DSpark

## Resumen

LingSante-3.1-flash-MXFP4-DSpark es un conjunto de pesos draft (borrador) para decodificacion especulativa, publicado por AQ-MedAI, que acelera la inferencia del modelo base LingSante-3.1-flash-MXFP4 (alojado en la organizacion inclusionAI). No es un modelo autonomo de proposito general: es el componente "draft" de un esquema de speculative decoding denominado DSpark, que predice varios tokens por paso de verificacion para reducir el coste por token generado en el modelo objetivo.

El artefacto contiene 3.413.421.825 parametros almacenados en safetensors (13,6 GB de repositorio). La variante INT4 emplea cuantizacion Humming W4A16 con group size 64 en los expertos enrutados, mientras que el resto de pesos y las activaciones del draft se mantienen en BF16; esto reduce el almacenamiento de 49,11 GB (draft BF16) a 13,62 GB. El modelo base es un transformer hibrido con arquitectura `bailing_hybrid` y soporte de contexto de 262.144 tokens segun la configuracion de ejemplo del autor.

Su relevancia es practica: permite desplegar aceleracion especulativa con una huella de memoria cuatro veces menor que el draft en BF16, manteniendo longitudes de aceptacion en torno a 3,35-3,78 tokens por paso de verificacion y multiplicando el throughput agregado respecto a la linea base MTP (hasta 2.384 tokens/s frente a 1.509 en DiagnosisArena-MCQ con concurrencia 64). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (transformer hibrido, codigo personalizado); pesos draft para decodificacion especulativa DSpark |
| Parametros totales | 3.413.421.825 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de servidor de ejemplo para el modelo base) |
| Tipos de cuantizacion | INT4 W4A16 (Humming, group size 64) en expertos enrutados; BF16 en resto de pesos y activaciones del draft |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`custom_code`, requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

El repositorio no documenta el proceso de entrenamiento del draft (datos, numero de tokens, objetivo de destilacion ni si hubo RLHF/DPO); esa informacion no esta disponible. Lo que si se describe es el mecanismo de despliegue: DSpark opera con block size 5 y una ventana de verificacion de 6, generando propuestas de tokens que el modelo objetivo valida en paralelo. La comparacion de la model card se establece frente a MTP con 4 pasos especulativos, top-k 1 y presupuesto de 5 tokens draft.

La innovacion tecnica central es la cuantizacion del draft: los expertos enrutados se almacenan en INT4 (W4A16) mediante el backend Humming, mientras que las activaciones del draft se excluyen explicitamente del override global FP8. El autor advierte que, por esta razon, las filas INT4 no constituyen una ablacion controlada de cuantizacion solo de pesos. El modelo base presenta arquitectura hibrida con atencion FA3, GEMM FP8 en Triton y backend MoE Humming, y el stack requiere una implementacion especifica de SGLang (rama `dev/ling-dspark-int4-minimal`).

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa DSpark sobre LingSante-3.1-flash-MXFP4.
- Generacion de tokens candidatos con ventana de verificacion de 6 y block size 5.
- Compatibilidad con el parser de tool calling `ling3` y el parser de razonamiento `ling3` del servidor SGLang.
- Soporte de contexto largo (hasta 262.144 tokens) heredado de la configuracion del modelo base.
- Capacidades multimodales, de vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible como capacidad documentada del draft.

## Casos de uso

- Despliegue de alta concurrencia en produccion: con 8 GPU H20 y TP8/EP8, el draft INT4 sostiene 2.107 tokens/s agregados en HealthBench Professional a concurrencia 64, frente a 1.937 del draft BF16, lo que lo hace adecuado para servir cargas con cola de peticiones.
- Reduccion de huella de memoria en clusters limitados: al pasar de 49,11 GB a 13,62 GB de almacenamiento de pesos draft, libera VRAM para cache KV y permite contextos mas largos en el mismo hardware.
- Evaluacion de dominio medico: los benchmarks de la model card usan HealthBench Professional (525 prompts) y DiagnosisArena-MCQ (915 prompts), escenarios donde el modelo base y su draft estan pensados para desplegarse.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar DSpark frente a MTP (NEXTN) con semilla fija 42, temperatura 0 y 2.048 tokens de salida.
- Integracion en pipelines con function calling: el servidor de ejemplo habilita `--tool-call-parser ling3`, lo que permite usar el modelo acelerado en flujos de agentes que invocan herramientas.
- Servicio de razonamiento multi-paso con contexto largo: la configuracion admite `--reasoning-parser ling3` y 262.144 tokens de contexto, util para analisis de documentos extensos o historiales clinicos largos.
- Benchmarking interno de infraestructura: permite medir throughput y longitud de aceptacion por GPU antes de escalar un despliegue del modelo base.

## Benchmarks y rendimiento

Datos de la model card. Cada celda muestra longitud de aceptacion / throughput agregado (tokens/s). Configuracion: 8 x H20 (81.559 MiB por GPU), TP8/EP8/DP1, fraccion de memoria 0,80, FA3 + Triton FP8 GEMM + Humming MoE, temperatura 0, 2.048 tokens de salida, semilla 42.

| Benchmark | Concurrencia | MTP 4/1/5 | DSpark BF16 | DSpark INT4 (W4A16) |
|---|---:|---:|---:|---:|
| HealthBench Professional | 16 | 1,8581 / 898,71 | 3,4010 / 1.358,14 | 3,3517 / 1.366,85 |
| HealthBench Professional | 64 | 1,8639 / 1.341,51 | 3,3877 / 1.937,81 | 3,3716 / 2.107,57 |
| DiagnosisArena-MCQ | 16 | 2,1183 / 1.014,83 | 3,7554 / 1.488,55 | 3,7771 / 1.521,57 |
| DiagnosisArena-MCQ | 64 | 2,1106 / 1.509,37 | 3,7686 / 2.180,71 | 3,7707 / 2.384,45 |

El autor indica que el re-test completo de INT4 sobre el commit `55d3afbf25` estaba en ejecucion y no se incluye. No se publican resultados de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el draft INT4 ocupa 13,62 GB en almacenamiento de pesos; el BF16, 49,11 GB. A esto se suma el modelo base MXFP4 y la cache KV, por lo que el despliegue de referencia usa 8 GPU.
- GPU del setup medido: 8 x NVIDIA H20 de 81.559 MiB, con TP8/EP8/DP1 y fraccion de memoria estatica 0,80.
- GPU consumer: no hay datos que confirmen viabilidad en RTX 4090 u otras consumer; el ejemplo distribuido en 8 GPU sugiere que no es un despliegue de una sola tarjeta.
- Despliegue: SGLang con soporte Humming (rama/commit especificos), backend de atencion FA3, backend GEMM FP8 Triton y backend MoE Humming. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: hasta 2.384,45 tokens/s agregados (DiagnosisArena-MCQ, concurrencia 64) y 2.107,57 tokens/s (HealthBench Professional, concurrencia 64).
- Limite de servidor: `--max-running-requests 32`; la concurrencia de cliente 64 incluye encolamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (aceptacion / tokens/s, DiagnosisArena-MCQ C64) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpark INT4 (este) | 3,41 B (draft) | 262.144 (base) | 3,7707 / 2.384,45 | MIT | Hugging Face |
| DSpark BF16 | no disponible | 262.144 (base) | 3,7686 / 2.180,71 | MIT | Hugging Face |
| MTP 4/1/5 (NEXTN) | no disponible | 262.144 (base) | 2,1106 / 1.509,37 | segun modelo base | integrado en SGLang |

La comparativa se limita a las tres variantes de aceleracion medidas por el autor; no se dispone de datos de otros drafts o esquemas de decodificacion especulativa para establecer una comparacion externa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base LingSante-3.1-flash-MXFP4 y una implementacion especifica de SGLang; no funciona como checkpoint independiente.
- Las cifras INT4 no son una ablacion controlada: las activaciones del draft se excluyen del override FP8 global, segun advierte el autor.
- Los resultados del re-test INT4 sobre el commit `55d3afbf25` no estaban incluidos en el momento de publicar la model card.
- Solo se miden rendimiento (aceptacion y throughput), no calidad de respuesta; no hay benchmarks de exactitud.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base y el codigo SGLang pueden tener condiciones propias que deben verificarse por separado.
- El despliegue exige `--trust-remote-code` y codigo personalizado (`bailing_hybrid`), lo que implica revisar el codigo antes de usarlo en produccion.
- Requiere hardware de datacenter (8 x H20 en el setup medido); no hay evidencia de funcionamiento en GPU consumer.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AQ-MedAI/LingSante-3.1-flash-MXFP4-DSpark
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash-MXFP4
- Implementacion SGLang (commit): https://github.com/yefei12/sglang/commit/55d3afbf25b8b49aa920e307ca7a453ddbfae07a
- Rama SGLang `dev/ling-dspark-int4-minimal`: https://github.com/yefei12/sglang/tree/dev/ling-dspark-int4-minimal
- Revision de resultados MTP/BF16: https://github.com/yefei12/sglang/commit/a26f7db32c
- Revision de resultados INT4: https://github.com/yefei12/sglang/commit/335e1ccf90
- SpecForge (agradecimiento del autor): no disponible
