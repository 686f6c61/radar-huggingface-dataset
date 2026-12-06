# HolyHoly111/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF

## Resumen

Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF es una versión cuantizada en formato GGUF del modelo DeepSeek-V4-Flash de DeepSeek, sometida a un proceso de "abliteration" para reducir los mecanismos de rechazo y filtrado de seguridad del modelo original. El resultado es un modelo de lenguaje de gran escala con arquitectura de mezcla de expertos (MoE) que conserva las capacidades del modelo base pero con una alineación de seguridad notablemente mermada. El autor de la cuantización es HolyHoly111, mientras que el proceso de abliteración se atribuye a huihui.ai y la creación de los formatos GGUF específicos a antirez.

El modelo cuenta con aproximadamente 284.300 millones de parámetros totales, lo que lo sitúa en la categoría de modelos de gran tamaño con activación selectiva de expertos. El repositorio ocupa 354,9 GB e incluye múltiples variantes de cuantización (desde IQ2_XXS de 74,7 GiB hasta Q4_K de 153 GiB), además de un archivo MTP opcional de 3,6 GiB para decodificación especulativa. Está diseñado específicamente para ejecutarse en los motores de inferencia DS4 (de antirez) y llama.cpp, con soporte para Apple Silicon (Metal) y GPUs NVIDIA mediante CUDA.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de última generación con arquitectura MoE de gran escala, una modificación que elimina las barreras de seguridad, y una optimización agresiva de cuantización que permite ejecutarlo en hardware de consumo de gama alta (Mac con 128 GB de RAM o GPUs con 96 GB de VRAM). Todo ello bajo licencia MIT, lo que facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; modelo base DeepSeek-V4-Flash |
| Parametros totales | 284.334.567.511 (284,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según el ejemplo de servidor de DS4 con `--ctx 131072`) |
| Tipos de cuantizacion | IQ2_XXS, Q2_K, Q2 (mixta IQ2_XXS + Q2_K), Q4_K; MTP en Q4K/Q8_0/F32 |
| Idiomas soportados | no disponible (el modelo base no especifica lista en la información proporcionada) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivos .gguf); el modelo base en safetensors |
| Tamano del repositorio | 354,9 GB |
| Variantes de cuantizacion | Q2 (80,8 GiB), IQ2_XXS (74,7 GiB), Q2_K (92,8 GiB), Q4_K (153 GiB), MTP (3,6 GiB) |
| Motor de inferencia | DS4 (antirez/ds4) y llama.cpp (fork Fringe210/llama.cpp-deepseek-v4-flash-cuda) |
| Soporte de hardware | Apple Silicon (Metal), NVIDIA CUDA (RTX 6000 Pro, DGX Spark) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4-Flash emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer, con 284.300 millones de parámetros totales. La información disponible no detalla el número de parámetros activos por token, la composición exacta del dataset de entrenamiento ni el número de tokens utilizados. Tampoco se especifica si el modelo base pasó por fases de RLHF o DPO, aunque es habitual en modelos de esta categoría.

La modificación principal de esta versión es la abliteración, una técnica que identifica y suprime las direcciones de activación asociadas a comportamientos de rechazo, reduciendo la tendencia del modelo a negarse a responder. El resultado es un modelo "uncensored" que mantiene las capacidades de generación pero con filtros de seguridad significativamente reducidos. Las cuantizaciones GGUF se han optimizado para los motores DS4 y llama.cpp: los expertos enrutados (`ffn_{gate,up,down}_exps`) se cuantizan a IQ2_XXS, Q2_K o Q4_K según la variante, mientras que las proyecciones de atención, expertos compartidos y salida se mantienen en Q8_0, el router, embeddings, indexer, compresor y HC en F16, y las normas, sinks y bias en F32. Esta estrategia de cuantización mixta preserva la precisión en las capas críticas mientras reduce drásticamente el tamaño de los expertos.

El modelo incluye soporte opcional de decodificación especulativa mediante un archivo MTP (Multi-Token Prediction) independiente de 3,6 GiB, que debe cargarse junto al modelo principal. Además, el autor proporciona parches de aceleración para DS4: un parche de Unix Domain Sockets (UDS) que sustituye TCP loopback para acelerar la inferencia multi-GPU en la misma máquina, y un parche de paralelismo tensorial (Tensor-Parallel) que acelera el reparto de capas entre GPUs en un solo proceso, con soporte para tarjetas gráficas de consumo.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredadas del modelo base DeepSeek-V4-Flash.
- Generación de código y tareas de programación, según la model card el Q2 es adecuado para escribir código.
- Capacidades multilingües: no se especifica lista de idiomas, pero el modelo base es presumiblemente multilingüe.
- Modo "uncensored": la abliteración reduce los rechazos, permitiendo respuestas sobre temas que el modelo original evitaría.
- Soporte de decodificación especulativa mediante el archivo MTP opcional, que acelera la generación.
- Compatibilidad con tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Capacidad de visión, audio o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con las del modelo base para analizar qué información se suprime mediante RLHF y cómo la abliteración afecta a la coherencia y utilidad.
- Generación de código en entornos controlados: la variante Q2 está indicada por el autor para escribir código, por lo que puede usarse en pipelines internos de generación de código donde se requiere un modelo local sin dependencia de APIs externas y con capacidad de ejecutarse en una Mac de 128 GB.
- Despliegue local en estaciones de trabajo con GPU de 96 GB: el autor reporta más de 35 tokens por segundo en una RTX 6000 Pro con la variante Q2, lo que permite usar el modelo como asistente de desarrollo o chat interno con latencia aceptable.
- Experimentación con cuantizaciones extremas: el repositorio ofrece cuatro variantes (IQ2_XXS, Q2, Q2_K, Q4_K) que permiten estudiar el impacto de la cuantización en la calidad de un MoE de 284B, comparando la tasa de rechazo (el autor advierte que Q2 tiene cierta tasa de rechazo) y la coherencia entre variantes.
- Inferencia multi-GPU en hardware de consumo: los parches de paralelismo tensorial y UDS de DS4 permiten repartir el modelo entre varias GPUs consumer, lo que hace viable ejecutar un modelo de este tamaño en configuraciones multi-GPU domésticas.
- Pruebas de decodificación especulativa: el archivo MTP permite evaluar el impacto del Multi-Token Prediction en el throughput, comparando la generación con y sin decodificación especulativa en distintos hardware.
- Desarrollo de aplicaciones que requieren contenido sin restricciones: en entornos de investigación creativa o generación de contenido adulto controlado, el modelo ofrece respuestas sin los rechazos del modelo original, aunque con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es que, en un entorno con Windows/WSL2, Ubuntu 24.04, RTX 6000 Pro (96 GB) y CUDA 13.0, la inferencia con DS4 alcanza más de 35 tokens por segundo con la variante Q2. No se han probado otros hardware según el autor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la variante IQ2_XXS ocupa 74,7 GiB; Q2 ocupa 80,8 GiB; Q2_K ocupa 92,8 GiB; Q4_K ocupa 153 GiB. A ello hay que sumar el archivo MTP de 3,6 GiB si se usa decodificación especulativa.
- GPU recomendadas: RTX 6000 Pro (96 GB) es el único hardware probado por el autor; también se mencionan DGX Spark y Apple Silicon (MacBook con 96 GB de RAM, Mac Studio).
- Cabe en consumer GPU: la variante Q2 (80,8 GiB) puede caber en una GPU de 96 GB como la RTX 6000 Pro; no cabe en GPUs de 24 GB (RTX 4090) ni de 48 GB sin repartir entre varias GPUs. En Apple Silicon, el autor recomienda Q2 para Mac de 128 GB y Q4 para máquinas con 256 GB o más.
- Opciones de despliegue: DS4 (antirez/ds4) con soporte CUDA y Metal; llama.cpp mediante el fork Fringe210/llama.cpp-deepseek-v4-flash-cuda (soporta multi-GPU). El servidor DS4 permite configurar contexto de 131.072 tokens, caché KV en disco y modo `--warm-weights`.
- Latencia y throughput: más de 35 tokens por segundo en RTX 6000 Pro con Q2 según el autor; no se han publicado datos para otros hardware.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (MoE de ~284B parámetros) que permitan una comparación rigurosa. El modelo base DeepSeek-V4-Flash sería el comparador natural, pero no se dispone de sus especificaciones detalladas (parámetros activos, contexto, benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce significativamente el filtrado de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado, y no es adecuado para audiencias públicas, menores o aplicaciones que requieran alta seguridad.
- El autor advierte explícitamente que el modelo no ha pasado por una optimización de seguridad rigurosa y que no ofrece garantías de seguridad por defecto.
- La variante Q2 presenta "cierta tasa de rechazo" según el autor; las demás variantes están en fase de pruebas.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran escala, agravado por la ausencia de benchmarks publicados que permitan evaluar su fiabilidad.
- Limitaciones de idioma: no se especifica la lista de idiomas soportados; el rendimiento en castellano no está documentado.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, pero el autor recomienda limitar el uso a investigación, pruebas o entornos controlados y evitar su uso directo en producción o aplicaciones comerciales de cara al público.
- El modelo solo se ha probado en RTX 6000 Pro (96 GB) con CUDA; no hay datos de rendimiento en otros hardware, incluido Apple Silicon (el autor indica que no se ha probado en entorno Apple).
- El archivo MTP requiere un cargador específico y no es autónomo; debe usarse junto al modelo principal.
- La responsabilidad legal y ética del uso recae enteramente en el usuario; el autor declina cualquier responsabilidad por las consecuencias derivadas del uso del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HolyHoly111/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Repositorio DS4 (antirez): https://github.com/antirez/ds4
- Fork de llama.cpp con soporte CUDA: https://github.com/Fringe210/llama.cpp-deepseek-v4-flash-cuda
- Parche UDS para DS4: https://github.com/huihui-support/ds4/tree/uds
- Parche Tensor-Parallel para DS4: https://github.com/huihui-support/ds4/tree/tp
- Archivo plantilla GGUF original: https://huggingface.co/antirez/deepseek-v4-gguf/tree/main
- Cuenta de soporte en X: https://x.com/support_huihui
