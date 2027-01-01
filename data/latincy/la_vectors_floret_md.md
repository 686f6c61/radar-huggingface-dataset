# latincy/la_vectors_floret_md

## Resumen

`latincy/la_vectors_floret_md` es un paquete de vectores de palabra (word embeddings) para latin, generado con la tecnica Floret, un algoritmo de embeddings de subpalabras basado en hashing desarrollado por el equipo de fastText/Gensim y adaptado al ecosistema de spaCy. Lo mantiene el proyecto LatinCy, una iniciativa comunitaria que publica pipelines y recursos de procesamiento del lenguaje natural para latin clasico y neo-latin. El paquete contiene vectores de 300 dimensiones con 50.000 cubetas hash, entrenados con CBOW sobre un corpus de 302,6 millones de tokens en latin.

El modelo resuelve un problema especifico del latin: la morfologia flexiva produce una enorme cantidad de formas distintas para una misma lema, de modo que los metodos clasicos (word2vec, GloVe) dejan muchas formas fuera del vocabulario. Al usar hashing de subpalabras, Floret asigna vector a cualquier palabra, incluida las no vistas en entrenamiento, lo que es especialmente util en un idioma con declinaciones y conjugaciones abundantes.

Es relevante porque los vectores Floret son la pieza que alimenta los modelos de pipeline de LatinCy (`la_core_web_md`), y la version media ofrecida aqui reduce el tamano del paquete unas cuatro veces respecto a la variante grande (200.000 cubetas) con una perdida de precision muy pequena en las tareas de evaluacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Floret: embeddings de subpalabras basados en hashing, entrenados con CBOW |
| Parametros totales | no disponible (50.000 cubetas hash x 300 dimensiones; el modelo no se expresa en parametros de red neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vectores de palabra estaticos, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (vectores en coma flotante de 32 bits dentro del paquete de spaCy) |
| Idiomas soportados | latin (`la`) |
| Licencia | MIT |
| Formato de pesos | paquete Python wheel de spaCy (`py3-none-any`), compatible con spaCy `>=3.8.11,<3.9.0` |

## Arquitectura y entrenamiento

El modelo no es un transformer: se trata de un espacio de embeddings estaticos de 300 dimensiones obtenido con Floret, que combina el entrenamiento estilo fastText (CBOW con subpalabras) con una funcion de hash que mapea las subpalabras a un numero fijo de cubetas. El paquete distribuido tiene un tamano de repositorio de 0,6 GB e incluye la tabla de cubetas y los vectores resultantes. La configuracion de entrenamiento de la receta v3.10 es CBOW, 300 dimensiones, frecuencia minima 50, 15 epocas, ventana de contexto 10 y `floret 5` (longitud de subpalabras).

El corpus es `latincy-texts` 0.4.0 (etiqueta v0.4.0): 14.347.497 frases de entrada, de las que quedan 13.862.248 frases (302,6 millones de tokens) tras eliminar el texto de desarrollo y test de los treebanks y las lineas basura. La composicion principal es: CC100 Latin (Common Crawl, 45,4 % de las frases), Latin Wikisource (27,4 %), Latin Wikipedia (6,8 %), CAMENA Neo-Latin Corpus (5,1 %), The Latin Library (4,5 %), Tesserae Classical Latin (3,6 %), Perseus Digital Library Latin (1,6 %) y digilibLT. No hay datos de RLHF ni DPO, al tratarse de un modelo de embeddings no generativo.

## Capacidades

- Representacion vectorial de palabras y documentos en latin con vectores de 300 dimensiones.
- Cobertura de vocabulario abierta: al usar hashing de subpalabras, cualquier forma, incluso no vista en entrenamiento, recibe un vector (sin palabras fuera de vocabulario).
- Similitud lexica y semantica mediante `doc.similarity`, util para analogias, deteccion de palabras relacionadas y agrupamiento.
- Analisis de analogias morfologicas y semanticas: la evaluacion publicada reporta un 67,7 % de acierto en rango 1 y un 80,7 % en rango 5 con deletreo normalizado (`v`→`u`, `j`→`i`).
- Tarea de "odd-one-out" (deteccion de la palabra que no encaja): 58,7 % con deletreo normalizado.
- Integracion directa como componente de vectores en los pipelines de LatinCy, en particular `la_core_web_md`.
- No es un modelo generativo: no produce texto, no tiene modo de razonamiento ni etiquetas think, y no soporta tool calling ni uso como agente.

## Casos de uso

- Enriquecimiento de pipelines de LatinCy: cargar el paquete con `spacy.load("la_vectors_floret_md")` antes de los componentes de etiquetado para proporcionar caracteristicas vectoriales al tagger, parser y NER de `la_core_web_md`.
- Analisis de similitud lexical en corpus clasicos: comparar pares como `bellum` y `pugna` para construir listas de sinonimos o estudiar campos semanticos en autores concretos.
- Agrupamiento de vocabulario y topic modelling: agrupar las formas de un texto latino por similitud vectorial para detectar familias de palabras o temas sin depender de listas de lemas.
- Busqueda por similitud en bibliotecas digitales: indexar documentos latinos de Wikisource o Perseus y recuperar pasajes semanticamente cercanos a una consulta, incluso si la consulta contiene formas no presentes en el corpus.
- Normalizacion y analisis de variantes ortograficas: la cobertura abierta de subpalabras permite manejar las variantes `v`/`u` y `j`/`i` sin descartar formas raras.
- Sistemas de recomendacion de lectura o ejercicios de latin: calcular la dificultad o la cercania tematica de un texto respecto a un temario a partir de los vectores de documento.
- Preprocesado para modelos supervisados: usar los vectores como caracteristicas de entrada en clasificadores de genero literario, datacion o atribucion de autor sobre textos latinos.

## Benchmarks y rendimiento

Los datos publicados corresponden al benchmark de desarrollo de LatinCy v0.2 (1.793 analogias y 1.285 conjuntos odd-one-out, con todos los items contados y sin filtro de solubilidad). La tabla siguiente compara el modelo con otros metodos de vectores entrenados sobre el mismo corpus:

| Modelo | Deletreo | Analogia rango 1 | Analogia rango 5 | Odd-one-out |
|---|---|---|---|---|
| FastText CBOW-300-10 | normalizado | 69,9 % | 82,0 % | 62,5 % |
| Floret lg 0.4.2 | normalizado | 68,0 % | 81,5 % | 60,2 % |
| **Floret md 0.4.2** | normalizado | 67,7 % | 80,7 % | 58,7 % |
| Word2Vec CBOW-300-10 | normalizado | 45,3 % | 70,2 % | 70,4 % |
| GloVe 300 | normalizado | 19,6 % | 38,5 % | 58,4 % |
| FastText CBOW-300-10 | tal cual | 55,3 % | 68,3 % | 47,4 % |
| Floret lg 0.4.2 | tal cual | 65,4 % | 78,6 % | 57,2 % |
| **Floret md 0.4.2** | tal cual | 63,7 % | 77,2 % | 56,0 % |
| Word2Vec CBOW-300-10 | tal cual | 37,9 % | 58,8 % | 54,9 % |
| GloVe 300 | tal cual | 17,2 % | 33,9 % | 44,6 % |

Ademas, la propia model card incluye una comparacion de la variante md frente a la lg en la receta 0.4.2 y 3.10: Floret md 0.4.2 obtiene 67,7 % en analogia rango 1 frente al 68,0 % de Floret lg 0.4.2 con deletreo normalizado. El autor advierte de que v0.2 es un benchmark de desarrollo, no una version final, y que las cifras pueden cambiar.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra publicada; el paquete ocupa 0,6 GB en disco y los vectores son estaticos, por lo que la inferencia se ejecuta en CPU con consumo de memoria del orden del tamano del paquete mas el modelo de spaCy que lo cargue.
- GPU recomendadas: no se requiere GPU; el modelo funciona en CPU. No hay datos publicados de rendimiento en GPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (o incluso sin GPU), al ser un modelo de embeddings estaticos.
- Opciones de despliegue: instalacion del wheel de spaCy (`pip install` del `.whl` publicado en Hugging Face) y carga con `spacy.load("la_vectors_floret_md")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Vocabulario | Licencia | Analogia rango 1 (normalizado) |
|---|---|---|---|---|---|
| **latincy/la_vectors_floret_md** | Floret (hashing de subpalabras) | 300 | Abierto (50.000 cubetas) | MIT | 67,7 % |
| latincy/la_vectors_floret_lg | Floret (hashing de subpalabras) | 300 | Abierto (200.000 cubetas) | MIT | 68,0 % |
| latincy/la_vectors (FastText CBOW-300-10) | fastText | 300 | Solo palabras vistas >= 50 veces | MIT (segun el proyecto) | 69,9 % |
| latincy/la_vectors (Word2Vec CBOW-300-10) | word2vec | 300 | Solo palabras vistas >= 50 veces | MIT (segun el proyecto) | 45,3 % |
| latincy/la_vectors (GloVe 300) | GloVe | 300 | Solo palabras vistas >= 50 veces | MIT (segun el proyecto) | 19,6 % |

La variante md sacrifica aproximadamente 0,3 puntos porcentuales de acierto en analogia rango 1 respecto a la lg a cambio de un paquete unas cuatro veces mas pequeno, segun la model card. Frente a FastText, la md es ligeramente inferior en analogias con deletreo normalizado pero ofrece cobertura de vocabulario abierta y un tamano menor.

## Limitaciones y advertencias

- El benchmark v0.2 es de desarrollo y no definitivo: las cifras pueden cambiar en versiones posteriores.
- Los vectores 0.4.2 se entrenaron solo con deletreo normalizado (`v`→`u`, `j`→`i`), por lo que el rendimiento con la ortografia tal cual es peor (63,7 % frente a 67,7 % en analogia rango 1).
- No es un modelo generativo: no responde preguntas, no redacta texto y no tiene capacidades de razonamiento ni de llamada a herramientas.
- Solo cubre latin (`la`); no hay soporte multilingue.
- Los vectores estaticos no capturan el sentido dependiente del contexto: una misma forma recibe siempre el mismo vector, lo que limita la desambiguacion de homonimos.
- La model card no documenta sesgos especificos, pero el corpus incluye texto de Common Crawl sin declaracion de derechos de autor, lo que introduce ruido y posibles sesgos de dominio.
- El corpus incluye fuentes con licencias variadas (CC BY-SA, GFDL, dominio publico, UB Public License, CC BY-NC); el paquete de vectores se distribuye bajo MIT, pero conviene revisar las condiciones de las fuentes si se redistribuyen los textos originales (los textos no se incluyen en el paquete).
- Requiere spaCy `>=3.8.11,<3.9.0`, lo que puede entrar en conflicto con entornos que usen otras versiones de spaCy.

## Enlaces

- Hugging Face: https://huggingface.co/latincy/la_vectors_floret_md
- Repositorio del proyecto LatinCy: https://github.com/latincy/latincy
- Paquete de vectores alternativos (FastText, Word2Vec, GloVe): https://huggingface.co/latincy/la_vectors
- Dataset CC100 Latin: https://huggingface.co/datasets/pstroe/cc100-latin
- Latin Wikisource: https://dumps.wikimedia.org/lawikisource/
- Latin Wikipedia: https://dumps.wikimedia.org/lawiki/
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- Tesserae Classical Latin: https://github.com/cltk/lat_text_tesserae
- Perseus Digital Library Latin: https://github.com/PerseusDL/canonical-latinLit
- digilibLT: https://github.com/lascivaroma/digiliblt
- Articulo de referencia (arXiv 2305.04365): https://arxiv.org/abs/2305.04365
