# JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-NVFP4-Cassandra

## Resumen

Nemotron-3.5-Bolt-74B-A9B-NVFP4-Cassandra es una cuantizacion NVFP4 del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, publicada por el usuario JoaoZaokk. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con un nucleo de texto de 74.000 millones de parametros y 9.000 millones de parametros activos (A9B), que ademas incluye un modulo de vision. El autor aplica una receta de cuantizacion estricta de 4 bits con formato OCP FP4 E2M1, rotacion Walsh-Hadamard `H_128`, cuantizacion block-wise Cassandra y SIGReg.

El objetivo principal es reducir el peso del nucleo de texto de 148,085 GB en BF16 a 44,044 GB (una compresion de 3,36x), permitiendo ejecutar el modelo en dos RTX 3090 (48 GB) sin offload a CPU. El repositorio completo, incluyendo la parte de vision, ocupa 44,553 GB frente a los 149,770 GB de la version BF16 original. La relevancia actual radica en que demuestra que la cuantizacion NVFP4 con rotacion Hadamard puede mantener la calidad del modelo original con una perdida minima de precision (KLD de 0,0369 frente a 0,0144 del FP8 de referencia), lo que facilita el despliegue de modelos MoE de gran tamano en hardware de consumo.

La cuantizacion emplea un esquema mixto `{16, 8, 4}` bits: 277 capas en NVFP4 con rotacion `H_128` (incluyendo 80 bloques MoE 3D apilados de 240 expertos), 190 capas en FP8 E4M3 por fila y 2 capas en INT8 por fila para embeddings y lm_head. El autor proporciona un loader independiente en PyTorch puro (`bolt74b_nvfp4_loader.py`) que permite verificar la integridad y exportar a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nemotron_h_omni) con modulo de vision incluido |
| Parametros totales | 74B (nucleo de texto); el recuento no esta verificado |
| Parametros activos | 9B (A9B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (OCP FP4 E2M1, group_size=16) con H_128, FP8 E4M3 per-row, INT8 per-row; esquema mixto {16, 8, 4} bits |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (44,6 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Nemotron con 74.000 millones de parametros totales y 9.000 millones activos, identificado con la arquitectura `nemotron_h_omni`. Incluye un modulo de vision (vision_model.radio_model) ademas del nucleo de texto. La cuantizacion se aplica sobre la version BF16 del modelo, que originalmente ocupa 149,770 GB en disco. El proceso de cuantizacion combina rotacion Walsh-Hadamard `H_128` para reducir valores atipicos, cuantizacion NVFP4 con group_size=16, cuantizacion block-wise Cassandra y SIGReg. El autor reporta una verificacion round-trip bit-exacta con `max_abs_err = 0.0` tanto en tensores 2D como en bloques MoE 3D, y cero valores NaN/Inf.

La receta de cuantizacion es estricta en el suelo de 4 bits: solo se usan formatos de 16, 8 y 4 bits, sin cuantizacion ternaria ni de 3 bits. El empaquetado cubre 469 capas cuantizadas: 277 en NVFP4 con `H_128` (incluyendo 80 bloques MoE 3D apilados de 240 expertos), 190 en FP8 E4M3 por fila y 2 en INT8 por fila para embeddings y lm_head, sin claves faltantes ni sobrantes respecto a `model.safetensors.index.json`. El loader independiente implementa el desempaquetado E2M1, la rotacion inversa Walsh-Hadamard `H_128`, el desempaquetado y division de expertos MoE 3D en claves por experto (`.experts.{e}.{up_proj|down_proj}.weight`), y la preservacion exacta del token `vision_model.radio_model.model.patch_generator.cls_token.token`.

## Capacidades

- Generacion de texto y razonamiento en el nucleo de 74B parametros con 9B activos.
- Capacidades de codigo, matematicas y conocimiento general verificadas en los benchmarks reportados (HumanEval, GSM8K, MATH, GPQA).
- Soporte multilingue, con evaluacion especifica en portugues de Brasil (PT-BR) donde el modelo cuantizado obtiene 19/20 (95,0%).
- Capacidad de vision mediante el modulo `vision_model.radio_model` incluido en el repositorio.
- Modo de razonamiento (`enable_thinking=True`) utilizado en la evaluacion generativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: el modelo cabe en 2x RTX 3090 (48 GB) sin offload a CPU gracias a la compresion a 44,044 GB del nucleo de texto, lo que permite ejecutar un MoE de 74B en estaciones de trabajo con GPUs consumer.
- Generacion de codigo en produccion: con 95,0% en HumanEval (19/20), el modelo es adecuado para asistencia de programacion y generacion de codigo en pipelines de desarrollo, manteniendo la calidad del FP8 de referencia.
- Razonamiento matematico: con 91,67% en GSM8K (22/24) y 81,25% en MATH (13/16), puede emplearse en tutoria matematica y resolucion de problemas paso a paso con modo de razonamiento activado.
- Atencion al cliente multilingue: la evaluacion en portugues de Brasil (95,0%) sugiere buen rendimiento en lenguas romanicas, adecuado para atencion automatizada en mercados hispanohablantes y lusofonos.
- Procesamiento de documentos con vision: el modulo de vision incluido permite tareas de comprension de imagenes y documentos, aunque no se detallan benchmarks especificos de vision.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible para estudiar el impacto de NVFP4 + Hadamard + Cassandra en modelos MoE, con loader independiente y verificacion bit-exacta.
- Evaluacion de calidad en produccion: el ladder de KLD y PPL permite comparar el impacto de la cuantizacion frente al BF16 original y al FP8 de referencia antes de adoptar el modelo.

## Benchmarks y rendimiento

### Ladder de KLD y PPL en 4 dominios (12.240 tokens)

| Escalon | Metodo | Nucleo texto (GB) | Disco total (GB) | KLD | PPL | Top-1 Agree | Kurtosis de pesos |
|---|---|---:|---:|---:|---:|---:|---:|
| 0 | BF16 oficial | 148,085 | 149,770 | 0,000000 | 4,3986 | 100,00% | -0,0456 |
| 1 | PTQ FP8 E4M3 8-bit ref | 74,850 | 75,700 | 0,014385 | 4,4089 | 94,82% | n/a |
| 2 | PTQ NVFP4 naive g=16 | 42,750 | 43,250 | 0,041023 | 4,4722 | 91,99% | -0,0456 |
| 3 | PTQ Hadamard H_128 + NVFP4 | 42,750 | 43,250 | 0,042982 | 4,5025 | 91,58% | -0,0616 |
| 4 | NVFP4 + H_128 + Cassandra + SIGReg | 44,044 | 44,553 | 0,036896 | 4,4712 | 92,30% | -0,0616 |

### Evaluacion generativa (N=100, enable_thinking=True, max_new_tokens=2048)

| Variante | VRAM en runtime | Micro (N=100) | Macro | GPQA (20) | GSM8K (24) | HumanEval (20) | MATH (16) | PT-BR (20) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FP8 E4M3 8-bit ref | 75,42 GB | 83/100 (83,0%) | 82,83% | 11/20 (55,0%) | 22/24 (91,67%) | 19/20 (95,0%) | 14/16 (87,5%) | 17/20 (85,0%) |
| NVFP4 + Cassandra (este repo) | 45,15 GB | 83/100 (83,0%) | 82,58% | 10/20 (50,0%) | 22/24 (91,67%) | 19/20 (95,0%) | 13/16 (81,25%) | 19/20 (95,0%) |

Comparacion pareada frente al FP8 de referencia: 77 ambos aciertan, 6 solo FP8, 6 solo NVFP4, 11 ambos fallan (delta micro = 0,0 pp, p = 1,0000).

### Microbenchmark de kernel NVFP4 en Blackwell SM120 (RTX PRO 6000)

| Operador (M x K x N) | BF16 (TF) | NVFP4 (TF) | Aceleracion |
|---|---:|---:|---:|
| Mamba in_proj (4096x4096x18560) | 383,8 | 1.471,1 | 3,83x |
| Mamba out_proj (4096x8192x4096) | 387,3 | 1.414,7 | 3,65x |
| Shared up (4096x4096x5376) | 377,7 | 1.367,8 | 3,62x |
| MoE up (4096x1024x2304) | 289,5 | 850,2 | 2,94x |
| MoE down (4096x2304x1024) | 285,4 | 758,2 | 2,66x |

## Requisitos de hardware

- VRAM estimada para inferencia: 45,15 GB en runtime segun la evaluacion generativa reportada; el nucleo de texto cuantizado ocupa 44,044 GB y el repositorio completo 44,553 GB.
- GPU recomendadas: 2x RTX 3090 (48 GB) con cero offload a CPU; el modelo cabe en 48 GB. Para los kernels NVFP4 optimizados se menciona Blackwell SM120 (RTX PRO 6000).
- Cabe en consumer GPU: si, en configuraciones de 48 GB o superiores (por ejemplo, dos RTX 3090). No cabe en una unica GPU consumer de 24 GB.
- Opciones de despliegue: el autor proporciona un loader independiente en PyTorch puro (`bolt74b_nvfp4_loader.py`) que implementa el desempaquetado y puede exportar a BF16 safetensors (requiere ~150 GB de disco libre). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El microbenchmark de kernels NVFP4 en RTX PRO 6000 muestra aceleraciones de 2,66x a 3,83x frente a BF16 en operadores concretos, pero no se reporta throughput de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B-NVFP4-Cassandra (este repo) | 74B totales, 9B activos | no disponible | Micro 83,0%, HumanEval 95,0%, GSM8K 91,67% | OpenMDW-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | 74B totales, 9B activos | no disponible | Referencia BF16 (KLD 0,0) | OpenMDW-1.1 | Hugging Face |
| PTQ FP8 E4M3 8-bit de referencia | 74B totales, 9B activos | no disponible | Micro 83,0%, HumanEval 95,0%, GSM8K 91,67% | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad medible: KLD de 0,0369 frente a 0,0144 del FP8 de referencia y 0,0 del BF16 original; PPL de 4,4712 frente a 4,4089 del FP8 y 4,3986 del BF16.
- La evaluacion generativa se realizo con N=100, un tamano de muestra reducido que limita la significancia estadistica (delta micro = 0,0 pp, p = 1,0000 frente al FP8).
- GPQA cae de 55,0% (FP8) a 50,0% (NVFP4) y MATH de 87,5% a 81,25%, lo que sugiere mayor degradacion en tareas de razonamiento complejo.
- El recuento de parametros no esta verificado por la plataforma; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo requiere hardware con soporte para NVFP4 o el uso del loader independiente; los kernels optimizados se reportan para Blackwell SM120 (RTX PRO 6000), por lo que el rendimiento en otras GPUs no esta cuantificado.
- La licencia OpenMDW-1.1 impone condiciones especificas de uso comercial; es necesario revisar el texto completo del acuerdo antes de un despliegue en produccion.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados oficialmente ni longitud de contexto; estos datos deben verificarse en la model card del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria independiente del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-NVFP4-Cassandra
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Loader independiente incluido en el repositorio: `bolt74b_nvfp4_loader.py` (referenciado en la model card)
