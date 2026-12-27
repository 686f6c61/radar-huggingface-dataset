# Beling86/Hy4.1-Flash-2.94BPW-DFly2.1-v3-H512

## Resumen

Hy4.1-Flash-2.94BPW-DFly2.1-v3-H512 es una cuantizacion de 4 bits del modelo tencent/Hy4.1-flash, publicada por el usuario Beling86. Se trata de un checkpoint de solo texto que combina una cola de cuantizacion mixta de precision (schedule Pareto) sobre 41 capas MoE enrutadas, un cabezal especulativo BF16 DFly2.1 y una tabla Engram en FP8 descargada a SSD/CPU. El objetivo declarado es servir el modelo en una unica GPU Ampere SM80 de 64 GiB (NVIDIA CMP 170HX), con un peso total en GPU de 55,008 GiB.

La innovacion tecnica principal es la rotacion ortogonal por bloques con matriz Hadamard H_512 aplicada a las 41 capas MoE enrutadas: se fusiona de forma offline en `mlp.pre_expert_proj` (sin coste en tiempo de ejecucion) y se aplica en linea antes de `down_proj` mediante `moe_hadamard_block_size: 512` en `config.json`. El autor compara la version v3-H512 contra las variantes v1 (2,85 BPW) y v2 (2,94 BPW) mediante divergencia KL sobre vocabulario completo, con mejora de la mediana de KL del 18,13 % frente a v1 y acuerdo top-1 del 80,38 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base tencent/Hy4.1-flash con capas MoE enrutadas (41), atencion SWA y DSA, shared experts y modulo Engram |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta de 4 bits: W5g128 (SWA), W6g128 (shared experts), W8g128 simetrica (DSA, L00, cuellos de botella y lm_head), W2/W3 con grupo g64 y g128 en las 41 capas MoE enrutadas; Engram en FP8 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un modelo de solo texto con 41 capas MoE enrutadas, atencion SWA y DSA, expertos compartidos y un modulo Engram. La cuantizacion de este repo se ha ajustado con AutoRound (SignRoundV2 + NeUQI, 1000 iteraciones, `not_use_best_mse=False`) usando kernels MoE 3D fusionados (`lib/fused_moe_autoround.py`), y aplica la rotacion H_512 de Hadamard a todas las capas MoE enrutadas: offline en `mlp.pre_expert_proj` y en linea antes de `down_proj` mediante el parametro `moe_hadamard_block_size: 512`. El checkpoint anade un cabezal especulativo BF16 DFly2.1 de 1,587 GiB y una tabla Engram en FP8 de 59,009 GiB descargada a SSD/CPU. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en dominios de chat, codigo, matematicas y prosa, evaluados en la tabla de divergencia KL del autor.
- Razonamiento y codigo: se documenta acuerdo top-1 de 89,74 % en Code y 85,06 % en Math frente al modelo docente.
- Decodificacion especulativa mediante el cabezal BF16 DFly2.1 incluido en el repo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Servicio de inferencia en GPU Ampere SM80 de 64 GiB: el checkpoint esta optimizado para caber en una NVIDIA CMP 170HX con 55,008 GiB en GPU y la tabla Engram en SSD/CPU, lo que permite desplegar un MoE de gran tamano en una unica tarjeta.
- Atencion al cliente automatica: el modelo cubre el dominio de chat con 75,34 % de acuerdo top-1 frente al docente, adecuado para conversaciones multi-turno siempre que se respete el contexto del modelo base.
- Generacion de codigo asistida: el dominio Code alcanza 89,74 % de acuerdo top-1 y 0,35056 de KL media, adecuado para autocompletado y generacion de funciones en editores.
- Tutorizacion y resolucion de problemas matematicos: el dominio Math presenta 85,06 % de acuerdo top-1, util para asistentes educativos que expliquen paso a paso.
- Investigacion sobre cuantizacion de MoE: el repo sirve como referencia reproducible de rotacion Hadamard H_512 fusionada offline, schedule Pareto de precision mixta y ajuste con AutoRound usando kernels MoE 3D.
- Despliegue con vLLM en SM80: el parche `vllm_patches/fused_humming_moe.py` incluido en el repo permite aplicar la matriz H_512 en `fused_humming_moe.py` de forma segura con CUDA graphs.
- Evaluacion de perdida de calidad por cuantizacion: las tablas de KL por dominio (chat, codigo, matematicas y prosa) permiten comparar variantes v1, v2 y v3 con criterios cuantitativos.

## Benchmarks y rendimiento

El autor publica divergencia KL sobre vocabulario completo en FP32 con 24.552 posiciones (24 x 1024), teacher-forced y Engram activo, con PPL del docente de 32,673. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | v1 (2,85 BPW) | v2 (2,94 BPW) | v3-H512 (2,94 BPW + H_512) |
|---|---:|---:|---:|
| Tamano en GPU | 52,57 GiB | 55,01 GiB | 55,01 GiB |
| KL media (±SEM) | 0,64773 (±0,0116) | 0,56548 (±0,0106) | 0,56654 (±0,0105) |
| KL mediana | 0,05200 | 0,04334 | 0,04257 |
| p99 / p99.9 | 10,183 / 17,964 | 9,039 / 17,079 | 9,148 / 17,123 |
| Acuerdo top-1 | 79,08 % | 80,23 % | 80,38 % |
| PPL cuantizada | 36,901 (+12,9 %) | 34,364 (+5,2 %) | 34,164 (+4,6 %) |

KL media y acuerdo top-1 por dominio:

| Dominio | v1 | v2 | v3-H512 |
|---|---:|---:|---:|
| Chat (10.230 posiciones) | 0,86994 / 73,35 % | 0,74032 / 75,04 % | 0,73860 / 75,34 % |
| Code (5.115 posiciones) | 0,40986 / 88,74 % | 0,35939 / 89,52 % | 0,35056 / 89,74 % |
| Math (5.115 posiciones) | 0,44889 / 83,97 % | 0,38786 / 85,06 % | 0,38919 / 85,06 % |
| Prose (4.092 posiciones) | 0,63809 / 75,22 % | 0,60802 / 75,51 % | 0,62805 / 75,46 % |

## Requisitos de hardware

- GPU objetivo declarada: NVIDIA CMP 170HX (Ampere SM80, 64 GiB). El checkpoint ocupa 55,008 GiB en GPU (53,421 GiB de backbone cuantizado y 1,587 GiB de cabezal BF16 DFly2.1).
- La tabla Engram en FP8 (59,009 GiB) se descarga a SSD o CPU, por lo que se necesita almacenamiento rapido adicional.
- Tamano del repositorio: 122,4 GB en disco para descargar los pesos.
- No cabe en GPU de consumo con 24 GiB (RTX 4090, RTX 3090) segun los requisitos documentados; el despliegue previsto es una GPU profesional SM80 de 64 GiB.
- Despliegue: vLLM con el parche `vllm_patches/fused_humming_moe.py` para aplicar la matriz H_512 en `down_proj` y mantener compatibilidad con CUDA graphs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Hy4.1-Flash-2.94BPW-DFly2.1-v3-H512 | No disponible | No disponible | KL media 0,56654; top-1 80,38 % frente al docente | other | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Beling86 v2 (2,94 BPW) | No disponible | No disponible | KL media 0,56548; top-1 80,23 % | other | Mismo autor, variante previa |
| Beling86 v1 (2,85 BPW) | No disponible | No disponible | KL media 0,64773; top-1 79,08 %; 52,57 GiB en GPU | other | Mismo autor, variante previa |
| tencent/Hy4.1-flash | No disponible | No disponible | PPL docente 32,673 en la evaluacion del autor | other (segun el repo) | Hugging Face, modelo base |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits con perdida: la PPL cuantizada empeora un 4,6 % frente al docente (34,164 frente a 32,673).
- Requiere un parche en vLLM (`fused_humming_moe.py`) para aplicar la rotacion H_512 antes de `down_proj`; sin el parche los pesos en base Hadamard producen salidas incorrectas.
- La tabla Engram en FP8 (59,009 GiB) se descarga a SSD o CPU, lo que introduce latencia dependiente del almacenamiento y requiere un disco de gran capacidad.
- La licencia es "other" y no se detallan sus terminos en la informacion proporcionada; debe revisarse antes de uso comercial.
- El modelo es de solo texto; no hay capacidades de vision, audio ni multimodalidad documentadas.
- Idiomas soportados, longitud de contexto y soporte de tool calling no disponibles.
- El repositorio tenia 0 descargas y 0 likes en la fecha de consulta (27 de diciembre de 2026); no existe validacion comunitaria publicada.
- El recuento de parametros no esta verificado y no deben inferirse tamano ni requisitos de VRAM a partir de el.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados; las cifras disponibles son de divergencia KL frente al docente.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Hy4.1-Flash-2.94BPW-DFly2.1-v3-H512
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio local del parche vLLM incluido en el repo: `vllm_patches/fused_humming_moe.py`
- Repositorio local de kernels MoE fusionados: `lib/fused_moe_autoround.py`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
