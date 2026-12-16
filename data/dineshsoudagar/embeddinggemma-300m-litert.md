# Dineshsoudagar/embeddinggemma-300m-litert

## Resumen

`Dineshsoudagar/embeddinggemma-300m-litert` es una réplica sin modificaciones de dos artefactos del repositorio `litert-community/embeddinggemma-300m` (revisión `459f1d37`), a su vez derivado de `google/embeddinggemma-300m`. Se trata de un modelo de embeddings de frases (pipeline `sentence-similarity`) con 300 millones de parámetros, exportado en formato LiteRT/TFLite para inferencia en dispositivo, con una ventana fija de 512 tokens de entrada y una salida de vector denso de 768 dimensiones.

El autor lo publica como dependencia de la aplicación Android Pocket LLM, donde se emplea para búsqueda semántica de documentos local. No aporta pesos nuevos ni ajuste fino: el repositorio contiene únicamente el binario TFLite en precisión mixta (179.132.472 bytes) y el tokenizador SentencePiece (4.683.319 bytes), con hashes SHA-256 documentados en la model card.

Su relevancia es operativa más que algorítmica: permite reproducir un entorno de búsqueda vectorial offline en Android con verificación de integridad por hash, sin depender del repositorio original. El modelo base es de Google y la licencia es Gemma, con las restricciones de uso que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings de frases (base `google/embeddinggemma-300m`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 300M (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada fija: `bos` + texto + `eos`, rellenada con 0) |
| Tipos de cuantizacion | Binario TFLite en precision mixta (`mixed-precision.tflite`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | TFLite / LiteRT (`embeddinggemma-300M_seq512_mixed-precision.tflite`) + `sentencepiece.model` |
| Dimension de salida | 768 floats |
| Tamano del repositorio | 0,2 GB |
| Libreria | `litert` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. Por la información disponible se sabe que es un encoder de frases de 300 millones de parámetros que produce embeddings de 768 dimensiones a partir de entradas de exactamente 512 tokens int32, con formato `bos` + texto + `eos` y relleno con el token 0. La exportación a LiteRT se realiza en precisión mixta, lo que reduce el tamaño del artefacto a unos 179 MB frente a los ~600 MB que ocuparían 300M parámetros en FP16.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de ajuste (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas del export LiteRT más allá del propio formato y la precisión mixta. Los dos ficheros incluidos son copias byte a byte de la revisión `459f1d37` de `litert-community/embeddinggemma-300m`, verificables mediante los SHA-256 listados en la model card.

## Capacidades

- Generación de embeddings de frases para similitud semántica (`pipeline_tag: sentence-similarity`).
- Búsqueda semántica y recuperación de documentos mediante comparación de vectores de 768 dimensiones.
- Inferencia en dispositivo (on-device) sobre Android mediante LiteRT/TFLite, sin conexión a red.
- Tokenización integrada con SentencePiece (`sentencepiece.model`).
- Entrada de longitud fija de 512 tokens, adecuada para fragmentos de documento de tamaño medio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido; el modelo es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica de documentos en Android: la aplicación Pocket LLM usa este artefacto para indexar y recuperar fragmentos de documentos localmente; el modelo convierte cada fragmento de hasta 512 tokens en un vector de 768 dimensiones que se compara por similitud coseno contra la consulta del usuario.
- Clasificación y agrupamiento de textos cortos en el dispositivo: al generar embeddings de 768 dimensiones se pueden aplicar k-means o clasificadores ligeros para etiquetar notas, correos o registros sin enviar datos a la nube.
- Deduplicación de contenido: comparar embeddings de entradas de una base de datos local permite detectar documentos casi idénticos por encima de un umbral de similitud, útil en gestores de notas o historiales.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperación en un dispositivo antes de invocar a un LLM remoto, reduciendo el número de fragmentos enviados y el coste de tokens.
- Recomendación de contenido offline: indexar artículos o entradas de un lector y sugerir lecturas relacionadas calculando vecinos más cercanos sobre los embeddings almacenados.
- Verificación de integridad en despliegues móviles: al incluir hashes SHA-256 de ambos ficheros, el equipo de la app puede comprobar en tiempo de empaquetado que el binario TFLite y el tokenizador no han sido alterados antes de distribuirlos.
- Búsqueda multilingüe (si el modelo base la soporta): no hay confirmación en la información disponible sobre los idiomas cubiertos, por lo que este caso queda sujeto a verificación con el modelo base de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@k, nDCG), ni de similitud semántica (MTEB, STS), ni latencias medidas en dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto TFLite en precisión mixta ocupa 179.132.472 bytes (~171 MiB); el tokenizador añade 4.683.319 bytes (~4,5 MiB). El pico de memoria durante la inferencia no está documentado en la información disponible.
- GPU recomendadas: no disponible; el formato LiteRT/TFLite está orientado a aceleradores móviles (GPU móvil, NPU o CPU con XNNPACK) más que a GPU de servidor.
- Cabe en GPU de consumo: sí, por tamaño (un modelo de 300M parámetros en precisión mixta es viable en cualquier GPU consumer con varios GB de VRAM), aunque el runtime objetivo es Android/LiteRT y no se documenta soporte para CUDA.
- Opciones de despliegue: LiteRT / TensorFlow Lite en Android (caso de uso declarado); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son runtimes de este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Dineshsoudagar/embeddinggemma-300m-litert` (este) | 300M | 512 tokens | 768 | TFLite / LiteRT + SentencePiece | Gemma Terms of Use | Hugging Face, 0 descargas, 0 likes |
| `litert-community/embeddinggemma-300m` | 300M | 512 tokens (revision `459f1d37`) | 768 | TFLite / LiteRT | Gemma Terms of Use | Hugging Face (repositorio origen) |
| `google/embeddinggemma-300m` | 300M | No disponible | 768 (segun export) | Pesos originales de Google (formato no detallado) | Gemma Terms of Use | Hugging Face (modelo base) |

Los tres comparten pesos y licencia; la diferencia es el formato de distribución y el mantenimiento. Este repositorio solo añade hashes verificables y una copia estable para la app Pocket LLM.

## Limitaciones y advertencias

- Entrada de longitud fija de 512 tokens: los textos más largos deben fragmentarse antes de la inferencia; no hay pooling documentado más allá del formato `bos` + texto + `eos` con relleno de ceros.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; cualquier expectativa de ese tipo es un error de uso.
- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; conviene revisar ambas antes de un despliegue comercial.
- Este repositorio no está afiliado ni respaldado por Google; Gemma es una marca de Google LLC, según indica la propia model card.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-16: sin señales de mantenimiento ni comunidad; para producción conviene referenciar el repositorio origen `litert-community/embeddinggemma-300m` o `google/embeddinggemma-300m`.
- No se documentan sesgos conocidos, tasas de alucinación (no aplica a un encoder) ni idiomas soportados; estos datos deben consultarse en la documentación del modelo base de Google.
- El binario está en precisión mixta: no hay garantía de que la calidad de los embeddings coincida exactamente con la de los pesos originales en mayor precisión, y no se aportan métricas que lo verifiquen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dineshsoudagar/embeddinggemma-300m-litert
- Repositorio origen LiteRT: https://huggingface.co/litert-community/embeddinggemma-300m
- Modelo base de Google: https://huggingface.co/google/embeddinggemma-300m
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
