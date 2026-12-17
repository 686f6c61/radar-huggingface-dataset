# foliokestrel/folio-dutch-newspaper-ocr

## Resumen

`folio-dutch-newspaper-ocr` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas y párrafos de periódicos neerlandeses impresos entre los siglos XVII y XIX. Lo desarrolla el autor `foliokestrel` y se distribuye en Hugging Face con licencia CC-BY-SA-4.0. El modelo deriva de `folio-swedish-newspaper-ocr` mediante ajuste fino sobre el dataset `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`, y está orientado a la transcripción de prensa histórica neerlandesa preservando grafías antiguas, mayúsculas y puntuación.

Con 1.315.513 parámetros, el modelo es muy compacto y está pensado para ejecutarse en CPU mediante ONNX Runtime, lo que facilita su uso en entornos sin GPU. El repositorio incluye pesos en safetensors y ONNX, así como un lector de navegador y herramientas offline para procesar TIFF locales. Su relevancia actual radica en la digitalización de archivos históricos neerlandeses (como los fondos de la KB, la Biblioteca Nacional de los Países Bajos) y en la posibilidad de buscar y comparar transcripciones sobre escaneos originales.

La longitud de contexto y el número de tokens de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de OCR de imagen a texto, ejecutable con ONNX Runtime) |
| Parametros totales | 1.315.513 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un modelo de imagen a texto para OCR, ejecutable con ONNX Runtime y con pesos en safetensors. El modelo base es `foliokestrel/folio-swedish-newspaper-ocr`, del que deriva mediante ajuste fino sobre el dataset `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`, orientado a líneas de periódicos neerlandeses históricos.

El modelo está diseñado para aceptar imágenes en escala de grises y en color, y para preservar la ortografía histórica, las mayúsculas y la puntuación cuando se reconocen, además de expandir la s larga y ligaduras tipográficas comunes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de líneas y párrafos de periódicos neerlandeses de los siglos XVII a XIX.
- Acepta imágenes en escala de grises y en color.
- Preserva ortografía histórica, mayúsculas y puntuación cuando se reconocen.
- Expande la s larga y ligaduras tipográficas comunes.
- Ejecución en CPU mediante ONNX Runtime.
- Lector de líneas en navegador y lector offline descargable para TIFF locales.
- Detección de líneas neerlandesas y modelo de lenguaje histórico opcional (lectura asistida por lenguaje).
- Exportación de resultados en JSONL con ubicación, lectura visual y lectura asistida por lenguaje de cada línea.
- Selección de párrafos mediante cajas (`--box LEFT TOP WIDTH HEIGHT`) o regiones PAGE XML.
- Soporte de múltiples frames en TIFF (`--page`).
- Búsqueda de palabras partidas entre dos líneas impresas en el JSONL de párrafos.
- No se menciona soporte de tool calling, function calling ni capacidades de agentes.

## Casos de uso

- Digitalización de archivos de prensa histórica neerlandesa: el modelo transcribe líneas y párrafos de escaneos de los siglos XVII-XIX preservando grafías antiguas, lo que permite generar corpus textuales buscables a partir de fondos como los de la KB.
- Búsqueda en archivos históricos: combinado con el lector de navegador y las herramientas de concordancia, permite buscar palabras en 28 números del siglo XVII e inspeccionar ambas lecturas OCR junto con la página fuente fechada.
- Procesamiento offline de TIFF locales: el lector descargable abre TIFF locales e incluye los modelos Standard, Wide margins y Haarlem 1675, útil para investigadores que trabajan con escaneos propios sin conexión.
- Corrección y revisión de transcripciones: el notebook en neerlandés permite comparar cada línea OCR con el escaneo, introducir correcciones y guardar ambas lecturas junto con el texto propio en CSV.
- Búsqueda de nombres partidos entre líneas: el JSONL de párrafos permite buscar la grafía completa de un nombre dividido entre dos líneas impresas, devolviendo ambas líneas fuente y sus coordenadas en el escaneo.
- Exportación a PDF buscable: mediante el archivo de idioma neerlandés histórico para Tesseract se puede usar la línea de comandos de Tesseract o la exportación directa a PDF buscable.
- Comparación de recortes y márgenes: el lector Wide margins y las evaluaciones de límites de línea permiten comparar selecciones ajustadas y holgadas sobre un mismo escaneo y reducir errores cuando el recorte incluye texto vecino.
- Revisión de varios párrafos: la hoja de revisión descargable permite corregir varios párrafos de forma conjunta.

## Benchmarks y rendimiento

Los datos de evaluación disponibles se refieren a tasas de error de caracteres (CER) y de número, no a benchmarks estándar como MMLU o HumanEval.

| Evaluación | Resultado |
|---|---|
| CER agrupado en 200 líneas de cinco títulos (lector general) | 5,33 % |
| CER agrupado en 200 líneas de cinco títulos (lector Haarlem 1675) | 6,26 % |
| Error medio por número en 14 números reservados de *Oprechte Haerlemsche courant* (1675), lector general | 17,76 % |
| Error medio por número en 14 números reservados de *Oprechte Haerlemsche courant* (1675), lector Haarlem | 10,49 % |
| Líneas de cuatro títulos adicionales con recorte amplio (lector Wide margins) | 185 errores frente a 229 del lector estándar |
| Comparación de 200 líneas con márgenes verticales amplios | Aumento de errores de carácter en los cinco títulos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponible; no se requieren GPU para el funcionamiento descrito.
- Cabe en GPU consumer: sí, por su tamaño (1.315.513 parámetros), aunque la información no especifica requisitos de GPU.
- Opciones de despliegue: ONNX Runtime, lector de navegador, lector offline descargable, paquete Python (`folio-dutch-line`), notebook de Jupyter y Tesseract (mediante el archivo de idioma neerlandés histórico).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-dutch-newspaper-ocr | 1.315.513 | no disponible | CER 5,33 % en 200 líneas de cinco títulos | CC-BY-SA-4.0 | Hugging Face |
| folio-swedish-newspaper-ocr | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| haerlem-1675-line-ocr | no disponible | no disponible | Error medio 10,49 % en 14 números de 1675; CER 6,26 % en 200 líneas de otros títulos | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; al tratarse de OCR, el riesgo principal es el error de reconocimiento de caracteres, no la generación inventada.
- Limitaciones de contexto o idioma: el modelo solo soporta neerlandés (nl) y está especializado en prensa histórica de los siglos XVII-XIX; no se indica su comportamiento en otros idiomas o épocas.
- Restricciones de licencia: CC-BY-SA-4.0, que exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial.
- Caveats para producción: los márgenes verticales amplios en el recorte aumentan los errores de carácter en los cinco títulos evaluados; se recomienda seleccionar una sola línea impresa manteniendo acentos y descendentes dentro del recorte. Si la selección incluye texto vecino, el lector Wide margins reduce los errores (de 229 a 185 en 37 líneas de cuatro títulos). Para el título *Oprechte Haerlemsche courant* de 1675, el lector específico Haarlem tiene menor error medio por número que este lector general. El modelo no está pensado para otros dominios distintos de la prensa histórica neerlandesa.

## Enlaces

- Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Dataset de entrenamiento: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Lector de líneas en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html
- Ejemplo de selección 1643 Leipzig: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?example=1643
- Lector offline (ZIP): https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/browser/dutch-newspaper-reader.zip?download=true
- Guía offline: browser/README.md
- Instrucciones en neerlandés: browser/nederlands.md
- Lector Haarlem 1675: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Resultados por título (Haarlem): https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/cce6d1033521ff374691ef3e02b7017299d8b81a/evaluation/other-titles/README.md
- Búsqueda Haarlem 1675: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html
- Dataset alineado Haarlem 1675: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Búsqueda de concordancia: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/concordance/index.html
- Comparación de selecciones de línea: evaluation/line-selections/README.md
- Selecciones con márgenes amplios: evaluation/wide-line-selections/README.md
- Límites de línea: evaluation/line-boundaries/README.md
- Comprobaciones de primer resultado Delpher: ./examples/delpher-index/issue-search/README.md
- Búsqueda de dos lecturas de una página archivada: ./examples/delpher-index/README.md
- Notebook en neerlandés: python/krantenalinea.ipynb
- Notebook (ZIP): https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/python/krantenalinea.zip?download=true
- Rueda Python: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/e99a1130ccd577ea17e60fddb51943b775e986d0/python/folio_dutch_newspaper_ocr-0.2.1-py3-none-any.whl#sha256=e0e4ad86d21966ae03eee302fb5c6bf91a6b284fdeae91da39b19701e92a2705
- Guía de instalación 0.2.1: python/INSTALL-0.2.1.md
- Guía de instalación 0.2.0: python/INSTALL-0.2.0.md
- Rueda anterior y API Python: python/README.md
- Búsqueda de palabras partidas: evaluation/paragraph-selections/printed-breaks/README.md
- Redibujado de contornos de línea: line-layout/README.md
- Recuento visible de filas: line-layout/counted/README.md
- Ejemplo de impresión inclinada: line-layout/sloped/README.md
- Archivo de idioma neerlandés histórico para Tesseract: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
