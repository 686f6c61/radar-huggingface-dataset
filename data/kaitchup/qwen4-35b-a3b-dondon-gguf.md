# kaitchup/Qwen4-35B-A3B-dondon-GGUF

## Resumen

Qwen4-35B-A3B-dondon-GGUF es una coleccion de cuantizaciones GGUF de baja precision del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros con aproximadamente 3.000 millones de parametros activos por token. La publica el usuario kaitchup dentro de su proyecto "dondon", orientado a ofrecer versiones cuantizadas de precision mixta para llama.cpp y kaiLLM.

El objetivo es reducir el peso en VRAM del modelo base hasta rangos de 8 a 24 GB en GPU, manteniendo la mayor fidelidad posible frente a BF16. Para ello se aplica una asignacion de precision por capa (mixed-precision GGML) ajustada de extremo a extremo contra el modelo en BF16, manteniendo `token_embd.weight` sin cuantizar (1,02 GB en BF16) y separando el codificador de vision, el borrador MTP y la tabla Engram (n-gram) en ficheros independientes.

Es relevante porque permite ejecutar un MoE de 35B en GPU de consumo (por ejemplo, 12 GB o 16 GB de VRAM) con perdidas medidas frente a BF16, y porque el autor publica evaluaciones held-out detalladas (KL@10, EAR@10 y GPQA Diamond) para cada checkpoint, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; el modelo base es Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | Aproximadamente 3.000 millones (segun la denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S, Q5_K_S (precision mixta por capa); `token_embd` en BF16; MTP en Q8_0; Engram en IQ4_NL (intercambiable por Q5_1, Q8_0 o BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards, layout de Unsloth); mmproj de vision en GGUF BF16; MTP drafter en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion dondon no modifica la arquitectura: cada capa recibe un formato GGML de precision mixta elegido segun su presupuesto de tamano, y las escalas y capas densas se ajustan de extremo a extremo contra el modelo en BF16.

Elementos tecnicos destacables del paquete:

- `token_embd.weight` (1,02 GB) se mantiene sin cuantizar en BF16 y puede descargarse a CPU con `-ot token_embd.weight=CPU` en llama.cpp.
- Se incluye un MTP (multi-token prediction) en Q8_0 de 0,92 GB para decodificacion especulativa, y un drafter MTP independiente opcional de 2,01 GB.
- Se empaqueta una tabla Engram (n-gram) de 11,52 GB en IQ4_NL procedente de Unsloth, intercambiable por Q5_1, Q8_0 o BF16.
- El codificador de vision (`mmproj-BF16.gguf`, 0,90 GB) se distribuye por separado.
- El autor indica que los checkpoints IQ2_XXS (8 GB) e IQ2_XS (10 GB) no se actualizaron y no los recomienda para tareas agenticas; Q2_K_S (12 GB) y Q3_K_S (16 GB) si recibieron mejor asignacion de bits y ajuste de extremo a extremo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de problemas: el autor evalua checkpoints en tareas de razonamiento extendido y GPQA Diamond.
- Generacion de codigo, incluida generacion de codigo de vóxeles 3D (`voxel-dev` en la evaluacion del autor).
- Matematicas e instrucciones complejas (conjuntos `hc2` y `hc2-L` de la evaluacion).
- Capacidades multimodales: se distribuye un codificador de vision `mmproj-BF16.gguf` (0,90 GB) para entrada de imagenes en llama.cpp.
- Decodificacion especulativa mediante MTP (multi-token prediction) integrado en Q8_0 o drafter independiente.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling y agentes: no consta explicitamente en la informacion disponible; el autor advierte que los checkpoints IQ2 no se recomiendan para tareas agenticas, lo que sugiere que los de mayor precision si se usan en ese contexto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Ejecucion local de un MoE de 35B en GPU de consumo: con el checkpoint Q2_K_S (12,00 GB en GPU) o Q3_K_S (15,99 GB en GPU) se puede servir el modelo en tarjetas de 16 GB o 24 GB con llama.cpp, manteniendo una fidelidad frente a BF16 medida (EAR@10 del 86,37% en `hc2` para Q2_K_S).
- Asistente de programacion en estacion de trabajo: el modelo base es un MoE con unos 3.000 millones de parametros activos, lo que reduce el coste por token; con Q3_K_S o Q5_K_S se puede integrar en editores o CLIs locales usando llama.cpp y el drafter MTP para acelerar la generacion.
- Analisis de imagenes en local: cargando `mmproj-BF16.gguf` junto al checkpoint se habilita entrada multimodal para tareas como descripcion de capturas, extraccion de texto de imagenes o revision de diagramas, sin salir del entorno local.
- Evaluacion y comparacion de cuantizaciones: el paquete incluye heatmaps de precision por capa y metricas held-out (KL@10, EAR@10, GPQA Diamond), lo que permite a un equipo de investigacion medir el impacto de la cuantizacion en su propia carga de trabajo antes de elegir checkpoint.
- Despliegue con descarga parcial de pesos a CPU: gracias a `-ot token_embd.weight=CPU` y a la separacion de la tabla Engram y del MTP, se puede ajustar el reparto GPU/CPU para encajar el modelo en memorias limitadas.
- Generacion de codigo 3D/voxel: el autor evalua explicitamente `voxel-dev`; un estudio o proyecto de generacion de escenas voxel puede usar el checkpoint Q3_K_S o Q5_K_S como generador local.
- Procesamiento por lotes de texto en ingles y multilingue: la evaluacion del autor cubre siete lenguajes naturales y cinco lenguajes de programacion, por lo que el modelo es apto para tareas de clasificacion, resumen o extraccion en varios idiomas, aunque los idiomas concretos no se detallan.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion held-out frente a BF16, con KV cache en BF16 y Engram en BF16):

| Checkpoint | On-GPU GB | Shard 1 GB (sin Engram) | `hc2` KL@10 (menor mejor) | `hc2` EAR@10 | `hc2-L` EAR@10 | `voxel-dev` EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| dondon IQ2_XXS | 7,99 | 9,92 | 0,3170 | 81,15% | 80,73% | 85,18% | 73,2 |
| dondon IQ2_XS | 9,99 | 11,92 | 0,2160 | 84,83% | 84,36% | 88,95% | 81,8 |
| dondon Q2_K_S | 12,00 | 13,93 | 0,2176 | 86,37% | 85,71% | no disponible en el extracto | no disponible en el extracto |

Notas: "On-GPU GB" excluye `token_embd.weight` (1,02 GB en BF16), la tabla Engram externa y los pesos MTP. El autor indica que evaluo 15 GGUFs de Qwen4 frente a BF16 procesando 12,6 millones de tokens por fichero, en siete lenguajes naturales y cinco lenguajes de programacion. Los resultados completos de Q3_K_S y Q5_K_S no aparecen en el extracto disponible.

## Requisitos de hardware

- VRAM en GPU por checkpoint (excluyendo `token_embd`, Engram y MTP): IQ2_XXS 7,99 GB; IQ2_XS 9,99 GB; Q2_K_S 12,00 GB; Q3_K_S 15,99 GB; Q5_K_S 23,98 GB.
- Tamano de descarga del shard 1 (incluye `token_embd` BF16 y MTP Q8_0): 9,92 GB (IQ2_XXS), 11,92 GB (IQ2_XS), 13,93 GB (Q2_K_S), 17,92 GB (Q3_K_S), 25,91 GB (Q5_K_S).
- Shard 2 (tabla Engram IQ4_NL): 11,52 GB en todos los checkpoints; intercambiable por Q5_1, Q8_0 o BF16.
- Ficheros adicionales: `mmproj-BF16.gguf` 0,90 GB (vision) y drafter MTP independiente 2,01 GB (opcional).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por los tamanos, Q2_K_S y Q3_K_S encajan en GPUs de consumo de 16 GB y 24 GB respectivamente; IQ2_XXS e IQ2_XS encajan en GPUs de 8 GB y 10 GB, aunque el autor no las recomienda para tareas agenticas.
- Opciones de despliegue: llama.cpp y kaiLLM. El autor recomienda, si se puede usar kaiLLM, el checkpoint chimachima (`kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ`), mas preciso y rapido en inferencia por lotes con el mismo tamano en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dondon (este) | 35B MoE (~3B activos) | No disponible | Apache 2.0 | GGUF cuantizado (precision mixta) | Multiples checkpoints de 8 a 24 GB en GPU; evaluacion KL/EAR y GPQA publicada |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | No disponible | Apache 2.0 | Safetensors (BF16) | Referencia de calidad; requiere mucha mas VRAM |
| kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ | 35B MoE (~3B activos) | No disponible | Apache 2.0 | kaiPTQ (kaiLLM) | Segun el autor, mas preciso y rapido en inferencia por lotes que dondon al mismo tamano en GPU |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE (~3B activos) | No disponible | Apache 2.0 | GGUF (UD-*) | Fuente de la tabla Engram IQ4_NL; `token_embd` en IQ4_NL (0,29 GB) |

## Limitaciones y advertencias

- Los checkpoints IQ2_XXS (8 GB) e IQ2_XS (10 GB) no se actualizaron con el ajuste de extremo a extremo y el autor no los recomienda para tareas agenticas.
- La cuantizacion de baja precision introduce degradacion medible: KL@10 de 0,3170 y EAR@10 de 81,15% en IQ2_XXS frente a valores de Q2_K_S (KL@10 0,2176, EAR@10 86,37%).
- La tabla Engram (11,52 GB en IQ4_NL) se descarga aparte y ocupa mas que varios de los checkpoints; hay que planificar el almacenamiento y la memoria en consecuencia.
- El modelo base no publica en esta informacion datos sobre sesgos, idiomas soportados ni riesgo de alucinacion; no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen4-35B-A3B; conviene verificar las condiciones del modelo base antes de produccion.
- El autor advierte explicitamente: "probar el modelo uno mismo antes de confiar en sus numeros".
- El tamano del repo es de 328,4 GB, lo que implica un coste de descarga y almacenamiento considerable si se quieren todos los checkpoints.
- La evaluacion se realizo con KV cache en BF16 y Engram en BF16; configuraciones distintas (por ejemplo, KV cache cuantizada) pueden degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint chimachima (kaiPTQ): https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- GGUF de Unsloth (tabla Engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Guia de cuantizacion de Qwen4-35B-A3B: https://kaitchup.substack.com/p/qwen4-35b-a3b-quantization-guide
- Comparativa de GGUFs y requisitos de VRAM: https://kaitchup.substack.com/p/qwen4-35b-a3b-gguf-vram-requirements-comparison
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers referenciados en los tags: arxiv:2505.22988 y arxiv:2406.11235
