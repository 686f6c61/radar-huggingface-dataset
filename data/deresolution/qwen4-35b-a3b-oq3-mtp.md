# deresolution/Qwen4-35B-A3B-oQ3-mtp

## Resumen

Qwen4-35B-A3B-oQ3-mtp es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El checkpoint original combina 35.038B parametros en el modelo de lenguaje con una tabla de embeddings N-gram de 20.480B parametros, un cabezal de vision de 0.447B y un cabezal MTP (Multi-Token Prediction) de 0.859B, sumando 56.823B parametros totales. El sufijo "A3B" indica aproximadamente 3B parametros activos por token, lo que reduce el coste computacional de inferencia pese al tamano total.

Esta version concreta, publicada por el usuario deresolution, aplica cuantizacion mixta mediante oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta para Apple Silicon. El resultado es un checkpoint de 30.9 GB con un promedio efectivo de 3.976 bits/peso (excluyendo la tabla N-gram) o 4.345 bits/peso para el conjunto completo. La mayor parte de los pesos del modelo de lenguaje se almacenan en affine 3-bit con grupo 64, mientras que la tabla N-gram usa affine 4-bit con grupo 32.

El modelo esta disenado para ejecutarse en Apple Silicon mediante MLX, con soporte de decodificacion especulativa via MTP y offload de la tabla N-gram a SSD. Su relevancia radica en hacer viable un modelo MoE de gran contexto (hasta 1M tokens nativo, con 128K practicos en 32 GB de memoria unificada) en hardware de consumo Apple, un escenario tradicionalmente reservado a GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabezal de vision y cabezal MTP; cuantizacion mixta oQ |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | 1M tokens nativo; 128.000 recomendado en 32 GB |
| Tipos de cuantizacion | Affine 3/4/5/6/8-bit (grupo 64 y 128), BF16, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 30.9 GB (28.742 GiB) |
| Bits efectivos por peso | 3.976 (sin N-gram) / 4.345 (completo) |
| Desglose de almacenamiento | LM 16.677 GB, N-gram 12.800 GB, vision 0.893 GB, MTP 0.492 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion estandar y un esquema de expertos que activa aproximadamente 3B parametros por token sobre un total de 35.038B en el modelo de lenguaje. Incorpora tres componentes adicionales: un cabezal de vision (0.447B) que habilita entrada multimodal, un cabezal MTP (0.859B) para decodificacion especulativa multitoken, y una tabla de embeddings N-gram de 20.480B parametros que actua como memoria asociativa de secuencias. La arquitectura exacta del modelo original (numero de capas, dimension oculta, numero de expertos) no esta disponible en la informacion proporcionada.

El proceso de cuantizacion aplicado por oQ asigna precision variable por tensor: el 56.688% de los pesos logicos (32.212B) se almacena en affine 3-bit grupo 64, la tabla N-gram (36.042%, 20.480B) en affine 4-bit grupo 32, y el resto se distribuye entre 4, 5, 6 y 8 bits, con 0.470B en BF16. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO. La innovacion tecnica destacable es la combinacion de MTP (decodificacion especulativa con profundidad adaptativa maxima de 2) y el offload selectivo de la tabla N-gram a SSD para reducir la presion de memoria.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (reasoning_effort: high).
- Procesamiento de vision gracias al cabezal de vision de 0.447B parametros.
- Decodificacion especulativa multitoken (MTP) con profundidad adaptativa, que acelera la generacion.
- Soporte de contexto largo: hasta 1M tokens nativo, con 128K validados como objetivo practico en 32 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el modo de razonamiento alto y el contexto largo lo permiten.
- Etiquetas think para modo de razonamiento (preserve_thinking configurable).

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede generar y revisar codigo Python con contexto de hasta 128K tokens, adecuado para proyectos medianos que caben en la ventana. La cuantizacion 3-bit del LM reduce el peso a 16.7 GB, dejando margen para el contexto en 32 GB de memoria unificada.
- Analisis de documentos largos: con 128K tokens de contexto practico, permite resumir o extraer informacion de informes, contratos o papers que no caben en modelos de contexto corto. El offload de la tabla N-gram a SSD libera memoria para el KV cache.
- Procesamiento multimodal de imagenes y texto: el cabezal de vision permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas, combinado con el razonamiento de texto.
- Prototipado de agentes multi-paso: el modo de razonamiento alto y el contexto largo permiten cadenas de razonamiento con multiples llamadas y estado acumulado, aunque el soporte de tool calling no esta confirmado.
- Inferencia en Apple Silicon de consumo: el modelo esta optimizado para MLX y oMLX, con ajustes medidos en un M5 de 32 GB (hasta 64.4 tokens/s de generacion en prompts de 16K), lo que lo hace viable en un portatil sin GPU dedicada.
- Experimentacion con decodificacion especulativa: el cabezal MTP permite probar tecnicas de aceleracion de inferencia (profundidad adaptativa 2) en un entorno local, comparando throughput con y sin MTP.
- Servicio de chat con batching: las pruebas con batch size 2 muestran 71.1 tokens/s de generacion, adecuado para un servidor personal con pocos usuarios concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son mediciones de throughput en un Apple M5 de 32 GB con oMLX 0.8.6rc1:

| Prompt tokens | TTFT (ms) | Prompt processing (tok/s) | Generacion (tok/s) | E2E (s) | Memoria pico (GiB) |
|---:|---:|---:|---:|---:|---:|
| 1.024 | 927,6 | 1.104,0 | 59,8 | 3,070 | 17,96 |
| 4.096 | 3.140,7 | 1.304,2 | 58,2 | 5,342 | 18,36 |
| 8.192 | 6.490,5 | 1.262,2 | 59,4 | 8,651 | 18,40 |
| 16.384 | 13.840,1 | 1.183,8 | 64,4 | 15,831 | 18,80 |
| 32.768 | 29.111,4 | 1.125,6 | 60,7 | 31,228 | 19,28 |
| 65.536 | 60.290,6 | 1.087,0 | 42,1 | 63,348 | 20,24 |

Con batch size 2 y prompt de 1K: prompt processing 1.029,3 tok/s, generacion 71,1 tok/s, TTFT medio 1.976,6 ms, E2E 5,548 s. A 64K, la memoria del sistema alcanzo 30,09 GiB de 32 GiB con 98,7% de utilizacion de GPU. Son mediciones de una sola ejecucion y no una evaluacion de precision.

## Requisitos de hardware

- VRAM/unified memory estimada: 17,96 GiB en prompts de 1K y 20,24 GiB a 64K en un M5 de 32 GB; el sistema completo puede llegar a 30,09 GiB a 64K.
- GPU recomendadas: Apple Silicon con MLX (M5 de 32 GB medido). No hay datos para A100, H100 ni RTX 4090, ya que el formato es MLX y no GGUF.
- Cabe en consumer GPU Apple: si, en un M5 de 32 GB con offload de la tabla N-gram a SSD. No hay datos de ejecucion en GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior con Trust Remote Code, qwen4_ple_ssd_offload activado, max_context_window 128000, MTP activado con profundidad adaptativa 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput: TTFT de 927,6 ms a 1K y 60.290,6 ms a 64K; generacion de 42,1 a 64,4 tok/s segun longitud de prompt; prompt processing de 1.087 a 1.304 tok/s.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria (MoE de aproximadamente 35B con 3B activos) ni sus benchmarks de precision, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No hay evaluacion de precision publicada: los datos son solo de throughput, no de calidad (MMLU, HumanEval, etc.).
- La cuantizacion 3-bit en la mayoria de pesos del LM puede degradar la calidad frente al modelo original en BF16; no se ha medido la perdida.
- La tabla N-gram de 11,92 GiB requiere offload a SSD; sin el, no cabe en 32 GB. El offload anade dependencia de la velocidad del SSD interno.
- El contexto de 1M tokens es nativo pero no practico en 32 GB; 128K es un objetivo a validar, no una garantia. Un test comunitario en M1 Max de 32 GB agoto memoria alrededor de 150K.
- El modelo esta atado a MLX y oMLX; no hay pesos GGUF ni soporte para vLLM, llama.cpp u Ollama en la informacion disponible.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Mediciones de una sola ejecucion, sensibles a carga del sistema y temperatura; el propio autor lo advierte.
- Un intento anterior de benchmark activo el limite de memoria de prefill; la ejecucion reportada se completo sin error, pero el margen es ajustado.
- El checkpoint se actualizo el 2026-12-07 (requantizado con oMLX v0.8.6rc1); copias anteriores deben descargarse de nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/deresolution/Qwen4-35B-A3B-oQ3-mtp
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Leaderboard de throughput (1K): https://omlx.ai/benchmarks/performance/184q8zjx
- Leaderboard de throughput (4K): https://omlx.ai/benchmarks/performance/rf0fm9i7
- Leaderboard de throughput (8K): https://omlx.ai/benchmarks/performance/8opu0utx
- Leaderboard de throughput (16K): https://omlx.ai/benchmarks/performance/8rk3yrwm
- Leaderboard de throughput (32K): https://omlx.ai/benchmarks/performance/ok9z5x9n
- Leaderboard de throughput (64K): https://omlx.ai/benchmarks/performance/nkjmcarn
