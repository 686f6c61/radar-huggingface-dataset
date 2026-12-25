# litert-community/pplx-embed-v2-late-0.6b

## Resumen

`litert-community/pplx-embed-v2-late-0.6b` es la exportación a LiteRT (`.tflite`, pesos en fp16) del codificador de texto del modelo de recuperación de Perplexity `perplexity-ai/pplx-embed-v2-late-0.6b`. El modelo original es un recuperador de interacción tardía (late interaction, estilo ColBERT) que opera sobre texto, imágenes y documentos visuales; esta exportación contiene únicamente la parte textual y está pensada para inferencia en dispositivo (on-device), incluyendo móviles Android.

El modelo no genera texto: produce, para cada posición de la secuencia de entrada, un vector de 128 dimensiones en float32 junto con una máscara de puntuación, de modo que la relevancia entre consulta y documento se calcula con MaxSim (producto escalar máximo por vector de consulta, sumado). Su relevancia actual radica en que permite ejecutar recuperación densa de tipo ColBERT completamente en local, sin GPU, con fidelidad prácticamente idéntica al modelo original en fp32 (coseno mínimo de 0,99999995 y diferencias de MaxSim del orden de 1e-4).

La exportación expone cuatro firmas (`embed_64`, `embed_128`, `embed_256`, `embed_512`) que fijan la longitud máxima de secuencia, con un límite práctico de 512 tokens por texto, muy por debajo de los 4.096 tokens que configura el modelo original para documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador con interacción tardía (ColBERT / late interaction); exportado a LiteRT (`.tflite`) |
| Parametros totales | 0,6B (según el nombre del modelo; no se detalla el desglose en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens máximo en esta exportación (firmas de 64, 128, 256 y 512); el modelo original configura 4.096 tokens para documentos |
| Tipos de cuantizacion | Pesos en fp16 en el archivo `.tflite`; salidas en float32 e int32 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; los ejemplos de validación son en inglés) |
| Licencia | MIT |
| Formato de pesos | LiteRT (`.tflite`), archivo único `pplx-embed-v2-late-0.6b_fp16.tflite` de 990.215.008 bytes |
| Dimension de embedding | 128 por token |
| Firmas de entrada | `embed_64`, `embed_128`, `embed_256`, `embed_512` |
| Entradas | `input_ids` int32 [1, S] y `attention_mask` int32 [1, S] |
| Salidas | `vectors` float32 [1, S, 128] y `scoring_mask` int32 [1, S] |
| Funcion de puntuacion | MaxSim sobre los vectores marcados por `scoring_mask` |
| Libreria | `litert` (`ai-edge-litert`) |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original más allá de su naturaleza de recuperador de interacción tardía (ColBERT): el codificador transforma cada token de la consulta y del documento en un vector de 128 dimensiones, y la puntuación de relevancia se obtiene mediante MaxSim, es decir, para cada vector de consulta se toma el producto escalar máximo contra los vectores del documento y se suman esos máximos. La exportación a LiteRT conserva esta semántica mediante la máscara `scoring_mask`, que indica qué posiciones deben puntuarse.

Tampoco se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO. Lo que sí se documenta es el proceso de conversión: el archivo se generó a partir de `perplexity-ai/pplx-embed-v2-late-0.6b` en la revisión `7bba8e7cf2075dec747fa8557f41eb90e70361ed`, con pesos en fp16 y cuatro firmas de longitud fija. La validación compara las salidas de esta exportación con el modelo original en fp32 sobre 20 consultas y 20 pasajes (más nueve pasajes largos en inglés), obteniendo un coseno mínimo de 0,99999995 en tokens no de relleno, una diferencia máxima absoluta de MaxSim de 1,13e-4 y un ranking idéntico en 20/20 consultas, tanto en CPU x86-64 Linux como en CPU arm64 de un Galaxy S26.

## Capacidades

- Generación de embeddings de texto a nivel de token (128 dimensiones por posición), no generación de texto.
- Recuperación densa mediante interacción tardía (MaxSim), apta para ranking de pasajes y búsqueda semántica.
- Procesamiento de consultas y documentos con marcadores explícitos `[Q] ` y `[D] ` al inicio del texto.
- Soporte de cuatro longitudes de secuencia fijas (64, 128, 256 y 512 tokens) seleccionables por firma.
- Ejecución en dispositivo (on-device) mediante LiteRT, con API de Python (`Interpreter`) y API de C.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes, razonamiento multi-paso, visión y audio: no disponibles; esta exportación solo cubre el lado textual del modelo original.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: integrar el `.tflite` en una app Android (validado en Galaxy S26, arm64) para indexar y recuperar pasajes sin conexión, usando MaxSim sobre los vectores de 128 dimensiones.
- Recuperación aumentada (RAG) en el borde: dividir documentos en fragmentos de hasta 512 tokens, codificarlos con `[D] ` y almacenar los vectores; en consulta, codificar con `[Q] ` y rankear con MaxSim antes de pasar el contexto a un LLM local.
- Búsqueda en bases de conocimiento privadas con requisitos de privacidad: al ejecutarse en CPU sin GPU, los textos no salen del dispositivo, lo que encaja en entornos sanitarios, legales o corporativos.
- Ranking de resultados en motores de búsqueda internos: usar el modelo como re-ranker de segunda fase sobre los candidatos devueltos por un índice léxico (BM25), aprovechando la interacción tardía para capturar coincidencias a nivel de término.
- Filtrado y deduplicación de corpus: codificar pasajes y comparar sus representaciones para detectar duplicados o passages casi idénticos antes de construir un índice.
- Asistentes de documentación técnica en portátiles: ejecutar el modelo en CPU de Apple Silicon o x86-64 (el ejemplo de la model card se ejecutó en un Mac con Python 3.12 y `ai-edge-litert` 2.4.1) para responder preguntas sobre manuales internos.
- Clasificación de relevancia en pipelines de compliance: puntuar pares consulta-documento y aplicar un umbral sobre el score MaxSim (en el ejemplo de la model card, 5,6496 frente a 5,4065) para decidir si un documento debe revisarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta la validación de fidelidad frente al modelo original en fp32:

| Entorno | Runtime | Coseno mínimo (tokens no de relleno) | Diferencia máxima absoluta de MaxSim | Mismo ranking |
|---|---|---:|---:|---:|
| Linux x86-64, CPU | LiteRT Python `Interpreter` y API C | 0,99999995 | 1,13e-4 | 20/20 consultas |
| Galaxy S26 (SM-S942Q, SM8850), Android arm64, CPU | LiteRT API C | 0,99999995 | 1 (valor truncado en la información disponible) | No disponible |

## Requisitos de hardware

- VRAM: no aplica; la inferencia documentada se ejecuta en CPU. En memoria, el pico residente medido es de hasta 6,111 GiB en Linux x86-64 con el `Interpreter` de Python y 6,095 GiB con la API C de LiteRT (cada firma en un proceso nuevo).
- En Galaxy S26 (arm64, API 36), el pico residente medido con la API C de LiteRT es de hasta 6,029 GiB.
- GPU recomendadas: no disponibles; la model card indica explícitamente que GPU, NPU e iPhone no se han probado.
- Cabe en hardware de consumo: sí, en CPU de móviles Android de gama alta (validado en Galaxy S26) y en CPU de Apple Silicon y x86-64; no se han publicado requisitos de VRAM para GPU.
- Opciones de despliegue: `ai-edge-litert` (Python `Interpreter` o API C) es la única vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en el teléfono según la model card; no disponibles para el resto de plataformas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, la única comparación documentada es contra el propio modelo original `perplexity-ai/pplx-embed-v2-late-0.6b` en fp32:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `litert-community/pplx-embed-v2-late-0.6b` | 0,6B | 512 tokens (exportación) | `.tflite` fp16 | MIT | Solo texto; on-device; coseno 0,99999995 frente al original |
| `perplexity-ai/pplx-embed-v2-late-0.6b` | 0,6B | 4.096 tokens (documentos) | No disponible | No disponible en la información | Original; cubre texto, imágenes y documentos visuales |

## Limitaciones y advertencias

- Límite estricto de 512 tokens por texto, marcador incluido; los textos más largos deben trocearse antes de codificar. El modelo original admite hasta 4.096 tokens por documento.
- El tokenizador no está incluido en el archivo: es obligatorio descargar `tokenizer.json` del repositorio original (revisión `7bba8e7cf2075dec747fa8557f41eb90e70361ed`) y usar el token de relleno `<|endoftext|>`.
- Los marcadores `[Q] ` y `[D] ` deben ir al inicio del texto con su espacio final; la model card advierte que PyLate los inserta en segunda posición en el modelo original.
- Solo se ha validado el lado textual; el modelo original cubre también imágenes y documentos visuales, que no están en esta exportación.
- GPU, NPU e iPhone no han sido probados; la velocidad en el teléfono no se ha medido.
- Consumo de memoria elevado para un modelo de 0,6B: hasta ~6,1 GiB de pico residente en CPU, lo que puede ser problemático en dispositivos con poca RAM.
- No se declaran idiomas soportados ni sesgos conocidos; los ejemplos de validación son en inglés, por lo que el comportamiento en castellano no está verificado.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los scores MaxSim no son probabilidades calibradas y requieren umbrales ajustados por caso de uso.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo original del que deriva.
- El repositorio tiene solo 45 descargas y 0 likes en el momento de la consulta; es una exportación comunitaria, no oficial de Perplexity.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/pplx-embed-v2-late-0.6b
- Modelo original: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Revisión del modelo original usada en la conversión: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b/tree/7bba8e7cf2075dec747fa8557f41eb90e70361ed
- Resultados de búsqueda web: no se encontraron enlaces relevantes al modelo (los resultados devueltos corresponden a NBC News y no guardan relación).
