# inuchntUwU/kotobazan-wiki-1m-tuned

## Resumen

`kotobazan-wiki-1m-tuned` es un modelo de embeddings de palabras (word2vec) para japones, desarrollado por el usuario `inuchntUwU` para su bot de juegos de palabras en Discord llamado kotobazan. No es un modelo de lenguaje generativo, sino un espacio vectorial de 300 dimensiones entrenado con gensim Word2Vec (skip-gram) sobre los primeros 1.000.000 de articulos de la Wikipedia en japones (version `20231101.ja`).

El modelo resuelve el problema de la aritmetica de palabras y la busqueda de vecinos semanticos en japones: dado un termino, permite calcular analogias (A - B + C) y recuperar los terminos mas cercanos en el espacio vectorial. Su relevancia es practica para aplicaciones ligeras de procesamiento de lenguaje natural en japones que no requieren un LLM, con un coste de inferencia minimo (simples operaciones de producto escalar sobre matrices de 300 dimensiones).

El repositorio ocupa 0,5 GB e incluye el vocabulario completo en formato gensim `KeyedVectors` (312.970 palabras) y una matriz precomputada de 50.000 sustantivos comunes en `float32`, lista para usar directamente en el bot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Word2Vec skip-gram (gensim) |
| Parametros totales | 312.970 palabras x 300 dimensiones (vectores de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos en `float32`; L2 normalizados) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | gensim `KeyedVectors` (`wiki_ja.kv`), NumPy `.npy` (`matrix.npy`), JSON (`words.json`, `nouns.json`, `meta.json`) |

## Arquitectura y entrenamiento

Modelo de embeddings estaticos basado en Word2Vec con arquitectura skip-gram, 300 dimensiones, `min_count` 10, ventana de contexto 10, 15 muestras negativas y 10 epocas, entrenado con 15 workers en 3 horas y 7 minutos. El corpus de entrenamiento son 34.495.581 frases extraidas de los primeros 1.000.000 de articulos de la Wikipedia japonesa (`wikimedia/wikipedia`, configuracion `20231101.ja`), con 10.000 caracteres por articulo.

La tokenizacion se realizo con SudachiPy en modo C usando `normalized_form()`, conservando solo sustantivos, verbos y adjetivos (se excluyeron numerales, nombres propios y pronombres). Se eliminaron palabras funcionales y 123 frases formulaicas de enciclopedia mediante una stoplist. El resultado son 312.970 palabras en el vocabulario, de las cuales se extrajeron 50.000 sustantivos comunes ordenados por frecuencia para la matriz del bot. No se aplicaron tecnicas de RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Representacion vectorial de palabras japonesas en 300 dimensiones (L2 normalizadas).
- Busqueda de vecinos mas cercanos (`most_similar`) y similitud coseno entre terminos.
- Aritmetica de palabras: analogias y operaciones de suma y resta de vectores.
- Extraccion de subconjuntos lexicos (por ejemplo, palabras compuestas de dos kanjis en el proyecto hermano `kotobazan-kanji2`).
- Uso directo como matriz NumPy (`matrix.npy`) sin dependencia de gensim en tiempo de inferencia.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Bot de juegos de palabras en Discord: el proyecto original usa `words.json` y `matrix.npy` para proponer analogias y terminos asociados en partidas de "kotobazan", con inferencia en milisegundos al ser una simple multiplicacion de matrices.
- Similitud lexica en japones: calcular los terminos mas cercanos a una palabra para construir glosarios, tesauros o sistemas de recomendacion de vocabulario.
- Aritmetica de palabras para aplicaciones educativas: generar ejercicios del tipo "rey - hombre + mujer" adaptados al japones con las analogias evaluadas en la model card.
- Expansion de consultas en buscadores japoneses: enriquecer una query con terminos semanticamente proximos antes de ejecutar la busqueda.
- Clasificacion y clustering de documentos japoneses: agregar embeddings por documento y aplicar k-means o clasificadores lineales ligeros.
- Analisis de discurso o deteccion de sesgos lexicos: inspeccionar vecinos de terminos sensibles para auditar asociaciones en el corpus de Wikipedia.
- Prototipado rapido de NLP en japones sin GPU: al ser un modelo estatico de 0,5 GB, se ejecuta en CPU y cabe en cualquier entorno de desarrollo.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card:

| Evaluacion | Resultado |
|---|---|
| Analogias top-1 / top-5 (50 preguntas) | 60,0 % / 78,0 % |
| Analogias MRR | 0,648 |
| Recall@10 de vecinos (30 palabras) | 31,1 % |
| Resta top-1 / top-5 (38 preguntas) | 68,4 % / 86,8 % |

No se han publicado comparaciones con otros modelos de embeddings japoneses en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo completo ocupa unos 0,5 GB en disco y carga en RAM sin necesidad de GPU; la matriz del bot (`50000 x 300` en `float32`) ocupa aproximadamente 60 MB.
- GPU: no es necesaria; cualquier GPU con soporte NumPy/CuPy acelera las operaciones, pero el cuello de botella es despreciable.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o contenedores pequenos.
- Despliegue: carga directa con `gensim.models.KeyedVectors.load(..., mmap="r")` o mediante NumPy; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia: del orden de microsegundos a milisegundos por consulta de similitud, segun el tamano del vocabulario consultado.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotobazan-wiki-1m-tuned | Word2Vec skip-gram | 300 | 312.970 | CC BY-SA 4.0 | Hugging Face |
| kotobazan-kanji2 | Subconjunto de kanji2 del anterior | 300 | no disponible | CC BY-SA 4.0 | Hugging Face |
| Otros embeddings japoneses (p. ej. chiVe, fastText ja) | Word2Vec / fastText | variable | variable | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo japones; los terminos formados unicamente por letras latinas o digitos se excluyeron durante el entrenamiento.
- Sesgo enciclopedico: al entrenarse sobre Wikipedia, el vocabulario y las asociaciones reflejan el estilo y los sesgos de una enciclopedia.
- La aritmetica de palabras es aproximada y puede producir resultados inesperados, como indica la propia model card.
- El modelo es estatico: no desambigua polisemia ni captura contexto oracional.
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir a Wikipedia y al proyecto.
- No apto para generacion de texto, razonamiento ni tareas que requieran comprension contextual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inuchntUwU/kotobazan-wiki-1m-tuned
- Proyecto hermano (kanji2): https://huggingface.co/inuchntUwU/kotobazan-kanji2
- Repositorio del bot: https://github.com/inuchntUwU/kotobazan
- Wikipedia en japones (fuente de datos): https://www.wikipedia.org/
