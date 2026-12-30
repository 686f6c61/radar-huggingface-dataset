# flintglass/PrismAsync-9B

## Resumen

PrismAsync-9B (Wave 62) es un adaptador LoRA PEFT publicado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en generacion de codigo Python para concurrencia con `asyncio`. Lo desarrolla el usuario flintglass y entrena exclusivamente sobre el corpus sintetico propio flintglass/PrismAsync-Hard-Corpus, con verificacion ejecutiva en vivo de cada implementacion contra harnesses de Python 3.10.

El problema que aborda es especifico: la correccion de codigo asincrono bajo limites de concurrencia, propagacion de cancelaciones, timeouts, backpressure y ausencia de tareas en segundo plano huérfanas. En la evaluacion declarada sobre 500 tareas `hard_test`, el adaptador eleva el Pass@1 en suites visibles y ocultas del 8,40 % (modelo base) al 43,80 %, y reduce los tokens de salida medios de 1371,6 a 922,0.

Su relevancia editorial es limitada pero clara: es un adaptador pequeno (repo de 0,2 GB), con licencia Apache-2.0, orientado a un nicho tecnico verificable, y con una comparativa publicada frente a modelos mucho mayores. El modelo base Qwen/Qwen3.5-9B tiene 9B parametros en arquitectura densa; la longitud de contexto y los idiomas del modelo no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M publicado en flintglass/PrismAsync-9B-GGUF (5,29 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) para PEFT; GGUF en el repo hermano |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA PEFT que se monta sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parametros. No hay modificaciones arquitectonicas propias del adaptador: se aplica la tecnica estandar de LoRA con libreria `peft`, y requiere cargar primero el modelo base y despues el adaptador mediante `PeftModel.from_pretrained`.

El entrenamiento se realizo unicamente sobre flintglass/PrismAsync-Hard-Corpus, un corpus sintetico generado con el modelo Apache-2.0 google/gemma-4-26b-a4b-it y verificado doblemente mediante ejecucion en vivo sobre Python 3.10 con `asyncio`. El autor declara seleccion estricta de checkpoint usando solo el conjunto de validacion (`best_epoch=2`). No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni del uso de RLHF o DPO. Las evaluaciones se realizaron con harnesses en memoria, sin sockets externos, I/O a disco ni hilos del sistema operativo.

## Capacidades

- Generacion de codigo Python con `asyncio`, centrada en concurrencia, cancelacion, timeouts y backpressure.
- Razonamiento sobre problemas de sistemas y ejecucion concurrente verificable.
- Generacion de implementaciones autocontenidas en memoria, sin dependencias de red ni I/O externo.
- Reduccion de verbosidad: los tokens de salida medios bajan un 32,8 % frente al modelo base en la评测 publicada.
- Capacidades generales heredadas del modelo base Qwen/Qwen3.5-9B (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Revision de codigo asincrono en CI: el modelo puede generar y contrastar implementaciones de `asyncio` frente a harnesses en memoria, lo que encaja con su entrenamiento verificado por ejecucion; util para gatear pull requests que tocan primitivas de concurrencia.
- Generacion de utilidades de concurrencia acotada: tareas como un semaforo con timeout, un `gather` con cancelacion propagada o un productor-consumidor con cola limitada, donde el modo de fallo tipico es dejar tareas huérfanas.
- Creacion de tests de estres sinteticos: el adaptador produce harnesses de concurrencia en memoria sin sockets ni disco, adecuados para pruebas reproducibles en entornos aislados.
- Migracion de callbacks a `asyncio`: reescritura de codigo basado en hilos o callbacks hacia patrones `async/await` con cancelacion correcta.
- Formacion interna de equipos: ejemplos didacticos de backpressure y timeouts generados y validados automaticamente, con la ventaja de que cada salida puede ejecutarse contra el harness.
- Despliegue local en portatil o estacion de trabajo: gracias al GGUF Q4_K_M de 5,29 GB, puede usarse con `llama.cpp` u Ollama para prototipado offline sin GPU de datacenter.

## Benchmarks y rendimiento

Evaluacion `hard_test` del autor (`n=500`, condiciones identicas para base y adaptador):

| Modelo | Pass@1 global async | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 51,20 % | 98,0 % | 70,6 % | 51,2 % | 898,2 |
| PrismAsync-9B (9B denso) | 43,80 % | 87,8 % | 59,4 % | 43,8 % | 922,0 |
| Qwen3.8-27B | 39,20 % | 94,6 % | 58,6 % | 39,2 % | 963,9 |
| GPT-OSS-120B | 31,80 % | 90,0 % | 51,2 % | 31,8 % | 1414,3 |
| DeepSeek-V3.2 | 25,20 % | 84,0 % | 44,4 % | 25,2 % | 1370,7 |
| Qwen3.6-35B-A3B | 19,80 % | 80,2 % | 35,8 % | 19,8 % | 1312,2 |
| Base Qwen/Qwen3.5-9B | 8,40 % | 59,0 % | 17,6 % | 8,4 % | 1371,6 |

Mejora declarada frente al base: +35,40 puntos de Pass@1 global, +41,8 puntos en visible, +35,4 en oculto y -32,8 % en tokens de salida. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador solo: 0,2 GB adicionales sobre el modelo base.
- Modelo base Qwen/Qwen3.5-9B en FP16: aproximadamente 18-20 GB de VRAM (estimacion por tamano, no confirmada en la informacion).
- Base en cuantizacion 4 bits: aproximadamente 6-7 GB de VRAM (estimacion).
- GGUF Q4_K_M publicado: 5,29 GB, ejecutable con `llama.cpp` u Ollama en consumer GPU (RTX 3060 12 GB, RTX 4070, RTX 4090) y en CPUs con suficiente RAM.
- Despliegue: `peft` + `transformers` para el adaptador; `llama.cpp` y Ollama para el GGUF; vLLM y TGI no estan confirmados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Pass@1 async | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-31B-IT | 31B denso | 51,20 % | no disponible | Hugging Face (google/gemma-4-31b-it) |
| PrismAsync-9B | 9B + LoRA | 43,80 % | Apache-2.0 | Hugging Face, adaptador PEFT y GGUF |
| Qwen3.8-27B | 27B dense | 39,20 % | no disponible | Hugging Face (qwen/qwen3.8-27b) |
| Base Qwen/Qwen3.5-9B | 9B | 8,40 % | Apache-2.0 | Hugging Face |

Comparado con modelos mayores de un cuarto o un tercio de su nombre en parametros, PrismAsync-9B queda por encima de Qwen3.8-27B y por debajo de Gemma-4-31B-IT en la suite async del autor. En la dimension de higiene, sin embargo, queda por detrás de tres de los modelos listados. No hay comparativa disponible frente a otros adaptadores especializados en asyncio.

## Limitaciones y advertencias

- Los benchmarks son del autor, con `n=500` y harnesses en memoria sin sockets ni I/O; no reproducidos de forma independiente.
- Especializacion estrecha: el modelo esta orientado a `asyncio`, y las evaluaciones no cubren codigo Python general, otros lenguajes, vision ni otras capacidades.
- La higiene declarada (87,8 %) es inferior a la de Qwen3.8-27B (94,6 %), GPT-OSS-120B (90,0 %) y Gemma-4-31B-IT (98,0 %); conviene revisar el codigo generado en produccion.
- Requiere demultiplexado: el adaptador no reemplaza el base, hay que cargar Qwen/Qwen3.5-9B y montar el LoRA con `peft`; para inferencia autonomia se aporta un GGUF separado.
- Longitud de contexto, composicion del dataset y configuracion de entrenamiento no estan publicados; no se puede evaluar el riesgo de olvido catrastrofico del modelo base ni el sobreajuste al corpus sintetico.
- Licencia Apache-2.0 del adaptador y del corpus; revisar los terminos de Qwen/Qwen3.5-9B para uso comercial combinado.
- Repositorio con 0 descargas y 0 likes en la fecha de creacion (2026-12-30): sin validacion de la comunidad.
- Riesgo de alucinacion en primitivas de concurrencia no cubiertas por el corpus, especialmente con librerias externas no usadas en el entrenamiento.

## Enlaces

- Adaptador PEFT: https://huggingface.co/flintglass/PrismAsync-9B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismAsync-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo generador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
