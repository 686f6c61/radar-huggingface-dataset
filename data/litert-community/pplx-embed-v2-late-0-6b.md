# litert-community/pplx-embed-v2-late-0.6b

## Resumen

pplx-embed-v2-late-0.6b es la versión en formato LiteRT (`.tflite`) del codificador de texto del modelo de recuperación de Perplexity AI `perplexity-ai/pplx-embed-v2-late-0.6b`. Se trata de un modelo de embeddings basado en interacción tardía (late interaction, estilo ColBERT) que produce un vector de 128 dimensiones por cada token del texto de entrada, en lugar de un único vector por documento. La puntuación entre consulta y documento se calcula mediante MaxSim: para cada vector de la consulta se toma el producto escalar máximo contra los vectores del documento y se suman esos máximos.

Este repositorio, mantenido por la comunidad litert-community, contiene únicamente el lado de texto del modelo original (que también cubre imágenes y documentos visuales) exportado a LiteRT con pesos en fp16, pensado para inferencia on-device. El archivo único `pplx-embed-v2-late-0.6b_fp16.tflite` ocupa 990.215.008 bytes (aproximadamente 1 GB) y expone cuatro firmas con longitudes fijas de 64, 128, 256 y 512 tokens.

Su relevancia radica en que permite ejecutar un recuperador de calidad sobre interacción tardía en dispositivos móviles Android sin GPU ni NPU, con una fidelidad numérica prácticamente idéntica al modelo original en fp32 (coseno mínimo de 0,99999995 y diferencias de MaxSim del orden de 1,13e-4). Está publicado bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder con salida de interacción tardía (ColBERT); exportado a LiteRT (`.tflite`) |
| Parámetros totales | no disponible (el nombre indica 0,6b; el archivo pesa 990.215.008 bytes en fp16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por texto en esta exportación (firmas `embed_64`, `embed_128`, `embed_256`, `embed_512`); el modelo original configura un límite de documento de 4.096 tokens |
| Tipos de cuantización | fp16 (pesos); entradas int32, salidas float32 e int32 |
| Idiomas soportados | no disponible (la model card no los enumera; las pruebas incluyen pasajes en inglés) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT) |
| Dimensión de embedding | 128 por token |
| Entradas | `input_ids` int32 [1, S] y `attention_mask` int32 [1, S] |
| Salidas | `vectors` float32 [1, S, 128] y `scoring_mask` int32 [1, S] |
| Tokenizador | no incluido en el archivo; debe usarse el del modelo original |
| Librería | `ai-edge-litert` (probado con 2.4.1) |

## Arquitectura y entrenamiento

El modelo subyacente es un codificador de texto para recuperación con esquema de interacción tardía tipo ColBERT: en lugar de comprimir cada documento en un solo vector, emite una matriz de vectores por token (128 dimensiones cada uno) y puntúa la relevancia con MaxSim, sumando para cada vector de consulta su mejor coincidencia contra los vectores del documento. Este esquema suele ofrecer mayor precisión que la similitud coseno sobre embeddings densos únicos, a cambio de mayor coste de almacenamiento y puntuación.

La exportación a LiteRT fija cuatro firmas de longitud estática (64, 128, 256 y 512 tokens) para evitar formas dinámicas en el runtime. Las entradas se rellenan por la derecha con el id del token `<|endoftext|>` del tokenizador original y la máscara de atención marca con 1 todos los tokens reales (incluido el marcador de rol) y con 0 el relleno. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión se realizó desde la revisión `7bba8e7cf2075dec747fa8557f41eb90e70361ed` del modelo original.

## Capacidades

- Generación de embeddings de texto por token para recuperación de información (retrieval) y búsqueda semántica.
- Puntuación de relevancia consulta-documento mediante MaxSim sobre interacción tardía.
- Distinción explícita de roles: las consultas deben prefijarse con `[Q] ` y los documentos con `[D] ` (con espacio final) antes de tokenizar.
- Producción de una máscara `scoring_mask` que indica qué vectores deben considerarse al puntuar, lo que permite manejar el relleno de forma limpia.
- Ejecución on-device en CPU de dispositivos Android (probado en Galaxy S26, arm64) y en CPU x86-64 con el runtime LiteRT.
- Extracción de características (`feature-extraction`) como tarea de pipeline.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es exclusivamente un codificador de recuperación.
- El modelo original cubre texto, imágenes y documentos visuales, pero esta exportación solo contiene el lado de texto.

## Casos de uso

- Búsqueda semántica on-device en aplicaciones Android: el modelo puede ejecutarse en la CPU del teléfono para puntuar consultas contra un índice local de pasajes, sin enviar datos a la nube, gracias a su formato `.tflite` y a su huella de aproximadamente 1 GB.
- Recuperación aumentada (RAG) en el borde: indexar fragmentos de documentos en un dispositivo y recuperar los pasajes más relevantes con MaxSim antes de pasarlos a un modelo generador local o remoto.
- Búsqueda en aplicaciones de notas o correo: codificar cada nota con el marcador `[D] ` y la consulta del usuario con `[Q] `, usando las firmas de 64 o 128 tokens para pasajes cortos y reducir latencia.
- Filtrado de candidatos en pipelines de búsqueda empresarial: usar la puntuación MaxSim como re-ranker ligero sobre un primer conjunto recuperado por un índice BM25 o denso.
- Asistentes de atención al cliente con base de conocimiento local: recuperar fragmentos relevantes de una FAQ o manual en el propio dispositivo para respuestas con contexto acotado.
- Aplicaciones de investigación legal o documental: la propia model card demuestra la puntuación de pasajes sobre estatutos, un escenario adecuado para búsqueda de cláusulas o referencias normativas.
- Detección de duplicados o similitud entre pasajes: comparar matrices de embeddings por token con MaxSim para medir cercanía semántica entre textos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. La model card sí incluye una validación de fidelidad frente al modelo original en fp32:

| Ejecución | Runtime | Coseno mínimo (tokens no de relleno) | Diferencia máxima de MaxSim (absoluta) | Mismo ranking |
|---|---|---:|---:|---|
| Linux x86-64 CPU | LiteRT Python `Interpreter` y API C de LiteRT | 0,99999995 | 1,13e-4 | 20/20 consultas |
| Galaxy S26 (SM-S942Q, SM8850), Android arm64 CPU | API C de LiteRT | 0,99999995 | 1,13e-4 (dato truncado en la información) | no disponible en el extracto |

El conjunto de prueba consta de 20 consultas y 20 pasajes evaluados en cada firma, más tres pasajes largos en inglés por cada firma de 128, 256 y 512 tokens (nueve en total). No se midió la velocidad en el teléfono.

## Requisitos de hardware

- Memoria: pico de memoria residente de 6,111 GiB con el `Interpreter` de Python y 6,095 GiB con la API C de LiteRT en Linux x86-64; 6,029 GiB con la API C de LiteRT en la CPU del Galaxy S26, en cada caso con una firma por proceso.
- GPU: no probado. La model card indica explícitamente que no se ha testeado GPU ni NPU.
- iPhone: no probado.
- Cabe en dispositivos de consumo: sí, en teléfonos Android de gama alta (validado en Galaxy S26); no se documenta su comportamiento en equipos con menos de aproximadamente 6 GB de RAM libre.
- Opciones de despliegue: runtime LiteRT (`ai-edge-litert` en Python o API C), con firmas estáticas `embed_64`, `embed_128`, `embed_256` y `embed_512`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no medidos en la información disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks frente a otros recuperadores (por ejemplo, modelos ColBERT o embeddings densos de tamaño similar) en la información proporcionada.

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pplx-embed-v2-late-0.6b (LiteRT, este repo) | no disponible (etiqueta 0,6b) | 512 tokens (exportación); 4.096 en el original | `.tflite` fp16 | MIT | Solo texto; on-device |
| perplexity-ai/pplx-embed-v2-late-0.6b (original) | no disponible (etiqueta 0,6b) | 4.096 tokens para documentos | no disponible | MIT (según este repo) | Texto, imágenes y documentos visuales |
| Alternativas ColBERT / recuperadores densos | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos en la información disponible |

## Limitaciones y advertencias

- Solo codifica texto: el modelo original cubre imágenes y documentos visuales, pero esta exportación no.
- Límite estricto de 512 tokens por texto, marcador de rol incluido; los textos más largos deben dividirse antes de codificar. El original admite documentos de hasta 4.096 tokens.
- El tokenizador no está incluido en el archivo; es obligatorio usar el del modelo original (revisión `7bba8e7cf2075dec747fa8557f41eb90e70361ed`).
- Los prefijos `[Q] ` y `[D] ` con espacio final son obligatorios; omitirlos altera la puntuación. La model card señala que PyLate inserta el marcador en segunda posición en el original.
- Consumo de memoria elevado para un dispositivo móvil: alrededor de 6 GiB de pico residente, lo que puede excluir a terminales con poca RAM.
- No probado en GPU, NPU ni iPhone; el rendimiento y la latencia en esos entornos son desconocidos.
- No se han medido la velocidad ni el throughput en el teléfono.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación (el modelo no genera texto, por lo que el riesgo de alucinación se traslada al sistema que consuma los resultados).
- Licencia MIT: permite uso comercial, pero conviene verificar los términos del modelo base original antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/pplx-embed-v2-late-0.6b
- Modelo base original: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Revisión del modelo base usada en la conversión: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b/tree/7bba8e7cf2075dec747fa8557f41eb90e70361ed
- Archivo de modelo: `pplx-embed-v2-late-0.6b_fp16.tflite` (SHA-256 `dc8c694cb418f0318602d636667176fb7795e92643428a384ab5d6dfe2576dc6`)
- Runtime LiteRT: paquete `ai-edge-litert` (https://pypi.org/project/ai-edge-litert/)
