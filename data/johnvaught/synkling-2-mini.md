# JohnVaught/Synkling-2-Mini

## Resumen

Synkling 2 Mini es un checkpoint cuantizado en formato mixto Box-12 Trellis de 9,45 GB derivado de `thinkingmachines/Inkling-2-Mini`, un modelo MoE disperso con bucle de 25,3B parametros (24 capas fisicas, 48 visitas virtuales, 128 expertos por capa y top-8 activos). Lo publica el usuario JohnVaught bajo licencia Apache-2.0, e incluye el checkpoint principal, una KV cache TurboQuant K4V3 (`turboquant_kv_signs_20261201.safetensors`) y una cabeza MTP de borrador curada (`mtp.safetensors`, 635,8 MB).

El objetivo del proyecto es reducir el peso del modelo base de 19,04 GB (NVFP4) a 9,45 GB manteniendo o mejorando el rendimiento en tareas de razonamiento, matematicas y codigo, con un runtime especifico (`sglang-trellis v2.01`) que soporta CUDA, ROCm gfx1200, TPU y CPU. Segun la model card, en la misma GPU (RTX PRO 6000) el modelo alcanza 894 tok/s frente a 264,9 tok/s del NVFP4 (3,37x mas rapido), con un 66% menos de energia y un 73% menos de coste de alquiler.

Es relevante ahora porque propone una via de cuantizacion agresiva con decodificacion especulativa integrada (MTP) y KV cache comprimida, orientada a servir modelos MoE grandes en hardware de consumo o GPUs profesionales de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con bucle (looped sparse MoE), 24 capas fisicas / 48 visitas virtuales, 128 expertos por capa, top-8 activos |
| Parametros totales | 25,3B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Box-12 Trellis mixta (5-bit GPTQ en proyecciones densas; 2, 3, 4 y 5 bits en shards de expertos MoE), KV cache TurboQuant K4V3 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout MasterQuant Box-12 Trellis), mas `mtp.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `thinkingmachines/Inkling-2-Mini`: un MoE disperso con bucle donde 24 capas fisicas se recorren dos veces (48 visitas virtuales), con 128 expertos por capa y 8 activos por token. Sobre esa base, JohnVaught aplica una cuantizacion MasterQuant Box-12 Trellis de precision mixta: las proyecciones densas usan GPTQ de 5 bits, los expertos MoE se reparten en shards de 2, 3, 4 y 5 bits con tablas de decodificacion Trellis en float32, y los controladores de bucle, normas, convoluciones y routers se mantienen en BF16/FP32.

El checkpoint incorpora ademas una cabeza MTP (Multi-Token Prediction) de 3 capas DSpark de 635,8 MB en BF16, descrita como "healed" (curada), pensada para decodificacion especulativa, y una KV cache TurboQuant K4V3 con signos Walsh-Hadamard deterministas que reduce el tamano de la cache en 3,88x. La model card menciona RLVR (RL con verificacion) y un dataset publico asociado, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico avanzado (AIME 2026, MATH-500) y razonamiento cientifico (GPQA Diamond).
- Generacion de codigo (HumanEval) y seguimiento de instrucciones (IFEval).
- Decodificacion especulativa mediante cabeza MTP integrada.
- KV cache comprimida (TurboQuant K4V3) para reducir huella de memoria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque los benchmarks de razonamiento sugieren capacidad para cadenas de pensamiento.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Servicio de razonamiento matematico en produccion: el modelo obtiene 86,7% en AIME 2026 y 95,0% en MATH-500 con 9,45 GB de pesos, lo que permite desplegarlo en una unica GPU profesional para resolver problemas de competicion o tutorizacion avanzada.
- Generacion de codigo asistida en IDE: con 97,0% en HumanEval, puede integrarse en un servidor local de autocompletado o generacion de funciones sobre un runtime compatible con Trellis, reduciendo coste frente a modelos NVFP4 de 19 GB.
- Evaluacion cientifica automatizada: GPQA Diamond al 82,8% permite usarlo como filtro o generador de respuestas tecnicas en dominios de fisica, quimica y biologia.
- Despliegue en hardware de consumo o gama media: al pesar 9,45 GB y soportar ROCm gfx1200, es adecuado para estaciones con RX 9060 XT o GPUs con 12-16 GB de VRAM, donde un modelo de 19 GB no cabria.
- Servicio de alto rendimiento con coste controlado: los 894 tok/s y el coste de 6,21 USD por 1.000 consultas en RTX PRO 6000 lo hacen viable para APIs internas con volumen alto de peticiones cortas.
- Investigacion en cuantizacion y decodificacion especulativa: al publicar tablas Trellis, cabeza MTP y dataset RLVR, sirve como referencia reproducible para estudiar el impacto de cuantizacion mixta en MoE con bucle.
- Seguimiento de instrucciones en pipelines de generacion estructurada: IFEval estricto al 89,8% lo hace util para tareas con formato controlado, aunque por debajo del NVFP4 en esta metrica.

## Benchmarks y rendimiento

| Benchmark | Synkling 2 Mini (9,45 GB) | Synkling 2 Mini Quant (9,45 GB) | Inkling-2-Mini NVFP4 (19,04 GB) |
|---|---:|---:|---:|
| Public-5 Macro | 90,3% | 89,4% | 89,7% |
| AIME 2026 (30) | 86,7% (26/30) | 86,7% (26/30) | 83,3% (25/30) |
| GPQA Diamond (198) | 82,8% (164/198) | 79,8% (158/198) | 79,8% (158/198) |
| MATH-500 (500) | 95,0% (475/500) | 94,4% (472/500) | 94,8% (474/500) |
| HumanEval (164) | 97,0% (159/164) | 95,7% (157/164) | 98,2% (161/164) |
| IFEval strict / loose (541) | 89,8% / 91,7% | 90,4% / 92,0% | 92,2% / 94,3% |
| AIME 24+25 (k=3, 60) | 93,3% (98,3% pass@3) | 95,0% | 95,0% |
| SynRL-Hard (k=3, 47) | 59,6% (76,6% pass@3) | 59,6% | 55,3% (k=1) |
| BiasBench v2 (k=3, 142) | 68,3% (15/15 ref) | 71,6% (15/15 ref) | 68,3% (14/15 ref) |
| Piccosta `opt_codebase` | 1,79x | 8,18x | 0,99x |

Eficiencia en la misma GPU (1x RTX PRO 6000, NVML en vivo, AIME 2026):

| Metrica | Synkling 2 Mini | Inkling-2-Mini NVFP4 | Mejora |
|---|---:|---:|---:|
| Throughput | 894,0 tok/s | 264,9 tok/s | 3,37x |
| Energia | 1,00 Wh/resuelto | 2,90 Wh/resuelto | -66% |
| Coste de alquiler | 6,21 USD/1k | 22,66 USD/1k | -73% |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 9,45 GB en disco, por lo que se necesita al menos ~10-12 GB de VRAM para cargar pesos y overhead del runtime; la KV cache TurboQuant K4V3 reduce adicionalmente el consumo respecto a una cache estandar.
- GPU recomendadas: RTX PRO 6000 (donde se midieron 894 tok/s), AMD RX 9060 XT (soportada via ROCm gfx1200), y en general GPUs con 12 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM; no se especifican modelos concretos de consumo en la informacion disponible.
- Opciones de despliegue: `sglang-trellis v2.01` (CUDA, AMD ROCm gfx1200, 6-8 GB UVA, TPU y CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 894,0 tok/s en una RTX PRO 6000 con AIME 2026; no hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Contexto | Public-5 Macro | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Synkling 2 Mini | 25,3B (MoE con bucle) | 9,45 GB | no disponible | 90,3% | 97,0% | Apache-2.0 | Hugging Face |
| Synkling 2 Mini Quant | 25,3B (MoE con bucle) | 9,45 GB | no disponible | 89,4% | 95,7% | Apache-2.0 | Hugging Face |
| Inkling-2-Mini NVFP4 | 25,3B (MoE con bucle) | 19,04 GB | no disponible | 89,7% | 98,2% | Apache-2.0 | Hugging Face (base) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con ventanas largas.
- La cuantizacion mixta de 2 a 5 bits puede degradar tareas fuera de los benchmarks publicados; el propio autor reporta ligeras caidas en IFEval y HumanEval frente al NVFP4.
- Requiere un runtime especifico (`sglang-trellis v2.01`) y un layout de ficheros no estandar (MasterQuant Box-12 Trellis), lo que limita la portabilidad frente a GGUF o safetensors convencionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; BiasBench v2 muestra 68,3% con 15/15 referencias, sin detalle de sesgos concretos.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar condiciones del proyecto `thinkingmachines/Inkling-2-Mini`.
- El repositorio tiene pocas descargas (187) y un solo like, por lo que la validacion comunitaria es limitada.
- La model card menciona "healed MTP draft head" y "healed quant" sin detallar el proceso de curacion, lo que reduce la trazabilidad del pipeline de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnVaught/Synkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint cuantizado companion: https://huggingface.co/JohnVaught/Synkling-2-Mini-Quant
- Dataset RLVR publico: https://huggingface.co/datasets/JohnVaught/Synkling-2-Mini-Public-RLVR
- Runtime sglang-trellis v2.01: https://github.com/Synoros-io/sglang-trellis/releases/tag/v2.01
- Atlas de 3.072 expertos y vision general: https://synoros.io/models/
- Informe tecnico: https://huggingface.co/spaces/JohnVaught/Synkling-2-Mini-Report
- Fork publico Halo (ft-inkling): https://github.com/superninjv/halo
