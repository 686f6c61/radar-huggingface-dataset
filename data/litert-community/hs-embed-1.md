# litert-community/hs-embed-1

## Resumen

hs-embed-1 es un modelo de embeddings de texto desarrollado por hindsight-ai y redistribuido por la comunidad litert-community en formato LiteRT/TFLite para su uso en dispositivos. Convierte cada texto en un vector de 384 dimensiones numericas, de modo que la similitud coseno entre dos vectores mide la cercania semantica entre los textos originales, incluso cuando estan en idiomas distintos.

La version publicada por litert-community esta cuantizada y empaquetada como archivo TFLite (`hs_embed_1_multi_fp16_int8emb.tflite`, 130,7 MB), pensada para ejecutarse en CPU de moviles Android, portatiles y equipos de escritorio mediante `ai-edge-litert`. Sustituye a cuatro archivos CPU anteriores (517,8 MB en total) y reduce la latencia a 1,6 ms para un texto de 10 tokens en un Mac M4 Max y a 2,0-2,4 ms para textos de hasta 16 tokens en un Snapdragon Galaxy S26.

Su relevancia actual reside en la busqueda semantica offline y en despliegues de edge computing: el modelo no requiere conexion a internet, cabe en un repositorio de 2,5 GB y dispone de 8 idiomas soportados (ingles, castellano, frances, aleman, portugues, japones, coreano y chino) con salida fija de 384 dimensiones compatible con indices vectoriales como FAISS, Qdrant o Pinecone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia de modelos de embeddings; detalles de capas y dimensiones no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas multiples de 16, 32, 64, 128, 256 y 512 tokens via firmas TFLite (L16 a L512) |
| Tipos de cuantizacion | fp16 con embeddings int8 (`multi_fp16_int8emb`) |
| Idiomas soportados | Ingles, castellano, frances, aleman, portugues, japones, coreano y chino |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT); el tokenizer se distribuye como `tokenizer.json` |
| Dimensiones del embedding | 384 numeros por texto |
| Tamano del archivo de modelo | 130,7 MB |
| Tamano del repositorio | 2,5 GB |
| Libreria requerida | `ai-edge-litert==2.5.0` (Python), `ai-edge-litert` 2.5.0 y Kotlin 2.3+ (Android) |

## Arquitectura y entrenamiento

El modelo es un encoder de texto de tipo transformer orientado a generar representaciones vectoriales densas de 384 dimensiones. La version LiteRT expone varias firmas con ventanas fijas (`L16`, `32`, `64`, `128`, `256`, `512`) de modo que el runtime selecciona dinamicamente la firma mas pequena que encaje con el numero de tokens del texto de entrada, incluyendo los tokens de inicio y fin. Esta estrategia de ventanas fijas evita el coste de recompilacion de grafos en dispositivos Android y reduce la latencia en textos cortos.

La cuantizacion combina pesos en fp16 con embeddings en int8, lo que reduce el tamaño a 130,7 MB manteniendo la salida de 384 dimensiones con calidad equivalente en similitud coseno: sobre el ejemplo de la documentacion, la similitud coseno con `L` en CPU coincide con la de los archivos anteriores. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO para el modelo base `hindsight-ai/hs-embed-1`. La version comunitaria no ha sido reentrenada; es una conversion y cuantizacion del modelo original.

## Capacidades

- Generacion de embeddings de 384 dimensiones para similitud coseno entre frases, parrafos y documentos.
- Busqueda semantica multilingue: recuperacion de pasajes en un idioma usando una consulta en otro de los 8 idiomas soportados.
- Seleccion en cascada con re-ranking: combinacion opcional con `litert-community/hs-rerank-1` para recalcular con probabilidades de relevancia los hasta 20 mejores pasajes obtenidos por similitud coseno.
- Ejecucion offline: una vez descargados los archivos no se requiere conexion ni servicio remoto.
- Integracion en Android mediante `com.google.ai.edge.litert:litert:2.5.0`, con soporte de aceleracion por CPU en la nueva version de archivo unico y por GPU/NPU en los archivos antiguos.
- API en Python (`embed`, `embed_many` y `search`) que devuelve arrays de NumPy.
- Soporte de tokenizacion personalizada mediante `tokenizer.json` y la clase `SearchTokenizer` en Kotlin.
- No incluye generacion de texto, razonamiento, codigo, vision ni audio: es exclusivamente un modelo de representacion.

## Casos de uso

- **Busqueda semantica offline en aplicaciones Android**: integrar `Embedder` y `SearchTokenizer` en una app Kotlin para permitir consultas en lenguaje natural sobre notas o documentos almacenados localmente, con una latencia de 2,0-2,4 ms por texto de hasta 16 tokens en un Snapdragon Galaxy S26.
- **Indice documental personal en escritorio**: generar embeddings de todos los pasajes de una coleccion de archivos UTF-8 (separados por lineas en blanco) y permitir consultas como "When does the ferry leave?", con un tiempo de 1,6 ms por texto de 10 tokens en un Mac M4 Max.
- **Recuperacion en pipelines RAG de bajo coste**: usar hs-embed-1 como embedder inicial y `hs-rerank-1` como re-ranker acotado a los 20 mejores candidatos por similitud coseno, sin salir del dispositivo ni depender de APIs de terceros.
- **Clasificacion y deduplicacion de contenidos**: aprovechar las 384 dimensiones para agrupar pasajes similares (por ejemplo, noticias o tickets de soporte en castellano e ingles) mediante umbrales de similitud coseno y clustering.
- **Procesado por lotes en entornos embebidos**: emplear `embed(texts)` desde Python para vectorizar grandes colecciones en CPU con dos hilos sin GPU, guardando los vectores y reutilizandolos en consultas posteriores.
- **Sistemas de recomendacion basados en texto**: calcular la similitud entre perfiles o descripciones cortas de usuario e items en aplicaciones multilingues sin conexion.
- **Buscador de documentacion tecnica multilingue**: indexar manuales en castellano, ingles, aleman y frances y consultar en cualquiera de los ocho idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, MTEB, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son latencias medidas de inferencia:

| Escenario | Texto | Version actual | Version anterior |
|---|---|---|---|
| CPU Mac M4 Max | 10 tokens | 1,6 ms | 3,6 ms |
| CPU Snapdragon Galaxy S26 | <= 16 tokens | 2,0-2,4 ms | 3,9-4,6 ms |

Ademas, el ejemplo de la documentacion reporta similitud coseno de 0,806701 para la frase relevante ("The ferry leaves at noon.") y de 0,277354 para una frase no relevante ("The library is closed.") frente a la consulta "When does the ferry leave?".

## Requisitos de hardware

- VRAM/RAM: el archivo TFLite ocupa 130,7 MB en disco; en memoria el modelo compilado mas el tokenizer cabe en una fraccion de gigabyte, apto para moviles Android.
- GPU recomendadas: no se especifican; la nueva version de archivo unico esta pensada para CPU. Para GPU o NPU hay que usar los archivos antiguos descritos en la model card.
- Caben en GPU de consumo (RTX 4090, portatiles con GPU integrada) con holgura, aunque el caso principal de uso es CPU; no hay datos de rendimiento en GPU para esta version.
- Opciones de despliegue: `ai-edge-litert` 2.5.0 en Python (Linux y macOS) y en Android; tambien es interoperable con el runtime LiteRT para Kotlin (`CompiledModel`, `Accelerator.CPU`).
- Latencia estimada: 1,6 ms por texto de 10 tokens en CPU de Mac M4 Max; 2,0-2,4 ms por texto de hasta 16 tokens en CPU de Snapdragon Galaxy S26, con cuatro hilos en Android y dos hilos en Python.
- El tokenizador tarda aproximadamente un segundo en cargar `tokenizer.json` en un Pixel 11 Pro; conviene mantener la instancia viva.

## Comparativa con modelos similares

| Modelo | Dimensiones | Longitud de contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| litert-community/hs-embed-1 | 384 | 512 tokens (ventanas 16-512) | 8 | MIT | TFLite | Conversion cuantizada de hindsight-ai/hs-embed-1 |
| hindsight-ai/hs-embed-1 | 384 | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva la version LiteRT |
| litert-community/hs-rerank-1 | no disponible | no disponible | no disponible | no disponible | TFLite | Re-ranker complementario del mismo autor comunitario |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No se han publicado datos de sesgos demograficos o linguisticos; cualquier uso en produccion con poblaciones diversas debe validarse empiricamente.
- Riesgo de alucinacion bajo en su tarea (representacion vectorial), pero las similitudes coseno no garantizan relevancia factual: un pasaje puede tener similitud alta sin responder a la consulta, motivo por el que se recomienda el re-ranker.
- La ventana maxima es de 512 tokens por pasaje; los textos mas largos deben dividirse en fragmentos separados por lineas en blanco.
- La nueva version de archivo unico no funciona con GPU/NPU; para aceleracion por hardware hay que usar los archivos antiguos de la model card.
- Requiere `ai-edge-litert==2.5.0` y `tokenizers==0.23.3`; en Android, Kotlin 2.3 o posterior, o compilar con `-Xskip-metadata-version-check` en Kotlin 2.2.
- En Android, ni `SearchTokenizer` ni `Embedder` leen desde `assets`: hay que copiar modelo y tokenizer a `context.filesDir`.
- La carga del tokenizer cuesta aproximadamente un segundo por primera vez; si se recrea en cada peticion se penaliza la latencia.
- La licencia MIT del artefacto puede no reflejar la del modelo base si este tuviera condiciones adicionales; debe verificarse antes de uso comercial.
- Despues de cambiar archivos de modelo en Python es necesario reiniciar el interprete porque el script mantiene los modelos en memoria.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/hs-embed-1
- Modelo base: https://huggingface.co/hindsight-ai/hs-embed-1/tree/cfb6c7d6bfd0ed423be7ebde16d035084ff06fe7
- Re-ranker complementario: https://huggingface.co/litert-community/hs-rerank-1
- Tokenizador Kotlin (`SearchTokenizer.kt`): https://github.com/john-rocky/LiteRT-Models/blob/main/hs_embed_search/app/src/main/java/com/johnrocky/documentsearch/SearchTokenizer.kt
