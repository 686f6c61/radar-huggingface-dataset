# fse/glove-twitter-25

## Resumen

GloVe Twitter (25 dimensiones) es un conjunto de vectores de palabras preentrenados con el algoritmo GloVe (Global Vectors for Word Representation) sobre 2.000 millones de tuits, lo que equivale a unos 27.000 millones de tokens. Lo publicó originalmente el Stanford NLP Group (Pennington, Socher y Manning, 2014) y el repositorio `fse/glove-twitter-25` lo redistribuye en formato gensim `KeyedVectors` para integrarse con la librería fse (Fast Sentence Embeddings).

No es un modelo generativo ni un transformer: es una tabla de embeddings estáticos de 25 dimensiones para 1.193.514 palabras y tokens, sin distinción de mayúsculas y minúsculas. Su relevancia actual es acotada: sirve como componente ligero para construir representaciones de frases mediante promediado CBOW, SIF o uSIF dentro de pipelines de fse, y como recurso de bajo coste para tareas de similitud léxica o clasificación de texto en inglés informal.

El repositorio ocupa 0,2 GB y el fichero de vectores en sí son 119 MB en float32. La licencia es PDDL (Public Domain Dedication and License), lo que permite uso comercial sin restricciones. La librería asociada es fse 1.x, y el autor advierte que requiere `fse<2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GloVe (embeddings estáticos de palabras, no neuronal) |
| Parametros totales | 1.193.514 vectores × 25 dimensiones (29.837.850 valores float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; representa palabras individuales) |
| Tipos de cuantizacion | float32 (formato original); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | PDDL (Public Domain Dedication and License) |
| Formato de pesos | gensim `KeyedVectors` (`.model` + `.model.vectors.npy`) |

## Arquitectura y entrenamiento

GloVe es un método de factorización de matrices de coocurrencia globales. El modelo entrena representaciones vectoriales minimizando la diferencia entre el producto escalar de dos vectores y el logaritmo de su frecuencia de coaparición, ponderado por una función que atenúa los pares muy frecuentes y muy raros. En esta variante concreta los vectores se entrenaron sobre 2.000 millones de tuits (27.000 millones de tokens) con vocabulario de 1.193.514 entradas y sin normalización de mayúsculas.

La dimensión es de 25, la más pequeña de la familia GloVe Twitter (que también ofrece 50, 100 y 200 dimensiones). No hay RLHF, DPO ni ajuste por instrucciones: es un recurso de embeddings estáticos. La innovación del empaquetado en este repositorio es la integración con fse, que convierte vectores de palabras en vectores de frases mediante CBOW averaging, SIF (smooth inverse frequency) y uSIF, y permite cargar los vectores con `mmap="r"` para no residentes en RAM.

## Capacidades

- Representación vectorial de palabras individuales en inglés (25 dimensiones por token).
- Construcción de embeddings de frases mediante CBOW averaging, SIF y uSIF a través de fse.
- Cálculo de similitud semántica y léxica entre palabras y frases cortas.
- Carga con memory-mapping (`Vectors.from_pretrained("glove-twitter-25", mmap="r")`) para reducir consumo de RAM.
- Entrenamiento de los pesos SIF sobre un corpus de frases (`model.train(sentences)`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No tiene modo thinking ni capacidades multimodales.
- Cobertura de vocabulario orientada a registro informal de Twitter (jerga, abreviaturas, errores ortográficos frecuentes).

## Casos de uso

- Clasificación de texto en inglés informal: usar los vectores de palabras como features de entrada en un clasificador (regresión logística, SVM) para detectar spam, toxicidad o sentimiento en tuits, aprovechando que el vocabulario incluye jerga y abreviaturas de Twitter.
- Similitud semántica de frases cortas: construir embeddings SIF con fse y calcular similitud coseno para deduplicación de titulares o agrupación de mensajes en inglés.
- Búsqueda léxica de bajo coste: indexar 1,19 millones de tokens en 119 MB y resolver consultas por vecindad de vectores en entornos con restricciones de memoria o sin GPU.
- Baseline para experimentos de NLP: servir como referencia rápida y reproducible en la comparación de codificadores de frases más pesados dentro del benchmark STS de fse.
- Análisis de redes sociales: agrupar términos y hashtags por proximidad semántica en corpus históricos de Twitter en inglés.
- Sistemas embebidos o edge: desplegar un modelo de embeddings de 119 MB en dispositivos con poca RAM gracias a la carga con memory-mapping.
- Preprocesado en pipelines de recuperación: generar representaciones iniciales de documentos cortos antes de un reranking con un modelo transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al benchmark STS de los conjuntos de vectores de la organización fse en el repositorio de GitHub, pero no incluye cifras concretas para esta variante de 25 dimensiones.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (no requiere GPU; los vectores ocupan 119 MB en float32).
- RAM: unos 119 MB si se cargan completos; con `mmap="r"` solo se pagina la parte consultada.
- GPU recomendadas: no aplica; la carga y la búsqueda por similitud funcionan en CPU.
- Cabe en cualquier GPU de consumo y en sistemas sin GPU.
- Opciones de despliegue: librería fse (`fse<2`) sobre gensim; también puede cargarse directamente con gensim `KeyedVectors` y usarse con NumPy o FAISS para búsqueda por vecinos.
- Latencia y throughput: no disponibles en la información proporcionada; al ser operaciones de producto escalar sobre 25 dimensiones, el coste por consulta es mínimo.

## Comparativa con modelos similares

| Modelo | Dimensiones | Vocabulario | Corpus | Licencia | Formato |
|---|---|---|---|---|---|
| fse/glove-twitter-25 | 25 | 1.193.514 | 2.000 M tuits (27.000 M tokens) | PDDL | gensim KeyedVectors |
| GloVe Twitter 50d (Stanford) | 50 | 1.193.514 | 2.000 M tuits | PDDL | texto plano |
| GloVe Twitter 100d (Stanford) | 100 | 1.193.514 | 2.000 M tuits | PDDL | texto plano |
| GloVe Twitter 200d (Stanford) | 200 | 1.193.514 | 2.000 M tuits | PDDL | texto plano |

Las variantes de 50, 100 y 200 dimensiones del mismo corpus ofrecen mayor capacidad de representación a cambio de más memoria (hasta 8 veces más en la de 200). Para tareas que requieran capturar matices semánticos finos conviene una dimensión mayor; la de 25 es la opción más ligera. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Son embeddings estáticos: una palabra tiene un único vector, sin desambiguación según contexto (polisemia no resuelta).
- Solo inglés y registro de Twitter de la década de 2010; el vocabulario y las frecuencias pueden estar desactualizados respecto al uso actual.
- No es un modelo generativo ni un transformer: no puede usarse para chat, razonamiento, código ni tool calling.
- La dimensión de 25 es muy baja y limita la expresividad semántica frente a variantes de 100 o 200 dimensiones.
- La librería fse 1.x está en mantenimiento; el autor recomienda migrar a fse 2.0 con codificadores terminados para nuevos proyectos.
- Riesgo de sesgos heredados del corpus de Twitter: sobrerrepresentación de determinados registros, jerga y comunidades, con posibles sesgos demográficos y de opinión.
- La licencia PDDL permite uso comercial sin restricciones, pero conviene verificar la procedencia de los tuits originales si se redistribuyen derivados.
- El repositorio no documenta métricas de calidad ni evaluaciones de sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fse/glove-twitter-25
- Página oficial de GloVe (Stanford NLP): https://nlp.stanford.edu/projects/glove/
- Paper GloVe: https://nlp.stanford.edu/pubs/glove.pdf
- Repositorio de fse: https://github.com/oborchers/Fast_Sentence_Embeddings
- Catálogo de modelos clásicos de fse 2.0: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/models.md
- Guía de migración de fse 1.x a 2.0: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/migrating-from-1x.md
- Licencia PDDL: https://opendatacommons.org/licenses/pddl/
- Documentación de gensim: https://radimrehurek.com/gensim/
- Perfil del mantenedor: https://www.drborchers.com/
