# cis-lmu/glotlid

## Resumen

GlotLID es un modelo de identificacion de idiomas desarrollado por el grupo CIS (Center for Information and Language Processing) de la Universidad Ludwig Maximilian de Munich (LMU). Se distribuye como un clasificador de texto basado en FastText, entrenado para reconocer mas de 2000 codigos de idioma (incluyendo variedades y lenguas de bajos recursos), lo que lo convierte en una de las herramientas de deteccion linguistica con mayor cobertura disponible en codigo abierto.

El modelo resuelve el problema de la identificacion automatica de idioma en corpus multilingues masivos, un paso previo critico para la filtracion de datos de entrenamiento de modelos de lenguaje, la construccion de datasets paralelos y el enrutamiento de contenido en aplicaciones multilingues. Su relevancia actual radica en que cubre lenguas de bajos recursos que otros detectores (como los basados en CLD3 o fastText lid.176) no contemplan, y se apoya en el corpus GlotLID-Corpus publicado por el mismo grupo.

Al ser un modelo FastText, no es un transformer generativo: es un clasificador ligero de bolsas de n-gramas que produce una etiqueta de idioma y una puntuacion de confianza. El repositorio ocupa 10,2 GB, lo que refleja el gran numero de clases y los datos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastText (clasificador lineal con embeddings de n-gramas de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador por documento o fragmento; no tiene ventana de contexto en el sentido de un LLM) |
| Tipos de cuantizacion | no disponible (formato nativo FastText, no requiere cuantizacion) |
| Idiomas soportados | mas de 2000 codigos de idioma (ISO 639-3 y variantes; la lista completa aparece en la model card) |
| Licencia | apache-2.0-plus-notices (licencia personalizada; ver fichero LICENSE del repositorio) |
| Formato de pesos | FastText (binario .bin / .ftz, libreria fasttext) |

## Arquitectura y entrenamiento

GlotLID emplea la arquitectura FastText para clasificacion de texto: representa cada documento como la media de embeddings de n-gramas de caracteres y aplica una capa lineal con softmax sobre las clases de idioma. Esta arquitectura es extremadamente rapida en inferencia (millones de documentos por minuto en CPU) y no requiere GPU, lo que la hace idonea para procesar corpus a gran escala.

El entrenamiento se realizo sobre el corpus GlotLID-Corpus, un dataset multilingue recopilado por el mismo grupo (CIS-LMU) que cubre miles de idiomas con datos de fuentes como GlotSparse y GlotStoryBook. La model card no detalla el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o calibracion de umbrales; estos datos no estan disponibles en la informacion proporcionada. La innovacion principal es la cobertura de clases (mas de 2000 idiomas) y el uso de umbrales de confianza calibrados para reducir falsos positivos en lenguas de bajos recursos.

## Capacidades

- Identificacion de idioma a nivel de documento o fragmento de texto, devolviendo codigo de idioma y puntuacion de confianza.
- Cobertura de mas de 2000 codigos de idioma, incluyendo lenguas de bajos recursos y variedades regionales.
- Clasificacion multietiqueta opcional (el modelo puede devolver las k etiquetas mas probables).
- Procesamiento muy rapido en CPU, adecuado para corpus de gran volumen.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: si, es su funcion principal.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtracion de corpus para entrenamiento de LLM: GlotLID permite etiquetar millones de documentos web por idioma antes de incluirlos en un dataset de preentrenamiento, descartando documentos en idiomas no deseados o mal etiquetados. Su velocidad en CPU y su cobertura de mas de 2000 idiomas lo hacen adecuado para pipelines de Common Crawl.
- Construccion de datasets paralelos: al identificar el idioma de cada oracion en un corpus multilingue, se pueden agrupar pares de oraciones por idioma para entrenar modelos de traduccion o alineamiento.
- Enrutamiento de contenido en aplicaciones multilingues: un servicio web puede detectar el idioma de la consulta del usuario y dirigirla al modelo o respuesta adecuada, usando la puntuacion de confianza para decidir si se necesita intervencion humana.
- Analisis de datos de redes sociales: clasificar publicaciones por idioma para estudios sociolinguisticos o de monitoreo de discurso, incluyendo lenguas minoritarias que otros detectores no cubren.
- Deteccion de idioma en pipelines de OCR y transcripcion: tras extraer texto de imagenes o audio, GlotLID etiqueta el idioma resultante para decidir el siguiente paso del pipeline (traduccion, moderacion, indexacion).
- Control de calidad de datasets anotados: verificar que los datos etiquetados como un idioma concreto realmente lo estan, detectando errores de anotacion en corpus de investigacion.
- Preprocesamiento para busqueda multilingue: indexar documentos por idioma para habilitar filtros y ranking especificos por lengua en motores de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo FastText se ejecuta en CPU; no requiere GPU).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en consumer GPU: no aplica, no necesita GPU.
- Opciones de despliegue: libreria oficial `fasttext` (Python/C++), servidores de inferencia personalizados, integracion en pipelines de procesamiento de datos (Spark, Dask). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos transformer.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; FastText es conocido por su alta velocidad en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlotLID (cis-lmu) | FastText | mas de 2000 | no aplica | apache-2.0-plus-notices | Hugging Face |
| fastText lid.176 | FastText | 176 | no aplica | MIT (fastText) | fastText oficial |
| CLD3 (Google) | Red neuronal ligera | ~100 | no aplica | Apache 2.0 | GitHub |
| lingua-py | Naive Bayes / n-gramas | ~75 | no aplica | Apache 2.0 | PyPI |

GlotLID destaca por su cobertura de idiomas (mas de 2000 frente a 176 de fastText lid.176 o ~100 de CLD3), a costa de un repositorio mucho mayor (10,2 GB) y una licencia personalizada que requiere revisar los avisos incluidos.

## Limitaciones y advertencias

- Sesgos conocidos: el rendimiento puede degradarse en lenguas con pocos datos de entrenamiento o en textos muy cortos (menos de una frase), donde la identificacion es menos fiable.
- Riesgo de confusion entre idiomas cercanos o variedades dialectales (por ejemplo, entre lenguas eslavas o entre variedades del arabe), especialmente con fragmentos breves.
- La puntuacion de confianza debe interpretarse con umbrales calibrados; no se garantiza una precision uniforme entre las mas de 2000 clases.
- Limitaciones de contexto: es un clasificador por documento o fragmento; no modela contexto largo ni dependencias entre documentos.
- Restricciones de licencia: la licencia es "apache-2.0-plus-notices", no Apache 2.0 estandar; es necesario revisar el fichero LICENSE del repositorio para conocer los avisos adicionales antes de uso comercial.
- Caveat para produccion: el repositorio ocupa 10,2 GB, lo que puede ser excesivo para entornos con almacenamiento limitado; conviene evaluar si la cobertura completa de idiomas es necesaria o si basta un subconjunto.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento ni comprension semantica profunda.

## Enlaces

- Hugging Face: https://huggingface.co/cis-lmu/glotlid
- Dataset GlotLID-Corpus: https://huggingface.co/datasets/cis-lmu/glotlid-corpus
- Dataset GlotSparse: https://huggingface.co/datasets/cis-lmu/GlotSparse
- Dataset GlotStoryBook: https://huggingface.co/datasets/cis-lmu/GlotStoryBook
- Libreria FastText: https://fasttext.cc/
