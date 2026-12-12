# lanicorp/embeddinggemma-2-onnx-q8

## Resumen

EmbeddingGemma 2 es un modelo de embeddings de texto desarrollado por Google, pensado para tareas de similitud semántica y recuperación de información (retrieval). Esta ficha concreta no es el modelo original, sino una conversión comunitaria publicada por el usuario `lanicorp`: una build ONNX cuantizada a 8 bits del modelo de texto de EmbeddingGemma 2, empaquetada para ejecutarse con el backend WebAssembly de onnxruntime directamente en un navegador, sin GPU.

El problema que resuelve esta build es de compatibilidad. La build q8 publicada por `onnx-community` utiliza el operador `com.microsoft` `GatherBlockQuantized` para la consulta de embeddings de token, y el backend WebAssembly de onnxruntime no dispone de kernel para ese operador, por lo que el modelo no carga en el navegador sobre CPU. Esta conversión reescribe esa única operación con operadores ONNX estándar (recolecta las filas de 8 bits con sus escalas y puntos cero y calcula `(q - zero_point) * scale` por bloque de 32), mantiene el fichero de pesos byte a byte idéntico al de origen y elimina del `config.json` las secciones de visión y audio para que el cargador abra únicamente el modelo de texto. El resultado es una descarga de 314 MB que produce vectores prácticamente idénticos a la build fp16.

La relevancia es acotada pero clara: permite búsqueda semántica y similitud de frases en el cliente, en el navegador, sin infraestructura de GPU ni servidor de inferencia. No se dispone de información sobre el tamaño de parámetros, la longitud de contexto ni la composición del entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (modelo base EmbeddingGemma 2 de Google); build ONNX para onnxruntime WebAssembly |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (q8, cuantización por bloques de 32 con escalas y puntos cero); build de origen disponible también en fp16 (542 MB) y fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx` + `model_quantized.onnx_data`), tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo base es EmbeddingGemma 2 de Google, un modelo de embeddings de texto orientado a similitud de frases y recuperación. Esta build no reentrena ni modifica los pesos: el fichero `onnx/model_quantized.onnx_data` (313.724.928 bytes) es byte a byte idéntico al de la revisión `daa72c51243991dfcaf9f9137d2c573d8f7790c0` de `onnx-community/embeddinggemma-2-ONNX`. El único cambio en el grafo es la sustitución del operador `GatherBlockQuantized` por operadores ONNX estándar que replican su semántica: recolección de las filas de 8 bits con sus escalas y puntos cero y cálculo de `(q - zero_point) * scale` por bloque de 32. El `config.json` se recorta para eliminar las secciones de visión y audio.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La build soporta pooling medio bajo la máscara de atención y genera embeddings con dimensiones reducibles (768, 512, 256 y 128), según las tablas de evaluación incluidas en la model card.

## Capacidades

- Generación de embeddings de texto para similitud de frases y búsqueda semántica.
- Extracción de características (`feature-extraction`) y tareas de `sentence-similarity`.
- Embeddings truncables a 768, 512, 256 y 128 dimensiones, lo que permite ajustar el coste de almacenamiento y búsqueda.
- Inferencia en navegador sobre CPU mediante el backend WebAssembly de onnxruntime, sin GPU.
- Compatibilidad de espacio vectorial entre esta build y la fp16: los vectores de una pueden buscarse contra los de la otra.
- Soporte de pooling medio bajo máscara de atención con longitud 1.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento para esta build (las secciones de visión y audio del modelo base se han eliminado del `config.json`).

## Casos de uso

- Búsqueda semántica en el navegador: indexar documentos del usuario en el cliente y calcular embeddings de consulta con esta build q8, sin enviar datos a un servidor ni requerir GPU. Adecuado por su tamaño de descarga (314 MB) y su ejecución sobre WebAssembly.
- Similitud de frases en aplicaciones web offline-first: comparar textos introducidos por el usuario contra una base local de frases canónicas usando similitud coseno, con vectores de 768 o 512 dimensiones.
- Deduplicación y agrupación de contenido en cliente: generar embeddings de entradas de un formulario o de un listado local y agrupar por cercanía vectorial antes de sincronizar con el backend.
- Prefiltrado de candidatos en pipelines de RAG: usar la build en el navegador para reducir un conjunto grande de documentos a los más relevantes y enviar solo esos al servicio de recuperación del servidor.
- Clasificación zero-shot ligera: comparar la representación de un texto contra descripciones de categorías precalculadas para etiquetar contenido sin entrenar un clasificador.
- Sistemas de recomendación de contenido textual: calcular similitud entre el historial de lectura del usuario y artículos candidatos, con vectores almacenados en el cliente y dimensiones reducidas a 256 o 128 para ahorrar espacio.
- Migración incremental de índices: al ser compatible el espacio vectorial con la build fp16, se puede reindexar por fases mezclando vectores de ambas builds sin romper la búsqueda.

## Benchmarks y rendimiento

La model card incluye datos de acuerdo entre esta build y la fp16 de la misma revisión, medidos el 2026-12-10 con onnxruntime 1.32.0 sobre CPU, con pooling medio bajo máscara de atención y longitud 1.

| Textos | Cantidad | Coseno medio entre vectores | Peor caso | A 0,99 o más |
|---|---|---|---|---|
| Documentos completos | 336 | 0,9999 | 0,9995 | todos |
| Preguntas | 192 | 1,0000 | 0,9998 | todos |
| Textos cortos | 840 | 0,9999 | 0,9995 | todos |

Además, ambas builds colocan el mismo documento en primera posición para el 97,9 % de las preguntas.

Recuperación, nDCG@10, con un único prompt de búsqueda por tarea:

| Tarea | Dimensiones | fp16 | Esta build |
|---|---|---|---|
| SciFact | 768 / 512 / 256 / 128 | 0,851 / 0,851 / 0,837 / 0,795 | 0,853 / 0,849 / 0,837 / 0,793 |
| ArguAna | 768 / 512 / 256 / 128 | 0,587 / 0,582 / 0,571 / 0,524 | 0,588 / 0,585 / 0,569 / 0,523 |

El autor advierte que estas cifras no reproducen las tablas publicadas del modelo base, porque estas usan un prompt por tarea y builds en precisión completa. No se incluyen resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generación, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- Inferencia en CPU mediante el backend WebAssembly de onnxruntime; no requiere GPU.
- Descarga total de 314 MB (pesos de 313,7 MB más tokenizer de 32,2 MB y ficheros de configuración).
- Ejecutable en navegadores de escritorio y móviles con soporte de WebAssembly; el coste de memoria depende del navegador y del tamaño de los lotes.
- Despliegue con transformers.js (librería declarada en la model card) y onnxruntime Web.
- La build de origen fp16 (542 MB) y fp32 también funcionan en WebAssembly; esta build q8 reduce la descarga aproximadamente un 42 % respecto a fp16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador (WASM) |
|---|---|---|---|---|---|
| Esta build (lanicorp/embeddinggemma-2-onnx-q8) | no disponible | no disponible | ONNX int8 | Apache 2.0 | Sí, corregida para onnxruntime WASM |
| onnx-community/embeddinggemma-2-ONNX (q8) | no disponible | no disponible | ONNX int8 | Apache 2.0 | No con el operador `GatherBlockQuantized` |
| onnx-community/embeddinggemma-2-ONNX (fp16) | no disponible | no disponible | ONNX fp16 | Apache 2.0 | Sí (542 MB) |
| google/embeddinggemma-2 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de parámetros, contexto ni benchmarks de generación para comparar con otras familias de modelos de embeddings; la comparación relevante es entre las distintas builds del mismo modelo base.

## Limitaciones y advertencias

- La build solo es válida dentro de un único espacio vectorial: los pesos permanecen en el mismo espacio solo con una build exacta. El autor recomienda fijar el repositorio a un commit sha completo y verificar cada fichero con los SHA-256 publicados.
- Los ficheros deben comprobarse contra la lista de hashes de la model card; cualquier variación de los pesos invalida la comparabilidad de los vectores.
- El `config.json` elimina las secciones de visión y audio, por lo que esta build solo cubre el modelo de texto.
- El modelo base es de Google; esta conversión la publica un tercero (`lanicorp`), sin descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No hay datos sobre sesgos, tasas de alucinación ni cobertura idiomática en la información disponible.
- Los benchmarks incluidos comparan esta build contra la fp16, no contra el modelo original en precisión completa con los prompts oficiales; las cifras no son directamente comparables con las tablas publicadas por Google.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio por los cambios declarados.
- El rendimiento en navegador depende del motor WebAssembly del navegador y de la memoria disponible; no se documentan límites de lote ni de longitud de secuencia.

## Enlaces

- Repositorio de esta build: https://huggingface.co/lanicorp/embeddinggemma-2-onnx-q8
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Build ONNX de origen: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Revisión de origen: `daa72c51243991dfcaf9f9137d2c573d8f7790c0`
