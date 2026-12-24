# IntrinsicBitsResearch/QuantFirefly

## Resumen

QuantFirefly (流萤) es una familia de cuatro checkpoints cuantizados con EXL3 y publicados por IntrinsicBitsResearch (IBR) sobre modelos base de la serie Qwen3: Qwen3-Next-80B-A3B (Instruct y Thinking) y Qwen3.5-122B-A10B. Todos son modelos de mezcla de expertos (MoE) de tipo transformer, con 80B y 122B parametros totales y unos 3B y 10B parametros activos respectivamente segun la nomenclatura A3B/A10B del modelo base.

El problema que resuelve es de despliegue: en una capa de 80B un token activa 10 de 512 expertos enrutados, y almacenar el conjunto completo de 48 capas en bfloat16 exige 154,62 GB. QuantFirefly codifica las proyecciones gate, up y down de cada experto con codigos trellis EXL3, de modo que todos los expertos enrutados permanecen en una sola GPU: Q80 baja a 19,71 GB y Q80T a 20,51 GB (ratios de compresion de 6,35x a 7,85x). Es relevante porque permite ejecutar modelos MoE de decenas de miles de millones de parametros en una RTX 4090 de 48 GB, con ventanas de contexto extensas mediante escalado YaRN y cache KV cuantizada.

Los cuatro checkpoints son Q80 y Q122 (orientados a contexto largo, con cache KV de 2 y 3 bits) y Q80T y Q122T (variantes con modo de razonamiento, "T" de Thinking, con cache KV de 4 bits y contexto de 262.144 tokens). La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con codificacion EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) cuantizado en EXL3 (trellis), segun los modelos base Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B |
| Parametros totales | 80B (Q80, Q80T) y 122B (Q122, Q122T) |
| Parametros activos | No disponible (los modelos base se etiquetan A3B y A10B) |
| Longitud de contexto | 262.144 tokens base; Q80 con YaRN 3,25x y Q122 con YaRN 6x; Q80T y Q122T con ventana de 262.144 tokens |
| Tipos de cuantizacion | EXL3 a 2,0, 2,5, 3,0 y 4,0 bits por peso enrutado segun capa y checkpoint; cache KV de 2, 3 o 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), tag exl3 / exllamav3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-Next-80B-A3B (Instruct y Thinking) y Qwen3.5-122B-A10B, modelos de mezcla de expertos con 512 expertos enrutados por capa y 48 capas en el caso de 80B, donde cada token activa 10 expertos. El trabajo de IBR no es un entrenamiento desde cero, sino una cuantizacion y adaptacion de inferencia: cada proyeccion gate, up y down de los expertos se codifica con codigos trellis EXL3 antes de la inferencia, de modo que la GPU lee los expertos seleccionados desde su propia memoria cada vez que cambia la ruta.

El reparto de bits varia por checkpoint. Q80 usa 2 bits por peso enrutado en todas las capas. Q122 usa 4 bits en la primera capa, 3 en las tres siguientes y 2 en el resto. Q80T usa 2,5 bits en las primeras y ultimas cuatro capas y 2 bits en las 40 centrales, mientras que Q122T emplea 2,5 bits en todas las capas. Los checkpoints de contexto largo combinan la cuantizacion de expertos con cache KV de 2 o 3 bits y escalados YaRN de 3,25x (Q80) y 6x (Q122). Las variantes T incorporan cache KV de 4 bits y, en el caso de Q80T, un adaptador de salida rank-16 en `head/`; Q122T lleva el adaptador ya fusionado en sus seis shards. No se informa del proceso de entrenamiento original ni de datos como numero de tokens o composicion del dataset, que corresponderian al modelo base y no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto con modo de razonamiento en las variantes Q80T y Q122T (etiquetas think).
- Recuperacion y razonamiento sobre entradas extremadamente largas: Q80 recupero un objetivo a 851.944 tokens de entrada en una RTX 4090 y Q122 hasta 1.572.352 tokens en una L40S.
- Resolucion de cuestiones de razonamiento y programacion con modo de pensamiento: hasta 1.094/1.441 y 1.212/1.441 preguntas resueltas en Q80T y Q122T a 32.768 tokens de salida.
- Evaluacion de tareas de contexto largo tipo RULER (13 tareas) con precision cercana a BF16 en 512K.
- Decodificacion de atencion y cache KV cuantizada integrada en el runtime ExLlamaV3.
- Capacidades de vision, audio o tool calling: no disponible en la informacion.

## Casos de uso

- Atencion al cliente con historial extenso: el modelo puede procesar conversaciones con ventanas de hasta cientos de miles de tokens, de modo que recupere detalles de interacciones antiguas sin truncar el historial.
- Analisis de repositorios de codigo de gran tamano: Q122T, con 1.572.352 tokens de recuperacion demostrada y capacidad de resolver problemas de programacion, sirve para resumir o razonar sobre codigos base completos en un solo contexto.
- Pipeline de revision de documentos legales o tecnicos largos: con cache KV de 2 o 3 bits y YaRN de 3,25x o 6x, un solo modelo puede revisar contratos o informes de centenares de miles de tokens en una unica pasada.
- Agente de busqueda y agregacion sobre corpus masivos: las pruebas RULER muestran mejoras en multi-key retrieval y mantenimiento de 9 de 13 tareas al nivel de BF16 a 512K.
- Servicio de inferencia de alto rendimiento en una sola GPU: Q80 ejecuta 588,75 tok/s end-to-end con 24 peticiones concurrentes en una RTX 4090 de 48 GB, y Q122 alcanza 604,52 tok/s end-to-end con 64 peticiones, adecuado para cargas de produccion con presupuesto de memoria ajustado.
- Despliegue edge o en estaciones de trabajo: el peso cuantizado de Q80 (19,71 GB) cabe en GPUs de consumo de 24 GB o superiores con contexto reducido, permitiendo uso local sin infraestructura de datacenter.
- Generacion de codigo asistida con modo de razonamiento: Q122T resuelve dos problemas de programacion adicionales frente a su modelo BF16 a 64K de salida, util como asistente de codigo en entornos con contexto amplio.

## Benchmarks y rendimiento

Recuperacion en contexto largo (probes de un unico objetivo):

| Modelo | GPU | Longitud de entrada | Resultado |
|---|---|---|---|
| Q80 | RTX 4090 (memoria limitada) | 851.944 tokens | Objetivo recuperado |
| Q122 | L40S | 1.572.352 tokens | Objetivo recuperado |

RULER (13 tareas, 512K):

| Modelo | Precisión |
|---|---|
| Q122 (cuantizado) | 79,74% |
| BF16 (H100 sharded) | 81,15% |

Razonamiento (limite de salida 32.768 tokens, 1.441 preguntas):

| Modelo | Resueltas | BF16 base | Diferencia |
|---|---|---|---|
| Q80T | 1.094 | 1.133 | -2,71 pp |
| Q122T | 1.212 | 1.220 | -0,56 pp |

A 48K, cada preview resuelve 10 preguntas mas; a 64K, Q122T resuelve 2 problemas de programacion adicionales y Q80T mantiene su total.

Rendimiento (1.024 tokens de entrada / 256 de salida, ExLlamaV3 1.7.0, 2026-12-19):

| Modelo | GPU | KV · C · rq | Wall (tok/s) | Decode (tok/s) |
|---|---|---|---|---|
| Q80 | RTX 4090 48 GB | Q2 · 24 · — | 588,75 | — |
| Q80T | RTX 4090 48 GB | Q2 · 24 · — | 573,19 | — |
| Q122 | RTX 4090 48 GB | Q2 · 64 · 2048 | 407,41 | 487,58 |
| Q122 | RTX 4090 48 GB | Q2 · 64 · 4096 | 407,53 | 484,43 |
| Q122T | RTX 4090 48 GB | Q2 · 48 · 2048 | 365,90 | 433,07 |
| Q122 | L40S 45 GB | Q2 · 48 · 4096 | 365,50 | 428,00 |
| Q122T | L40S 45 GB | Q3 · 32 · 4096 | 321,15 | 371,58 |

## Requisitos de hardware

- VRAM para expertos enrutados: 19,71 GB en Q80 y 20,51 GB en Q80T, frente a 154,62 GB en BF16; el total con tensores auxiliares y cache KV debe anadirse encima.
- La cache KV cuantizada de 2 bits con Q80 usa 24,94 GiB a ventana completa si se usaran codigos de 2,5 bits; con 2 bits los expertos ahorran 4,50 GiB a esa longitud.
- GPU validadas en la documentacion: RTX 4090 de 48 GB, L40S de 45 GB y H100 en configuracion sharded para la referencia BF16.
- Encaje en GPU de consumo: si, el peso cuantizado de Q80 cabe en una RTX 4090 de 48 GB; en GPUs de 24 GB el margen para cache KV y tensores auxiliares no esta documentado.
- Despliegue: ExLlamaV3 (version 1.7.0 probada), con configuracion de runtime especifica en `long-context/README.md`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 588,75 tok/s end-to-end en Q80 y 604,52 tok/s end-to-end en Q122 a 64 peticiones concurrentes en una RTX 4090 de 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q80/Q80T | 80B / no disponible | 262.144 (YaRN 3,25x) | 588,75 tok/s wall en 4090 48 GB | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| QuantFirefly Q122/Q122T | 122B / no disponible | 262.144 (YaRN 6x) | 79,74% en RULER 512K; 604,52 tok/s end-to-end | Apache 2.0 | Hugging Face |
| Qwen3-Next-80B-A3B (BF16 base) | 80B / A3B | 262.144 | Base de Q80/Q80T; -2,71 pp sobre Q80T | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-122B-A10B (BF16 base) | 122B / A10B | no disponible | Base de Q122/Q122T; -0,56 pp sobre Q122T | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Los pesos requieren el runtime ExLlamaV3 con soporte EXL3; no son compatibles directamente con motores estandar como vLLM o llama.cpp.
- Q80T necesita el adaptador de salida rank-16 en `head/`; omitirlo invalida los resultados publicados.
- El ratio de compresion de 6,35x a 7,85x implica perdida de precision: -2,71 pp en Q80T y -0,56 pp en Q122T frente a BF16 en razonamiento, y -1,41 pp en RULER 512K para Q122.
- Las pruebas de recuperacion a 851.944 y 1.572.352 tokens son probes de un unico objetivo y no garantizan rendimiento general a esas longitudes.
- En RULER hay degradacion en word aggregation y variable tracking parcialmente compensada por ganancias en multi-key retrieval.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser modelos base de Qwen, aplican los caveats habituales de sus model cards.
- Idiomas soportados: no disponible; la model card esta en ingles y chino.
- El repositorio tiene 121,3 GB y 0 descargas; la validacion por terceros es inexistente, por lo que el soporte en produccion depende del propio autor.
- No se especifican requisitos minimos de VRAM para GPUs de 24 GB ni configuraciones de paralelismo tensor.

## Enlaces

- Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Configuracion de contexto largo (ingles): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- Configuracion de contexto largo (chino): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
- Documentacion EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Demo de liberacion: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/release/demo.py
- Graficas interactivas: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/?lang=en#bench
- Informe tecnico bilingue: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
