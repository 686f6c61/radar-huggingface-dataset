# Majipa/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la colección de cuantizaciones en formato GGUF del modelo openbmb/MiniCPM5-2B, publicada por el usuario Majipa. El modelo base es un transformer de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) desarrollado por OpenBMB, orientado a generación de texto, razonamiento y uso de herramientas. Esta publicación facilita la ejecución local del modelo con llama.cpp en hardware modesto, incluyendo CPU y GPUs de consumo.

El repositorio ofrece un espectro muy amplio de cuantizaciones, desde 1 bit (IQ1_S, Q1_0) hasta 8 bits (Q8_0), con archivos que van desde 0,50 GiB hasta 2,50 GiB. Esta granularidad permite ajustar el equilibrio entre calidad y consumo de memoria en función del hardware disponible. El autor incluye benchmarks propios de velocidad de inferencia y métricas de calidad (entropía cruzada y divergencia KL frente a BF16) sobre WikiText-2, lo que aporta información práctica poco habitual en repositorios de cuantización.

La relevancia actual de esta ficha radica en que demuestra que un modelo de 2,5B con capacidades de razonamiento y function calling puede desplegarse en equipos con 4 GiB de VRAM o incluso solo CPU, con velocidades de generación de entre 36 y 101 tokens por segundo según la cuantización. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B; detalles de arquitectura interna no disponibles en la información proporcionada) |
| Parametros totales | 2.516.756.480 (aprox. 2,5B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks del autor usan 2048 tokens) |
| Tipos de cuantizacion | IQ1_M, IQ1_S, Q1_0, TQ1_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos .gguf para llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base openbmb/MiniCPM5-2B más allá de su naturaleza transformer y su tamaño de 2,5B parámetros. No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización de esta publicación. El autor generó las cuantizaciones a partir de BF16 y emplea matrices de importancia (imatrix) de bartowski/MiniCPM5-2B-GGUF para las variantes IQ, y una imatrix propia entrenada sobre WikiText-2 para IQ3_M e IQ3_S. Las cuantizaciones Q_K y Q_0 son "plain" (sin imatrix). El autor publica métricas de calidad sobre WikiText-2 (1.020 tokens evaluados en 4 fragmentos de 512 tokens) que permiten cuantificar la degradación: Q8_0 presenta una entropía cruzada de 2,5749 nats/token frente a 2,5722 de BF16, mientras que las cuantizaciones de 1 bit se degradan severamente (IQ1_M: 8,8189; Q1_0: 15,9586).

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y resolución de problemas, con puntuaciones publicadas por OpenBMB en LiveCodeBench v6 (69,1) e IFEval (86,7).
- Generación de código, evaluada mediante LiveCodeBench v6.
- Seguimiento de instrucciones, evaluado mediante IFEval.
- Function calling y uso de herramientas, evaluado mediante BFCL v4 (66,6).
- Capacidades multilingües: no documentadas en la información proporcionada.
- Modo thinking: no documentado en la información proporcionada.
- Visión o audio: no documentados; la información disponible indica únicamente text-generation.

## Casos de uso

- Asistente conversacional local en equipos de gama baja: con la cuantización Q4_K_M (1,45 GiB) el modelo puede ejecutarse en un portátil con 8 GiB de RAM y una GTX 1650 de 4 GiB, ofreciendo conversaciones multi-turno fluidas a unos 64 tokens/s de generación según los benchmarks del autor.
- Generación de código en entornos con recursos limitados: las puntuaciones de LiveCodeBench v6 (69,1) y el soporte de function calling (BFCL v4: 66,6) permiten integrarlo en asistentes de programación locales o plugins de IDE que no pueden depender de APIs en la nube.
- Automatización de tareas con herramientas (tool calling): su puntuación en BFCL v4 lo hace adecuado para agentes que invocan APIs, consultan bases de datos o ejecutan comandos en pipelines de automatización, siempre con validación humana en operaciones críticas.
- Prototipado rápido y experimentación en investigación: el rango de cuantizaciones (de 0,50 a 2,50 GiB) permite comparar el impacto de la precisión en tareas de razonamiento sin necesidad de GPUs de datacenter, usando llama.cpp en CPU.
- Despliegue en dispositivos edge o embebidos: las variantes IQ2 e IQ3 (0,74-1,17 GiB) caben en sistemas con poca memoria, lo que habilita asistentes offline en Raspberry Pi o mini-PCs con CPU moderna.
- Evaluación de seguimiento de instrucciones en producción: con IFEval de 86,7, el modelo puede emplearse para tareas de extracción de información estructurada, resumen con formato fijo o clasificación guiada por instrucciones, ejecutándose en local para preservar la privacidad de los datos.
- Filtrado y moderación de contenido en local: su tamaño reducido y su velocidad (hasta 101 tok/s en Q2_0) permiten procesar grandes volúmenes de texto en CPU sin costes de API.

## Benchmarks y rendimiento

Resultados publicados por OpenBMB para el modelo base (según la model card del autor):

| Benchmark | Puntuación |
|---|---:|
| LiveCodeBench v6 | 69,1 |
| IFEval | 86,7 |
| BFCL v4 | 66,6 |

Rendimiento de inferencia medido por el autor (Intel i5-9300H, 4 hilos de CPU, GTX 1650 4 GiB, contexto 2048, Vulkan auto-offload):

| Formato | Tamano (GiB) | Prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|---:|
| Q1_0 | 0,50 | 498,55 | 91,01 |
| Q2_0 | 0,87 | 406,11 | 101,76 |
| Q2_K_S | 0,92 | 360,94 | 90,16 |
| IQ2_XXS | 0,74 | 376,40 | 67,30 |
| Q4_K_M | 1,45 | 299,36 | 64,51 |
| Q5_K_M | 1,68 | 243,98 | 57,59 |
| Q6_K | 1,93 | 231,91 | 53,10 |
| Q8_0 (referencia) | 2,50 | 249,06 | 42,66 |

Calidad sobre WikiText-2 (nats/token, menor es mejor):

| Formato | Entropia cruzada | KL vs BF16 |
|---|---:|---:|
| BF16 (referencia) | 2,5722 | 0,0000 |
| Q8_0 | 2,5749 | 0,0014 |
| Q6_K | 2,5675 | 0,0070 |
| Q5_K_M | 2,5736 | 0,0175 |
| Q4_K_M | 2,5975 | 0,0646 |
| IQ4_XS | 2,6211 | 0,0666 |
| Q3_K_M | 2,7680 | 0,2151 |
| IQ3_M | 2,8022 | 0,3166 |
| IQ2_M | 3,5161 | 1,0294 |
| IQ1_M | 8,8189 | 6,5938 |
| Q1_0 | 15,9586 | 13,7111 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 0,50 GiB (Q1_0) hasta 2,50 GiB (Q8_0) solo para los pesos; añadir espacio para el contexto KV (con 2048 tokens el autor reserva 512 MiB de headroom en GPU).
- GPU recomendadas: cualquier GPU con 4 GiB o más (GTX 1650, RTX 3050, RTX 4060) puede ejecutar las cuantizaciones de 4-8 bits con offload completo o parcial; para Q8_0 con contexto largo se recomienda 6-8 GiB de VRAM (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q4_K_M (1,45 GiB) y Q5_K_M (1,68 GiB) son las opciones recomendadas por equilibrio calidad/velocidad.
- Solo CPU: viable; el autor reporta 42-101 tok/s de generación en un i5-9300H de 4 núcleos, suficiente para uso interactivo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput: prompt processing de 231-498 tok/s y generación de 36-101 tok/s según cuantización en el hardware de referencia; en GPUs dedicadas modernas se espera un throughput notablemente superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| MiniCPM5-2B (este, GGUF) | 2,5B | No disponible | Apache 2.0 | Hugging Face (GGUF) | LiveCodeBench v6 69,1; IFEval 86,7; BFCL v4 66,6 |
| Qwen2.5-1.5B | 1,5B | 32K (tipico) | Apache 2.0 | Hugging Face, GGUF | Menor tamaño; rendimiento en código e instrucciones inferior según datos públicos habituales |
| Qwen2.5-3B | 3B | 32K (tipico) | Qwen license | Hugging Face, GGUF | Mayor tamaño; requiere más memoria |
| Llama-3.2-1B | 1,2B | 128K | Llama 3.2 license | Hugging Face, GGUF | Menor tamaño; licencia con restricciones de uso |

Los datos de los modelos alternativos no se han verificado en la información proporcionada; se incluyen como referencia de categoría. No se dispone de comparaciones directas de benchmarks entre estos modelos y MiniCPM5-2B en la información disponible.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits presentan una degradación severa de calidad: IQ1_M tiene una entropía cruzada de 8,82 frente a 2,57 de BF16, y Q1_0 de 15,96; no son adecuadas para tareas que requieran precisión.
- Incluso IQ2_M (3,52 de entropía cruzada) muestra una degradación notable; para uso en producción se recomienda Q4_K_M o superior.
- No se documentan sesgos conocidos del modelo base en la información proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos, pero no hay evidencia específica disponible.
- Riesgo de alucinación inherente a modelos de 2,5B; su capacidad de razonamiento es limitada en comparación con modelos de mayor tamaño, y las puntuaciones de benchmark deben interpretarse en su categoría.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto no documentada; los benchmarks del autor usan 2048 tokens, lo que sugiere que contextos más largos pueden degradar el rendimiento o no estar soportados.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el autor de esta cuantización no añade garantías; verificar la licencia del modelo base en su repositorio original.
- El repositorio tiene muy pocas descargas (4) y likes (0), por lo que no cuenta con validación comunitaria amplia; los benchmarks de velocidad y calidad son del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Majipa/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Resultados de evaluación del modelo base (referenciados por el autor): https://huggingface.co/openbmb/MiniCPM5-2B/blob/42433e90dad95123ab87729fd7011e7110629556/README.md#evaluation-results
- Cuantizaciones de referencia con imatrix: https://huggingface.co/bartowski/MiniCPM5-2B-GGUF
- llama.cpp (runtime): https://github.com/ggerganov/llama.cpp
