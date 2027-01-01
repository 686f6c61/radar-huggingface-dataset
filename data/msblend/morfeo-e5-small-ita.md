# msblend/morfeo-e5-small-ita

## Resumen

MORFEO-e5-small-ita es un modelo de embeddings de frases en italiano desarrollado por Michele Sblendorio (usuario msblend) a partir de `intfloat/multilingual-e5-small`. Su particularidad es que sustituye el tokenizador de subpalabras por MORFEO (MORphological FEatures, One word per position): cada palabra sintactica ocupa una posicion y su vector se compone como suma de un embedding de lema y embeddings de categoria gramatical, rasgos morfologicos y capitalizacion. Los cliticos reciben posiciones propias (por ejemplo, *darglielo* se descompone en *dar* + *glie* + *lo*).

El modelo conserva intacto el cuerpo de E5 y solo reentrena la tabla de entrada (12,3 M de parametros) mediante destilacion de embeddings de frase y estados a nivel de palabra del modelo original, sobre 50 millones de palabras de Wikipedia en italiano. Cuenta con 33,8 M de parametros, 384 dimensiones y produce vectores normalizados.

Su relevancia radica en la comparativa con el modelo base: iguala la calidad en similitud semantica de frases (STS-B italiano: 78,07 frente a 78,22) con una representacion linguistica explicitamente morfologica y sin tokenizador de subpalabras, lo que abre la puerta a analisis mas interpretables. No obstante, el propio autor advierte de que su rendimiento en recuperacion (MRR@10 de 18,28 frente a 25,61) es claramente inferior, por lo que no esta pensado para busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), con tabla de entrada MORFEO en lugar de tokenizador de subpalabras |
| Parametros totales | 33.808.896 (33,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 posiciones (unas 400 palabras); textos mas largos se dividen en ventanas cuyos vectores se promedian |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 para pesos y codigo; tabla y vocabulario de lemas (`morfeo-v2.json`) bajo CC BY-SA 4.0; E5 original bajo MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 (vectores normalizados) |
| Modelo base | intfloat/multilingual-e5-small |
| Tipo de tarea | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT de `multilingual-e5-small`, cuyo cuerpo se mantiene sin cambios. La unica modificacion es la tabla de entrada: en lugar de la tabla de 250.000 tokens de subpalabras del modelo original, se emplea una tabla MORFEO precompilada con un encoder en Rust, de modo que no se necesita analizador morfologico en inferencia. Cada palabra sintactica ocupa una posicion y su vector es la suma de un embedding de lema, embeddings de categoria gramatical, rasgos morfologicos y capitalizacion.

El entrenamiento se limito a la tabla de entrada (12,3 M de parametros), mediante destilacion de los embeddings de frase y de los estados a nivel de palabra del modelo E5 original, sobre un corpus de 50 millones de palabras de Wikipedia en italiano. El propio autor indica que la tabla aproxima el analisis de Stanza y hereda sus errores, y que los homografos se resuelven unicamente a partir del token adyacente. El repositorio incluye la seed 0 de un experimento con 3 seeds; segun la model card, no es la de mejor puntuacion.

## Capacidades

- Generacion de embeddings de frases en italiano para tareas de similitud semantica (pipeline `sentence-similarity`).
- Representacion morfologica explicita del texto: lema, categoria gramatical, rasgos morfologicos y capitalizacion por posicion.
- Segmentacion de cliticos en posiciones independientes.
- Vectores normalizados de 384 dimensiones, comparables mediante similitud coseno.
- Procesamiento de textos largos mediante division en ventanas de 510 posiciones y promediado de vectores (no evaluado en textos largos, segun el autor).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modelo es solo italiano.
- Capacidades especiales adicionales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Similitud semantica entre frases italianas: es el uso previsto por el autor. Permite puntuar pares de frases, deduplicar documentos o agrupar consultas por cercania semantica con vectores de 384 dimensiones.
- Deteccion de parafrasis y duplicados: con STS-B italiano en 78,07 (Spearman x 100), el modelo puntua de forma comparable al E5 original en pares de frases, lo que permite filtrar contenidos duplicados en corpus italianos.
- Analisis morfologico asistido por embeddings: al exponer lemas y rasgos morfologicos por posicion, permite construir representaciones de frases utiles en tareas linguisticas y de analisis de texto en italiano.
- Clustering de documentos italianos: los vectores normalizados de 384 dimensiones admiten agrupaciones (por ejemplo, k-means) sobre articulos o resenas en italiano sin necesidad de tokenizador de subpalabras.
- Sistemas de recomendacion basada en texto: comparar descripciones de productos o articulos italianos por similitud coseno, con la advertencia de que el rendimiento en recuperacion es inferior al del modelo base.
- Clasificacion por similitud a prototipos: clasificar textos en categorias predefinidas comparando cada embedding contra embeddings prototipo de cada categoria, ventaja util cuando no hay datos etiquetados para entrenar un clasificador.

## Benchmarks y rendimiento

| Modelo | STS-B italiano, test (Spearman x 100) | MRR@10, dev de mMARCO italiano (reranking de top 100 de BM25) |
|---|---|---|
| multilingual-e5-small | 78,22 | **25,61** |
| MORFEO-e5-small-ita | 78,07 | 18,28 |

Segun la model card, la cifra de MORFEO corresponde al promedio de 3 seeds; el repositorio contiene la seed 0 (STS-B 78,0 y MRR@10 18,2), que no es la de mejor puntuacion. El autor atribuye parte de la caida en recuperacion a que la entrada MORFEO no usa los prefijos "query:" y "passage:". No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,8 M de parametros en float32 el modelo ocupa aproximadamente 135 MB de pesos, cifra coherente con un repositorio de 0,3 GB.
- GPU recomendadas: no disponible; por tamano, cabe en cualquier GPU consumer moderna y tambien en CPU.
- Cabe en GPU consumer: si; por tamano cabe en practicamente cualquier GPU consumer, aunque el autor no publica recomendaciones especificas.
- Despliegue: el modelo no carga con `AutoModel` ni `SentenceTransformer`; requiere descargar el repositorio (por ejemplo, con `snapshot_download`) y construir el encoder en Rust desde `https://github.com/msblendorio/morfeo#subdirectory=morfeo-rs`, junto con `torch`, `transformers`, `safetensors` y `huggingface_hub`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | STS-B italiano (Spearman x 100) | MRR@10 en mMARCO italiano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MORFEO-e5-small-ita | 33,8 M | 510 posiciones | 78,07 | 18,28 | Apache 2.0 (pesos y codigo) + CC BY-SA 4.0 (tabla) | Hugging Face, con encoder en Rust |
| intfloat/multilingual-e5-small | no disponible en la informacion (modelo base; tabla de entrada de 250.000 tokens) | no disponible en la informacion | 78,22 | 25,61 | MIT (segundo el repo de MORFEO) | Hugging Face, carga con `AutoModel`/`SentenceTransformer` |
| Otros modelos de embeddings para italiano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo italiano. No hay soporte documentado para otros idiomas.
- El STS-B italiano empleado esta traducido automaticamente, segun la model card.
- La tabla MORFEO aproxima el analisis de Stanza y hereda sus errores; los homografos se resuelven solo con el token adyacente.
- En Word-in-Context italiano la precision es ligeramente inferior a la del modelo original, porque los lemas pueden fusionar acepciones.
- El rendimiento en recuperacion es claramente inferior al del modelo base: el autor recomienda usar el modelo original para busqueda.
- No se deben anadir los prefijos "query:" ni "passage:", a diferencia de E5. Las similitudes coseno se concentran en un rango alto, por lo que deben compararse entre si en lugar de contra un umbral fijo.
- Textos de mas de 510 posiciones (unas 400 palabras) se dividen en ventanas y se promedian sus vectores; este comportamiento no se ha evaluado en textos largos.
- La licencia de la tabla (`morfeo-v2.json`, CC BY-SA 4.0) incluye analisis de pasajes de entrenamiento de mMARCO italiano (sin texto de los pasajes). mMARCO deriva de MS MARCO, cuyos terminos restringen los datos a investigacion no comercial, y los modelos de Stanza italianos se entrenaron con treebanks de licencia no comercial: conviene revisar `NOTICE` antes de un uso comercial.
- El modelo no carga con `AutoModel` ni con `SentenceTransformer` y exige compilar la extension Rust, lo que anade friccion al despliegue.
- No hay descargas ni likes registrados en el momento de la consulta (0 y 0), por lo que la validacion comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msblend/morfeo-e5-small-ita
- Repositorio de MORFEO: https://github.com/msblendorio/morfeo
- Extension Rust del encoder: https://github.com/msblendorio/morfeo#subdirectory=morfeo-rs
- Modelo base intfloat/multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Aviso de licencias y atribuciones: https://huggingface.co/msblend/morfeo-e5-small-ita/blob/main/NOTICE
- Toolchain de Rust (requisito de compilacion): https://rustup.rs
