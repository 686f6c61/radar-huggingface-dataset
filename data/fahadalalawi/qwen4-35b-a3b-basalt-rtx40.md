# FahadAlAlawi/Qwen4-35B-A3B-Basalt-RTX40

## Resumen

Qwen4-35B-A3B-Basalt-RTX40 es una cuantización especializada del modelo Qwen4-35B-A3B de Qwen, publicada por FahadAlAlawi y empaquetada en el formato propietario Basalt para su uso con el motor Basalt-RTX40, una build adaptada a GPUs NVIDIA Ada (sm_89, serie RTX 40). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B), equipado además con una tabla n-gram por capa de 20.500 millones de parámetros que se consulta por búsqueda directa y no mediante multiplicación de matrices.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización mixta muy agresiva: expertos en NVFP4 calibrados, matrices densas en int8, embeddings en Q8_0 y la tabla n-gram en IQ4_NL, con un promedio de aproximadamente 4,7 bits por peso sobre el modelo de lenguaje. El archivo NVFP4 ocupa 34,4 GB y está diseñado para ejecutarse en una única GPU RTX 40, incluyendo tarjetas de 16 GB donde los expertos que no caben en VRAM permanecen en RAM del sistema. Incluye además dos drafters de decodificación especulativa (MTP propio y DFlash 2 de RadixArk) y la torre de visión en BF16, todo en un único archivo autocontenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla n-gram por capa, hyper-connections y torre de visión |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); la tabla n-gram suma 20,5B adicionales |
| Parametros activos | Aproximadamente 3B (top-8 de 256 expertos enrutados por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (matrices densas y cabeza de salida), Q8_0 (embeddings y drafter MTP), FP8 E4M3 (hyper-connections), IQ4_NL (tabla n-gram), BF16 (router, GDN alpha/beta, torre de visión); variante MXFP8 disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; dos ficheros: NVFP4 de 34,4 GB y MXFP8 de 61,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa y top-8 activos, lo que da lugar a unos 3.000 millones de parámetros activos sobre 35.000 millones totales. Qwen4 incorpora además una tabla n-gram por capa: un embedding consultado por los tres últimos tokens, donde cada n-grama se hashea en 16 cabezas de aproximadamente 10 millones de filas cada una y las filas resultantes se suman a la entrada de esa capa. Al ser una búsqueda y no una matriz, la tabla aporta 20.500 millones de parámetros pero solo se leen unas pocas filas por token. También aparecen componentes GDN, QSA, hyper-connections de 4 streams con rango 256, y una torre de visión para imágenes y vídeo.

La cuantización de esta ficha se realizó desde el checkpoint BF16 oficial de Qwen. Los expertos enrutados se redondearon a NVFP4 con escalas UE4M3 por bloque de 16 valores, ponderadas por la media cuadrática de las entradas de cada columna, y con redondeo secuencial con realimentación de error (GPTQ). Las estadísticas de calibración provienen de conversaciones de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2, conjuntos que no forman parte de la suite de calidad. Las matrices de atención, GDN, QSA y expertos compartidos usan int8 con una escala FP32 por fila; el router y los parámetros alpha/beta de GDN se mantienen en BF16; las hyper-connections en FP8 E4M3 con escala BF16 por fila; la tabla n-gram en IQ4_NL con escala con signo de mínimo error cuadrático por bloque de 32 valores. El archivo incluye dos drafters de decodificación especulativa: el MTP propio del modelo (con pesos actualizados al 2026-12-07) y DFlash 2 de RadixArk, que redacta bloques de 7 tokens por pasada; los tokens redactados se verifican, de modo que la salida greedy es bit a bit idéntica con o sin drafting.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de hasta 1.048.576 tokens.
- Capacidad de código y matemáticas, con KLD especialmente baja en la suite de código (0,0144) y razonamiento (0,0187) frente a la referencia BF16.
- Soporte multilingüe (la suite de calidad incluye 33.823 tokens multilingües), aunque la lista de idiomas no está publicada.
- Tool calling y function calling: la suite de calidad evalúa 5.211 tokens de herramientas con top-1 del 96,45 %.
- Capacidades de agente y razonamiento multi-paso, apoyadas por el contexto largo y el soporte de herramientas.
- Visión: imágenes de hasta 16.384 tokens fusionados y vídeo de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Decodificación especulativa integrada con dos drafters seleccionables (DFlash 2 por defecto en una tarjeta, MTP con `--drafter mtp`).
- Gestión de memoria que permite mantener expertos en RAM del sistema y la tabla n-gram en SSD o RAM (`--ple-io ram`).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite arrastrar historiales largos y documentación de producto sin truncar; la cuantización NVFP4 mantiene un top-1 del 91,36 % en chat frente a BF16.
- Generación de código en producción: con tool calling y un top-1 del 97,62 % en la suite de código, puede integrarse en pipelines de CI/CD para revisión, generación de tests o corrección automática de parches.
- Asistentes de razonamiento matemático: la suite de razonamiento muestra KLD de 0,0187 y top-1 del 97,79 %, adecuado para resolución de problemas paso a paso con verificación de resultados.
- Agentes autónomos con acceso a herramientas: el soporte de function calling y el contexto largo permiten orquestar flujos multi-paso que consultan APIs, leen ficheros y ejecutan acciones encadenadas.
- Análisis de documentos e imágenes: la torre de visión en BF16 admite hasta 16.384 tokens fusionados por imagen, útil para extracción de información de capturas, formularios o diagramas.
- Procesamiento de vídeo: con `--video-max-tokens` hasta 262.144, se pueden analizar clips completos para resumen, detección de eventos o descripción estructurada.
- Despliegue en estaciones de trabajo con una sola RTX 40: en tarjetas de 16 GB los expertos que no caben en VRAM permanecen en RAM del sistema, lo que permite ejecutar un modelo de 35B en hardware de consumo profesional.
- Evaluación comparativa de cuantizaciones: la suite de calidad publicada (KLD, top-1, ratio de perplejidad por dominio) sirve como referencia para medir el impacto de NVFP4 frente a BF16 en distintos tipos de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica una evaluación de calidad de la cuantización frente al mismo modelo en vLLM a BF16 como referencia, con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente puntuados), `--kv int8` y `--ple-io ram`:

| Tipo | Tokens | KLD media | Top-1 | Ratio de PPL |
|---|---:|---:|---:|---:|
| chat | 92.124 | 0,0962 | 91,36 % | 1,066 |
| multilingual | 33.823 | 0,1236 | 91,19 % | 1,080 |
| code | 59.558 | 0,0144 | 97,62 % | 1,009 |
| reasoning | 10.732 | 0,0187 | 97,79 % | 1,011 |
| tools | 5.211 | 0,0549 | 96,45 % | 1,029 |
| long | 4.011 | 0,0558 | 94,32 % | 1,042 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero NVFP4 ocupa 34,4 GB (32,0 GiB); el fichero MXFP8 ocupa 61,9 GB (57,6 GiB) y está pensado para tarjetas con espacio para todos los expertos (por ejemplo, 96 GB).
- GPU recomendadas: cualquier GPU NVIDIA Ada (sm_89, serie RTX 40) con soporte del motor Basalt-RTX40. Una tarjeta de 96 GB aloja el fichero MXFP8 completo; el NVFP4 está diseñado para ejecutarse en una sola RTX 40.
- En tarjetas de 16 GB: los expertos que no caben en VRAM permanecen en RAM del sistema, y el motor admite datos respaldados en SSD mediante su sistema de gestión de memoria.
- La tabla n-gram (20,5B de parámetros, unos 20 GiB en BF16) puede residir en SSD por defecto o en RAM con `--ple-io ram` (unos 11 GiB en este fichero); RAM es más rápida para las búsquedas.
- Opciones de despliegue: motor Basalt-RTX40 (formato `.basalt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el motor incorpora decodificación especulativa con DFlash 2 (bloques de 7 tokens por pasada) o MTP para reducir latencia.
- Caché KV: `--kv int8` reduce el tamaño de la caché; el contexto por defecto es 8.192 tokens y el máximo 1.048.576.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-RTX40 (NVFP4) | 35B totales, ~3B activos + 20,5B tabla n-gram | Hasta 1.048.576 tokens | KLD 0,0144-0,1236 frente a BF16 según dominio | Apache-2.0 | Hugging Face, formato `.basalt` |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos + tabla n-gram | No disponible | Referencia BF16 de la evaluación | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Basalt-RTX40 (MXFP8) | 35B totales, ~3B activos + tabla n-gram | Hasta 1.048.576 tokens | Más cercano a BF16, más lento; requiere tarjeta con espacio para todos los expertos | Apache-2.0 | Hugging Face, formato `.basalt` |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de bloques (0,8 GB en BF16) | No aplica | Redacta bloques de 7 tokens por pasada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Qwen4-35B-A3B y calibrarse con smoltalk, aya_dataset y self-oss-instruct-sc2, hereda los sesgos del modelo base y de esos conjuntos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la cuantización introduce divergencia respecto a BF16 (KLD de hasta 0,1236 en multilingüe y ratio de PPL de hasta 1,080).
- Limitaciones de contexto e idioma: la lista de idiomas soportados no está disponible; el contexto por defecto es de 8.192 tokens y ampliarlo hasta 1.048.576 requiere ajustar `--max-context` y considerar `--kv int8`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato `.basalt` y el motor Basalt-RTX40 son específicos del autor y no se indica compatibilidad con otros motores.
- Caveat de producción: la calidad de la cuantización NVFP4 se midió con una suite propia de 417 conversaciones, no con benchmarks estándar; los expertos en RAM o SSD en tarjetas de 16 GB implican latencias mayores no cuantificadas.
- El fichero MXFP8 es más lento y requiere una tarjeta con espacio para todos los expertos; el NVFP4 es la opción recomendada para una sola RTX 40.
- La tabla n-gram de 20,5B de parámetros es una búsqueda por hash de los tres últimos tokens; su comportamiento fuera de distribución no está evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadAlAlawi/Qwen4-35B-A3B-Basalt-RTX40
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Web del proyecto: https://github.com/FahadAlAlawi/Basalt-RTX40
