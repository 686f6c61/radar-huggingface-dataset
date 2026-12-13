# GEHIRNS/melchior-1.0-1.7B-MLX

## Resumen

melchior-1.0-1.7B-MLX es un modelo de lenguaje de 1.728.801.536 parámetros (1,73B) desarrollado por GEHIRNS, primera entrega de su línea "Melchior" dentro de la familia MAGI de modelos de densidad ternaria. Se trata de un ajuste fino destilado a partir de Triolet-1.7B de LISNlab, que a su vez es un reentrenamiento con pesos ternarios (−1, 0, +1, con una escala por cada 128 valores) del LFM3-1.7B de Liquid AI. La arquitectura subyacente es LFM3, un transformer de 24 capas con vocabulario de 128K tokens.

La propuesta central del modelo es la eficiencia en memoria y velocidad en hardware Apple Silicon mediante MLX: almacena la tabla de embeddings (también capa de salida, con pesos atados) en forma ternaria de 2 bits con escalas FP16, reduciendo el fichero de pesos a 462,1 MB. Según la model card, alcanza 1,63 GiB de memoria pico a 32K de contexto en un Apple M2 Pro de 16 GB, frente a 3,73 GiB del LFM3-1.7B en BF16, manteniendo el 71,2% de la puntuación de benchmark del original (82,5%) y multiplicando por 1,6 la capacidad por GiB.

Es relevante ahora porque demuestra que la cuantización ternaria aplicada también a los embeddings permite ejecutar un modelo de 1,7B con contexto de 32K en un portátil con 16 GB de RAM unificada, con una velocidad de decodificación de 169 tok/s por stream, más de tres veces la del modelo base en el mismo hardware. El modelo está orientado a inglés y su licencia es lfm1.0 (marcada como "other" en el Hub).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (24 capas, vocabulario de 128K tokens, pesos atados entre embedding y capa de salida) |
| Parámetros totales | 1.728.801.536 (1,73B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (probado a 32K) |
| Tipos de cuantización | Ternaria (−1, 0, +1) con una escala FP16 por cada 128 valores en proyecciones y embeddings; escalas, RMSNorm, gates de atención y kernels de convolución en FP16; activaciones y caché KV en float32 |
| Idiomas soportados | inglés (en); el set de identidad incluye también francés |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (repositorio MLX, librería mlx); requiere custom_code; tamaño del repo 0,5 GB; fichero de pesos 462,1 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI a través de Triolet-1.7B: un transformer de 24 capas con vocabulario de 128.000 tokens y atención híbrida (la model card menciona seis capas de atención completa, lo que implica capas con atención lineal en el resto). Los códigos ternarios de las proyecciones son los de Triolet y permanecieron congelados durante el ajuste. La innovación de GEHIRNS consiste en almacenar además el embedding de tokens (tabla atada, 524 MB en BF16 en el export MLX de Triolet) en la misma forma ternaria de 2 bits con una escala FP16 por grupo de 128 valores, tras verificar que los 2.048.000 grupos quedaban dentro del 2% de una rejilla ternaria (error de reexpansión del 0,33% del valor máximo).

El ajuste consistió en 600 pasos de destilación de vocabulario completo desde Triolet sobre texto de WikiText-2 y GSM8K-train, mezclado con un pequeño conjunto de identidad de 174 conversaciones en inglés y francés, con modo thinking activado y desactivado, para enseñar al modelo su nombre. Solo se actualizaron las escalas FP16 (como multiplicadores), los pesos de RMSNorm, los gates de atención y los kernels de convolución. La model card indica que una variante de 20 capas (cuatro capas eliminadas y regeneradas) bajaba al 44,4% en el benchmark y no se publicó. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, con modo thinking (etiquetas think) y un presupuesto de hasta 4.096 tokens de razonamiento antes de forzar la respuesta.
- Razonamiento matemático y de sentido común (GSM8K, ARC-Challenge, OpenBookQA, WinoGrande en el benchmark propio).
- Generación de código (HumanEval+, MBPP+, LiveCodeBench) y resolución de problemas algorítmicos.
- Tool calling / function calling: la suite ToolCall del benchmark usa 42 ítems del Berkeley Function-Calling Leaderboard v3 "simple", con 35 de 42 superados.
- Razonamiento multi-paso mediante el modo thinking, con una tasa de bucles del 0,4% de las trazas.
- Capacidades multilingües limitadas: el modelo está declarado solo en inglés, aunque el ajuste de identidad incluyó francés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente local en portátiles Apple Silicon: con 1,63 GiB de memoria pico a 32K de contexto en un M2 Pro de 16 GB, permite mantener conversaciones largas con contexto extenso sin agotar la RAM unificada, algo inviable con el modelo base en BF16 (3,73 GiB).
- Generación de código en entornos con recursos limitados: sus resultados en HumanEval+ (33/42) y MBPP+ (27/42) lo hacen utilizable para autocompletado y explicación de código en editores o CLI locales, donde la latencia de 169 tok/s por stream ofrece respuestas casi interactivas.
- Automatización de atención al cliente con contexto largo: la ventana de 32K tokens permite procesar historiales de conversación e instrucciones de producto extensas en una sola pasada, con un coste de memoria de 1,00 GiB si se usa caché KV de 4 bits (estimación de la model card).
- Agentes con tool calling en pipelines ligeros: el soporte de function calling (35/42 en BFCL simple) permite integrarlo en flujos de automatización que invocan APIs o herramientas, ejecutándose en el propio dispositivo sin depender de servicios en la nube.
- Procesamiento por lotes en hardware de gama consumer: la relación capacidad por GiB (1,100, o 1,804 con caché KV de 4 bits) lo hace adecuado para servir varias tareas de clasificación, extracción o resumen en máquinas modestas.
- Investigación sobre cuantización ternaria y eficiencia: sirve como referencia reproducible para estudiar el impacto de almacenar embeddings en forma ternaria, con métricas publicadas de KL (0,007) y acuerdo top-1 (95,4%) frente a Triolet.
- Prototipado educativo y demos offline: su tamaño de 462,1 MB de pesos y su ejecución vía MLX/mlx-lm permiten distribuirlo y ejecutarlo en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card: 504 tareas (42 por suite, 12 suites), ejecutadas en un Apple M2 Pro de 16 GB con MLX 0.32.4 y mlx-lm 0.32.2, thinking activado con máximo de 4.096 tokens, decodificación greedy y sin system prompt.

| Métrica | LFM3-1.7B BF16 | Triolet-1.7B (MLX) | melchior-1.0-1.7B |
|---|---|---|---|
| Puntuación benchmark (504 tareas) | 82,5% | 71,6% | 71,2% |
| Intervalo 95% (bootstrap) | 79,6–85,5 | 68,3–75,2 | 67,7–74,8 |
| Memoria a 32K de contexto (GiB) | 3,73 | 3,02 | 1,63 |
| Capacidad por GiB | 0,674 | 0,602 | 1,100 |
| Memoria a 32K con caché KV 4 bits (GiB) | 3,46 | 2,38 | 1,00 |
| Capacidad por GiB con caché KV 4 bits | 0,727 | 0,763 | 1,804 |
| Pesos en memoria (GiB) | 3,22 | 0,85 | 0,43 |
| Velocidad de decodificación (tok/s, 1 stream) | 49 | 50 | 169 |
| Tokens de thinking medios | 1.252 | 1.545 | 1.473 |
| Agota el presupuesto de 4.096 tokens | 13,1% | 17,3% | 17,5% |
| Thinking termina en bucle | 0,0% | 0,6% | 0,4% |

Resultados por suite (tareas superadas de 42):

| Suite | LFM3-1.7B BF16 | Triolet-1.7B | melchior-1.0-1.7B |
|---|---|---|---|
| HumanEval+ | 38 | 32 | 33 |
| MBPP+ | 31 | 28 | 27 |
| LiveCodeBench | 16 | 6 | 7 |
| GSM8K | 41 | 36 | 38 |
| ARC-Challenge | 42 | 38 | 37 |
| MMLU | 37 | 27 | 24 |
| HellaSwag | 29 | 28 | 32 |
| WinoGrande | 34 | 29 | 28 |
| OpenBookQA | 40 | 38 | 35 |
| SciQ | 41 | 38 | 38 |
| TruthfulQA | 30 | 24 | 25 |
| ToolCall (BFCL simple) | 37 | 37 | 35 |

La model card señala que la diferencia de precisión frente a Triolet no es medible (24 tareas que solo resuelve melchior, 26 solo Triolet; test de signos exacto p = 0,89), mientras que frente al base BF16 la diferencia es significativa (13 vs 70; p < 0,001). En la distribución propia de Triolet (16 fragmentos de WikiText-2 y 16 chats de GSM8K, 512 tokens), la divergencia KL es 0,007 y el acuerdo top-1 del 95,4%.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 0,43 GiB solo para pesos en memoria; 1,63 GiB de memoria pico a 32K de contexto con caché KV por defecto; 1,00 GiB con caché KV de 4 bits (cifra calculada, no ejecutada, según la model card).
- Hardware de referencia probado: Apple M2 Pro con 16 GB de memoria unificada, MLX 0.32.4 y mlx-lm 0.32.2.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para CUDA ni ROCm en la información disponible.
- Cabe en GPU consumer: sí, en cualquier Mac con al menos 16 GB de memoria unificada según las pruebas publicadas; no hay datos para GPUs discretas.
- Opciones de despliegue: MLX y mlx-lm (librería declarada); el repositorio requiere custom_code. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 169 tok/s en decodificación con un solo stream en M2 Pro de 16 GB (frente a 49 del BF16 y 50 de Triolet en el mismo equipo). No se publican cifras de prefill ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación benchmark | Memoria a 32K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| melchior-1.0-1.7B-MLX | 1,73B (ternario) | 32K | 71,2% (504 tareas) | 1,63 GiB | lfm1.0 | Hugging Face, formato MLX |
| Triolet-1.7B (MLX) | 1,7B (ternario) | 32K | 71,6% (504 tareas) | 3,02 GiB | no disponible en la información | Hugging Face (LISNlab) |
| LFM3-1.7B BF16 | 1,7B | 32K | 82,5% (504 tareas) | 3,73 GiB | no disponible en la información | Hugging Face (LiquidAI) |

La comparativa se limita a los tres modelos medidos en la model card con el mismo arnés de evaluación; no se dispone de datos de otros modelos de tamaño similar evaluados con estas 504 tareas, por lo que no se incluyen alternativas adicionales.

## Limitaciones y advertencias

- Sin ganancia de precisión frente a Triolet: la mejora es de eficiencia (memoria y velocidad), no de calidad; la diferencia de 71,2% frente a 71,6% está dentro del ruido estadístico.
- Pérdida notable frente al modelo base BF16: 11,3 puntos porcentuales en el benchmark (71,2% vs 82,5%), con caídas acusadas en MMLU (24 vs 37 de 42) y LiveCodeBench (7 vs 16 de 42).
- Riesgo de alucinación: no se publican métricas específicas de factualidad más allá de TruthfulQA (25/42); el modo thinking agota el presupuesto de 4.096 tokens en el 17,5% de las trazas y termina en bucle en el 0,4%.
- Idioma: declarado únicamente en inglés; el soporte de francés se limita al conjunto de identidad y no está evaluado.
- Licencia lfm1.0: es necesario revisar los términos del fichero LICENSE del repositorio antes de cualquier uso comercial, ya que el Hub la etiqueta como "other".
- Dependencia de MLX y custom_code: requiere la librería mlx y código personalizado del repositorio; no hay pesos GGUF ni soporte documentado para ecosistemas CUDA.
- Caché KV y activaciones en float32 en el código heredado de Triolet, lo que supone 0,76 GiB de los 1,63 GiB a 32K; las cifras con caché KV de 4 bits son calculadas, no medidas.
- Ecosistema muy pequeño: 0 descargas y 0 likes en el momento de la consulta, sin validación externa independiente.
- El benchmark propio (GEHIRNS) no es público en su totalidad; la suite ToolCall usa ítems de BFCL v3 y el resto se extrae de la lista interna del benchmark, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GEHIRNS/melchior-1.0-1.7B-MLX
- Modelo base Triolet-1.7B (LISNlab): https://huggingface.co/LISNlab/Triolet-1.7B
- Modelo original LFM3-1.7B (Liquid AI): https://huggingface.co/LiquidAI/LFM3-1.7B
- Datos del paper magi-1.0 (repositorio GEHIRNS): https://github.com/GEHIRNS/magi/tree/main/data
