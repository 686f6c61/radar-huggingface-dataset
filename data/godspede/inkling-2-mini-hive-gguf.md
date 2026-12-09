# godspede/Inkling-2-Mini-Hive-GGUF

## Resumen

Inkling-2-Mini-Hive-GGUF es una cuantizacion comunitaria del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario godspede bajo la marca Famelos. Se trata de un conjunto de ficheros GGUF optimizados para servir el modelo base en GPUs de consumo de 8, 12, 16 y 24 GB mediante una pila de ejecucion propia llamada `inkling-llama-hive`, un fork de llama.cpp. El modelo base es un transformer con arquitectura de bucle (loop-aware): sus 12 capas Core (L6-L17) se ejecutan tres veces por token, mientras que las 6 capas Prelude y 6 Coda se ejecutan una sola vez.

El repositorio incluye cuatro ficheros: dos variantes de alta calidad (LoopQ6K, 17,74 GiB) y una variante universal Q4 (13,78 GiB) que cabe en GPUs de 8 GB, mas un drafter especulativo DFlash2 de 352 MiB. La innovacion principal es la rotacion offline de pesos mediante transformada de Rademacher Walsh-Hadamard de 128 vias (RWHT128), que reduce la divergencia KL frente al BF16 de referencia entre un 58,5 % y un 64,9 % respecto al cuantizado IQ4_NL original.

La relevancia actual radica en que demuestra que tecnicas de cuantizacion conscientes de la estructura del modelo (loop-aware) y rotaciones ortogonales permiten ejecutar un modelo de ~494 millones de parametros con contexto de hasta 256K en hardware de consumo, con velocidades de decodificacion de entre 26 y 102 tokens por segundo segun el tier de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (loop-aware): 6 capas Prelude + 12 capas Core ejecutadas 3 veces + 6 capas Coda; MoE en capas FFN |
| Parametros totales | 494.491.136 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K (verificado con needle-in-a-haystack segun la model card) |
| Tipos de cuantizacion | Q6_K + Q5_1 mixto (LoopQ6K-DownQ51), Q4 mixto (Famelos-Hive-Q4), Q4_K/Q8_0 (drafter DFlash2); variantes con y sin rotacion RWHT128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura transformer con ejecucion en bucle: las 12 capas Core (L6-L17) se evaluan tres veces por token, mientras que las 6 capas Prelude (L0-L5) y las 6 Coda (L18-L23) se ejecutan una sola vez. Las capas de feed-forward son de tipo mezcla de expertos (MoE), lo que permite offload selectivo de expertos a CPU o RAM fijada. El checkpoint BF16 de referencia ocupa 48,64 GiB, lo que sugiere pesos en BF16 con un ratio de parametros por byte superior al de un modelo denso equivalente, coherente con la presencia de multiples expertos.

La cuantizacion comunitaria aplica dos tecnicas principales. Primero, asignacion de bits consciente del bucle (loop-aware): se dedica mayor precision a las capas Core, cuyo error se compone tres veces, y se aprieta mas en las capas de una sola pasada; esto permite superar a un cuantizado uniforme All24-Q5K (17,84 GiB, KL 0,00465) con menos VRAM (17,74 GiB, KL 0,00430). Segundo, rotacion offline RWHT128: se aplica una transformada de Walsh-Hadamard de Rademacher de 128 vias a los pesos, emparejada con rotacion de activaciones en vivo e `imatrix-rwht128`, lo que reduce la KL de las variantes Q6 a 0,00394. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en el repo).
- Razonamiento multi-paso gracias a la arquitectura de bucle, que reutiliza las capas Core tres veces por token.
- Decodificacion especulativa mediante el drafter DFlash2-Mix, que acelera la generacion.
- Soporte de contexto largo: hasta 256K tokens verificado con needle-in-a-haystack.
- Ejecucion en GPUs de consumo de 8, 12, 16 y 24 GB mediante offload hibrido de expertos MoE a RAM fijada (CUDA_Host) con DMA por PCIe 4.0.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistente conversacional en local para equipos con GPU de 8 GB: la variante Famelos-Hive-Q4-RWHT128 (13,78 GiB) con offload de expertos a CPU permite ejecutar el modelo en una RTX 3060 Ti o similar, manteniendo 28-30 t/s en contexto de 8K.
- Procesamiento de documentos largos: con 128K-256K de contexto verificado, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada, con velocidades de 26-62 t/s segun el tier.
- Generacion de codigo asistida en estaciones de trabajo sin GPU de datacenter: la variante Q6 LoopQ6K en 24 GB (RTX 3090/4090) ofrece 96/100 en GSM-100 y 80/80 de top-1 match, adecuada para autocompletado y refactorizacion.
- Despliegue en edge o portatiles con 16 GB de RAM: la receta de 16 GB con `LLAMA_MOE_HOST_CACHE_MIB` limita el proceso a menos de 7,95 GiB, permitiendo servir el modelo en un portatil gaming.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia reproducible de tecnicas loop-aware y RWHT128, con metricas de KL y top-1 frente al BF16, util para estudiar el impacto de la rotacion en modelos con capas recurrentes.
- Prototipado de agentes con contexto largo: la ventana de 256K y la decodificacion especulativa permiten mantener historiales de conversacion extensos y cadenas de razonamiento largas en hardware modesto.
- Servicio de inferencia en single-GPU con llama.cpp: la variante no rotada LoopQ6K-Core funciona como drop-in en llama.cpp estandar, lo que simplifica el despliegue en infraestructura existente sin parches.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion y de velocidad, no benchmarks academicos estandar (MMLU, HumanEval, etc.).

| Metrica | LoopQ6K-Core-RWHT128 | LoopQ6K-Core (sin rotar) | Famelos-Hive-Q4-RWHT128 | IQ4_NL (referencia) | All24-Q5K (referencia) |
|---|---|---|---|---|---|
| Tamano | 17,74 GiB | 17,74 GiB | 13,78 GiB | 16,42 GiB | 17,84 GiB |
| BPW | 5,84 | 5,84 | 4,54 | no disponible | no disponible |
| KL vs BF16 | 0,00394 | 0,00430 | 0,00465 | 0,01121 | 0,00465 |
| Mejora vs IQ4_NL | -64,9 % | -61,6 % | -58,5 % | — | — |
| Top-1 match | 79/80 | 80/80 | 80/80 | 79/80 | 79/80 |
| GSM-100 oficial | 96/100 | no disponible | 95/100 | 94/100 | no disponible |

Rendimiento de decodificacion segun la model card (t/s generacion / procesamiento):

| Tier de GPU | 8K contexto | 128K contexto | 256K contexto |
|---|---|---|---|
| 16 GB | 102,6 / 99,6 t/s | 62,8 t/s | 51,9 t/s |
| 12 GB | 48,3 / 58,4 t/s (6,24 GiB RAM) o 69,4 / 77,5 t/s (32 GB PC) | 33,4 t/s | 26,5 t/s |
| 8 GB | 28,1 / 30,1 t/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 13,78 GiB para la variante Q4 universal; 17,74 GiB para las variantes Q6. Con offload de expertos a CPU, la VRAM baja hasta caber en 8 GB, a costa de usar RAM del sistema.
- GPUs recomendadas: RTX 4090 o RTX 3090 (24 GB) para las variantes Q6 sin offload; RTX 4080/4070 Ti (16 GB) para Q6 con offload parcial o Q4 completo; RTX 3060 12 GB para Q4 con offload; RTX 3060 8 GB o similar para Q4 con offload agresivo.
- Cabe en GPU de consumo: si, en todas las gamas mencionadas mediante la pila `inkling-llama-hive` con cache MoE hibrida.
- Opciones de despliegue: `inkling-llama-hive` (fork de llama.cpp con soporte RWHT128, rotacion de activaciones en vivo, cache MoE y decodificacion especulativa DFlash2); llama.cpp estandar solo para el fichero no rotado LoopQ6K-Core.
- Latencia y throughput: ver tabla de benchmarks; el drafter DFlash2 anade aceleracion especulativa con `--spec-draft-n-ubatch 16` y `--spec-draft-n-max` entre 4 y 8 segun tier.
- RAM del sistema: 4,22 GiB en tier de 16 GB, 6,24 GiB en tier de 12 GB con 16 GB de RAM, y hasta 7,78 GiB en tier de 8 GB; en PCs de 32 GB o mas se recomienda dejar `LLAMA_MOE_HOST_CACHE_MIB` sin fijar para DMA completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Hive-GGUF (este) | 494 M | 256K | Apache 2.0 | GGUF | Cuantizacion comunitaria con RWHT128 y cache MoE |
| Inkling 2 Mini (base) | 494 M | no disponible | Apache 2.0 | safetensors BF16 | Checkpoint original de Thinking Machines Lab, 48,64 GiB |
| IQ4_NL (cuantizado de referencia) | 494 M | no disponible | Apache 2.0 | GGUF | 16,42 GiB, KL 0,01121, GSM-100 94/100 |
| All24-Q5K (cuantizado uniforme) | 494 M | no disponible | Apache 2.0 | GGUF | 17,84 GiB, KL 0,00465, top-1 79/80 |

No se dispone de informacion sobre modelos alternativos de otros desarrolladores con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros `*-RWHT128.gguf` requieren `inkling-llama-hive` con `INKLING_RWHT128_WEIGHTS=1`; cargarlos en llama.cpp sin modificar produce salida invalida.
- Solo el fichero `Inkling-2-Mini-LoopQ6K-DownQ51-Core.gguf` es drop-in en llama.cpp estandar; el resto depende de la pila propietaria.
- La cuantizacion es una obra comunitaria no afiliada ni respaldada por Thinking Machines Lab; la calidad final depende de la implementacion del fork.
- El rendimiento en GPUs de 8 y 12 GB depende criticamente de la configuracion de offload, tamano de batch y cache MoE; una mala configuracion puede agotar la VRAM o degradar la velocidad.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones multilingues en la informacion disponible.
- El modelo base tiene 494 millones de parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos de mayor escala, aunque el bucle de capas Core mitiga parcialmente esta limitacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion.
- El contexto de 256K verificado con needle-in-a-haystack no garantiza calidad uniforme en toda la ventana; el rendimiento decae a 26,5 t/s en el tier de 12 GB con 256K.
- En PCs con 16 GB de RAM es obligatorio fijar `LLAMA_MOE_HOST_CACHE_MIB` para no superar los 7,95 GiB de proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/godspede/Inkling-2-Mini-Hive-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del runtime `inkling-llama-hive`: https://github.com/godspede/inkling-llama-hive
- Sitio del autor de la cuantizacion: https://famelos.com
