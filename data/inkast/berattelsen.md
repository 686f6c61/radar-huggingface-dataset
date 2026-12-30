# Inkast/berattelsen

## Resumen

Inkast/berattelsen no es un modelo de lenguajes: es un repositorio de datos que contiene un lexicón sueco y un corpus de traducciones al ruso, creado por el usuario Inkast para una aplicación de lectura. El componente principal, `lexicon-2026-12-23.db.gz`, es un fichero SQLite comprimido con gzip que reúne 181.152 palabras suecas, 1.525.455 formas de palabra y 253.241 glosas en ruso, inglés y sueco. El segundo, `sentences-2026-12-30-0710.db.gz`, contiene traducciones al ruso, oración por oración, de libros de la biblioteca sueca.

El recurso es relevante para desarrolladores de aplicaciones de lectura asistida, aprendizaje de idiomas o procesamiento del sueco, ya que combina datos morfológicos (SALDO), niveles CEFR y frecuencias (Kelly), traducciones al ruso (LEXIN, Wiktionary) y vocabulario histórico (Dalin, 1850-55) en un único fichero consultable. Su interés no reside en el rendimiento de inferencia, sino en la disponibilidad de un lexicón abierto consolidado y licenciado bajo CC BY-SA 4.0.

Los datos están orientados a `sv`, `ru` y `en`, se publicaron el 30 de diciembre de 2026 y el tamaño declarado del repositorio es 0,0 GB (los ficheros están comprimidos y no se reflejan en esa cifra). No incluye pesos, código ni pipeline de Hugging Face `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de datos (ficheros SQLite comprimidos con gzip) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Sueco (sv), ruso (ru), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No aplica; datos en SQLite dentro de fichero `.db.gz` |

## Arquitectura y entrenamiento

No hay una arquitectura de red neuronal ni un proceso de entrenamiento. El repositorio agrega y transforma fuentes léxicas existentes mediante scripts de fusión, selección y conversión no publicados en el repositorio:

- SALDO morphology (Språkbanken Text, Universidad de Gotemburgo): palabras, formas, género y partes de compuestos (CC BY 4.0).
- Lista Kelly sueca (Volodina y Johansson Kokkinakis, 2012): frecuencia y nivel CEFR (CC BY 4.0 según la página; CC BY-SA 3.0 / LGPL 3.0 en textos antiguos).
- LEXIN sueco-ruso (Institutet för språk och folkminnen): traducciones y expresiones al ruso (CC BY 4.0).
- Dalin, Ordbok öfver svenska språket (1850-55): palabras antiguas, grafías y definiciones (CC BY 4.0).
- Wiktionary en inglés y ruso, extraído con Kaikki.org: traducciones y pronunciación (CC BY-SA 4.0 y GFDL).

Las glosas marcadas `pivot-en` (obtenidas a través de una palabra inglesa) y `composed` (compuestas a partir de partes de un compuesto) se generaron automáticamente y pueden ser incorrectas. El fichero `sentences-2026-12-30-0710.db.gz` contiene traducciones al ruso generadas por máquina con Google Gemini 3.1 Flash-Lite, sin revisión humana.

## Capacidades

- Consulta léxica de 181.152 palabras suecas y 1.525.455 formas de palabra.
- Glosas multilingües en ruso, inglés y sueco (253.241 entradas).
- Información morfológica: género y segmentación de compuestos (procedente de SALDO).
- Metadatos de frecuencia y nivel CEFR (procedente de la lista Kelly).
- Vocabulario histórico y grafías antiguas (procedente de Dalin).
- Traducciones sueco-ruso por oración de libros de la biblioteca de la aplicación.
- No incluye tool calling, function calling, agentes, razonamiento, código, visión ni audio: es un recurso de datos, no un modelo generativo.
- No dispone de modo *thinking* ni etiquetas think; no aplica.

## Casos de uso

- Aplicaciones de lectura para estudiantes de sueco: el lexicón permite resolver clicando sobre una palabra, mostrar género, formas flexionadas y glosa en ruso, inglés o sueco, útil para interfaces de lectura asistida.
- Generación de ejercicios por nivel CEFR: los metadatos de la lista Kelly permiten filtrar vocabulario por nivel (A1-C2) y construir listas de repaso o exámenes automáticos.
- Traducción asistida sueco-ruso a nivel de oración: el fichero `sentences-...db.gz` permite mostrar la traducción rusa junto al texto sueco en un visor bilingüe.
- Corpus para investigación morfológica: los 1.525.455 formas de palabra con partición de compuestos son un punto de partida para estudios sobre morfología del sueco o para entrenar taggers.
- Normalización de texto histórico: el vocabulario de Dalin (1850-55) sirve para mapear grafías antiguas a formas modernas en proyectos de digitalización de textos del siglo XIX.
- Búsqueda y autocompletado léxico: al ser SQLite consultable directamente, se puede integrar en un backend ligero para sugerencias de palabras y búsquedas por prefijo o por glosa.
- Diccionario bilingüe offline: el paquete comprimido se puede distribuir dentro de una aplicación móvil o de escritorio que funcione sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un conjunto de datos léxicos y no de un modelo, no existen métricas de MMLU, HumanEval o GSM8K; la model card solo declara recuentos (181.152 palabras, 1.525.455 formas, 253.241 glosas) y los SHA-256 de los ficheros.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal.
- GPU: no se requiere GPU. Cualquier máquina capaz de ejecutar SQLite puede consultar los ficheros.
- Hardware recomendado: un equipo con almacenamiento suficiente para descomprimir los `.db.gz` y RAM acorde al tamaño de la tabla que se consulte; no se ha publicado el tamaño descomprimido.
- Despliegue: cualquier motor compatible con SQLite (Python `sqlite3`, SQLite en C, Android `Room`/SQLite, etc.). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de los índices y del modelo de datos interno, no documentado en la model card.
- Integridad: SHA-256 de `lexicon-2026-12-23.db.gz` = `b5844bcbd4e691fec096f7d39f58ea4dc2a5bbcbba822900c7a24d5a5e6b9d7d`; SHA-256 de `sentences-2026-12-30-0710.db.gz` = `a79447e52f207b603b09ead167d9663fc5f1a539f54da8d7a3c9a7384419ee82`.

## Comparativa con modelos similares

| Recurso | Naturaleza | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkast/berattelsen | Lexicón SQLite sueco-ru-en + traducciones | 181.152 palabras, 1.525.455 formas, 253.241 glosas | CC BY-SA 4.0 | Hugging Face (descargas: 0) |
| SALDO morphology | Lexicón morfológico sueco | Palabras, formas, género, compuestos | CC BY 4.0 | Språkbanken Text |
| LEXIN sueco-ruso | Diccionario sueco-ruso | Traducciones y expresiones | CC BY 4.0 | Isof |
| Lista Kelly | Lista de frecuencias y niveles CEFR | Vocabulario graduado | CC BY 4.0 | Språkbanken Text |
| Wiktionary (sv, ru, en) | Diccionario colaborativo | Cobertura variable | CC BY-SA 4.0 y GFDL | Wikimedia / Kaikki.org |

No disponibles modelos comparables de la misma categoría (LLM) porque este elemento no es un modelo de lenguaje.

## Limitaciones y advertencias

- No es un modelo de lenguajes: no genera texto ni realiza inferencia. Cualquier evaluación de "rendimiento" de un LLM queda fuera de su ámbito.
- Las glosas `pivot-en` y `composed` son automáticas y pueden contener errores; no se han validado fila por fila.
- Las traducciones al ruso de `sentences-...db.gz` las produjo Google Gemini 3.1 Flash-Lite sin corrección humana; la model card advierte explícitamente de que contienen errores.
- Las traducciones de cuentos con licencia CC BY (adaptaciones) heredan la licencia del original; hay que respetar las atribuciones de cada cuento listado en la model card.
- Licencia CC BY-SA 4.0 para el conjunto de datos: impone atribución y *share-alike*; si se distribuye una obra derivada, debe licenciarse bajo la misma licencia.
- No hay información sobre el tamaño descomprimido de los ficheros ni sobre el esquema interno de las tablas SQLite; el repositorio aparenta 0,0 GB por estar comprimido.
- Sin descargas ni likes publicados: no hay evidencia de uso o validación por terceros.
- El campo de pipeline de JSON de Hugging Face aparece como "no disponible", por lo que las herramientas de la plataforma no lo tratarán como un modelo estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Inkast/berattelsen
- SALDO morphology: https://spraakbanken.gu.se/en/resources/saldom
- Lista Kelly sueca: https://spraakbanken.gu.se/en/resources/kelly
- LEXIN sueco-ruso: https://sprakresurser.isof.se/lexin/
- Dalin, Ordbok öfver svenska språket (1850-55): https://spraakbanken.gu.se/en/resources/dalin
- Wiktionary en inglés: https://en.wiktionary.org
- Wiktionary en ruso: https://ru.wiktionary.org
- Kaikki.org: https://kaikki.org
- Berättelser för Sverige: https://berattelser.se
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
