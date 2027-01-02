# FlamingTelepath/furiganar-lectures-model

## Resumen

Furiganar readings model es un modelo ligero para desambiguar la lectura (furigana) de palabras kanji en japones segun su contexto. Lo desarrolla FlamingTelepath como pieza central de Furiganar, un editor de escritorio de japones con furigana. El problema que resuelve es concreto: muchas palabras kanji admiten varias lecturas y elegir la correcta es la parte dificil del furigana automatico (por ejemplo, 母 se lee はは en 母は元気です pero かあ en お母さん).

No es una red neuronal: son dos SVM lineales almacenados en un unico fichero JSON de 5.9 MB que se puntua en CPU con Python puro, sin GPU, sin transformers y sin conexion. El modelo cubre 807 palabras con multiples lecturas, 503 palabras con lectura fija que MeCab lee mal o no puede leer, y un segundo SVM que decide si unir piezas cortadas por MeCab en una sola palabra (鱼市場, 世界中).

Su relevancia practica es directa: anadido a MeCab, reduce casi a la mitad los errores de lectura en esas palabras, pasando de 91.1 % a 95.3 % de acierto en 3,484 casos no usados en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos SVM lineales (scikit-learn `LinearSVC`) sobre caracteres de contexto y tipos de palabra de MeCab |
| Parametros totales | No aplica (modelo basado en pesos de caracteristicas; fichero JSON de 5.9 MB) |
| Parametros activos | No aplica |
| Longitud de contexto | 3 caracteres a la izquierda y 3 a la derecha (bigramas y par de frontera incluidos) |
| Tipos de cuantizacion | No aplica (pesos en coma flotante dentro de JSON; sin pesos GGUF ni safetensors) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | JSON (`model_readings.json`, 5,935,656 bytes, SHA-256 `17306305d70add4bbe2cbced0d02aea4c181bc9dce4ad1cb34e8a5692781950d`) |

## Arquitectura y entrenamiento

El modelo combina dos clasificadores lineales independientes. El primero, el modelo de lecturas, recibe una palabra kanji con varias candidatas (807 palabras, por ejemplo 中 con なか, ちゅう, じゅう) y puntua cada candidata con un SVM lineal entrenado sobre caracteres vecinos; cuando se usa con MeCab se anaden tambien los tipos de palabra de la propia palabra y de sus vecinas, y solo se cambia la lectura de MeCab si otra candidata alcanza una probabilidad de 0.4. El segundo SVM decide si varias piezas segmentadas por MeCab forman en realidad una sola palabra con lectura propia (鱼市場, 世界中). Ademas, el fichero incluye 503 palabras con lectura fija (断捨離, entre otras) para casos que MeCab lee mal o no puede leer.

El entrenamiento se realizo con `LinearSVC` de scikit-learn (C = 0.3) y poda de pesos pequenos. Solo se usaron corpus cuya licencia permite publicar los pesos: Tanaka Corpus (CC BY 2.0 FR), transcripciones de Tatoeba revisadas por personas (CC BY 2.0 FR), ITA corpus (dominio publico), ROHAN de Masanori Morise (CC0 1.0) y el corpus de furigana de Aozora Bunko de NDL Lab (sin derechos de autor conocidos). Las lecturas se extrajeron de esos corpus, se normalizaron y se filtraron. Mistral Large 3 se uso para descartar ejemplos dudosos de entrenamiento (no genero ninguno) y las 503 palabras de lectura fija las escribio Claude y las reviso Mistral Large 3. No hubo RLHF ni DPO: son clasificadores supervisados clasicos.

## Capacidades

- Seleccion de lectura de kanji en contexto para 807 palabras polivalentes.
- Union de palabras fragmentadas por MeCab (鱼市場, 世界中) mediante un segundo SVM lineal.
- Lectura correcta de 503 palabras modernas o problematicas que MeCab no resuelve bien, con lectura fija (断捨離).
- Funcionamiento autonomo sin analizador morfologico ni diccionario usando solo los caracteres vecinos (solo para palabras de su vocabulario).
- Integracion con MeCab + `unidic-lite` usando tipos de palabra como caracteristicas adicionales, que es el modo recomendado.
- Ejecucion en CPU en Python puro, sin GPU, sin `transformers` y sin conexion a red.
- Inspeccion completa del modelo: el JSON contiene campos `tipo`, `nota`, `umbral`, `lexico`, `pesos`, `palabras`, `pesos_palabras`, `sesgo_palabras`, `umbral_palabras` y `lecturas`.
- No soporta generacion de texto, razonamiento general, codigo, tool calling, agentes ni vision.

## Casos de uso

- Edicion de texto japones con furigana: Furiganar lo usa para corregir la lectura de MeCab antes de renderizar los furigana, reduciendo los errores en palabras con multiples lecturas desde el 91.1 % al 95.3 %.
- Anotacion y creacion de materiales de aprendizaje de japones: generacion de lineas de lectura para textos destinados a estudiantes, donde palabras como 母 o 中 deben recibir la lectura contextual correcta.
- Preprocesado de TTS en japones: corrige lecturas ambiguas antes de sintetizar voz, evitando que un sintetizador pronuncie mal palabras como お母さん o 一日.
- Normalizacion de textos para pipelines de analisis morfologico: unir piezas que MeCab corta (鱼市場, 世界中的拆分) evita errores en busquedas, conteos de palabras e indexacion.
- Formacion de corpus anotados con furigana: el modelo sirve para generar lecturas preliminares sobre grandes volumenes de texto en CPU, sin infraestructura de GPU, que despues se revisan manualmente.
- Diccionarios digitales y lectores electronicos: resaltado y lectura de kanji contexto a contexto en aplicaciones locales, ya que el modelo cabe en un unico fichero de 5.9 MB y no requiere red.
- Aplicaciones de escritorio o embebidas sin acceso a red: al no depender de `transformers` ni de GPU, puede distribuirse dentro de una aplicacion local y ejecutarse incluso en maquinas modestas.

## Benchmarks y rendimiento

Evaluacion sobre KWDLC y el corpus anotado de Wikipedia (el model card se corta en la descripcion de la evaluacion, por lo que no se detallan las metricas por corpus).

| Metrica | Linea base (MeCab solo) | Con el modelo | Casos |
|---|---|---|---|
| Acierto en lecturas de palabras con multiples lecturas | 91.1 % | 95.3 % | 3,484 casos no usados en entrenamiento |

El resto de resultados de benchmarks no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM: 0, el modelo se ejecuta integramente en CPU.
- GPU: no se necesita ninguna (A100, H100, RTX 4090 u otras no aportan beneficio).
- Memoria: fichero JSON de 5.9 MB; huella en memoria del orden de decenas de MB con el diccionario cargado en Python.
- Despliegue: Python puro con `json` y `huggingface_hub` para la descarga; opcionalmente MeCab con `unidic-lite` para el modo recomendado. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma cuantitativa; el model card solo indica que la puntuacion se hace en CPU en Python puro.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Furiganar readings model | SVM lineales sobre caracteres y tipos de MeCab | No aplica (5.9 MB JSON) | 3 caracteres por lado | MIT | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| MeCab (con unidic-lite) | Analizador morfologico con diccionario | No aplica | Por palabra | Depende de la distribucion | Ampliamente disponible |
| Modelos de lenguaje japoneses para furigana (p. ej. basados en transformers) | Transformer generativo o etiquetador | Miles de millones | Miles de tokens | Variable | Requieren GPU y mayor infraestructura |

No se dispone de datos de benchmarks comparativos publicados con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Cubre solo 807 palabras con multiples lecturas y 503 palabras de lectura fija; fuera de ese vocabulario el modelo no aporta lectura o devuelve `None`.
- En modo autonomo (sin MeCab) solo puede decidir entre las palabras de su vocabulario y pierde las caracteristicas de tipos de palabra; el modo recomendado exige instalar MeCab con `unidic-lite`.
- Hay que pasarle unicamente la parte kanji de la palabra (弹 en 弹ける) y numeros escritos en kanji (一日, no 1日).
- Contexto limitado a 3 caracteres a la izquierda y 3 a la derecha; errores de segmentacion previos de MeCab o contextos muy alejados no se consideran.
- El umbral de cambio de lectura (0.4) prioriza no cambiar la lectura de MeCab, lo que reduce falsos positivos pero puede dejar errores cuando la confianza es baja.
- No es un modelo generativo: no traduce, no explica ni razona; solo etiqueta lecturas y uniones de palabras.
- El desarrollo se apoyo en modelos de IA externos (Mistral Large 3 y Claude) para filtrar ejemplos y escribir las 503 palabras de lectura fija, lo que conviene tener en cuenta en auditorias de calidad.
- Licencia MIT permite uso comercial, pero los corpus de entrenamiento tienen licencias propias (CC BY 2.0 FR, CC0 1.0, dominio publico) que conviene respetar en caso de redistribucion de datos derivados.
- La evaluacion solo incluye lecturas de palabras con multiples lecturas; no hay datos publicados de otros benchmarks ni de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/FlamingTelepath/furiganar-lectures-model
- MeCab: https://taku910.github.io/mecab/
- Tanaka Corpus: https://www.edrdg.org/wiki/Tanaka_Corpus.html
- Tatoeba downloads: https://tatoeba.org/downloads
- ITA corpus: https://github.com/mmorise/ita-corpus
- ROHAN: https://github.com/mmorise/rohan4600
- Aozora Bunko furigana corpus: https://github.com/ndl-lab/huriganacorpus-aozora
