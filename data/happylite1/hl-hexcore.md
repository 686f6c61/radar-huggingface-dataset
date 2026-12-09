# HappyLite1/HL-HexCore

## Resumen

HL-HexCore no es un modelo de lenguaje, sino un motor de inferencia especializado en la gestión de la caché KV (KV-cache) y en la atención paginada para servir LLM de contexto largo. Lo desarrolla HappyLite1 en el marco de la campaña HappyLite, una iniciativa open source que publica benchmarks reproducibles. El proyecto se distribuye como librería de Python (`hl-hexcore`) con núcleo en C++20 y un kernel CUDA propio, sin dependencias de frameworks como PyTorch o vLLM.

El problema que aborda es el cuello de botella de memoria en el serving de modelos con ventanas de contexto grandes: la caché KV crece linealmente con la longitud de secuencia y limita el número de peticiones concurrentes que caben en la VRAM. HL-HexCore combina una caché KV paginada con compresión INT4/INT2, una capa de compartición de prefijos (RadixCache) con copy-on-write y un kernel de atención paginada al estilo FlashInfer. Según los datos publicados por el autor, esto permite alojar entre 4 y 8 veces más secuencias en la misma VRAM y acelera la decodificación 1,78 veces con INT4 frente a FP16 en una Tesla T4.

Es relevante porque ataca una pieza concreta y crítica de la pila de inferencia con una licencia Apache 2.0 permisiva para uso comercial, y porque publica metodología, logs y notebooks de reproducción. Conviene leerlo como infraestructura de serving, no como un modelo entrenado: no tiene pesos, ni parámetros, ni capacidades generativas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de caché KV paginada y kernel de atención CUDA (no es un modelo neuronal) |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible como cifra fija; los benchmarks usan secuencias de 512 y conversaciones de 8k tokens |
| Tipos de cuantización | FP16, BF16, INT4 e INT2 para la caché KV (bloques de 64 tokens, group size 32, 3 modos de calibración) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no distribuye pesos; librería Python con núcleo C++20 y kernel CUDA) |

## Arquitectura y entrenamiento

HL-HexCore es un componente de infraestructura, no un modelo entrenado, por lo que no hay dataset, tokens de entrenamiento ni fases de RLHF o DPO. Su arquitectura se compone de tres piezas. La primera es un asignador de caché KV paginada con bloques de 64 tokens y tablas de bloques en FP16, BF16, INT4 e INT2; el autor reporta `grow_sequence()` a 42,6 ns por llamada (23,5 millones de operaciones por segundo). La segunda es RadixCache, una capa inmutable de compartición de prefijos con clonación en O(1), bloques copy-on-write y `share_block()` a 192 ns por llamada, pensada para reutilizar el prefijo común en cargas como system prompts o conversaciones multi-turno. La tercera es un kernel CUDA de atención paginada al estilo FlashInfer con la firma `run(q, k_cache, v_cache, kv_indptr, kv_indices, kv_last_page_len, sm_scale)`, compatible con GPUs de compute capability sm_75 en adelante.

El proyecto se presenta como "verification-first": incluye fuzzers con ASan, UBSan y TSAN, además de una suite formal de 24 propiedades que el autor declara superada en su totalidad. La innovación técnica principal es la compresión de la caché KV a 2 y 4 bits con calibración, que reduce el coste por token de 4.096 bytes en FP16 a 1.024 bytes en INT4 y 512 bytes en INT2, manteniendo latencias de decodificación competitivas.

## Capacidades

- Gestión de caché KV paginada con asignación incremental de secuencias y tablas de bloques en cuatro precisiones.
- Compresión de la caché KV a INT4 e INT2 con tres modos de calibración configurables.
- Compartición de prefijos mediante RadixCache con clonación en tiempo constante y bloques copy-on-write.
- Kernel CUDA de atención paginada invocable desde Python con la interfaz indicada.
- Núcleo en C++20 sin dependencias de frameworks de deep learning.
- Suite de verificación con fuzzers de memoria e hilos y 24 propiedades formales.
- Compatibilidad con GPUs desde sm_75 (incluida la Tesla T4).
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es una capa de serving.

## Casos de uso

- Serving de LLM con contexto largo: el motor reduce el coste de memoria por token de 4.096 a 1.024 bytes en INT4, lo que permite alojar hasta 1.280 secuencias de 8k tokens en un presupuesto de 10 GB de caché KV frente a 320 en FP16.
- Chat multi-turno con system prompt compartido: RadixCache reutiliza el prefijo común entre peticiones con clonación en O(1), lo que evita recalcular la atención sobre el mismo prompt de sistema en cada turno.
- Despliegue en GPUs de gama de entrada o cloud económica: el soporte de sm_75 y el benchmark publicado en Tesla T4 lo hacen adecuado para entornos con GPUs de 16 GB donde el margen de VRAM es ajustado.
- Aumento de concurrencia en APIs de inferencia: con INT2 la caché se reduce 8 veces, lo que permite multiplicar el número de usuarios simultáneos sin cambiar de hardware.
- Integración en pilas de serving propias: al ser una librería sin dependencias de framework, puede incorporarse en motores de inferencia en C++ o Python que necesiten atención paginada sin adoptar vLLM o TGI completos.
- Investigación en compresión de caché: los tres modos de calibración y la suite de verificación permiten experimentar con precisión de caché y medir su efecto en latencia y calidad.
- Evaluación comparativa de motores: el arnés de benchmarks y el cuaderno de Colab permiten reproducir la comparación frente a vLLM en T4.

## Benchmarks y rendimiento

Datos publicados por el autor en NVIDIA Tesla T4 (lote de 32, secuencia de 512):

| Precisión KV | Latencia de decodificación | Frente a FP16 | Bytes KV por token |
|---|---|---|---|
| FP16 | 2.196 µs | 1,00× | 4.096 B |
| INT4 | 1.237 µs | 1,78× más rápido | 1.024 B (4× menor) |
| INT2 | no disponible | no disponible | 512 B (8× menor) |

| Presupuesto de caché KV | Secuencias de 8k tokens en FP16 | En INT4 | En INT2 |
|---|---|---|---|
| 10 GB | 320 | 1.280 | 2.560 |

| Operación | Métrica reportada |
|---|---|
| `grow_sequence()` | 42,6 ns por llamada (23,5 M ops/s) |
| `share_block()` | 192 ns por llamada |
| Suite de verificación | 24/24 propiedades superadas |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) porque el proyecto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: depende del modelo servido y del presupuesto de caché KV; el motor reduce el consumo de caché entre 4 y 8 veces según precisión.
- GPU compatibles: compute capability sm_75 o superior; el benchmark de referencia se ejecutó en NVIDIA Tesla T4.
- GPUs recomendadas: cualquier GPU con soporte CUDA sm_75+; no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: no se confirma compatibilidad explícita con RTX 4090 u otras consumer, aunque sm_75+ cubre arquitecturas Turing y posteriores.
- Despliegue: librería Python `hl-hexcore` instalable desde PyPI, con núcleo C++20 y kernel CUDA; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.237 µs de decodificación con INT4 en T4 a lote 32 y secuencia 512; el resto de configuraciones no está disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Compresión KV | Licencia | Disponibilidad |
|---|---|---|---|---|
| HL-HexCore | Motor de caché KV y atención paginada | INT4 e INT2 | Apache 2.0 | PyPI, GitHub, Hugging Face |
| vLLM | Motor de serving completo con PagedAttention | FP16/BF16 (cuantización KV limitada en la versión comparada) | Apache 2.0 | PyPI, GitHub |
| FlashInfer | Kernels de atención para serving | Según integración | Apache 2.0 | GitHub, PyPI |

La comparación directa frente a vLLM está publicada por el autor en un cuaderno de Kaggle; los resultados concretos de ese enfrentamiento no se detallan en la información disponible. No se dispone de datos de otros motores comparables en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos, por lo que no puede evaluarse con benchmarks de calidad tipo MMLU o HumanEval.
- El proyecto tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta; la adopción comunitaria es prácticamente nula.
- Todos los benchmarks proceden del propio autor; no se han verificado de forma independiente en la información disponible.
- El rendimiento se midió en una única GPU (Tesla T4) y con configuraciones concretas (lote 32, secuencia 512); no hay datos para A100, H100 u otras GPUs.
- La compresión INT2 puede degradar la calidad de la atención; no se publican métricas de perplejidad o exactitud que cuantifiquen esa pérdida.
- No se especifican los modelos de lenguaje con los que se ha probado la integración ni los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte declarado.
- La fecha de creación del repositorio (diciembre de 2026) y el volumen de actividad sugieren un proyecto muy reciente; conviene evaluar su madurez antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/HappyLite1/HL-HexCore
- GitHub: https://github.com/HappyLite-AI/HL-HexCore
- PyPI: https://pypi.org/project/hl-hexcore/
- Cuaderno de benchmarks en Colab: https://colab.research.google.com/github/HappyLite-AI/HL-HexCore/blob/main/benchmarks/colab/HL_HexCore_Benchmark_Colab.ipynb
- Comparativa frente a vLLM en Kaggle: https://www.kaggle.com/code/happylite/hl-hexcore-vs-vllm-t4-head-to-head
- Metodología y logs: https://github.com/HappyLite-AI/HL-HexCore/blob/main/benchmarks/STATUS.md
- Modelo en Kaggle: https://www.kaggle.com/models/happylite/hl-hexcore
- Discusión en FlashInfer-Bench: https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace/discussions/320
- Proyecto hermano HL-Code-Tokenizer-32K: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
