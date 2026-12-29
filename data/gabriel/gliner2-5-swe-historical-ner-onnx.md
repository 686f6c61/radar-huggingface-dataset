# Gabriel/gliner2.5-swe-historical-ner-onnx

## Resumen

GLiNER2.5 swe historical NER ONNX es una adaptacion en formato ONNX de `fastino/gliner2.5-multi-v1` (Apache 2.0), afinada para extraer entidades nombradas en sueco historico mediante un esquema de NER de marcado libre (zero-shot) con etiquetas definidas por el usuario. La publica el usuario Gabriel como modelo experimental (0 descargas, 0 likes en el momento de la consulta) sobre el pipeline `token-classification`, con pesos cuantizados a 4 bits y un repositorio de 0,1 GB pensado para ejecutarse en el navegador con WebGPU.

El modelo identifica personas, lugares, fechas, oficios, organizaciones y sumas de dinero, y permite anadir tipos adicionales describiendolos en el prompt (por ejemplo, *ship* o *time of day*). Su caso de uso principal declarado es el proyecto RA-ATR de Riksarkivet, que lo emplea para sugerir etiquetas en archivos historicos digitalizados. Por su tamano (125 MB el fichero `model_q4.onnx`) y su licencia permisiva, resulta relevante para labores de etiquetado asistido en corpus diplomaticos y archivisticos suecos sin infraestructura GPU dedicada.

La arquitectura subyacente es la de GLiNER2.5 (familia de modelos de extraccion de entidades basada en transformer codificador con una cabeza de puntuacion por span y tipo), pero la model card no detalla el numero de parametros ni la longitud de contexto del modelo base; la adaptacion reescribe el grafo sin la busqueda de nombres de la libreria `gliner2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador con cabeza de clasificacion por span y tipo (GLiNER2.5); grafo ONNX propio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la inferencia evalua spans de hasta 24 palabras |
| Tipos de cuantizacion | pesos 4 bits (`model_q4.onnx`) |
| Idiomas soportados | sueco (`sv`), orientado a sueco historico |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_q4.onnx`) |
| Tamano del fichero | 125 MB (repositorio de 0,1 GB) |
| Libreria | `onnx` (no compatible con `gliner2`) |
| Modelo base | `fastino/gliner2.5-multi-v1` |
| Entradas | `ids`/`ids_mask`, `words`/`words_mask`, `kinds`/`kinds_mask`, `spans` (todos int64) |
| Salida | `out` float32 `[c, q]` (logits; sigmoid = confianza) |
| Pipeline HF | token-classification |

## Arquitectura y entrenamiento

El modelo parte de `fastino/gliner2.5-multi-v1` y se reentrena para NER zero-shot sobre texto sueco historico. La inferencia recibe los tokens (`ids`), los inicios de palabra (`words`), las posiciones de las etiquetas del prompt (`kinds`) y los spans candidatos (`spans`), y devuelve una matriz `[c, q]` con una puntuacion por span y tipo. El grafo ONNX es propio del autor y omite la busqueda interna de nombres de la libreria `gliner2`; las entradas son todas int64 y pueden rellenarse hasta un tamano fijo para acelerar WebGPU (las mascaras indican que entradas son reales). Un `vocabulary.json` recortado elimina piezas no usadas en sueco e ingles.

El entrenamiento combina varios corpus: SWENER-1800 (Riksarkivet/Språkbanken, CC BY 4.0), SUCX 3.0 NER (KBLab, CC BY 4.0), cartas suecas antiguas de 1380 a 1382 etiquetadas manualmente para la tesis de master *Old Swedish Entities* (Linnaeus University, 2026) y textos suecos diacronicos de Riksarkivet (MIT). En estos ultimos, las seis categorias principales se etiquetaron con un modelo entrenado sobre SWENER-1800 y otras categorias con Gemma 4 31B; tambien se anotaron categorias adicionales en parte del conjunto de entrenamiento de SWENER-1800. El texto se corto en fragmentos, se variaron las redacciones y el orden de las etiquetas, y se mantuvieron las mayusculas. Los umbrales publicados por categoria (person 0.30, place 0.40, date 0.40, occupation 0.75, organisation 0.55, money 0.80) se seleccionaron sobre validacion retenida.

## Capacidades

- Extraccion zero-shot de entidades con etiquetas definidas en el prompt (`E` vector), incluyendo nuevas categorias no vistas en entrenamiento.
- Entidades cubiertas de serie: persona (con cargo u oficio), lugar (paises, ciudades, parroquias, granjas, calles y aguas), fecha, oficio, organizacion y cantidad monetaria.
- Evaluacion de spans candidatos mediante puntuacion sigmoidal por span y tipo.
- Ejecucion en navegador con ONNX Runtime sobre CPU o WebGPU (sin dependencia de `gliner2`).
- Preserva mayusculas del texto original para el reconocimiento.
- No incluye capacidades generativas, de razonamiento, vision ni tool calling.

## Casos de uso

- Etiquetado asistido en RA-ATR: el modelo sugiere automaticamente etiquetas de personas y lugares en transcripciones archivisticas antes de la revision humana, reduciendo el coste de anotacion manual en archivos digitales suecos.
- Busqueda y recuperacion sobre corpus diplomaticos historicos: al extraer entidades limitadas por fecha y lugar, permite indexar documentos medievales y facilitar consultas tipo "documentos que nombran X parroquia en 1380-1382".
- Enriquecimiento de catálogos de bibliotecas y archivos: detectar oficios, organizaciones y montos monetarios en boletines historicos permite construir campos estructurados para registros catalograficos.
- Analisis economico de fuentes historicas: la extraccion de sumas monetarias (con F1 exacto 0.77) facilita estudios cuantitativos de precios y transacciones en documentos antiguos.
- Pipelines de transcripcion asistida: al ejecutarse en navegador y ser ligeros, pueden integrarse en herramientas web para revisar entidades sobre los textos devueltos por modelos de transcripcion manual.
- Prototipado de NER zero-shot en sueco moderno: aunque no medido en sueco moderno, las mismas etiquetas pueden probarse como linea base para nuevas categorias especificas antes de reentrenar.
- Extraccion de nuevas categorias bajo demanda: mediante prompts como *ship* o *time of day*, el mismo modelo admite ampliar el conjunto de tipos sin reentrenamiento.

## Benchmarks y rendimiento

Metricas declaradas por el autor sobre la particion de evaluacion de SWENER-1800 (exacto = limites coinciden exactamente con los expertos; touching = comparte una palabra):

| Tipo | F1 exacto | F1 touching |
|---|---|---|
| person | 0.82 | 0.96 |
| place | 0.72 | 0.87 |
| date | 0.75 | 0.88 |
| occupation | 0.83 | 0.86 |
| organisation | 0.68 | 0.74 |
| money | 0.77 | 0.89 |

En 75 cartas medievales etiquetadas por expertos no vistas en entrenamiento, el modelo antes de cuantizar obtuvo F1 exacto 0.95 / touching 0.98 para personas y 0.95 / 0.97 para lugares. Para categorias no aprendidas: 0.61 touching en *times of the day* y 0.15 en *symptoms* (umbral 0.3, modelo previo a la cuantizacion). No hay comparativas publicadas frente a modelos de la misma categoría.

## Requisitos de hardware

- Inferencia en CPU: viable por el tamano (125 MB, 4 bits), orientado a ejecucion en navegador.
- GPU: no se especifican modelos recomendados; WebGPU permite acelerar la decodificacion usando `ids_mask`, `words_mask` y `kinds_mask` con tamanos fijos.
- Consumer GPU: cabe en cualquier GPU con soporte WebGPU o en equipos de escritorio comunes por el tamano del fichero.
- Despliegues recomendados: ONNX Runtime (CPU o WebGPU) con los ficheros `model_q4.onnx`, `vocabulary.json` y `tokenizer.json`; no funciona con `gliner2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Gabriel/gliner2.5-swe-historical-ner-onnx | no disponible | no disponible | F1 exacto 0.68-0.83 en SWENER-1800 (segun tipo); 0.95 en cartas medievales para person/place | Apache 2.0 | ONNX 4-bit, 125 MB |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | Referencia base, sin afinado historico | Apache 2.0 | Modelo original |
| Otros NER suecos (SWENER-1800) | no disponible | no disponible | no disponible en esta ficha | variable | no disponible |

## Limitaciones y advertencias

- No evaluado en otros idiomas, en sueco moderno ni sobre salidas de modelos de transcripcion.
- El rendimiento en categorias no aprendidas es bajo (0.61 touching en *time of day*, 0.15 en *symptoms*): las etiquetas nuevas requieren validacion manual.
- Los titulos se incorporan al nombre de la persona, coherente con los datos de entrenamiento; esto puede no coincidir con esquemas que separan cargo y nombre.
- Requiere revision humana: el autor recomienda que una persona verifique los resultados.
- Parte del corpus de entrenamiento fue etiquetado por modelos (incluido Gemma 4 31B), lo que puede introducir sesgos y errores sistematicos.
- Licencia Apache 2.0 permite uso comercial, pero los datasets subyacentes tienen sus propias condiciones (CC BY 4.0 en SWENER-1800 y SUCX 3.0 NER; MIT en textos diacronicos), que hay que respetar al redistribuir derivados.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni auditorias externas publicadas.

## Enlaces

- [Hugging Face: Gabriel/gliner2.5-swe-historical-ner-onnx](https://huggingface.co/Gabriel/gliner2.5-swe-historical-ner-onnx)
- [Modelo base fastino/gliner2.5-multi-v1](https://huggingface.co/fastino/gliner2.5-multi-v1)
- [Proyecto RA-ATR (AI-Riksarkivet)](https://github.com/AI-Riksarkivet/ra-atr)
- [Dataset Riksarkivet/swener_1800](https://huggingface.co/datasets/Riksarkivet/swener_1800)
- [Dataset KBLab/sucx3_ner](https://huggingface.co/datasets/KBLab/sucx3_ner)
- [Dataset Riksarkivet/mini_cleaned_diachronic_swe](https://huggingface.co/datasets/Riksarkivet/mini_cleaned_diachronic_swe)
- [Tesis Old Swedish Entities (Linnaeus University, 2026)](https://urn.kb.se/resolve?urn=urn:nbn:se:lnu:diva-148739)
- [SDHK (Riksarkivet)](https://sok.riksarkivet.se/sdhk)
- [Gemma 4 31B it qat w4a16 ct](https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct)
