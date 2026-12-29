# latincy/la_vectors_floret_lg

## Resumen

`latincy/la_vectors_floret_lg` es un paquete de vectores de palabras en latin obtenidos con Floret, el algoritmo de embeddings basado en subpalabras y hashing que utiliza spaCy. Lo desarrolla el proyecto LatinCy, que publica pipelines preentrenados de PLN para latin, y se distribuye como paquete instalable para spaCy 3.8.x. No es un modelo generativo: es una pieza de representacion lexica que asigna un vector denso de 300 dimensiones a cualquier token.

Su relevancia esta en una particularidad del latin: es una lengua con morfologia muy rica y con una variacion ortografica considerable (v/u, j/i, acentos y grafias medievales). Al usar hashing de subpalabras, Floret no deja fuera ningun termino del vocabulario: cada palabra, incluidas formas flexionadas raras, neologismos renacentistas o variantes ortograficas, recibe un vector. La variante `lg` emplea 200.000 cubetas de hash, frente a 50.000 en la variante `md`, lo que reduce las colisiones y permite distinciones mas finas.

El paquete forma parte del ecosistema LatinCy y esta pensado como componente de los pipelines `la_core_web_lg`, aunque puede usarse de forma independiente para similitud lexica, analisis de corpus o como inicializacion de caracteristicas en modelos supervisados. El repositorio ocupa 2,2 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings Floret (CBOW) con hashing de subpalabras; no es un transformer |
| Parametros totales | No aplica como modelo neuronal; 200.000 cubetas de hash x 300 dimensiones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; son vectores estaticos por token |
| Tipos de cuantizacion | No disponible; no se distribuyen cuantizaciones (formato nativo de spaCy) |
| Idiomas soportados | Latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Paquete wheel de spaCy (`.whl`), instalable con pip; vectores en formato spaCy |

## Arquitectura y entrenamiento

Floret es una reformulacion de fastText en la que las palabras se representan mediante la suma de vectores de subpalabras (n-gramas de caracteres) mapeados a un numero fijo de cubetas de hash. El modelo se entrena con CBOW, ventana de contexto de 10, 300 dimensiones, frecuencia minima de 50, 15 epocas y configuracion `floret 5` (n-gramas de hasta 5 caracteres). Las dos variantes publicadas, `md` y `lg`, comparten receta salvo por el numero de cubetas (50.000 y 200.000 respectivamente).

El corpus de entrenamiento es `latincy-texts` v0.4.0: 14.347.497 frases de entrada, que quedan en 13.862.248 frases y aproximadamente 302,6 millones de tokens tras eliminar texto de desarrollo y prueba de treebanks y lineas basura. La distribucion es heterogenea: CC100 Latin aporta el 45,4 %, Wikisource latino el 27,4 %, Wikipedia latina el 6,8 %, CAMENA Neo-Latin el 5,1 %, The Latin Library el 4,5 %, Tesserae Classical Latin el 3,6 %, Perseus el 1,6 %, digilibLT el 1,4 %, CSEL el 1,3 %, texto de treebanks el 1,0 %, Patrologia Latina el 0,9 % y la Epigraphic Database Heidelberg el 0,4 %. No se publica el texto fuente en el paquete. La version 0.4.2 se entreno unicamente con ortografia plegada (`v` a `u`, `j` a `i`), coherente con la normalizacion del tokenizador de LatinCy.

## Capacidades

- Representacion vectorial de cualquier token en latin, sin palabras fuera de vocabulario gracias al hashing de subpalabras.
- Calculo de similitud coseno entre palabras, frases o documentos a traves de `Doc.similarity`.
- Cobertura de variantes ortograficas y de formas flexionadas gracias a los n-gramas de caracteres.
- Integracion directa en pipelines de spaCy (`la_core_web_lg`) como componente `vectors`.
- Uso independiente para busqueda lexica, agrupacion de vocabulario y analisis exploratorio de corpus.
- Capacidad multilingue: no disponible; solo latin.
- Tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento: no disponibles, al no ser un modelo generativo.

## Casos de uso

- Analisis de similitud lexica en corpus clasicos: calcular `Doc.similarity` entre lemas o frases permite detectar sinonimos, campos semanticos y variacion lexica en textos de Ciceron, Virgilio o Plauto sin necesidad de un diccionario manual; la ventaja frente a vectores de vocabulario cerrado es que las formas raras tambien tienen vector.
- Filologia computacional con ortografia variable: al existir un vector para cada forma, el investigador puede comparar grafias medievales (`mihi`/`michi`), contracciones y neologismos humanisticos sin perder cobertura.
- Incorporacion de rasgos en modelos supervisados: los vectores de 300 dimensiones se usan como entrada en clasificadores de genero textual, datacion de manuscritos o etiquetado de dependencias, inicializando la capa de entrada de un modelo secuencial.
- Busqueda y recuperacion documental sobre latin: indexar fragmentos con la media de sus vectores permite recuperar pasajes semanticamente proximos en bibliotecas digitales (Perseus, digilibLT, Patrologia) sin depender de coincidencia exacta de cadenas.
- Deduplicacion y agrupacion de corpus: agrupar por similitud vectorial detecta pasajes copiados o parafrasis en grandes recopilaciones (CSEL, Patrologia Latina) antes del entrenamiento de otros modelos.
- Ensenanza asistida de latin: ejercicios de analogia (`rex : regis :: dux : ?`) y deteccion de la palabra fuera de lugar con las 1.285 series del benchmark de LatinCy para generar material didactico o evaluar progreso.
- Preprocesamiento para pipelines LatinCy: sustituir vectores de vocabulario cerrado en `la_core_web_lg` para tareas de reconocimiento de entidades y analisis morfosintactico, aprovechando la cobertura de formas nunca vistas.

## Benchmarks y rendimiento

Benchmark LatinCy de vectores de palabras v0.2 (desarrollo, no definitivo): 1.793 analogias y 1.285 series de "palabra fuera de lugar", con todos los items contabilizados sin filtro de resolubilidad. Ortografia plegada (`v` a `u`, `j` a `i`):

| Modelo | Analogia Rank 1 | Analogia Rank 5 | Odd-One-Out |
|---|---|---|---|
| FastText CBOW-300-10 | 69,9 % | 82,0 % | 62,5 % |
| **Floret lg 0.4.2** | 68,0 % | 81,5 % | 60,2 % |
| Floret md 0.4.2 | 67,7 % | 80,7 % | 58,7 % |
| Word2Vec CBOW-300-10 | 45,3 % | 70,2 % | 70,4 % |
| GloVe 300 | 19,6 % | 38,5 % | 58,4 % |

Ortografia tal como esta escrita:

| Modelo | Analogia Rank 1 | Analogia Rank 5 | Odd-One-Out |
|---|---|---|---|
| **Floret lg 0.4.2** | 65,4 % | 78,6 % | 57,2 % |
| Floret md 0.4.2 | 63,7 % | 77,2 % | 56,0 % |
| FastText CBOW-300-10 | 55,3 % | 68,3 % | 47,4 % |
| Word2Vec CBOW-300-10 | 37,9 % | 58,8 % | 54,9 % |
| GloVe 300 | 17,2 % | 33,9 % | 44,6 % |

En la misma model card se compara la version 0.4.2 con los resultados de la receta 3.10: en ortografia plegada, Floret lg 3.10 obtiene 67,4 % / 81,4 % / 57,3 % y Floret lg 0.4.2 obtiene 68,0 % / 81,5 % / 60,2 %. En ortografia tal cual, Floret lg 3.10 alcanza 68,4 % / 82,7 % / 58,1 % frente a 65,4 % / 78,6 % / 57,2 % de la 0.4.2. El autor senala que Floret compite con FastText en analogias siendo mas pequeno y con vocabulario arbitrario.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; la inferencia se hace en CPU. El repositorio occupa 2,2 GB y la carga en memoria se concentra en la tabla de vectores y el modelo spaCy.
- GPU recomendadas: ninguna necesaria; el modelo es independiente de GPU y corre en cualquier maquina con spaCy 3.8.11 a 3.9.0.
- Cabe en GPU de consumo: si, aunque no se necesita; el cuello de botella es memoria RAM, no VRAM.
- Despliegue: instalacion con `pip` del wheel desde Hugging Face; carga con `spacy.load("la_vectors_floret_lg")`. No hay soporte de vLLM, TGI, llama.cpp ni Ollama al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante es el calculo de similitud coseno sobre documentos, lineal en el numero de tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Vocabulario | Analogia Rank 1 (plegada) | Odd-One-Out (plegada) | Licencia |
|---|---|---|---|---|---|---|
| Floret lg 0.4.2 (este) | Floret CBOW | 300 | Hashing, 200k cubetas | 68,0 % | 60,2 % | MIT |
| Floret md 0.4.2 | Floret CBOW | 300 | Hashing, 50k cubetas | 67,7 % | 58,7 % | MIT |
| FastText CBOW-300-10 | FastText | 300 | Solo palabras con frecuencia >= 50 | 69,9 % | 62,5 % | No se publican los vectores |
| Word2Vec CBOW-300-10 | Word2Vec | 300 | Solo palabras con frecuencia >= 50 | 45,3 % | 70,4 % | No se publican los vectores |
| GloVe 300 | GloVe | 300 | Solo palabras con frecuencia >= 50 | 19,6 % | 58,4 % | No se publican los vectores |

La model card indica que FastText, Word2Vec y GloVe no se publican y que sus vectores solo cubren palabras vistas al menos 50 veces. No se dispone de datos de otros modelos comparables como Latin BERT o modelos de embeddings contextuales.

## Limitaciones y advertencias

- Los vectores son estaticos: cada forma recibe un unico vector independientemente del contexto, por lo que no capturan polisemia ni desambiguacion contextual (por ejemplo, `malum` como "manzana" o "mal").
- La version 0.4.2 se entreno solo con ortografia plegada; en textos sin plegar el rendimiento en analogias cae (65,4 % frente a 68,0 % en Rank 1), y conviene plegar la entrada o asumir esta perdida.
- El benchmark v0.2 que acompanja a la model card es de desarrollo, no es una evaluacion definitiva, y el autor advierte que las cifras pueden cambiar.
- El corpus de entrenamiento incluye CC100 Latin, cuyos derechos sobre las paginas rastreadas no constan; el paquete no incluye el texto fuente, pero la procedencia de esa porcion (45,4 % de las frases) es incierta.
- Parte del corpus proviene de fuentes con licencias no equivalentes a MIT: digilibLT es CC BY-NC-SA 4.0, Perseus CC BY-SA 3.0/4.0 y otros con condiciones de atribucion; la distribucion de los vectores bajo MIT no elimina las obligaciones que puedan aplicar a los textos de origen.
- No hay modelo de lenguaje asociado: no genera texto, no responde preguntas, no soporta function calling ni agentes. Usarlo fuera de su ambito de similitud lexica no es adecuado.
- Riesgo de alucinacion no aplicable al no generar texto; si se usan los vectores como rasgos en otro sistema, los errores de similitud por colisiones de hash pueden propagarse.
- Solo cubre latin; no hay soporte multilingue ni de otras lenguas.
- El repositorio ocupa 2,2 GB y la instalacion requiere spaCy 3.8.11 a 3.9.0, lo que impide usarlo con versiones mas recientes de spaCy sin migracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latincy/la_vectors_floret_lg
- Proyecto LatinCy: https://github.com/latincy/latincy
- Paper referenciado (arXiv:2305.04365): https://arxiv.org/abs/2305.04365
- CC100 Latin: https://huggingface.co/datasets/pstroe/cc100-latin
- Latin Wikisource: https://dumps.wikimedia.org/lawikisource/
- Wikipedia latina: https://dumps.wikimedia.org/lawiki/
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- Tesserae Classical Latin: https://github.com/cltk/lat_text_tesserae
- Perseus Digital Library: https://github.com/PerseusDL/canonical-latinLit
- digilibLT: https://github.com/lascivaroma/digiliblt
- CSEL: https://github.com/OpenGreekAndLatin/csel-dev
- Patrologia Latina: https://github.com/OpenGreekAndLatin/patrologia_latina-dev
- Epigraphic Database Heidelberg: https://github.com/epigraphic-database-heidelberg/data
