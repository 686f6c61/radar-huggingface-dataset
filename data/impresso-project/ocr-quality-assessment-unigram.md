# impresso-project/OCR-quality-assessment-unigram

## Resumen

El repositorio `impresso-project/OCR-quality-assessment-unigram` no contiene un modelo de lenguaje neuronal, sino un conjunto de listas de palabras conocidas (datos unigram) almacenadas en formato Bloom filter, disenadas para evaluar de forma eficiente y robusta la calidad del texto resultante de procesos de OCR (reconocimiento optico de caracteres) en corpus historicos de prensa. Lo desarrolla el proyecto impresso, una iniciativa de investigacion centrada en el procesamiento de colecciones digitalizadas de periodicos.

El mecanismo es sencillo pero efectivo: se normaliza el texto OCR (minusculas, NFKC, digitos mapeados a `0` y puntuacion convertida en espacios) y se consulta cada token contra un Bloom filter que contiene vocabulario conocido extraido de volcados de Wikipedia. Los tokens ausentes se interpretan como posibles errores de OCR. El repositorio ocupa aproximadamente 0,1 GB e incluye ficheros con prefijo `ocrqa-` que codifican modelo, version e idioma (por ejemplo, `ocrqa-wp_v1.0.6-de.bloom`).

Su relevancia actual radica en que ofrece una alternativa ligera y determinista frente a modelos neuronales para control de calidad de digitalizacion, con muy bajo coste computacional y sin necesidad de GPU, integrable directamente en pipelines de procesamiento documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloom filter sobre listas de palabras unigram (no es una red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Frances y aleman |
| Licencia | GPL-3.0 |
| Formato de pesos | Ficheros Bloom filter (`pybloomfiltermmap3`, extension `.bloom`) |

## Arquitectura y entrenamiento

No se trata de un transformer ni de un modelo neuronal. Cada fichero `.bloom` es un filtro de Bloom probabilista construido a partir de listas de palabras conocidas, mayoritariamente derivadas de volcados de Wikipedia de 2019. El proceso de compilacion normaliza las palabras a minusculas, aplica normalizacion Unicode NFKC, convierte todos los digitos en `0` y sustituye numerosos signos de puntuacion y simbolos no alfanumericos por espacios.

El modelo se actualiza por versiones: la v1.0.5 fue la release inicial con listas de impresso 1 (solo de uso interno), y la v1.0.6 anadio palabras de alta frecuencia para aleman (incluida ortografia historica) y algunas para frances, con vistas a su uso en la webapp y la API de impresso. No hay datos publicados sobre numero de tokens de entrenamiento ni sobre procesos de RLHF/DPO, ya que no aplican a esta tecnologia.

## Capacidades

- Evaluacion de calidad de texto OCR mediante deteccion de palabras desconocidas.
- Normalizacion configurable de texto (NFKC, minusculas, mapeo de digitos y puntuacion).
- Consulta rapida de pertenencia de tokens a un vocabulario conocido mediante Bloom filter.
- Soporte para frances y aleman.
- Integracion con Python 3.11 mediante `cython`, `pybloomfiltermmap3` y `huggingface_hub`.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Control de calidad en pipelines de digitalizacion de prensa historica: tras el OCR, se tokeniza el texto y se calcula la proporcion de tokens desconocidos para marcar paginas o articulos con posible degradacion, permitiendo priorizar revision manual.
- Filtrado previo en proyectos de humanidades digitales: descartar o marcar automaticamente documentos con alta tasa de errores antes de incorporarlos a un corpus de investigacion.
- Segmentacion de calidad por idioma en colecciones multilingues: al disponer de filtros separados para frances y aleman, se puede evaluar cada documento contra el filtro del idioma esperado y detectar asignaciones erroneas.
- Monitorizacion continua de pipelines OCR en produccion: integrar la consulta al Bloom filter en un servicio que registre metricas de calidad por lote y alerte de regresiones tras cambios en el motor OCR.
- Enriquecimiento de metadatos en APIs documentales: exponer una puntuacion de calidad OCR por registro en la API de impresso para que los usuarios filtren resultados por fiabilidad.
- Validacion de vocabulario en tareas de correccion ortografica: usar los tokens desconocidos como candidatos a correccion o como entrada para modelos posteriores de post-procesado.
- Investigacion sobre evolucion ortografica: comparar tasas de palabras desconocidas frente a listas modernas de Wikipedia para estudiar variantes historicas del aleman o el frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU.
- CPU: cualquier CPU moderna es suficiente; el Bloom filter se mapea en memoria (`pybloomfiltermmap3`).
- Memoria RAM: el repositorio completo ocupa aproximadamente 0,1 GB, por lo que cada filtro cabe holgadamente en memoria en equipos convencionales.
- GPU recomendadas: no aplica.
- Opciones de despliegue: scripts Python propios con `pybloomfiltermmap3` y `huggingface_hub`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser consultas de pertenencia en un Bloom filter, se espera un coste por token muy bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Uso principal |
|---|---|---|---|---|
| impresso-project/OCR-quality-assessment-unigram | Bloom filter de palabras unigram | Frances, aleman | GPL-3.0 | Evaluacion de calidad OCR |
| Diccionarios Hunspell | Listas de palabras y reglas morfologicas | Multiples | Varía (LGPL/GPL/MPL) | Correccion ortografica |
| Modelos de lenguaje para perplejidad (p. ej. n-gramas o LM pequenos) | Estadistico o neuronal | Multiples | Variable | Scoring de fluidez textual |

No se dispone de datos comparativos de rendimiento publicados entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se soportan frances y aleman; otros idiomas no estan cubiertos.
- Las listas de palabras provienen de volcados de Wikipedia de 2019 y deberian actualizarse con volcados mas recientes.
- Al ser un Bloom filter, existen falsos positivos (palabras erroneas que podrian considerarse conocidas); la tasa depende de la configuracion del filtro y no se documenta.
- La normalizacion agresiva (digitos a `0`, puntuacion a espacios) puede ocultar ciertos errores OCR que afecten solo a signos o cifras.
- El vocabulario de Wikipedia no refleja necesariamente la ortografia historica de la prensa antigua, lo que puede generar falsos negativos en palabras validas pero arcaicas; la v1.0.6 mitiga parcialmente esto en aleman.
- La licencia GPL-3.0 impone obligaciones de copyleft en caso de distribucion de software derivado; debe revisarse su compatibilidad con el uso comercial previsto.
- No es un modelo de lenguaje: no genera texto ni ofrece puntuaciones de fluidez contextual, por lo que no detecta errores que produzcan palabras validas pero incoherentes en contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/impresso-project/OCR-quality-assessment-unigram
- DOI asociado: 10.57967/hf/6701
- Proyecto impresso: no disponible en la informacion proporcionada
- Documentacion de `pybloomfiltermmap3`: no disponible en la informacion proporcionada
