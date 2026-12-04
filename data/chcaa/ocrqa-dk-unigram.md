# chcaa/ocrqa-dk-unigram

## Resumen

ocrqa-dk-unigram es un recurso de evaluación de calidad OCR para danés publicado por el Center for Humanities Computing de la Universidad de Aarhus (chcaa). No es un modelo neuronal: es un filtro Bloom que contiene 1.990.494 palabras danesas conocidas, desde el siglo XVIII hasta la actualidad, y que permite puntuar un texto OCR calculando la proporción de palabras distintas que resultan conocidas. Se trata de una adaptación al danés del filtro OCR-quality-assessment-unigram de Impresso, manteniendo el mismo formato de fichero, la misma normalización y la misma escala de puntuación que las versiones francesa y alemana.

El problema que resuelve es concreto: detectar y cuantificar la degradación de textos históricos digitalizados sin necesidad de un ground truth. Las herramientas basadas en listas de palabras modernas confunden la ortografía histórica (kiøb, huus, qv) con errores OCR, lo que infravalora la calidad real de corpus bien digitalizados. Este filtro incorpora léxicos históricos de DSL (ODS, DDO, Flexikon), COR1 de Dansk Sprognævn, topónimos y nombres propios, además de reglas de variantes ortográficas, lo que eleva la puntuación de texto histórico limpio de 0,70–0,84 a 0,93–0,98.

Es relevante para proyectos de humanidades digitales, archivos y bibliotecas que necesiten filtrar o priorizar documentos OCR antes de procesarlos con modelos de lenguaje, y para pipelines de control de calidad en digitalización masiva. El repositorio ocupa 0,0 GB y el filtro pesa 5 MB, por lo que el coste de integración es mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Filtro Bloom (pybloomfiltermmap3) sobre léxico normalizado |
| Parametros totales | 1.990.494 palabras conocidas (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (procesa el texto que se le entrega) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | danés (da) |
| Licencia | dsl-open-and-other-sources (DSL Open License y otras fuentes) |
| Formato de pesos | fichero .bloom (5 MB) + .bloom.json con parámetros de construcción |

## Arquitectura y entrenamiento

No hay red neuronal ni entrenamiento en el sentido habitual. El artefacto es un filtro Bloom construido a partir de varias fuentes léxicas y de conteos de corpus. La normalización aplicada es NFKC, minúsculas, conversión de puntuación y guiones en espacios y de dígitos en `0`, idéntica a la de Impresso. Los léxicos aceptados siempre como conocidos incluyen formas completas de ODS (1700–1950, ortografía antigua), DDO y Flexikon de DSL, COR1/Retskrivningsordbogen 5.1 de Dansk Sprognævn, topónimos de Danske Stednavne (unas 156.000 entidades), nombres de vías y distritos catastrales vía Datafordeler, GeoNames y nombres propios de Wikidata con al menos dos portadores daneses (81.000 nombres adicionales). Los diccionarios suman 1,77 millones de palabras distintas.

Sobre esa base se aplican conteos de frecuencia extraídos de unos 200 millones de tokens de subconjuntos limpios de Danish Dynaword (modernos: wikipedia, ft, tv2r, danske-taler; históricos: adl, grundtvig, kalliope, wikisource, gutenberg, jvj, relig, trykkefrihedens_skrifter), descartando documentos en alemán, francés o inglés mediante listas de stop-words de spaCy. Una palabra se acepta si su conteo es al menos `max(2, 2500 / longitud²)`, el ajuste de Impresso v2.0.0, lo que añade 65.000 palabras. Se incorporan además reglas de variantes ortográficas históricas (kiøb→køb, huus→hus, jndhold→indhold, qv→kv, høyst→højst, øxe→økse, ph→f) cuando la forma aparece al menos dos veces en corpus limpios o diez en conjuntos OCR de Dynaword (33.000 palabras), y todas las palabras con å se aceptan también en su grafía aa pre-1948 (23.500 palabras). Se excluyen nombres que parecen errores OCR de palabras comunes, abreviaturas de una o dos letras y nombres a una confusión típica de una palabra frecuente.

El filtro tiene una tasa de falsos negativos nula (nunca rechaza una palabra conocida) y una tasa de falsos positivos de aproximadamente 1 entre 20.000 palabras desconocidas.

## Capacidades

- Puntuación de calidad OCR de textos daneses: devuelve la proporción de palabras distintas reconocidas como conocidas, redondeada a tres decimales.
- Manejo de ortografía histórica danesa (siglos XVIII y XIX), incluyendo variantes aa/å, kiøb/køb, huus/hus.
- Cobertura de nombres propios: topónimos, vías, distritos catastrales, nombres y apellidos daneses.
- Compatibilidad de escala con las versiones francesa y alemana de Impresso, lo que permite comparar puntuaciones entre idiomas.
- Detección indirecta de texto no danés: los documentos en otros idiomas obtienen puntuaciones bajas.
- Integración ligera en pipelines Python mediante `pybloomfiltermmap3` y `huggingface_hub`.
- Procesamiento por fragmentos: la función de ejemplo puntúa cualquier cadena de texto sin límite de longitud.

## Casos de uso

- Control de calidad en digitalización masiva: puntuar cada documento OCR de un archivo histórico y marcar como prioritarios para revisión manual aquellos con puntuación por debajo de un umbral (por ejemplo, 0,85), usando la ventana de 5 MB del filtro para procesar millones de páginas sin coste de GPU.
- Filtrado previo a entrenamiento de modelos de lenguaje: descartar documentos con OCR deficiente antes de incluirlos en un corpus danés, evitando que errores sistemáticos contaminen el dataset.
- Evaluación comparativa de motores OCR: procesar el mismo documento con Tesseract, ABBYY o un modelo HTR y comparar sus puntuaciones para seleccionar el motor adecuado por tipo de fuente (gótica, Fraktur, imprenta moderna).
- Investigación en humanidades digitales: medir la calidad de corpus históricos (Enevældens Nyheder, Danmarks Breve) antes de aplicar análisis lingüístico o de extracción de entidades.
- Detección de idioma en corpus mixtos: identificar documentos en alemán, francés o inglés dentro de colecciones danesas por su baja puntuación, tal como se hizo al excluir los folletos de Trykkefrihedens Skrifter.
- Monitorización continua de pipelines de digitalización: integrar la función `ocrqa` en un servicio que registre la puntuación media por lote y alerte de regresiones tras cambios en el preprocesado de imágenes.
- Segmentación de colecciones por dificultad: agrupar documentos según su puntuación para asignar esfuerzo de corrección proporcional a la calidad detectada.

## Benchmarks y rendimiento

Evaluación sobre fragmentos de 3000 caracteres de documentos reservados (cada vigésimo documento apartado para test), solo documentos daneses:

| Texto | Solo Wikipedia (regla de frecuencia de Impresso) | Este modelo |
|---|---|---|
| Texto moderno limpio | 0,88–0,94 | 0,93–0,99 |
| Texto histórico limpio (1700–1900) | 0,70–0,84 | 0,93–0,98 |
| Enevældens Nyheder, 1660–1849 (OCR/HTR) | 0,71 | 0,91 |
| Danmarks Breve (OCR sin corregir) | 0,75 | 0,90 |

La mejora en texto moderno se atribuye en parte a que Folketinget, TV 2 y Danske Taler figuran entre las fuentes de conteo (los documentos de test están reservados, pero otros documentos de las mismas fuentes sí se usaron). Los conjuntos OCR/HTR no se emplearon para los conteos. El resultado principal es el de las filas históricas, donde una lista solo de Wikipedia confunde la ortografía antigua con errores OCR. Con errores OCR simulados sobre texto histórico limpio, la puntuación cae de forma monótona con la tasa de error de carácter; las simulaciones incluyen confusiones danesas y de Fraktur: æ/œ, ø/ö, å/aa, ſ/f, e/c, rn/m, letras omitidas y palabras partidas.

## Requisitos de hardware

- VRAM: no aplica; el filtro reside en memoria RAM o mapeado en disco.
- Espacio en disco: 5 MB para el fichero .bloom más el .bloom.json de parámetros.
- Memoria: unos pocos megabytes al cargar el filtro con `pybloomfiltermmap3`; el coste depende del texto a puntuar, no del modelo.
- GPU: no necesaria; funciona en cualquier CPU.
- Cabe en cualquier máquina, incluidos contenedores pequeños y entornos serverless.
- Despliegue: script Python con `pybloomfiltermmap3` y `huggingface_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados; al ser una búsqueda en filtro Bloom por palabra, el coste dominante es la normalización y el split del texto.

## Comparativa con modelos similares

| Recurso | Idiomas | Tamaño | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chcaa/ocrqa-dk-unigram | da | 1.990.494 palabras, 5 MB | Filtro Bloom con léxico histórico y conteos de corpus | dsl-open-and-other-sources | Hugging Face |
| impresso-project/OCR-quality-assessment-unigram | fr, de | no disponible en la información | Filtro Bloom, misma escala y formato | no disponible | Hugging Face |
| Lista solo de Wikipedia (regla de frecuencia de Impresso) | da | no disponible | Léxico moderno sin reglas históricas | no disponible | no disponible |

El modelo se posiciona como la adaptación danesa del recurso de Impresso; la comparativa con alternativas neuronales de scoring OCR no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El filtro mide palabras desconocidas, no errores OCR: el vocabulario especializado, las entidades nombradas poco frecuentes y el texto en otros idiomas reducen la puntuación aunque el OCR sea correcto.
- La puntuación es una proporción de palabras distintas conocidas; no distingue entre un error de un carácter y una palabra completamente corrupta.
- Solo cubre danés; textos multilingües o con citas largas en otros idiomas obtendrán puntuaciones artificialmente bajas.
- El filtro admite falsos positivos en aproximadamente 1 de cada 20.000 palabras desconocidas, por lo que puntuaciones muy altas no garantizan OCR perfecto.
- El fichero .bloom no es reversible: no puede leerse como lista de palabras, lo que limita la depuración de por qué una palabra concreta se considera conocida o no.
- La licencia dsl-open-and-other-sources combina la DSL Open License con otras fuentes (Datafordeler, GeoNames, Wikidata, Dansk Sprognævn); es necesario revisar cada licencia para uso comercial.
- La mejora en texto moderno está parcialmente inflada por el solapamiento de fuentes entre conteo y test, aunque los documentos concretos estén reservados.
- No se han publicado resultados de latencia ni throughput, ni comparativas con alternativas neuronales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chcaa/ocrqa-dk-unigram
- Modelo de referencia de Impresso: https://huggingface.co/impresso-project/OCR-quality-assessment-unigram
- Licencia DSL Open: https://korpus.dsl.dk/resources/licences/dsl-open.html
- Recursos de DSL: https://korpus.dsl.dk/resources/index.html
- Dansk Sprognævn / Ordregister: https://ordregister.dk/
- Datafordeler: https://datafordeler.dk/
- GeoNames: https://www.geonames.org/
- Wikidata: https://www.wikidata.org/
- Dataset Danish Dynaword: https://huggingface.co/datasets/danish-foundation-models/danish-dynaword
