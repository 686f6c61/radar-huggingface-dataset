# Hellisotherpeople/debate2vec

## Resumen

debate2vec es un conjunto de vectores de palabras de 300 dimensiones entrenado con FastText sobre 222.485 documentos de evidencia de debate competitivo de politica (formato Cross-Examination), procedentes del Open Evidence Project y correspondientes a las temporadas 2013-2020. Lo desarrolla Allen Roush (Hellisotherpeople) y se publica junto al dataset DebateSum, presentado en el workshop ARGMIN 2020 de COLING.

El corpus suma 101 millones de tokens y 107.555 palabras unicas con frecuencia igual o superior a 10. El modelo no es un transformer generativo, sino un modelo de embeddings estaticos pensado para representar vocabulario muy especializado: filosofia continental y teoria critica, derecho, politica publica, relaciones internacionales y jerga propia del debate. Es relevante para tareas de recuperacion, similitud lexica y clasificacion de texto en ese dominio concreto, donde los embeddings generalistas tienen una cobertura pobre.

El repositorio ocupa 0,3 GB e incluye el binario de FastText (`debate2vec.bin`, unos 260 MB). La licencia es MIT y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastText (skipgram/bolsas de n-gramas de palabras; vectores estaticos, sin transformer) |
| Parametros totales | no disponible (107.555 palabras x 300 dimensiones; el binario pesa unos 260 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de embeddings por palabra; no procesa secuencias) |
| Tipos de cuantizacion | no aplica (formato binario nativo de FastText; no hay versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binario de FastText (.bin) |

## Arquitectura y entrenamiento

debate2vec es un modelo de embeddings de palabras estaticos entrenado con FastText, con vectores de 300 dimensiones, `min_count=10`, 100 epocas y `lr=0.10`. El texto se paso a minusculas y no se emplearon n-gramas de subpalabras, por lo que el vocabulario queda limitado a las 107.555 palabras que aparecen al menos 10 veces en el corpus. No hay capa de atencion, ni contexto posicional, ni fases de RLHF o DPO: cada palabra tiene un unico vector fijo.

El corpus de entrenamiento proviene de las evidencias publicadas por la comunidad en Open Evidence (2013-2020), con 222.485 documentos unicos de mas de 200 palabras y 101 millones de palabras en total. Las temporadas cubiertas abarcan los topicos de Cuba/Mexico/Venezuela (2013-2014), oceanos (2014-2015), vigilancia domestica (2015-2016), China (2016-2017), educacion (2017-2018), inmigracion (2018-2019) y reduccion de ventas de armas (2019-2020). El resultado es una cobertura especialmente densa en filosofia (teoria critica y literatura postmoderna), derecho, gobierno y politica.

## Capacidades

- Representacion vectorial de palabras especializadas en debate competitivo, filosofia, derecho y politica publica.
- Calculo de similitud coseno y vecinos mas cercanos entre terminos del dominio (`get_nearest_neighbors`).
- Uso como capa de entrada para clasificacion de texto, tal y como declara la pipeline `text-classification` del repositorio.
- Recuperacion de evidencia y busqueda semantica sobre documentos de debate.
- Analisis de argumentos (argument mining) sobre el corpus DebateSum.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta vision, audio ni modo de razonamiento.
- Multilingue: no; solo ingles.

## Casos de uso

- Recuperacion de evidencia en un motor de busqueda de fichas de debate: los vectores permiten indexar los 222.485 documentos y recuperar pasajes similares a una consulta, con buena cobertura de terminos tecnicos que los embeddings generalistas no representan bien.
- Clasificacion de documentos por topico o area tematica: entrenando un clasificador lineal sobre los vectores agregados (media o suma) de cada documento se pueden etiquetar evidencias por temporada o por area de politica.
- Analisis de argumentos y deteccion de premisas y conclusiones: los embeddings sirven como caracteristicas para modelos de argument mining en el dominio del debate, en linea con el dataset DebateSum.
- Construccion de grafos de conocimiento terminologico: los vecinos mas cercanos permiten agrupar conceptos de teoria critica, derecho o relaciones internacionales y detectar sinonimos o relaciones taxonomicas dentro del corpus.
- Normalizacion y expansion de consultas: al mapear terminos de jerga del debate a sus vecinos mas cercanos se pueden ampliar busquedas internas en herramientas de gestion de evidencia.
- Analisis exploratorio de un corpus especializado: visualizaciones de clusters (como las incluidas en la model card) para estudiar la estructura del vocabulario de debate entre 2013 y 2020.
- Baseline ligero en pipelines de NLP: al ser un modelo de 260 MB sin dependencias de GPU, sirve como punto de partida rapido para tareas de similitud o clasificacion antes de invertir en modelos transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el binario de FastText (unos 260 MB) se carga en memoria RAM y funciona sin GPU; es el escenario habitual para este tipo de modelo.
- VRAM estimada: no aplica; no requiere GPU para inferencia ni para entrenamiento ligero.
- GPU recomendadas: no aplica. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) puede cargar el modelo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier equipo con al menos 1 GB de RAM libre para el modelo y el vocabulario.
- Opciones de despliegue: libreria `fasttext` de Python (carga directa del `.bin`), descarga mediante `huggingface_hub`. No hay versiones para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una consulta de vector por palabra, la latencia esperada es de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Vocabulario / corpus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debate2vec | FastText estatico | 300 | 107.555 palabras, 101M tokens de debate | MIT | Hugging Face y GitHub |
| fastText cc.en.300 | FastText estatico | 300 | Corpus web general (Common Crawl) | MIT | fasttext.cc |
| GloVe 6B 300d | Embeddings estaticos | 300 | 6.000 millones de tokens de web y Wikipedia | Dominio publico | Stanford NLP |
| Word2Vec GoogleNews | Embeddings estaticos | 300 | 100.000 millones de tokens de noticias | Apache 2.0 | Google Code |

Los tres alternativos son modelos generalistas con vocabularios mucho mayores, pero sin cobertura especifica de jerga de debate ni de filosofia continental. debate2vec es mas pequeno y especializado, y su ventaja se limita a ese dominio concreto. No se dispone de comparativas de rendimiento publicadas.

## Limitaciones y advertencias

- Sesgo de dominio: el vocabulario y los vectores reflejan el estilo y los topicos de las evidencias de debate competitivo estadounidense (2013-2020); fuera de ese dominio la calidad de la similitud cae.
- Sin subpalabras: al entrenarse sin n-gramas de caracteres, las palabras poco frecuentes (menos de 10 apariciones) no tienen vector y las variantes morfologicas no se generalizan.
- Vectores estaticos: no capturan polisemia ni contexto; una palabra tiene un unico vector independientemente de la frase.
- Idioma unico: solo ingles; cualquier texto en otro idioma queda fuera del vocabulario.
- Riesgo de alucinacion: no aplica como tal al no ser generativo, pero las similitudes pueden producir asociaciones espurias entre terminos si el corpus es sesgado o escaso en esa area.
- Corpus temporalmente acotado: los topicos cubren 2013-2020; conceptos posteriores no estan representados.
- Licencia MIT: permite uso comercial con atribucion; no obstante, el corpus de origen proviene de material publicado por la comunidad de debate y conviene revisar las condiciones de las fuentes originales antes de redistribuir datos derivados.
- No es adecuado como modelo generativo ni para tareas que requieran contexto secuencial, atencion o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hellisotherpeople/debate2vec
- Repositorio de codigo: https://github.com/Hellisotherpeople/debate2vec
- Paper DebateSum (ARGMIN 2020 @ COLING 2020): https://aclanthology.org/2020.argmining-1.1/
- arXiv:2011.07251: https://arxiv.org/abs/2011.07251
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2011.07251
- Paper CX_DB8 (resumen y busqueda): https://arxiv.org/abs/2012.03942
- Pagina del paper CX_DB8 en Hugging Face: https://huggingface.co/papers/2012.03942
- Repositorio CX_DB8: https://github.com/Hellisotherpeople/CX_DB8
- Dataset DebateSum: https://huggingface.co/datasets/Hellisotherpeople/DebateSum
- Dataset OpenDebateEvidence-Anonymized: https://huggingface.co/datasets/Hellisotherpeople/OpenDebateEvidence-Anonymized
- Space de resumen extractivo no supervisado: https://huggingface.co/spaces/Hellisotherpeople/Unsupervised_Extractive_Summarization
- Space DebateKG: https://huggingface.co/spaces/Hellisotherpeople/DebateKG
- Motor de busqueda de evidencia: http://debate.cards/
- Open Evidence Project: https://openev.debatecoaches.org/
- Perfil del autor: https://huggingface.co/Hellisotherpeople
