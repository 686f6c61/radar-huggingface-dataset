# litert-community/granite-embedding-311m-multilingual-r2

## Resumen

`litert-community/granite-embedding-311m-multilingual-r2` es la conversión a LiteRT (`.tflite` y `.litertlm`) del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM, un bi-encoder basado en ModernBERT de 311 millones de parámetros que produce vectores de 768 dimensiones normalizados en L2 para tareas de recuperación, búsqueda y RAG multilingüe. La conversión la mantiene la comunidad LiteRT y está pensada para inferencia totalmente offline en CPU, tanto en móvil como en escritorio.

El interés de esta versión radica en que el pooling CLS y la normalización L2 están integrados dentro del grafo: una llamada de entrada devuelve un embedding listo para usar, sin código de post-procesado en el host. Se publican dos recetas (int8 dynamic-range de 336 MB y fp16 de 629 MB) con firmas estáticas de 64, 128, 256 y 512 tokens, más ficheros `.litertlm` para el runtime `litert-lm` a partir de la versión 0.17.0. La verificación reportada por el autor indica resultados bit-exactos frente a escritorio en un iPhone 17 Pro (coseno 1.000000, diferencia máxima 0.0).

Es relevante ahora porque permite desplegar búsqueda semántica y RAG multilingüe en dispositivos sin GPU dedicada ni conexión de red, con un coste de memoria contenido (518 MiB de pico en int8 para las cuatro firmas) y latencias de decenas de milisegundos en aceleradores móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder (encoder transformer) |
| Parametros totales | 311 M (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el grafo on-device (firmas 64/128/256/512); el modelo base acepta 32768 |
| Tipos de cuantizacion | int8 dynamic-range (linears + tabla de embeddings) y fp16 |
| Idiomas soportados | Multilingüe (el campo `language` no está poblado en la ficha de HF) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM EmbeddingEngine, litert-lm ≥ 0.17.0) |

Tamaños de fichero publicados:

| Fichero | Receta | Firmas | Tamano |
|---|---|---|---|
| `granite-embedding-311m-r2_wi8fc.tflite` | int8 dynamic-range | 64, 128, 256, 512 | 336 MB |
| `granite-embedding-311m-r2_fp16.tflite` | fp16, cómputo float | 64, 128, 256, 512 | 629 MB |
| `granite-embedding-311m-r2_wi8fc.litertlm` | tabla int8 + encoder int8 | 64/128/256/512 | 332 MB |
| `granite-embedding-311m-r2_fp16.litertlm` | tabla int8 + encoder fp16 | 64/128/256/512 | 436 MB |

## Arquitectura y entrenamiento

El modelo base es un bi-encoder ModernBERT multilingüe de IBM, con 311 millones de parámetros, que genera embeddings de 768 dimensiones. La conversión a LiteRT mantiene la arquitectura del encoder y añade dentro del grafo dos operaciones: pooling sobre el token CLS y normalización L2 del vector resultante. Las firmas son de batch 1 y forma estática: `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]` (1 = token real, 0 = pad), con salida `output_0` float32 `[1, 768]`.

Un detalle técnico destacado por el autor es que el resultado es independiente de la firma utilizada: el mismo texto procesado por `embed_64`, `embed_128`, `embed_256` o `embed_512` devuelve vectores idénticos bit a bit, y los tokens de la zona de padding no pueden influir en la salida. El modelo no requiere prefijos de consulta o documento (`query:` / `passage:`): su `config_sentence_transformers.json` declara prompts vacíos y ese es el contrato usado en todas las mediciones publicadas. IBM documenta truncamiento Matryoshka sobre el modelo base (recortar las primeras 256 dimensiones y renormalizar), aunque el autor de la conversión indica que no lo ha verificado de forma independiente.

No se proporcionan en la información disponible datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones, normalizados en L2 (la similitud coseno equivale a producto escalar).
- Recuperación y búsqueda semántica multilingüe, incluyendo coincidencia entre consulta y documento en idiomas distintos.
- Soporte de RAG: el modelo está etiquetado para recuperación y RAG en la model card.
- Funcionamiento totalmente offline en CPU, sin dependencia de red ni GPU.
- Ejecución en móvil y escritorio mediante LiteRT (`.tflite`) y LiteRT-LM EmbeddingEngine (`.litertlm`) con APIs en Python, C y Kotlin.
- Firmas estáticas de 64, 128, 256 y 512 tokens con resultados bit-exactos entre ellas.
- Truncamiento Matryoshka documentado en el modelo base (256 dimensiones, no verificado en esta conversión).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo de extracción de características, no generativo.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el modelo permite indexar y consultar documentos localmente en el dispositivo con el fichero int8 de 336 MB, sin enviar datos a la nube, usando las firmas de 128 o 256 tokens para fragmentos cortos.
- RAG offline en escritorio: integrado en un pipeline de recuperación con el runtime `litert-lm`, se puede construir un índice vectorial local y recuperar pasajes relevantes antes de pasarlos a un LLM, manteniendo todo el proceso en CPU.
- Deduplicación y agrupamiento de documentos multilingües: al producir vectores L2-normalizados, la similitud coseno se calcula con un producto escalar, lo que facilita el clustering y la detección de duplicados en corpus con varios idiomas.
- Filtrado y enrutado de consultas en atención al cliente: el modelo puede clasificar o enrutar tickets y mensajes por similitud con ejemplos de referencia, ejecutándose en el propio dispositivo del agente o en un servidor sin GPU.
- Búsqueda entre idiomas en bases de conocimiento internas: la model card demuestra coincidencia cross-lingual (consulta en inglés contra documento en japonés), útil para organizaciones con documentación en varios idiomas.
- Indexación en el borde para dispositivos con recursos limitados: con un pico de 518 MiB en int8 para las cuatro firmas, es viable en móviles de gama alta y en equipos de escritorio sin acelerador dedicado.
- Verificación de similitud en pipelines de moderación o recomendación: la independencia bit-exacta entre firmas permite cachear embeddings sin preocuparse por la longitud de la firma elegida.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones propias del autor de la conversión, no benchmarks estándar completos:

| Metrica | Resultado | Contexto |
|---|---|---|
| en-en STS17 | 0.783 | Texto plano, sin prefijo (contrato del modelo) |
| en-en STS17 con prefijo `query: ` | 0.826 | Medición no oficial, solo similitud simétrica |
| nDCG@10 (recuperación) | 0.836 | Texto plano |
| nDCG@10 con prefijo `query: ` | 0.832 | El prefijo empeora la recuperación |
| recall@5 (recuperación) | 0.900 | Texto plano |
| recall@5 con prefijo `query: ` | 0.860 | El prefijo empeora la recuperación |
| Coseno frente a escritorio (iPhone 17 Pro) | 1.000000 | Diferencia máxima 0.0, cinco scripts y ambas longitudes de firma |
| Latencia en Hexagon NPU (Galaxy S26) | 49.37 ms | Fichero fp16 tras compilación ahead-of-time |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de embeddings y no generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en int8 dynamic-range, pico de 518 MiB para las cuatro firmas en CPU/XNNPACK, sin necesidad de permisos especiales de memoria; en fp16, pico de 3700 MiB y hasta 6 veces más lento en XNNPACK, que expande los pesos fp16 a fp32 al empaquetar cada subgrafo de firma.
- GPU recomendadas: no aplica; el modelo está orientado a CPU y aceleradores móviles. No se mencionan requisitos de GPU de escritorio.
- Cabe en consumer GPU: sí, pero el diseño objetivo es CPU; no se reportan datos de ejecución en GPU de consumo.
- Aceleradores móviles: en un Galaxy S26 el fichero int8 no compila en ninguno de los dos aceleradores, mientras que el fp16 sí se ejecuta en la NPU Hexagon con 49.37 ms tras compilación ahead-of-time.
- Opciones de despliegue: LiteRT Interpreter (`ai_edge_litert`) en Python con `num_threads` configurable; LiteRT-LM EmbeddingEngine (Python, C, Kotlin) desde `litert-lm` 0.17.0 con ficheros `.litertlm`.
- Latencia y throughput: solo se publica la latencia de 49.37 ms en Hexagon NPU con fp16; no hay datos de throughput para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litert-community/granite-embedding-311m-multilingual-r2` | 311 M | 512 en grafo on-device (32768 en el base) | 768 (truncable a 256 según IBM) | Apache 2.0 | LiteRT `.tflite` y `.litertlm` |
| `ibm-granite/granite-embedding-311m-multilingual-r2` | 311 M | 32768 | 768 | Apache 2.0 | Pesos originales (safetensors) en HF |
| `nvidia/Nemotron-3-Embed` | No disponible | No disponible | No disponible | No disponible | Mencionado en la model card como modelo de estilo E5 con prefijos obligatorios |

La comparativa se limita a las referencias presentes en la información proporcionada; no hay datos de rendimiento de los modelos alternativos para contrastar. La diferencia operativa señalada por el autor es que `granite-embedding-311m-multilingual-r2` no exige prefijos `query:` / `passage:`, mientras que los modelos de estilo E5 como `nvidia/Nemotron-3-Embed` sí los requieren.

## Limitaciones y advertencias

- Textos de más de 512 tokens deben trocearse: aunque el modelo base acepta 32768 tokens, un grafo on-device estático a esa longitud no es práctico.
- El prefijo `query: ` mejora la similitud simétrica (STS17 de 0.783 a 0.826) pero degrada la recuperación (nDCG@10 de 0.836 a 0.832 y recall@5 de 0.900 a 0.860); para recuperación debe usarse texto plano.
- En el fichero `.litertlm` hay que mantener `insert_special_tokens` en su valor por defecto (`True`): el fichero declara `<bos>` como el token que lee la posición CLS y el tokenizador del runtime no ejecuta el post-procesador del tokenizador, por lo que desactivar la opción devuelve vectores incorrectos de forma silenciosa.
- En XNNPACK, el fichero fp16 consume hasta 3700 MiB y es hasta 6 veces más lento que int8; en un Galaxy S26 el int8 no compila en los aceleradores y solo funciona el fp16.
- El truncamiento Matryoshka a 256 dimensiones está documentado por IBM pero no verificado de forma independiente en esta conversión.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica a un modelo de embeddings, pero sí la calidad de recuperación), cobertura de idiomas concreta ni composición del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM por si añade requisitos adicionales.
- La ficha de HF no tiene el campo de idiomas poblado, por lo que el alcance multilingüe concreto no está documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/granite-embedding-311m-multilingual-r2
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Repositorio LiteRT (runtime): no se proporciona URL en la información disponible
- Paquete `litert-lm` (pip, versión ≥ 0.17.0): no se proporciona URL en la información disponible
- Paper, blog o demo oficiales: no disponibles en la información proporcionada
