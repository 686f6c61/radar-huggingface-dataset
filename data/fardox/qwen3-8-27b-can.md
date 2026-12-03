# FardoX/Qwen3.8-27B-CAN

## Resumen

Qwen3.8-27B-CAN es una cuantizacion extrema de tipo GGUF derivada del modelo base Qwen/Qwen3.8-27B (Apache-2.0), publicada por el usuario FardoX. El problema que resuelve es concreto: comprimir un modelo de 27.320.697.856 parametros desde los aproximadamente 55 GB en bf16 hasta ficheros de entre 6,8 y 7,1 GB, manteniendo una calidad util para inferencia real en CPU. Emplea un esquema propietario de cuantizacion aditiva llamado CAN (additive nibble code), con codigos de 4 bits resueltos mediante cuatro codebooks de 16 entradas y una rotacion Hadamard por bloques de 512 columnas.

La relevancia de esta ficha esta en el enfoque: no se trata de una cuantizacion estandar (Q4_K_M, IQ2, etc.) sino de un codec aditivo con kernel propio que requiere aplicar un parche a llama.cpp. El autor publica varias variantes (PTQ puro, PTQ mas destilacion de conocimiento, y una variante A6 que baja de 2 bits por peso contando la cabecera completa), junto con resultados de GSM8K, MATH-500 y mediciones de velocidad en CPU. La variante `-kd` alcanza 0,876 en GSM8K (98,6 % del bf16 original) con 2,05 bits por peso.

Es un artefacto de investigacion reproducible, con pre-registros de los criterios de aceptacion y logs publicos, orientado a desarrolladores que necesitan ejecutar un modelo de 27B en hardware sin GPU o con GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.8-27B (no se detalla en la informacion disponible); incluye capa MTP (multi-token prediction) y parametros `ssm_alpha`/`ssm_beta`, lo que sugiere componentes de estado recurrente |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CAN-128 (2,05 bits/peso), CAN-96 (1,9965 bits/peso en variante A6), CAN-96 para embedding y MTP, Q8_0 para `ssm_alpha`/`ssm_beta`, Q4_K para la capa MTP en la variante rapida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere parche `can3.patch` o `can4.patch` sobre llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, del que no se detalla la arquitectura interna en la informacion proporcionada; la presencia de parametros `ssm_alpha` y `ssm_beta` y de una capa MTP indica que el modelo original incorpora componentes de estado selectivo y prediccion multi-token, ademas de atencion convencional. La contribucion del autor es el codec CAN: cada grupo de 8 pesos se representa como la suma de 4 palabras de codigo, una de cada uno de 4 codebooks de 16 entradas, tras aplicar una transformada de Hadamard por bloques de 512 columnas con una escala fp16 por fila y bloque. La decodificacion se resuelve con lookups de tabla (`pshufb`), lo que explica el rendimiento del kernel en CPU.

El proceso de construccion tiene tres etapas documentadas. Primero, cuantizacion post-entrenamiento (PTQ) directa desde el modelo bf16. Segundo, una destilacion de conocimiento corta contra el bf16 que solo ajusta escalas y normas, sin tocar codigos ni codebooks ni el tamano del fichero (variante `-kd`). Tercero, la variante A6, que parte de `-kd` y modifica unicamente el almacenamiento: escalas de 8 bits como indice a una paleta de 256 valores fp16 por tensor (tipos `CAN128D8` y `CAN96D8`), embedding re-cuantizado a CAN-96 desde bf16 sin Hessiano ni KD, capa MTP re-cuantizada a CAN-96 desde el CAN-128 decodificado (doble cuantizacion) y `ssm_alpha`/`ssm_beta` en Q8_0. El autor declara que A6 se pre-registro con puertas de tamano, kernel, paridad de perplejidad y GSM8K antes de medir, y que se desvio del plan (6 bits de escala) a 8 bits porque 6 bits daba un tamano de fila no entero en ggml.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico: GSM8K 0,876 y MATH-500 395/500 en la variante `-kd`, con caida notable respecto a bf16 en MATH-500 (91,4 % del original).
- Decodificacion especulativa mediante la capa MTP, con la variante `-kd-mtpQ4_K.gguf` y el flag `--spec-type draft-mtp`.
- Ejecucion en CPU sin GPU: kernels propios con `pshufb` integrados en llama.cpp mediante parche.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 27B en servidores sin GPU: con 7 GB de fichero y unos 5,75 t/s de generacion en CPU, es viable para asistentes internos de baja concurrencia donde no hay acelerador disponible.
- Despliegue en portatiles y mini-PC: el fichero de 6,8 GB cabe en equipos con 16 GB de RAM y permite ejecutar un modelo de clase 27B en local, algo inviable con cuantizaciones de 4 bits (unos 15-16 GB).
- Investigacion sobre cuantizacion extrema: los ficheros `ptq/`, `ptq_mtp/`, `kd/delta.npz` y los pre-registros en `resultados/` permiten reproducir y auditar el pipeline PTQ + KD, util para grupos que estudien codecs aditivos.
- Evaluacion comparativa de kernels: el parche `can3.patch` frente a `can4.patch` (misma salida bit a bit, distinto rendimiento segun numero de hilos) sirve como banco de pruebas de optimizacion SIMD en llama.cpp.
- Generacion de codigo y matematicas en entornos aislados: la retencion del 98,6 % en GSM8K respecto a bf16 permite tareas de razonamiento aritmetico en despliegues con restricciones severas de memoria.
- Prototipado de decodificacion especulativa: la variante con MTP en Q4_K esta pensada explicitamente para `--spec-type draft-mtp`, util para medir aceleraciones en pipelines de llama.cpp antes de invertir en hardware.
- Educacion y demostraciones: permite mostrar el comportamiento de un modelo de 27B en un portatil de 4 nucleos, con cifras de rendimiento publicadas y reproducibles.

## Benchmarks y rendimiento

| Modelo | bits/peso (fichero completo) | GSM8K (N=1319) | Porcentaje del bf16 | CPU tg128 (t/s) | CPU pp512 (t/s) |
|---|---|---|---|---|---|
| bf16 original | 16 | 0,889 | 100 % | — | — |
| CAN + KD (`-kd`) | 2,05 | 0,876 | 98,6 % | 5,75 | 9,84 |
| CAN + KD, variante A6 | 1,9965 | 0,873 | 98,1 % | no disponible | no disponible |
| CAN, solo PTQ | 2,05 | 0,825 | 92,8 % | 5,75 | 9,84 |
| ECTV/IQ2 con KD (repo GPU del mismo autor) | 1,99 | 0,870 | 97,9 % | 2,57 | 8,28 |
| Q4_0 (`--pure`) | 4,51 | — | — | 3,25 | 5,87 |

Datos adicionales declarados por el autor: en la verificacion sobre el kernel de CPU real con las primeras 200 preguntas de GSM8K, `-kd` obtiene 167/200 frente a 168/200 en emulacion GPU (coincidencia del 98,5 %, McNemar p = 1,0), y A6 obtiene 170/200 frente a 167/200 (coincidencia del 97,5 %, p = 0,375). Frente a una re-ejecucion en bf16 sobre la misma clase de GPU, ambos ficheros quedan por debajo de forma detectable: `-kd` al 98,38 % (p = 0,020) y A6 al 97,96 % (p = 0,0079). En MATH-500, solo para `-kd` y con tope de 4096 tokens, se obtienen 395/500 frente a 432/500 en bf16 (91,4 %); subir el tope de 1536 a 4096 no cambio la diferencia.

## Requisitos de hardware

- VRAM: no aplica para los ficheros de este repositorio, que son de CPU. El fichero `-kd` ocupa 6.999.474.688 bytes y A6 6.818.272.640 bytes; se necesita RAM suficiente para el fichero mas el estado de inferencia (orientativo: 8-10 GB de RAM).
- GPU recomendadas: ninguna para estos ficheros; el autor remite explicitamente a su repositorio GPU (`FardoX/Qwen3.8-27B-Sasori-2bit-GPU-GGUF`) para equipos con acelerador.
- GPU de consumo: no aplicable a esta variante; el kernel publicado es CPU-only.
- Despliegue: llama.cpp compilado con `can3.patch` (actualizado para A6) o `can4.patch` (kernel por defecto, misma salida bit a bit, mas rapido en algunos recuentos de hilos). No se mencionan vLLM, TGI ni Ollama.
- Rendimiento medido en CPU: 5,75 t/s de generacion (tg128) y 9,84 t/s de prefill (pp512) para `-kd` y PTQ; la variante A6 no publica cifras en la informacion disponible. Como referencia, Q4_0 rinde 3,25 t/s y 5,87 t/s, y el fichero GPU del mismo autor 2,57 t/s y 8,28 t/s.
- Advertencia de compatibilidad: el fichero A6 no carga con la version antigua de `can3.patch`; es necesario reconstruir llama.cpp con el parche actualizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | bits/peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-CAN `-kd` | 27,32 B | no disponible | 0,876 | 2,05 | Apache-2.0 | GGUF + parche llama.cpp |
| Qwen3.8-27B-CAN A6 | 27,32 B | no disponible | 0,873 | 1,9965 | Apache-2.0 | GGUF + parche llama.cpp actualizado |
| Qwen3.8-27B-Sasori-2bit-GPU-GGUF (mismo autor) | 27,32 B | no disponible | 0,870 | 1,99 | Apache-2.0 | GGUF orientado a GPU |
| Qwen3.8-27B bf16 (original) | 27,32 B | no disponible | 0,889 | 16 | Apache-2.0 | safetensors |
| Q4_0 del mismo modelo | 27,32 B | no disponible | no disponible | 4,51 | Apache-2.0 | GGUF estandar |

La comparacion con cuantizaciones estandar de la comunidad (Q4_K_M, IQ2_XXS de otros autores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un parche no estandar de llama.cpp (`can3.patch` o `can4.patch`); no funciona con builds oficiales ni con otras herramientas (vLLM, Ollama, TGI) sin desarrollo adicional.
- La variante A6 exige el parche actualizado; con el parche antiguo el fichero no carga. El fichero PTQ no fue probado con el parche actualizado segun la model card.
- Perdida de calidad medible frente a bf16: en GSM8K la diferencia es pequena pero estadisticamente significativa (p = 0,020 para `-kd`, p = 0,0079 para A6), y en MATH-500 la retencion cae al 91,4 %.
- El PTQ sin destilacion baja a 0,825 en GSM8K (92,8 % del bf16), por lo que no es recomendable para tareas de razonamiento sin la variante `-kd`.
- El modelo es un derivado no oficial: no esta afiliado ni respaldado por Qwen ni por Alibaba.
- Idiomas soportados no declarados; no se puede garantizar comportamiento multilingue.
- No hay informacion sobre sesgos, alucinacion, tool calling ni seguridad en la model card.
- La licencia Apache-2.0 del derivado permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la estabilidad del kernel.
- El autor advierte que los numeros de GSM8K principales provienen de emulacion en GPU, con verificacion parcial (200 preguntas) sobre CPU real; la variante A6 no tiene cifras de velocidad publicadas en la informacion disponible.
- El repositorio tiene 0 likes y 6476 descargas, con actualizacion reciente (2026-12-01); la madurez del ecosistema alrededor del codec CAN es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/Qwen3.8-27B-CAN
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GPU del mismo autor: https://huggingface.co/FardoX/Qwen3.8-27B-Sasori-2bit-GPU-GGUF
- Parche y artefactos: `can3.patch`, `can4.patch`, `ptq/`, `ptq_mtp/`, `kd/delta.npz` y `resultados/` dentro del repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
