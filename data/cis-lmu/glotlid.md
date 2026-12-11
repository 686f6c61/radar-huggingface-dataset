# cis-lmu/glotlid

## Resumen

GlotLID es un modelo de identificacion de idioma (language identification, LID) desarrollado por el grupo CIS de la Universidad Ludwig Maximilian de Munich (LMU). Se distribuye como un clasificador de texto basado en fastText que cubre un numero excepcionalmente amplio de idiomas: mas de 2000 codigos ISO 639-3, incluyendo lenguas de bajos recursos, variedades historicas y dialectos que practicamente ningun otro modelo LID cubre. Resuelve el problema de clasificar texto en un espacio linguistico muy fragmentado, donde los modelos convencionales suelen limitarse a unos cientos de idiomas.

El modelo se publico en octubre de 2023 junto con el paper "GlotLID: Language Identification for Low-Resource Languages" (arXiv:2310.16248) y se entrena sobre el corpus GlotLID, construido a partir de GlotStoryBook, GlotSparse y otros recursos multilingues. Su relevancia actual radica en que es una pieza clave para pipelines de filtrado de datos multilingues en el entrenamiento de LLMs, donde la identificacion fiable de idiomas de bajos recursos es un cuello de botella.

Al ser un modelo fastText, es extremadamente ligero y rapido en comparacion con clasificadores basados en transformers, lo que lo hace adecuado para procesar corpus de miles de millones de documentos. La ficha se centra en sus caracteristicas tecnicas y de despliegue, dado que no es un modelo generativo sino un clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con n-gramas de caracteres y subwords) |
| Parametros totales | no disponible (el repositorio ocupa 10,2 GB, incluyendo pesos y artefactos auxiliares) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador por documento/linea; no tiene ventana de contexto) |
| Tipos de cuantizacion | no disponible (fastText usa representaciones propias en formato binario; no hay cuantizacion tipo GGUF/AWQ) |
| Idiomas soportados | mas de 2000 codigos ISO 639-3 (af, am, ar, az, be, bg, bn, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, ga, gl, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, ko, lt, lv, mk, ml, mn, mr, ms, mt, nl, no, pa, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, ta, te, th, tr, uk, ur, vi, zh, zu, entre muchos otros, incluyendo lenguas de bajos recursos y variedades historicas) |
| Licencia | Apache 2.0 con avisos adicionales (apache-2.0-plus-notices) |
| Formato de pesos | fastText binario (.bin) y vectores (.vec) |

## Arquitectura y entrenamiento

GlotLID emplea la arquitectura clasica de fastText para clasificacion de texto: una capa de embedding promedio sobre n-gramas de caracteres (con buckets de subwords) seguida de una capa lineal con softmax sobre las etiquetas de idioma. Esta eleccion es deliberada: permite entrenar y ejecutar inferencia a velocidades muy superiores a las de un transformer, a costa de una capacidad de modelado limitada. El modelo se entrena sobre el corpus GlotLID, construido a partir de GlotStoryBook (textos paralelos multilingues), GlotSparse y otros recursos, con un pipeline de limpieza y deduplicacion descrito en el paper.

El paper introduce tecnicas de balanceo y aumento de datos para lenguas de bajos recursos, asi como una evaluacion especifica en idiomas con pocos hablantes. No hay RLHF, DPO ni etapas de alineacion, ya que no es un modelo generativo. La innovacion principal es la cobertura: supera los 2000 idiomas, un orden de magnitud por encima de la mayoria de modelos LID comerciales o academicos (por ejemplo, los basados en CLD3 o los LID de transformers que rara vez superan los 100-300 idiomas).

## Capacidades

- Clasificacion de texto por idioma entre mas de 2000 codigos ISO 639-3.
- Deteccion de lenguas de bajos recursos y variedades historicas (por ejemplo, alto aleman antiguo, griego antiguo, sánscrito, etc.).
- Manejo de texto corto y ruidoso (comentarios, titulos, mensajes) gracias al uso de n-gramas de caracteres.
- Salida con etiqueta de idioma y puntuacion de confianza (probabilidad softmax).
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking ni capacidades de vision o audio.
- Capacidad multilingue: es su funcion principal, cubriendo practicamente todo el espectro de lenguas escritas con codificacion ISO 639-3.
- No genera texto, traduccion ni resumen; su unica tarea es la clasificacion.

## Casos de uso

- Filtrado de corpus para entrenamiento de LLMs: clasificar cada documento de un crawl web (por ejemplo, Common Crawl) por idioma antes de incluirlo en el dataset de preentrenamiento, usando la etiqueta y la confianza para descartar documentos mal etiquetados o de idiomas no deseados. Es adecuado por su velocidad y cobertura de lenguas de bajos recursos.
- Enrutamiento multilingue en atencion al cliente: detectar el idioma de cada mensaje entrante para dirigirlo al agente o al modelo generativo especializado en ese idioma, con soporte para lenguas minoritarias que otros LID no reconocen.
- Moderacion de contenido en plataformas globales: identificar el idioma de publicaciones y comentarios para aplicar politicas y modelos de moderacion especificos por idioma, incluyendo variedades regionales.
- Investigacion linguistica y sociolinguistica: etiquetar grandes colecciones de textos (periodicos historicos, transcripciones, redes sociales) por idioma y variedad para estudios de frecuencia, cambio linguistico o dialectologia.
- Construccion de datasets paralelos: en combinacion con GlotStoryBook u otros corpus, verificar y limpiar alineaciones bilingues detectando pares mal emparejados por idioma.
- Preprocesamiento en pipelines de traduccion automatica: seleccionar el modelo de traduccion adecuado o validar que el texto de entrada esta en el idioma esperado antes de invocar un sistema NMT.
- Analisis de mercado y escucha social: segmentar menciones y resenas por idioma para agregar sentiment y topicos por region linguistica, incluyendo idiomas con pocos recursos que las herramientas comerciales no cubren.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado (arXiv:2310.16248) contiene la evaluacion del modelo, pero los valores concretos no se incluyen en la informacion proporcionada; consultese el paper para las metricas de precision, recall y F1 por idioma.

## Requisitos de hardware

- VRAM estimada: el modelo fastText es muy ligero en inferencia; el repositorio completo ocupa 10,2 GB, pero el modelo en si puede cargarse en memoria RAM/VRAM del orden de cientos de MB a pocos GB segun el numero de idiomas y buckets. No requiere GPU para funcionar.
- GPU recomendadas: no es necesario GPU; funciona en CPU. Si se procesan corpus masivos en paralelo, cualquier GPU moderna (RTX 4090, A100, H100) puede acelerar el preprocesamiento por lotes, pero el cuello de botella suele ser I/O.
- Cabe en cualquier consumer GPU y en la mayoria de entornos CPU; incluso en Raspberry Pi o contenedores de baja memoria con la version reducida.
- Opciones de despliegue: fastText (Python/C++), carga directa con `fasttext.load_model`, integracion en pipelines de Spark o Dask para procesamiento distribuido, y servidores de inferencia ligeros (FastAPI, ONNX si se exporta).
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica fastText procesa millones de documentos por minuto en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| GlotLID (cis-lmu) | mas de 2000 | fastText | Apache 2.0 + avisos | Hugging Face |
| CLD3 (Google) | ~160 | red neuronal ligera | Apache 2.0 | open source |
| langid.py | ~97 | naive Bayes | BSD | open source |
| fastText lid.176 (Facebook) | 176 | fastText | CC BY-SA 3.0 | open source |

GlotLID destaca por su cobertura de idiomas muy superior a las alternativas, a costa de una evaluacion mas compleja por la cantidad de lenguas de bajos recursos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no responde preguntas, no traduce ni resume.
- La precision en lenguas de bajos recursos con pocos datos de entrenamiento puede ser inferior a la de idiomas mayoritarios; conviene validar con un conjunto propio antes de usarlo en produccion.
- Riesgo de confusion entre lenguas cercanas o variedades dialectales (por ejemplo, variedades del arabe, del chino o del quechua), especialmente en textos muy cortos.
- No modela contexto largo: clasifica fragmentos o documentos, no secuencias extensas con cambios de idioma internos.
- La licencia Apache 2.0 incluye avisos adicionales (apache-2.0-plus-notices); revisar el archivo LICENSE antes de uso comercial para conocer las obligaciones de atribucion.
- El repositorio es grande (10,2 GB) por incluir artefactos auxiliares; el modelo efectivo es mucho mas pequeno, pero hay que seleccionar los archivos necesarios al desplegar.
- No hay garantia de actualizacion continua; la ultima actualizacion del repositorio es de diciembre de 2026 segun los metadatos, pero la version del paper es de 2023.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cis-lmu/glotlid
- Paper: https://arxiv.org/abs/2310.16248
- Corpus GlotLID: https://huggingface.co/datasets/cis-lmu/glotlid-corpus
- Dataset GlotStoryBook: https://huggingface.co/datasets/cis-lmu/GlotStoryBook
- Dataset GlotSparse: https://huggingface.co/datasets/cis-lmu/GlotSparse
- fastText (libreria): https://fasttext.cc/
