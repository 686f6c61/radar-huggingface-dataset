# minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter

## Resumen

2DSD DFlash drafter es un modelo borrador (drafter) de decodificacion especulativa disenado especificamente para acelerar la inferencia de Nanbeige4.2-3B, un modelo de lenguaje con arquitectura de bucles (looped language model). Lo desarrolla Minseo Kim y colaboradores del SqueezeAILab (UC Berkeley), y se publica bajo licencia Apache 2.0. No es un modelo de proposito general: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, reduciendo el coste por token generado.

La innovacion principal es que el drafter es "depth-conditioned": un unico borrador sirve para todas las profundidades de bucle del modelo objetivo (r = 1, ..., R, con R = 2), combinando caracteristicas del ultimo bucle de los tokens ya confirmados con las del bucle en curso de los tokens en vuelo. Esto evita entrenar un borrador distinto por cada iteracion del bucle, algo que en modelos con decodificacion iterativa seria prohibitivo.

El modelo tiene 1.273.271.552 parametros (aproximadamente 1,3 mil millones) y 5 capas Transformer con ancho oculto de 3072, igual que el objetivo. Su relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para reducir latencia en produccion, y este trabajo extiende la tecnica a la familia de modelos con bucles, un patron arquitectonico en auge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, drafter de decodificacion especulativa con acondicionamiento por profundidad (DFlash) |
| Parametros totales | 1.273.271.552 (aproximadamente 1,27 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del objetivo Nanbeige4.2-3B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter consta de 5 capas Transformer con ancho oculto de 3072, coincidente con el del modelo objetivo. El tamano de bloque especulativo es k = 16. En lugar de recibir solo la representacion final del objetivo, consume entradas de contexto de bucle procedentes de cinco capas del objetivo por cada bucle (indices de capa 1, 6, 10, 14 y 19 de un total de 22). Al redactar en el bucle r, el contexto combina caracteristicas del bucle R (el ultimo) de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. El modelo reutiliza los embeddings y la cabeza LM congelados del objetivo; solo el embedding de mascara se aprende.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas, con tamano de bloque 16 y profundidades de entrenamiento r en {1, 2} muestreadas uniformemente. El objetivo asociado es Nanbeige4.2-3B con comparticion de KV del ultimo bucle (W = 64), publicado como `minseo25/2dsd-nanbeige4.2-3b-shared-kv`. La verificacion se hace con el ultimo bucle, de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo objetivo Nanbeige4.2-3B; no es un modelo autonomo de generacion.
- Acondicionamiento por profundidad: un unico drafter cubre todas las profundidades de bucle r = 1, ..., R (R = 2 en la configuracion publicada).
- Integracion con decodificacion greedy y con muestreo (temperatura 0.6, top-p 0.95) conservando la distribucion del objetivo.
- Reutilizacion de embeddings y cabeza LM del objetivo, lo que reduce el coste de almacenamiento y mantiene coherencia de vocabulario.
- Soporte de tool calling, agentes, vision o audio: no disponible (depende del modelo objetivo, no del drafter).
- Capacidades multilingues: no disponibles de forma explicita; heredadas del objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion para Nanbeige4.2-3B: desplegar el drafter junto al objetivo en un servidor de inferencia para reducir la latencia por token generado, aprovechando los speedups medidos de hasta 2,64x en tareas de matematicas.
- Servicio de razonamiento matematico de bajo coste: en cargas con GSM8K, MATH-500, AIME o OlympiadBench, el drafter eleva el throughput de 145-158 tok/s a 350-412 tok/s, lo que permite atender mas peticiones por GPU.
- Generacion de codigo en pipelines de CI/CD: con HumanEval+ y MBPP+ mostrando speedups de 2,61x y 2,22x respectivamente, resulta adecuado para tareas de autocompletado y generacion de tests donde la latencia importa.
- Evaluacion de modelos con bucles en investigacion: permite medir el impacto de la decodificacion especulativa depth-conditioned sobre modelos looped sin reentrenar el objetivo.
- Reduccion de coste en despliegues con GPU H100 NVL: al multiplicar el throughput por 2,36x de media, se reduce el numero de GPU-hora necesarias para una misma carga de trabajo.
- Prototipado de tecnicas de decodificacion especulativa: sirve como referencia reproducible para implementar drafters con comparticion de KV y contexto multi-capa en otros modelos looped.

## Benchmarks y rendimiento

Rendimiento de decodificacion en tokens de salida por segundo (speedup frente a autorregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 2, en H100 NVL.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 157,8 | 368,1 | 2,33x |
| MATH-500 | 156,0 | 412,0 | 2,64x |
| HumanEval+ | 159,1 | 415,1 | 2,61x |
| MBPP+ | 159,3 | 353,7 | 2,22x |
| AIME24/25 | 146,8 | 362,1 | 2,47x |
| GPQA-Diamond | 148,6 | 283,9 | 1,91x |
| OlympiadBench | 145,5 | 350,6 | 2,41x |
| Media | 153,3 | 363,6 | 2,36x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en porcentaje de acierto) en la informacion disponible; el modelo es un drafter y su calidad se mide por la tasa de aceptacion, no reportada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,5 GB en safetensors; en precision completa (fp16/bf16) se estiman unos 2,5-2,6 GB solo para los pesos del drafter, a los que se suma el objetivo Nanbeige4.2-3B (aproximadamente 6-7 GB en bf16).
- GPU recomendadas: H100 NVL es la plataforma de referencia de los benchmarks. Para el conjunto drafter + objetivo en bf16, una A100 de 40 GB o una H100 de 80 GB ofrecen margen holgado.
- Cabe en GPU de consumo: si, el drafter por si solo cabe en RTX 4090 (24 GB) e incluso en GPUs de 8-12 GB; el conjunto con el objetivo de 3B en bf16 requiere al menos 12-16 GB, por lo que una RTX 4090 o RTX 4080 es suficiente.
- Opciones de despliegue: el repositorio 2DSD (SqueezeAILab) mediante `scripts/generate.py`; el benchmark autorregresivo de referencia usa vLLM. No se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: 363,6 tok/s de media en H100 NVL con concurrencia 1 y greedy, frente a 153,3 tok/s del objetivo autorregresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash drafter (este) | 1,27 B | no disponible | Drafter especulativo para Nanbeige4.2-3B looped | Apache 2.0 | Hugging Face |
| EAGLE-3 drafter | no disponible | no disponible | Drafter especulativo para LLMs estandar | no disponible | Repositorios de investigacion |
| Medusa heads | no disponible | no disponible | Cabezas especulativas sobre modelo base | no disponible | Repositorios de investigacion |
| Lookahead decoding | no disponible | no disponible | Decodificacion especulativa sin drafter | no disponible | Implementaciones abiertas |

La comparacion directa es limitada: los drafters especulativos se evaluan por speedup y tasa de aceptacion sobre un objetivo concreto, y este esta disenado exclusivamente para Nanbeige4.2-3B con comparticion de KV, por lo que no es intercambiable con drafters de modelos densos estandar.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo funciona acoplado a Nanbeige4.2-3B con comparticion de KV del ultimo bucle (W = 64); no puede usarse de forma autonoma.
- La profundidad de bucle esta limitada a R = 2 en la configuracion publicada; otros valores de R requeririan reentrenamiento o no estan validados.
- Los speedups reportados corresponden a H100 NVL, concurrencia 1 y decodificacion greedy; el rendimiento en otras GPU, con batching o con muestreo puede diferir.
- GPQA-Diamond muestra el speedup mas bajo (1,91x), lo que sugiere menor tasa de aceptacion en tareas de razonamiento cientifico de alta entropia.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica propios; estos dependen del modelo objetivo y de su model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo incorpora una copia de la cabeza LM del objetivo y se entrena sobre sus salidas; conviene revisar los terminos del objetivo Nanbeige4.2-3B.
- No se especifican requisitos de version de transformers, dependencias ni pasos de cuantizacion para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter
- Modelo base (objetivo con comparticion KV): https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv
- Modelo objetivo original: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD
