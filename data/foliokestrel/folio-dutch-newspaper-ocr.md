# foliokestrel/folio-dutch-newspaper-ocr

## Resumen

Folio Dutch Newspaper OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en transcribir líneas y párrafos de periódicos neerlandeses impresos entre los siglos XVII y XIX. Lo desarrolla el usuario foliokestrel y se distribuye bajo licencia CC BY-SA 4.0. El modelo parte de foliokestrel/folio-swedish-newspaper-ocr, un modelo base de OCR de periódicos históricos, y se ha adaptado al neerlandés histórico mediante un conjunto de datos propio de líneas de periódicos (foliokestrel/kb-impact-dutch-newspaper-ocr-lines).

Con 1.315.513 parámetros, es un modelo compacto orientado a inferencia en CPU mediante ONNX Runtime, lo que permite ejecutarlo en el dispositivo del usuario sin necesidad de GPU. Su tarea principal es la transcripción de texto histórico preservando la ortografía original, las mayúsculas y la puntuación, además de expandir la s larga y ligaduras tipográficas comunes.

Su relevancia actual reside en la digitalización y búsqueda de corpus de prensa histórica neerlandesa: el autor publica herramientas complementarias (lector de líneas en navegador, lector offline, cuaderno de Jupyter, modelos específicos por título como el de Haarlem 1675) que facilitan la corrección humana y la comparación de lecturas OCR frente a escaneos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de image-to-text sobre base folio-swedish-newspaper-ocr) |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo; se trata de un modelo de image-to-text afinado a partir de foliokestrel/folio-swedish-newspaper-ocr, que actúa como modelo base. El modelo se distribuye en formato ONNX para ejecución con ONNX Runtime en CPU, y también incluye pesos en safetensors. El repositorio ocupa 0,6 GB e incluye, además del modelo de línea, un modelo de párrafo, detección de líneas para neerlandés y un modelo de lenguaje histórico opcional para lecturas asistidas.

El entrenamiento se realizó sobre el conjunto de datos foliokestrel/kb-impact-dutch-newspaper-ocr-lines, compuesto por líneas de periódicos neerlandeses históricos. No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El modelo está diseñado para preservar la ortografía histórica, las mayúsculas y la puntuación, y para expandir la s larga y ligaduras tipográficas comunes.

## Capacidades

- Transcripción OCR de líneas y párrafos de periódicos neerlandeses de los siglos XVII a XIX.
- Acepta imágenes en escala de grises y en color.
- Preserva la ortografía histórica, mayúsculas y puntuación cuando se reconocen.
- Expande la s larga y ligaduras tipográficas comunes.
- Detección de líneas específica para neerlandés histórico.
- Lectura asistida por un modelo de lenguaje histórico opcional (modo `--assisted`).
- Salida en JSONL con ubicación, lectura visual y lectura asistida por lenguaje de cada línea.
- Procesamiento de páginas completas mediante regiones PAGE XML o cajas delimitadoras (`--box`).
- Soporte de TIFF multipágina mediante selección de fotograma (`--page`).
- Ejecución en CPU en el dispositivo del usuario mediante ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión general o audio.

## Casos de uso

- Digitalización de prensa histórica neerlandesa: el modelo transcribe líneas y párrafos de escaneos de los siglos XVII-XIX conservando la grafía original, lo que permite generar corpus textuales buscables a partir de colecciones como las de la KB (Koninklijke Bibliotheek).
- Búsqueda de palabras en archivos de periódicos: combinado con las herramientas de concordancia del autor, permite localizar términos en 28 números del siglo XVII y abrir la página fuente original, útil para investigación histórica y lingüística.
- Corrección humana asistida: el cuaderno de Jupyter en neerlandés permite comparar cada línea OCR con el escaneo, introducir correcciones y guardar ambas lecturas junto con el texto corregido en CSV, lo que encaja en flujos de revisión de proyectos de humanidades digitales.
- Comparación de lecturas OCR frente a transcripciones de archivo: para una página descargada de Delpher, el modelo permite buscar simultáneamente en la transcripción del archivo y en una lectura OCR nueva, detectando discrepancias.
- Extracción de párrafos en pipelines documentales: mediante `--box` o regiones PAGE XML se pueden procesar párrafos concretos de una página y obtener JSON con la ubicación y lectura de cada línea, integrable en sistemas de gestión documental.
- Lectura offline en navegador: el lector descargable abre TIFF locales e incluye los modelos Standard, Wide margins y Haarlem 1675, lo que permite a investigadores sin conexión transcribir y comparar recortes de una misma publicación.
- Exportación a PDF con texto buscable: mediante el archivo de idioma nativo para Tesseract del autor se puede generar un PDF buscable a partir de los escaneos, complementando la salida del modelo.

## Benchmarks y rendimiento

Los datos disponibles comparan este lector general con el lector específico de Haarlem 1675 sobre recortes idénticos:

| Comparacion | Metrica | Este modelo | Haarlem 1675 |
|---|---|---|---|
| 14 numeros reservados de Oprechte Haerlemsche courant (1675) | Error medio por numero | 17,76 % | 10,49 % |
| 200 lineas de cinco titulos distintos | Tasa de error de caracteres agrupada | 5,33 % | 6,26 % |
| 37 lineas de cuatro titulos adicionales (recortes amplios) | Errores con recorte amplio | 185 (lector wide-margin) | 229 (lector estandar) |

En el experimento de 200 líneas con márgenes verticales amplios, los errores de carácter aumentaron en los cinco títulos comparados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no requiere GPU.
- El modelo de línea y el de párrafo están incluidos en la rueda de Python `folio_dutch_newspaper_ocr-0.2.1`, que también incorpora detección de líneas y el modelo de lenguaje histórico opcional.
- VRAM estimada: no aplica para ejecución en CPU; no se dispone de estimaciones de VRAM para GPU.
- GPU recomendadas: no disponible; el diseño está orientado a CPU.
- Cabe en cualquier equipo de consumo, dado el tamaño del repositorio (0,6 GB) y el número de parámetros (1,3 M).
- Opciones de despliegue: ONNX Runtime, lector offline descargable (ZIP), lector de líneas en navegador (Hugging Face Spaces), cuaderno de Jupyter y línea de comandos `folio-dutch-line` / `folio-dutch-body`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-dutch-newspaper-ocr (este modelo) | 1.315.513 | no disponible | 5,33 % CER en 200 lineas de cinco titulos | CC BY-SA 4.0 | Hugging Face, ONNX, rueda Python |
| foliokestrel/haarlem-1675-line-ocr | no disponible | no disponible | 10,49 % error medio por numero en 14 numeros de 1675; 6,26 % CER en 200 lineas de otros titulos | no disponible en la informacion | Hugging Face |
| foliokestrel/tesseract-nld-historical-newspapers | no disponible (archivo de idioma Tesseract) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| foliokestrel/folio-swedish-newspaper-ocr (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado únicamente en neerlandés histórico; no se documenta soporte para otros idiomas.
- Los márgenes verticales amplios en el recorte aumentan los errores de carácter en todos los títulos evaluados; se recomienda recortar líneas ajustadas.
- El lector general presenta un error medio por número notablemente superior al lector específico de Haarlem 1675 (17,76 % frente a 10,49 %) en los 14 números reservados de esa publicación.
- La detección automática de líneas puede omitir o fusionar filas; el autor documenta flujos para redibujar contornos o introducir el número de filas visibles.
- Para impresión inclinada se requiere el flujo de enderezado documentado en el ejemplo de cuatro filas de Bohemia.
- Riesgo de alucinación: no se documenta explícitamente; al ser un modelo OCR, la salida se limita a la transcripción de la imagen, pero no se aportan garantías sobre caracteres dudosos.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia CC BY-SA 4.0 permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- El modelo base es foliokestrel/folio-swedish-newspaper-ocr; no se detallan las condiciones de licencia de ese modelo base en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Modelo Haarlem 1675: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Archivo de idioma Tesseract para neerlandés histórico: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
- Dataset de líneas OCR: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Dataset alineado de Haarlem 1675: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Lector de líneas en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html
- Ejemplo de comparación 1643 Leipzig: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?example=1643
- Descarga del lector offline: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/browser/dutch-newspaper-reader.zip?download=true
- Búsqueda Haarlem 1675: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html
- Búsqueda de concordancias: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/concordance/index.html
- Cuaderno de Jupyter (neerlandés): python/krantenalinea.ipynb
- Descarga del cuaderno: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/python/krantenalinea.zip?download=true
- Rueda de Python 0.2.1: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/e99a1130ccd577ea17e60fddb51943b775e986d0/python/folio_dutch_newspaper_ocr-0.2.1-py3-none-any.whl#sha256=e0e4ad86d21966ae03eee302fb5c6bf91a6b284fdeae91da39b19701e92a2705
- Guía de instalación: python/INSTALL-0.2.1.md
- Comparación de selecciones de línea: evaluation/line-selections/README.md
- Lector de márgenes amplios: evaluation/wide-line-selections/README.md
- Comparación de límites de línea: evaluation/line-boundaries/README.md
- Resultados por título del modelo Haarlem: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/cce6d1033521ff374691ef3e02b7017299d8b81a/evaluation/other-titles/README.md
- Ejemplo de índice Delpher: examples/delpher-index/README.md
- Ejemplo de búsqueda de número: examples/delpher-index/issue-search/README.md
- Diseño de líneas: line-layout/README.md
- Recuento de líneas: line-layout/counted/README.md
- Ejemplo de impresión inclinada: line-layout/sloped/README.md
- Hoja de revisión offline: review-priority/README.md
- Flujo con editor PAGE XML: pagexml/paired/README.md
