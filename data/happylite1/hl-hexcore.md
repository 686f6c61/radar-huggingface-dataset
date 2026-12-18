# HappyLite1/HL-HexCore

## Resumen

HL-HexCore no es un modelo de lenguaje, sino un motor de inferencia y gestion de KV-cache para servir LLM de contexto largo. Lo desarrolla HappyLite1 (proyecto HappyLite) y se publica bajo licencia Apache 2.0. Su proposito es reducir el consumo de memoria de la KV-cache durante la generacion autoregresiva mediante paginacion de bloques, compresion a 4 y 2 bits, y comparticion de prefijos, de modo que quepan mas secuencias concurrentes en la misma VRAM.

El componente tecnico central es un asignador de KV-cache paginado con bloques de 64 tokens, una capa de comparticion de prefijos tipo RadixCache con copy-on-write, y un kernel CUDA de paged-attention al estilo de FlashInfer, todo escrito en C++20 sin dependencias de frameworks. La model card reporta, sobre una NVIDIA Tesla T4, una mejora de 1,78x en latencia de decodificacion con KV en INT4 frente a FP16 y una reduccion de 4x en bytes por token (de 4.096 B a 1.024 B).

Es relevante ahora porque el cuello de botella en despliegues de contexto largo suele ser la memoria de la KV-cache, no los pesos. HL-HexCore ataca ese cuello de botella con resultados reproducibles publicos (notebook de Colab, ejecuciones en Kaggle y validacion frente a FlashInfer), y se presenta como alternativa ligera a soluciones como vLLM o FlashInfer para entornos con GPUs modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia y KV-cache paginada (no es un modelo de red neuronal); kernel CUDA de paged-attention estilo FlashInfer, C++20 |
| Parametros totales | No aplica (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible como limite fijo; disenado para contexto largo (ejemplos con conversaciones de 8k tokens) |
| Tipos de cuantizacion | FP16, BF16, INT4, INT2 (bloques de 64 tokens, group size 32, 3 modos de calibracion) |
| Idiomas soportados | No disponible (no aplica a un motor de inferencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuye como libreria (PyPI `hl-hexcore`) y codigo fuente C++/CUDA |

## Arquitectura y entrenamiento

HL-HexCore no entrena ningun modelo: es una libreria de infraestructura de inferencia. Su arquitectura se compone de tres piezas. Primero, un asignador de KV-cache paginado que reserva memoria en bloques de 64 tokens y expone operaciones como `grow_sequence()`, medida en 42,6 ns por llamada (23,5 millones de operaciones por segundo). Segundo, una capa de comparticion de prefijos denominada RadixCache, con clonado O(1), bloques copy-on-write y `share_block()` medido en 192 ns por llamada. Tercero, un kernel CUDA de paged-attention con firma `run(q, k_cache, v_cache, kv_indptr, kv_indices, kv_last_page_len, sm_scale)`, compatible con GPUs desde `sm_75` (Tesla T4).

La cuantizacion de la KV-cache opera por bloques con group size 32 y ofrece tres modos de calibracion para INT4 e INT2. El proyecto enfatiza la verificacion: incluye fuzzers con ASan/UBSan/TSAN y una suite formal de 24 propiedades, con un resultado reportado de 24/24 superadas y 48/48 cargas de trabajo superadas en la validacion de FlashInfer-bench sobre 2x Tesla T4. No hay datos de entrenamiento porque no procede.

## Capacidades

- Gestion paginada de KV-cache con bloques de 64 tokens y operaciones de crecimiento de secuencia de bajo coste.
- Comparticion de prefijos entre secuencias mediante RadixCache con clonado O(1) y bloques copy-on-write, util para prompts de sistema repetidos.
- Cuantizacion de KV-cache a FP16, BF16, INT4 e INT2 con tres modos de calibracion.
- Kernel CUDA de paged-attention con interfaz tipo FlashInfer, ejecutable en GPUs `sm_75` o superiores.
- Escalado de numero de secuencias concurrentes en un presupuesto de VRAM fijo (de 320 a 1.280 con INT4 y a 2.560 con INT2 para conversaciones de 8k tokens y 10 GB de KV).
- Reduccion de latencia de decodificacion (1,78x con INT4 frente a FP16 en el benchmark publicado).
- Implementacion en C++20 sin dependencias de frameworks de deep learning.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo ni tool calling por si mismo; esas capacidades dependen del LLM que se sirva sobre el motor.

## Casos de uso

- Servicio de chat multi-turno con contexto largo: al comprimir la KV-cache a INT4 o INT2, el motor permite mantener muchas mas conversaciones de 8k tokens simultaneas en la misma GPU, lo que reduce el coste por sesion en despliegues con GPUs de VRAM limitada como la T4.
- Sistemas con prompt de sistema compartido: la capa RadixCache reutiliza prefijos comunes entre peticiones mediante bloques copy-on-write, lo que ahorra memoria y tiempo de prefill en asistentes con instrucciones fijas o RAG con cabeceras repetidas.
- Despliegue en hardware de gama media: el kernel funciona desde `sm_75`, por lo que es adecuado para servidores con Tesla T4 o GPUs consumer compatibles donde soluciones mas pesadas no caben o no son rentables.
- Integracion como backend de inferencia en pipelines propios: al ser una libreria C++20 sin dependencias de frameworks, se puede enlazar en servidores de inferencia personalizados que necesiten control fino sobre la asignacion de KV-cache.
- Evaluacion y benchmarking reproducible: los notebooks de Colab y las ejecuciones en Kaggle permiten reproducir las cifras de latencia y memoria antes de adoptar el motor en produccion.
- Investigacion sobre cuantizacion de KV-cache: los tres modos de calibracion y los formatos INT4/INT2 permiten estudiar el compromiso entre precision y memoria en tareas de contexto largo.
- Comparativa frente a vLLM o FlashInfer: el proyecto publica una comparacion head-to-head en T4, util para decidir el motor de serving en funcion del hardware disponible.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NVIDIA Tesla T4 (decodificacion, batch b=32, secuencia de 512 tokens):

| Precision KV | Latencia de decodificacion | Frente a FP16 | Bytes KV por token |
|---|---|---|---|
| FP16 | 2.196 µs | 1,00x | 4.096 B |
| INT4 | 1.237 µs | 1,78x mas rapido | 1.024 B (4x menor) |
| INT2 | No disponible | No disponible | 512 B (8x menor) |

Capacidad de secuencias con conversaciones de 8k tokens y un presupuesto de 10 GB de KV:

| Precision KV | Secuencias concurrentes |
|---|---|
| FP16 | 320 |
| INT4 | 1.280 |
| INT2 | 2.560 |

Validacion frente a FlashInfer-bench sobre 2x Tesla T4 (`sm_75`): 48/48 cargas de trabajo superadas; velocidad media de 0,906x frente a FlashInfer y maxima de 1,36x, con 15 de 48 cargas mas rapidas que la referencia. La model card documenta ademas que las soluciones CUDA de stock del bench fallan 0/48 en `sm_75` por falta de `#include <ATen/cuda/CUDAContext.h>`, con el arreglo incluido en el PR #320.

## Requisitos de hardware

- GPU compatible con CUDA `sm_75` o superior; los benchmarks publicados se ejecutaron en NVIDIA Tesla T4.
- VRAM: no es un modelo con pesos propios; el consumo depende del LLM servido y del presupuesto de KV-cache asignado. La model card ilustra con un presupuesto de 10 GB de KV para conversaciones de 8k tokens.
- Ahorro de memoria: 4.096 B por token en FP16, 1.024 B en INT4 y 512 B en INT2, lo que multiplica por 4 y por 8, respectivamente, el numero de secuencias que caben en la misma VRAM.
- Cabe en GPUs consumer y de gama media compatibles con `sm_75`; no se especifican modelos concretos de consumer GPU en la informacion disponible.
- Opciones de despliegue: libreria PyPI `hl-hexcore` y codigo fuente C++/CUDA en GitHub; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (solo una comparativa head-to-head frente a vLLM).
- Latencia y throughput: latencia de decodificacion de 2.196 µs (FP16) y 1.237 µs (INT4) con b=32 y seq=512 en T4; `grow_sequence()` a 42,6 ns por llamada (23,5 millones de operaciones por segundo) y `share_block()` a 192 ns por llamada.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Enfoque | Rendimiento reportado |
|---|---|---|---|---|
| HL-HexCore | Motor de KV-cache y paged-attention en C++/CUDA | Apache 2.0 | KV paginada, RadixCache, cuantizacion INT4/INT2 | 1,78x frente a FP16 en T4; 0,906x medio frente a FlashInfer |
| FlashInfer | Libreria de kernels de attention para serving | No disponible en la informacion | Kernels CUDA de paged-attention | Referencia de comparacion: HL-HexCore alcanza 0,906x medio y hasta 1,36x |
| vLLM | Motor de serving de LLM con PagedAttention | No disponible en la informacion | Serving completo con gestion de KV paginada | Comparativa head-to-head publicada en Kaggle sobre T4; resultados no detallados en la informacion |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento de vLLM y FlashInfer mas alla de lo indicado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ofrece capacidades cognitivas por si mismo; requiere un LLM subyacente.
- Los benchmarks publicados se limitan a NVIDIA Tesla T4 (`sm_75`) con b=32 y secuencia de 512; el rendimiento en GPUs mas modernas (A100, H100, RTX 4090) no esta documentado en la informacion disponible.
- No hay datos publicados de latencia para la ruta INT2 (aparece como no disponible en la tabla de benchmarks).
- La cuantizacion INT4 e INT2 de la KV-cache puede degradar la calidad de la generacion; la model card no reporta metricas de calidad (perplejidad, exactitud) asociadas a cada precision.
- El proyecto tiene un historial muy reciente (creado en diciembre de 2026) y cero descargas en Hugging Face, por lo que la madurez y el soporte comunitario son limitados.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan garantias ni soporte.
- No se especifican idiomas ni dominios de aplicacion porque no aplica a un motor de inferencia.
- La validacion frente a FlashInfer se realizo en `sm_75`; el comportamiento en otras arquitecturas no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HappyLite1/HL-HexCore
- GitHub: https://github.com/HappyLite-AI/HL-HexCore
- PyPI: https://pypi.org/project/hl-hexcore/
- Notebook de benchmark en Colab: https://colab.research.google.com/github/HappyLite-AI/HL-HexCore/blob/main/benchmarks/colab/HL_HexCore_Benchmark_Colab.ipynb
- Comparativa frente a vLLM en Kaggle: https://www.kaggle.com/code/happylite/hl-hexcore-vs-vllm-t4-head-to-head
- Metodologia y logs: https://github.com/HappyLite-AI/HL-HexCore/blob/main/benchmarks/STATUS.md
- Modelo en Kaggle: https://www.kaggle.com/models/happylite/hl-hexcore
- Discusion FlashInfer-trace #320: https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/discussions/320
- Discusion FlashInfer-trace #321: https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/discussions/321
- Discusion en GitHub de FlashInfer #10675: https://github.com/orgs/flashinfer-ai/discussions/10675
- Validacion FlashInfer-bench en Kaggle: https://www.kaggle.com/code/happylite/hl-hexcore-flashinfer-bench-validation
- Proyecto hermano HL-Code-Tokenizer-32K: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
