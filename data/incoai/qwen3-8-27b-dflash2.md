# incoai/Qwen3.8-27B-DFlash2

## Resumen

DFlash 2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por Inco AI, diseñado especificamente para acelerar la inferencia de `Qwen/Qwen3.8-27B`. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificacion especulativa (SGLang o vLLM) y propone bloques de tokens que el modelo objetivo verifica. Con 1.924 millones de parametros y un peso en el repositorio de 3,8 GB, resulta muy ligero frente a los 27.000 millones del modelo objetivo que acelera.

La innovacion clave es su enfoque de *block diffusion*: predice un bloque completo de tokens en una sola pasada, manteniendo los mejores candidatos en cada posicion, y un selector ligero traza una ruta coherente a traves de ellos. Esta publicacion llega en un momento en que la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir la latencia en despliegues de LLM en produccion, y ofrece mejoras medibles tanto en longitud de aceptacion como en throughput respecto a MTP y a borradores comunitarios como DSpark.

Se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial, y cuenta con 251.033 descargas en Hugging Face, lo que sugiere una adopcion significativa por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion drafter con convoluciones dinamicas de dos taps y selector de ruta de candidatos |
| Parametros totales | 1.924.404.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

DFlash 2 es un modelo borrador de difusion por bloques. En lugar de generar tokens autoregresivamente uno a uno, predice un bloque completo de tokens en una unica pasada y conserva los principales candidatos en cada posicion, de modo que un selector ligero puede trazar una ruta coherente a traves de ellos. Para evitar que la calidad del borrador se degrade hacia el final del bloque, la columna vertebral incorpora convoluciones dinamicas de dos taps. La decodificacion es sin perdidas: la salida codiciosa coincide exactamente con la del modelo objetivo y el muestreo preserva su distribucion.

No se dispone de informacion publica en la model card sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset. El checkpoint es un ajuste fino de `Qwen/Qwen3.8-27B` como modelo base. Se recomienda usar un tamano de bloque de especulacion de 8 (7 tokens de borrador por paso de verificacion), parametro empleado como referencia en la evaluacion publicada.

## Capacidades

- Generacion de tokens borrador para el modelo objetivo Qwen3.8-27B en el marco de decodificacion especulativa.
- Prediccion paralela de bloques completos de tokens mediante difusion por bloques.
- Seleccion de caminos coherentes a traves de candidatos por posicion.
- Mantenimiento de la calidad del borrador a lo largo del bloque gracias a las convoluciones dinamicas de dos taps.
- Compatibilidad con servidores SGLang y vLLM a traves de sus configuraciones de especulacion (algoritmo DFLASH en SGLang).
- Decodificacion sin perdidas: reproduce la distribucion de muestreo del modelo objetivo.
- No realiza por si mismo generacion de texto, razonamiento, codigo, vision, tool calling ni funciones de agente: delega en el modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia de Qwen3.8-27B: instalar el borrador en SGLang con `--speculative-algorithm DFLASH` incrementa el throughput hasta 3,43x con concurrencia 1 respecto a la decodificacion autoregresiva. Es plenamente aplicable en entornos de atencion al usuario o generacion interactiva.
- Reduccion de costes en despliegues con concurrencia alta: incluso con 32 peticiones simultaneas, DFlash 2 mantiene entre 1,01x y 1,45x de mejora sobre autoregresivo, mientras que MTP y DSpark caen por debajo de 1x en varios benchmarks. Aplicable en infraestructuras con H200 que atienden cargas mixtas.
- Generacion de codigo en produccion: el modelo acelera especialmente tareas de codigo (HumanEval y MBPP muestran mejoras de 2,67x-3,29x a concurrencia 1). Puede integrarse en pipelines de completado de codigo o en asistentes IDE con Qwen3.8-27B como modelo principal.
- Razonamiento matematico interactivo: en GSM8K y MATH-500 se obtienen longitudes de aceptacion de 5,46 y 5,28 respectivamente, lo que se traduce en respuestas mas rapidas en tutores o copilotos matematicos con cadenas de razonamiento largas.
- Despliegue de agentes multi-turno: la decodificacion especulativa mantiene la salida intacta del modelo objetivo, de modo que los agentes basados en Qwen3.8-27B conservan tool calling y razonamiento, con menor latencia por turno.
- Evaluacion comparativa de timidamente decodificacion especulativa: es un componente de referencia para investigadores que benchmarkean estrategias de borrador sobre Qwen3.8-27B (MTP, DSpark y DFlash 2 tienen metricas publicas bajo la misma configuracion).
- Redaccion asistida y chat conversacional: MT-Bench con 4,10 de longitud de aceptacion y 2,67x con concurrencia 1 lo hacen adecuado para asistentes conversacionales con H200.

## Benchmarks y rendimiento

Longitud de aceptacion (media de tokens de completado dividida por pasos de verificacion; mayor es mejor):

| Tarea | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: |
| GSM8K | 5,02 | 4,36 | **5,46** |
| MATH-500 | 4,72 | 3,92 | **5,28** |
| HumanEval | 3,91 | 3,30 | **4,39** |
| MBPP | 3,99 | 3,51 | **4,79** |
| MT-Bench | 3,74 | 3,01 | **4,10** |

Throughput con concurrencia 1 (tokens de salida por segundo, y speedup frente a autoregresivo):

| Tarea | Autoregresivo | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 68,9 | 178,5 (2,59x) | 185,3 (2,69x) | **236,1 (3,43x)** |
| MATH-500 | 69,0 | 172,8 (2,51x) | 174,5 (2,53x) | **230,7 (3,34x)** |
| HumanEval | 69,0 | 151,9 (2,20x) | 159,9 (2,32x) | **214,6 (3,11x)** |
| MBPP | 69,0 | 153,1 (2,22x) | 163,3 (2,37x) | **226,9 (3,29x)** |
| MT-Bench | 68,9 | 134,9 (1,96x) | 137,6 (2,00x) | **184,0 (2,67x)** |

Throughput con concurrencia 8:

| Tarea | Autoregresivo | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 467,2 | 1.022,1 (2,19x) | 1.040,8 (2,23x) | **1.328,7 (2,84x)** |
| MATH-500 | 480,0 | 1.023,5 (2,13x) | 1.025,8 (2,14x) | **1.368,3 (2,85x)** |
| HumanEval | 483,4 | 934,2 (1,93x) | 956,5 (1,98x) | **1.291,5 (2,67x)** |
| MBPP | 478,0 | 938,1 (1,96x) | 974,1 (2,04x) | **1.328,0 (2,78x)** |
| MT-Bench | 480,5 | 835,2 (1,74x) | 802,3 (1,67x) | **1.090,2 (2,27x)** |

Throughput con concurrencia 32:

| Tarea | Autoregresivo | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 1.329,8 | 1.381,1 (1,04x) | 1.506,5 (1,13x) | **1.922,5 (1,45x)** |
| MATH-500 | 1.505,8 | 1.415,6 (0,94x) | 1.429,0 (0,95x) | **1.951,8 (1,30x)** |
| HumanEval | 1.546,5 | 1.296,8 (0,84x) | 1.330,1 (0,86x) | **1.799,0 (1,16x)** |
| MBPP | 1.507,7 | 1.314,9 (0,87x) | 1.361,3 (0,90x) | **1.886,8 (1,25x)** |
| MT-Bench | 1.507,4 | 1.159,7 (0,77x) | 1.115,5 (0,74x) | **1.525,3 (1,01x)** |

Condiciones de medida: SGLang sobre una NVIDIA H200, FlashAttention 3 para la atencion del objetivo y del borrador, tamano de bloque de especulacion 8 (7 tokens de borrador por paso de verificacion), parametros de muestreo recomendados por Qwen3.8 (temperatura 1,0, top-p 0,95, top-k 20), esfuerzo de razonamiento `xhigh` y maximo de 4096 tokens nuevos.

## Requisitos de hardware

- El checkpoint del borrador ocupa 3,8 GB en safetensors (1.924 millones de parametros en bf16 o equivalente). Requiere ademas el modelo objetivo Qwen3.8-27B, cuyo peso y VRAM depende del despliegue.
- GPU de referencia en la evaluacion publicada: una NVIDIA H200 con FlashAttention 3.
- No hay cifras publicadas de VRAM total para el modelo objetivo; con pesos completos en bf16 se estima por encima de 54 GB, por lo que no cabe en consumer GPU de forma holgada con precision original. Con cuantizacion (no documentada por el autor) podria reducirse, pero no se dispone de datos del modelo objetivo en esta ficha; tratelo como "no disponible" en lo que respecta a este borrador.
- Motores soportados: SGLang (version 1.0.1, `--speculative-algorithm DFLASH`, `--speculative-num-draft-tokens 8`) y vLLM (a partir de un commit concreto del PR 52816, `"method": "dflash"`, `num_speculative_tokens: 7`).
- No se documentan despliegues con llama.cpp, Ollama ni TGI en la model card; el campo `inference: false` de la metadata indica que el repositorio no se usa directamente con el pipeline de `transformers`, sino a traves del motor de servidor.
- Latencia y throughput estimados: segun los datos publicados (H200, SGLang, concurrencia 1), entre 184 y 236 tokens de salida por segundo segun la tarea, con speedups de 2,67x a 3,43x frente a autoregresivo. Con concurrencia 32, entre 1,5 y 1,9 mil tokens por segundo con speedups de 1,01x a 1,45x.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Longitud de aceptacion media (GSM8K) | Throughput C1 (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MTP integrado en Qwen3.8 | Borrador nativo del objetivo | No disponible | 5,02 | 178,5 tok/s (2,59x) | Apache 2.0 (heredada de Qwen3.8) | Integrado en el modelo objetivo |
| RadixArk/Qwen3.8-27B-DSpark | Borrador comunitario | No disponible | 4,36 | 185,3 tok/s (2,69x) | No disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | Borrador DFlash 2 | 1.924.404.480 | 5,46 | 236,1 tok/s (3,43x) | Apache 2.0 | Hugging Face (y espejo z-lab) |

Respecto a MTP integrado, DFlash 2 mejora en longitud de aceptacion en las cinco tareas evaluadas y en throughput en todas las concurrencias consideradas. Frente a DSpark, las ventajas son mayores en HumanEval y MBPP. Con concurrencia 32, DFlash 2 es el unico de los tres que supera al autoregresivo en las cinco tareas; MTP y DSpark caen por debajo de 1x en varias de ellas.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador dentro de un servidor con soporte para decodificacion especulativa DFlash (SGLang o vLLM con el commit indicado). No debe intentarse usarlo como generador de texto directo.
- Depende estrictamente del modelo objetivo `Qwen/Qwen3.8-27B`: la calidad de la aceptacion y la validez de la decodificacion sin perdidas presuponen el uso exacto de ese objetivo.
- Requiere infraestructura de servidor avanzada: la model card recomienda SGLang 1.0.1 o una build de vLLM concreta (PR 52816), lo que puede implicar versiones fijadas de dependencias en produccion.
- Las mejoras de rendimiento publicadas son menores con concurrencia alta; con 32 peticiones simultaneas el speedup en MT-Bench es de 1,01x, practicamente neutro, y en otros casos de la evaluacion (MTP, DSpark) se observa regresion frente a autoregresivo.
- No se publican datos sobre idiomas soportados, sesgos, tasas de alucinacion ni longitud de contexto del borrador. Dado que la decodificacion es sin perdidas, las caracteristicas semanticas coinciden con las del modelo objetivo, pero cualquier limitacion cualitativa de Qwen3.8-27B se hereda.
- No se proporciona informacion sobre cuantizaciones oficiales del borrador ni sobre despliegues en llama.cpp, Ollama o TGI.
- La licencia es Apache 2.0, por lo que no hay restriccion comercial conocida en el borrador; no obstante, verifique la licencia del modelo objetivo Qwen3.8-27B junto con este.
- Los datos de evaluacion se han medido en una unica plataforma (H200 con SGLang y FlashAttention 3). El rendimiento en GPUs consumer o en otros motores no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Espejo del checkpoint: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- GitHub de DFlash: https://github.com/z-lab/dflash
- Borrador DSpark de comparacion: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Paper original DFlash (ICML 2026): Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding" (referencia bibliografica en la model card, sin URL directa disponible)
