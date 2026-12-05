# devvexus/Qwen3.6-35B-A3B-MS

## Resumen

Qwen3.6-35B-A3B-MS es una colección de cuantizaciones GGUF en formato propietario "MS (Mad Shift)" del modelo mixture-of-experts Qwen3.6-35B-A3B de Qwen, publicada por el desarrollador Matthew Priester (usuario devvexus). El problema que resuelve es la pérdida de calidad habitual en cuantizaciones agresivas: según su autor, estos ficheros logran entre 1,25 y 1,86 veces menos divergencia KL respecto al modelo BF16 original que los GGUF de unsloth del mismo tamaño, manteniendo además un tamaño de fichero menor.

Los ficheros no son compatibles con llama.cpp estándar, Ollama ni LM Studio: requieren el fork ms-llama.cpp en su versión ms-v1.1 o posterior, dado que usan anchos por experto e identificadores de tipo MS. Es un proyecto relevante para quien ejecuta modelos MoE de 35B parámetros (3B activos) en GPU domésticas de 16 a 32 GB, ya que ofrece niveles de cuantización ajustados a cada presupuesto de VRAM, un fichero MTP propio para decodificación especulativa y velocidades medidas de 82-94 tokens/s en una RTX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | 3 B (aprox., derivado de la nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configurable en el servidor; la maxima del modelo base no consta en la ficha) |
| Tipos de cuantizacion | Niveles propios MS: MS2.7 (12,28 GB), MS3 (16,83 GB), MS3.5 (17,70 GB), MS3.7, MS4 (22,12 GB), MS4.3, MS5 (26,43 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato MS, requiere ms-llama.cpp ms-v1.1+) |

## Arquitectura y entrenamiento

El modelo base, Qwen3.6-35B-A3B, es un transformer mixture-of-experts con 34,66 mil millones de parametros totales de los que aproximadamente 3 mil millones se activan por token. El paper de referencia citado en la ficha (arXiv:2406.11235) corresponde al informe tecnico de la serie Qwen. Los datos de entrenamiento del modelo base, el numero de tokens y el uso de RLHF o DPO no estan detallados en la informacion disponible.

La innovacion principal de esta coleccion no esta en el modelo sino en el formato de cuantizacion: MS (Mad Shift) emplea anchos variables por experto y tipos de cuantizacion propios, lo que segun el autor reduce la divergencia KL frente a BF16 entre 1,25 y 1,86 veces respecto a los GGUF equivalentes de unsloth, con un acuerdo top-1 del 92,2-97,7 % frente al 89,9-97,6 % de unsloth. Ademas, incluye un fichero MTP (multi-token prediction) de 0,45 GB reutilizable en todos los niveles, que acelera la generacion entre 1,32 y 1,41 veces a costa de unos 0,9 GiB adicionales de memoria de GPU.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational")
- Capacidades propias del modelo base Qwen3.6-35B-A3B: el README menciona pruebas sobre llamadas a herramientas (tool calls), sesiones agenticas, chat, codigo, contenido multilingue y contexto largo, lo que sugiere soporte de function calling y agentes en el modelo original
- Modo de razonamiento con "etiquetas think" (el README referencia pruebas con thinking activado y desactivado)
- Decodificacion especulativa mediante MTP (multi-token prediction) integrada en ms-llama.cpp
- Servidor integrado con pagina de chat y API compatible con el endpoint de Anthropic (usable con Claude Code)

Los benchmarks de capacidad del modelo base (MMLU, HumanEval, etc.) no se incluyen en la informacion disponible.

## Casos de uso

- Chat local privado en GPU de consumo: con MS2.7 (12,28 GB) cabe en una RTX 4070 Ti Super de 16 GB y sirve una pagina de chat y API en localhost, ideal para despiegues offline sin enviar datos a terceros.
- Ejecucion de Claude Code con modelo local: el servidor expone un endpoint compatible con la API de Anthropic, permitiendo usar un agente de codigo comercial sobre este modelo local; conviene un contexto amplio porque el prompt propio de Claude Code ronda los 24k tokens.
- Agentes con tool calling: el propio autor ha validado la calidad de los ficheros sobre textos de llamadas a herramientas y sesiones agenticas, por lo que es adecuado para pipelines de agentes multi-paso en local.
- Generacion y revision de codigo en local: las pruebas de calidad incluyen conjuntos de codigo, y la velocidad de 82-94 tokens/s permite uso interactivo de autocompletado o refactorizacion.
- Procesamiento de prompts largos: con 3.076-3.829 tokens/s de procesamiento de prompt (512 tokens, RTX Spark) es apto para resumir o analizar documentos de forma rapida en local.
- Comparacion de calidad de cuantizacion: para investigadores que estudian perdida de calidad en cuantizacion MoE, este repositorio ofrece datos de divergencia KL y top-1 por nivel frente a BF16, unsloth y NVFP4 de NVIDIA.
- Despliegue en hardware compacto: la RTX Spark (GB10) y DGX Spark alcanzan 82-94 tokens/s de generacion, lo que lo hace viable en estaciones de trabajo de bajo consumo.

## Benchmarks y rendimiento

La propia model card publica metricas de calidad de cuantizacion (divergencia KL respecto al modelo BF16 original y acuerdo top-1), no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Datos publicados:

| Metrica | Valor |
|---|---|
| Divergencia KL vs unsloth (mismo tamaño) | 1,25-1,86x menor (MS2.7: 1,59x; MS3: 1,86x; MS3.5: 1,75x; MS3.7: 1,53x; MS4: 1,53x; MS4.3: 1,41x; MS5: 1,25x) |
| Acuerdo top-1 vs BF16 | 92,2-97,7 % (unsloth: 89,9-97,6 %) |
| KL en 10 conjuntos adicionales (tool calls, agentic, chat, codigo, multilingue, contexto largo) | 1,16-1,73x menor que unsloth en media geometrica |
| KL vs NVIDIA NVFP4 (22,12 GB) | MS4: 4,6x menor (eval), 3,0x menor (conjuntos adicionales); MS3 (16,83 GB) tambien inferior a NVFP4 |
| Velocidad de generacion (RTX Spark, ms-v1.1) | 82-94 tokens/s |
| Procesamiento de prompt (RTX Spark, prompts de 512 tokens) | 3.076-3.829 tokens/s |
| Aceleracion con MTP | 1,32-1,41x |

Nota: parte de los conjuntos de tool calls, agentic y contexto largo comparte texto con los datos de conversion, por lo que esas metricas pueden estar favorecidas (advertencia del propio autor).

## Requisitos de hardware

- 16 GB de VRAM (RTX 4070 Ti Super, 4080, 5070 Ti, 5080): fichero MS2.7, 12,28 GB
- 24 GB de VRAM (RTX 3090, RTX 4090): fichero MS3.5, 17,70 GB
- 32 GB o mas (RTX 5090, RTX Spark, DGX Spark): fichero MS5, 26,43 GB
- El fichero MTP anade unos 0,9 GiB de uso de GPU; sin el se ahorra aproximadamente 1 GB
- Contexto recomendado: 32.768 tokens con `-c 32768`, ampliable si la GPU tiene memoria libre; el autor advierte de que en Windows el dimensionado automatico puede sobreestimar la memoria libre y provocar spill a RAM con caida severa de velocidad
- Software: exclusivamente ms-llama.cpp ms-v1.1 o posterior (sin soporte en llama.cpp estandar, Ollama ni LM Studio); binarios para Windows (NVIDIA, ARM64 y x64 con CUDA 12), archivos precompilados para Linux y macOS, o compilacion desde fuente
- Latencia/throughput: 82-94 tokens/s de generacion y 3.076-3.829 tokens/s de prompt processing en RTX Spark; el servidor sirve una conversacion paralela por defecto (`-np 1`), cada slot adicional requiere estado recurrente propio

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Requisitos | Observaciones |
|---|---|---|---|---|
| devvexus/Qwen3.6-35B-A3B-MS | 34,66 B (3 B activos) | GGUF MS (12,28-26,43 GB) | ms-llama.cpp ms-v1.1+, 16-32 GB VRAM | Menor KL que unsloth a igual tamaño; MTP incluido |
| unsloth/Qwen3.6-35B-A3B-GGUF | 34,66 B (3 B activos) | GGUF estandar | llama.cpp, Ollama, LM Studio | Compatibilidad mas amplia, pero 1,25-1,86x mas KL y ficheros de mayor tamaño |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | 34,66 B (3 B activos) | NVFP4 (22,16 GB sin capa MTP) | Hardware/software NVIDIA compatible FP4 | 4,6x mas KL que MS4 en evals del autor |

## Limitaciones y advertencias

- Compatibilidad muy restringida: los ficheros exigen ms-llama.cpp ms-v1.1 o superior; no funcionan con llama.cpp oficial, Ollama ni LM Studio
- Las metricas de calidad provienen del propio autor, no de una evaluacion independiente; parte de los conjuntos de prueba comparte texto con los datos de conversion, lo que puede favorecer los resultados
- Las metricas de KL y top-1 se midieron sobre textos en ingles, y no se publican los conjuntos adicionales usados
- Sesgos y tasa de alucinacion del modelo: no disponibles en la informacion proporcionada
- Idiomas soportados: no disponibles en la ficha; las mediciones de calidad se centraron en ingles
- La longitud de contexto maxima del modelo base no se detalla; el ejemplo usa 32k tokens y el autor advierte del riesgo de spill a RAM si se configura un contexto demasiado grande
- El fork es un proyecto de un desarrollador individual; conviene evaluar su madurez y mantenimiento antes de uso en produccion
- El autor solicita acreditar "MS (Mad Shift) by Matthew Priester" si se reutilizan los ficheros o el formato; la licencia Apache 2.0 del modelo base permite uso comercial

## Enlaces

- Repositorio del modelo: https://huggingface.co/devvexus/Qwen3.6-35B-A3B-MS
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF de unsloth (referencia comparativa): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Checkpoint NVFP4 de NVIDIA (referencia comparativa): https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- Motor ms-llama.cpp: https://github.com/devvexus/ms-llama.cpp
- Releases de ms-llama.cpp: https://github.com/devvexus/ms-llama.cpp/releases
- GitHub del autor: https://github.com/devvexus
- ORCID del autor: https://orcid.org/0009-0000-0032-5292
- Paper de referencia de la serie Qwen: https://arxiv.org/abs/2406.11235
