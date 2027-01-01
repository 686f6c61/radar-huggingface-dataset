# latincy/la_vectors_floret_lg

## Resumen
`la_vectors_floret_lg` es un paquete de vectores de palabras en latín generados con Floret, la implementación de fastText basada en hashing de subpalabras. Lo mantiene el proyecto LatinCy, orientado a pipelines de procesamiento del lenguaje natural para latín, y se distribuye como wheel instalable de spaCy (`latincy/la_vectors_floret_lg`, versión 0.4.2).

El modelo resuelve un problema concreto de las lenguas morfológicamente ricas: al usar buckets de hash para representar subpalabras, ningún token queda fuera del vocabulario, por lo que obtiene un vector para cualquier forma latina aunque no haya aparecido en el corpus de entrenamiento. La variante grande emplea 200 000 buckets de hash y 300 dimensiones, frente a los 50 000 del tamaño medio, lo que reduce colisiones.

Es relevante para quien construya herramientas de análisis, lematización, similitud semántica o anotación estilística sobre textos latinos, tanto clásicos como neolatinos. El repositorio ocupa 2,2 GB y está bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Floret: embeddings de subpalabras basados en hashing (CBOW) |
| Parametros totales | No aplica: no es una red neuronal de transformadores; 200 000 buckets de hash y vectores de 300 dimensiones |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (vectores estáticos sin ventana de contexto) |
| Tipos de cuantizacion | No disponible; vectores de precisión estándar empaquetados en un wheel de spaCy |
| Idiomas soportados | Latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Wheels de spaCy (`.whl`), instalables con `pip`; librería `spacy` |

## Arquitectura y entrenamiento
Se trata de un modelo de vectores de palabras estáticos de distribución de tipo CBOW, entrenado con Floret sobre subpalabras dispersas con 200 000 buckets de hash, 300 dimensiones, frecuencia mínima 50, 15 épocas, ventana de contexto de 10 y longitud de subpalabra de 5. Al asignar cada n-grama de caracteres a un bucket mediante hash, todos los tokens reciben representación aunque nunca aparezcan en el corpus, lo que es especialmente importante en latín por la abundancia de flexiones.

El corpus de entrenamiento es `latincy-texts` v0.4.0: 14 347 497 frases de entrada y 13 862 248 frases (302,6 millones de tokens) tras eliminar el texto de desarrollo y test de los treebanks y las líneas basura. La composición principal es CC100 Latin (45,4 % de las frases), Latin Wikisource (27,4 %), Latin Wikipedia (6,8 %), CAMENA Neo-Latin Corpus (5,1 %), The Latin Library (4,5 %), Tesserae Classical Latin (3,6 %), Perseus Digital Library Latin (1,6 %) y digilibLT. La versión 0.4.2 se entrenó solo con grafía plegada (`v` a `u`, `j` a `i`), lo que explica el distinto rendimiento frente a la variante 3.10 según la grafía del benchmark.

## Capacidades
- Representación vectorial de cualquier palabra o forma latina, incluidos neologismos y formas ausentes del corpus, gracias al hashing de subpalabras.
- Cálculo de similitud semántica entre tokens, frases o documentos (`doc.similarity`).
- Análisis de analogías morfológicas y léxicas mediante aritmética de vectores.
- Integración nativa como componente de los pipelines de spaCy de LatinCy (`la_core_web_lg`) y uso independiente con `spacy.load`.
- Eliminación de problemas de vocabulario abierto (OOV) en un idioma con flexión nominal y verbal intensa.
- Soporte de tool calling y de agentes: no disponible (no es un modelo generativo).
- Capacidades multilingües: no, el modelo está entrenado únicamente en latín.

## Casos de uso
- Búsqueda semántica en corpus latinos escolares o académicos: indexar pasajes con vectores por token y consultar con términos equivalentes (por ejemplo, `bellum` frente a `pugna`) para localizar pasajes temáticamente próximos sin depender de coincidencia exacta de lemas.
- Lematización y etiquetado morfosintáctico dentro de un pipeline spaCy de LatinCy: los vectores alimentan las capas de características de los modelos de anotación, mejorando la cobertura en formas raras.
- Investigación filológica cuantitativa: medir distancia semántica entre autores u obras mediante la agregación de vectores a nivel de documento para detectar cambios de vocabulario entre periodos.
- Resolución de búsquedas en bases de datos epigráficas o de ediciones digitales: normalizar variantes ortográficas y errores de transcripción aprovechando la representación por subpalabras.
- Agrupamiento y visualización de conceptos: proyectar los vectores con UMAP o t-SNE para explorar campos semánticos del léxico latino en docencia universitaria.
- Preprocesamiento para modelos de clasificación de textos: generar características de entrada compactas para clasificar géneros (poesía, epístola, jurisprudencia) en corpus pequeños donde un transformer grande sería costoso.
- Análisis de neologismos en latín científico y neolatino moderno: como todos los tokens obtienen vector, se pueden comparar términos técnicos nuevos con vocabulario clásico.

## Benchmarks y rendimiento
Los datos provienen del LatinCy word-vector benchmark v0.2 (benchmark de desarrollo, con 1 793 analogías y 1 285 conjuntos odd-one-out, sin filtro de resolubilidad).

| Vectores | Grafía del benchmark | Analogía Rank 1 | Analogía Rank 5 | Odd-One-Out |
|---|---|---|---|---|
| FastText CBOW-300-10 | plegada | 69,9 % | 82,0 % | 62,5 % |
| Floret lg 0.4.2 | plegada | 68,0 % | 81,5 % | 60,2 % |
| Floret md 0.4.2 | plegada | 67,7 % | 80,7 % | 58,7 % |
| Word2Vec CBOW-300-10 | plegada | 45,3 % | 70,2 % | 70,4 % |
| GloVe 300 | plegada | 19,6 % | 38,5 % | 58,4 % |
| FastText CBOW-300-10 | tal cual | 55,3 % | 68,3 % | 47,4 % |
| Floret lg 0.4.2 | tal cual | 65,4 % | 78,6 % | 57,2 % |
| Floret md 0.4.2 | tal cual | 63,7 % | 77,2 % | 56,0 % |
| Word2Vec CBOW-300-10 | tal cual | 37,9 % | 58,8 % | 54,9 % |
| GloVe 300 | tal cual | 17,2 % | 33,9 % | 44,6 % |

Según el autor, Floret es competitivo con FastText en analogías con menor tamaño y con vocabulario arbitrario, motivo por el que se emplea en el entrenamiento de los pipelines.

## Requisitos de hardware
- Inferencia en CPU: los vectores estáticos no requieren GPU; la carga en memoria depende del tamaño del repositorio (2,2 GB) y de la estructura de hashing en disco.
- VRAM estimada para inferencia en GPU: no disponible; no se publican requisitos ni es un caso de uso habitual para este tipo de modelo.
- GPU recomendadas: no aplica; cualquier CPU moderna sirve para consultar vectores y similitudes.
- Consumer GPU: no es necesaria.
- Opciones de despliegue: instalación mediante `pip` del wheel y uso a través de spaCy; no hay soporte publicado para vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Vocabulario abierto | Licencia | Analogía Rank 1 (grafía plegada) |
|---|---|---|---|---|---|
| `latincy/la_vectors_floret_lg` | Floret, 200k buckets | 300 | Sí | MIT | 68,0 % |
| LatinCy Floret md | Floret, 50k buckets | 300 | Sí | MIT | 67,7 % |
| FastText CBOW-300-10 (en `latincy/la_vectors`) | FastText | 300 | Sí | No disponible en la ficha | 69,9 % |
| Word2Vec CBOW-300-10 (en `latincy/la_vectors`) | Word2Vec | 300 | No (mínimo 50 apariciones) | No disponible en la ficha | 45,3 % |
| GloVe 300 (en `latincy/la_vectors`) | GloVe | 300 | No (mínimo 50 apariciones) | No disponible en la ficha | 19,6 % |

## Limitaciones y advertencias
- Los vectores estáticos no capturan polisemia contextual: una forma latina con varios significados comparte una única representación.
- El benchmark empleado es una versión de desarrollo (v0.2) y los números pueden cambiar en futuras revisiones; no es un benchmark definitivo.
- La versión 0.4.2 se entrenó solo con grafía plegada, por lo que su rendimiento baja cuando los textos no están normalizados (`v` y `j` sin plegar): la analogía Rank 1 cae del 68,0 % al 65,4 %.
- El corpus incluye texto de Common Crawl sin declaración de titularidad de derechos para las páginas rastreadas; conviene revisar las condiciones de uso si se redistribuye el modelo en productos comerciales.
- La licencia MIT cubre el paquete de vectores, pero no necesariamente los textos de origen; los pesos se entrenan sobre corpus con licencias heterogéneas (CC BY-SA, dominio público, UB Public License).
- No es un modelo de generación de texto y no debe presentarse como tal: no produce respuestas ni razonamiento simbólico.
- El tamaño del paquete (2,2 GB) exige considerar espacio en disco y tiempo de carga en entornos limitados; para tales casos la variante `md` puede ser más adecuada.
- Cobertura lingüística limitada al latín; no aporta nos patrones de detección de sesgos documentados en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/latincy/la_vectors_floret_lg
- Repositorio LatinCy: https://github.com/latincy/latincy
- Vectores alternativos (fastText, word2vec, GloVe): https://huggingface.co/latincy/la_vectors
- Dataset CC100 Latin: https://huggingface.co/datasets/pstroe/cc100-latin
- Latin Wikisource: https://dumps.wikimedia.org/lawikisource/
- Latin Wikipedia: https://dumps.wikimedia.org/lawiki/
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- Tesserae Classical Latin: https://github.com/cltk/lat_text_tesserae
- Perseus Digital Library Latin: https://github.com/PerseusDL/canonical-latinLit
- digilibLT: https://github.com/lascivaroma/digiliblt
- Referencia arXiv mencionada en los tags: https://arxiv.org/abs/2305.04365
