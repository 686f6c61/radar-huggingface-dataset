# fse/glove-wiki-gigaword-200

## Resumen

GloVe Wikipedia + Gigaword (200 dimensiones) es un conjunto de vectores de palabras preentrenados de tipo estático, distribuido en el repositorio `fse/glove-wiki-gigaword-200`. No se trata de un modelo generativo ni de un transformer: son 400.000 vectores densos de 200 dimensiones para palabras en ingles, entrenados por el Stanford NLP Group con el algoritmo GloVe sobre un corpus combinado de Wikipedia 2014 y Gigaword 5 (6.000 millones de tokens, sin distincion de mayusculas). El repositorio, mantenido por la organizacion `fse`, los redistribuye en formato gensim `KeyedVectors` para su uso con la libreria Fast Sentence Embeddings (fse).

Su relevancia actual es la de un componente clasico y ligero dentro del ecosistema de embeddings: sirve como linea base para tareas de similitud lexica y semantica, y como entrada para la construccion de embeddings de frase mediante promediado CBOW, SIF o uSIF. Ocupa solo 0,3 GB en el repositorio (320 MB de vectores en float32) y puede mapearse en memoria con `mmap`, lo que lo hace adecuado para entornos con recursos limitados.

No es un modelo conversacional ni soporta generacion de texto: es una tabla de vectores de palabras. Cualquier uso como encoder de frases requiere pasar por la API de fse 1.x (`fse<2`), ya que el repositorio no es compatible con fse 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GloVe (vectores de palabras estaticos, co-ocurrencia global con regresion de minimos cuadrados) |
| Parametros totales | 400.000 vectores x 200 dimensiones (80 millones de valores float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de secuencia; se combinan vectores de palabras a nivel de frase) |
| Tipos de cuantizacion | no disponible (vectores float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | PDDL (Public Domain Dedication and License) |
| Formato de pesos | gensim `KeyedVectors` (`.model` + `.model.vectors.npy`) |

## Arquitectura y entrenamiento

GloVe no es una red neuronal profunda secuencial, sino un metodo de factorizacion de la matriz de co-ocurrencia global de palabras. El algoritmo construye una matriz de co-ocurrencias sobre el corpus y aprende vectores de palabra y de contexto minimizando una funcion de perdida ponderada de minimos cuadrados sobre los logaritmos de las frecuencias de co-ocurrencia. Los vectores resultantes capturan relaciones semanticas y sintacticas de forma lineal (analogias del tipo "rey - hombre + mujer = reina").

El entrenamiento se realizo sobre Wikipedia 2014 y Gigaword 5, con un total de 6.000 millones de tokens, vocabulario de 400.000 palabras y sin distincion de mayusculas. No hay fases de ajuste fino con RLHF ni DPO, ni innovaciones de decodificacion: el artefacto es puramente estatico. La innovacion del repositorio es de empaquetado: la conversion al formato gensim y su integracion con fse, que permite transformar los vectores de palabra en vectores de frase mediante CBOW, SIF (Smooth Inverse Frequency) y uSIF, ademas de soportar carga mapeada en memoria con `mmap="r"`.

## Capacidades

- Representacion de palabras en ingles como vectores densos de 200 dimensiones.
- Calculo de similitud coseno entre palabras y resolucion de analogias lineales.
- Construccion de embeddings de frase a partir de vectores de palabra mediante CBOW, SIF y uSIF (a traves de fse 1.x).
- Carga eficiente en memoria mediante mapeo de ficheros (`mmap="r"`).
- Uso como caracteristica de entrada en clasificadores, clustering y sistemas de recuperacion lexica.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Linea base en tareas de similitud semantica: usar los vectores para calcular similitud coseno entre pares de palabras y establecer un suelo de referencia antes de evaluar modelos contextuales como Sentence-BERT.
- Recuperacion lexica en motores de busqueda: indexar documentos por promedio ponderado de vectores de palabra (SIF) para busquedas por similitud en corpus en ingles con recursos muy limitados.
- Clasificacion de texto ligera: generar la media de vectores de palabra de cada documento y alimentar un clasificador lineal (regresion logistica, SVM) para tareas de moderacion o etiquetado, con coste de inferencia minimo.
- Deduplicacion y clustering de titulares: agrupar noticias o titulares por similitud de embeddings de frase calculados con uSIF, aprovechando la carga en memoria mapeada para corpus grandes.
- Enriquecimiento de features en pipelines de NLP: incorporar los vectores como caracteristica adicional en modelos supervisados que ya usan otras senales, sin anadir coste de GPU.
- Prototipado y docencia: disponer de un artefacto pequeno (320 MB) y de dominio publico para explicar embeddings estaticos, analogias y tecnicas de pooling de frases sin depender de infraestructura de GPU.
- Filtrado de candidatos en sistemas de recomendacion de contenido: precalcular similitudes entre descripciones cortas en ingles para una primera fase de recuperacion barata antes de un reranker neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (no requiere GPU; los 320 MB de vectores caben en RAM o pueden mapearse en disco).
- GPU recomendadas: no aplica; cualquier CPU es suficiente. En caso de usar GPU para operaciones vectoriales masivas, una GPU consumer basica es mas que suficiente.
- Cabe en cualquier GPU consumer y en practicamente cualquier maquina: el fichero de vectores ocupa 320 MB en float32.
- Opciones de despliegue: libreria fse 1.x (`pip install "fse<2"`) con gensim; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible de forma oficial; al tratarse de operaciones de lookup y pooling, el coste dominante es el acceso a memoria y el calculo del promedio ponderado por frase.

## Comparativa con modelos similares

| Modelo | Dimension | Vocabulario | Corpus | Licencia | Formato |
|---|---|---|---|---|---|
| fse/glove-wiki-gigaword-200 | 200 | 400.000 palabras | Wikipedia 2014 + Gigaword 5 (6.000 M tokens) | PDDL | gensim `KeyedVectors` |
| GloVe 6B (otras dimensiones, Stanford) | 50, 100, 200, 300 | 400.000 palabras | Wikipedia 2014 + Gigaword 5 (6.000 M tokens) | PDDL | texto plano y binario |
| word2vec de Google News | 300 | 3 millones de palabras | Google News (100.000 M tokens) | no disponible en la informacion | binario |
| fastText (vecinos de Facebook) | 300 | no disponible en la informacion | Wikipedia y Common Crawl | MIT (fastText) | binario y texto |

La comparativa se limita a otros embeddings de palabra estaticos; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre ingles: no hay soporte para castellano ni otros idiomas.
- Vectores estaticos: una misma palabra tiene un unico vector, por lo que no desambigua polisemia ni captura contexto sintactico.
- Riesgo de sesgos: al derivarse de Wikipedia y Gigaword, hereda sesgos de genero, geograficos y culturales presentes en esos corpus; se han documentado analogias sesgadas en embeddings GloVe.
- No genera texto: no puede alucinar contenido, pero tampoco razonar ni responder preguntas.
- Vocabulario limitado a 400.000 palabras sin distincion de mayusculas; las palabras fuera de vocabulario (OOV) no tienen representacion.
- Dependencia de version: el repositorio usa la API de fse 1.x y requiere `fse<2`; con fse 2.0 hay que migrar a un encoder del catalogo clasico.
- Licencia PDDL: permite uso comercial y redistribucion, pero conviene revisar las condiciones de atribucion de la Open Data Commons para usos derivados.
- En produccion, los embeddings de frase derivados por promediado CBOW/SIF son una linea base; para calidad semantica actual es preferible un encoder contextual, a costa de mucho mayor coste computacional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fse/glove-wiki-gigaword-200
- Proyecto GloVe (Stanford NLP): https://nlp.stanford.edu/projects/glove/
- Paper de GloVe (Pennington, Socher y Manning, 2014): https://nlp.stanford.edu/pubs/glove.pdf
- Fast Sentence Embeddings (GitHub): https://github.com/oborchers/Fast_Sentence_Embeddings
- Catalogo de modelos clasicos de fse: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/models.md
- Guia de migracion desde fse 1.x: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/migrating-from-1x.md
- Licencia PDDL (Open Data Commons): https://opendatacommons.org/licenses/pddl/
- Documentacion de gensim: https://radimrehurek.com/gensim/
