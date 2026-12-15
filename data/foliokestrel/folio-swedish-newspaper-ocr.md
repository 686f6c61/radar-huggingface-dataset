# foliokestrel/folio-swedish-newspaper-ocr

## Resumen

Folio Swedish Newspaper OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en prensa sueca del siglo XIX, desarrollado por el usuario foliokestrel. Se trata de un modelo de imagen a texto (image-to-text) de tan solo 1,31 millones de parámetros, diseñado para transcribir líneas de periódicos históricos impresos en tipografía fraktur, preservando la ortografía diplomática original, incluyendo la ese larga (ſ), acentos y puntuación.

El modelo parte del modelo base foliokestrel/folio-finnish-newspaper-ocr y se ha afinado con los conjuntos de datos Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance. Su principal valor es que puede ejecutarse en CPU, lo que lo hace adecuado para proyectos de digitalización masiva de archivos históricos sin necesidad de GPU. Además, el autor proporciona un paquete de Python, kits offline de lectura y corrección, y ejemplos interactivos para navegador que permiten buscar y revisar transcripciones sobre escaneos reales de la Kungliga biblioteket.

El modelo está publicado bajo licencia CC BY-SA 4.0 y solo soporta el idioma sueco (sv). Por su tamaño reducido y su enfoque específico, no es un modelo de propósito general, sino una herramienta de nicho para digitalización de patrimonio documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de imagen a texto, OCR) |
| Parametros totales | 1.312.303 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en ONNX y safetensors) |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención, etc.). Se sabe que es un modelo de imagen a texto con 1.312.303 parámetros, lo que sugiere una red neuronal compacta orientada a la transcripción de líneas de texto. El modelo se ha afinado a partir de foliokestrel/folio-finnish-newspaper-ocr, un modelo previo del mismo autor para prensa finlandesa.

El entrenamiento se ha realizado con los conjuntos de datos Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance, orientados a texto impreso en fraktur sueco. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye con pesos en ONNX y safetensors, y el autor ofrece un paquete de Python que incluye los datos de idioma sueco y los pesos del OCR.

## Capacidades

- Transcripción de líneas de texto de periódicos suecos del siglo XIX impresos en tipografía fraktur.
- Preservación de ortografía diplomática: ese larga (ſ), acentos y puntuación original.
- Detección de rectángulos de línea en escaneos completos de periódicos (el ejemplo de la model card detecta 65 rectángulos en una página de 1823).
- Salida en JSONL con coordenadas de línea (izquierda, arriba, derecha, abajo en píxeles) y texto OCR.
- Procesamiento en CPU, sin necesidad de GPU.
- Soporte para imágenes JPEG, PNG, TIFF multipágina y páginas seleccionadas de PDF.
- Integración con flujos de trabajo OCR-D y exportación a PDF con texto buscable.
- Capacidad de comparar dos lecturas OCR sobre el mismo recorte para corrección.
- No se mencionan capacidades de tool calling, agentes, razonamiento multietapa ni multilingüismo más allá del sueco.

## Casos de uso

- Digitalización masiva de archivos de prensa histórica sueca: el modelo puede procesar páginas completas de periódicos del siglo XIX en CPU, detectando líneas y transcribiendo texto con ortografía diplomática, lo que permite crear corpus buscables sin infraestructura GPU.
- Búsqueda en colecciones de periódicos digitalizados: al generar JSONL con coordenadas y texto, se pueden construir índices de búsqueda que permitan localizar palabras o frases en escaneos originales, como el ejemplo de la palabra "Flyglar" en un anuncio de piano de 1894.
- Corrección y revisión de transcripciones: el kit offline de 17,24 MB permite exportar cada línea detectada con su texto, coordenadas y fuente OCR, de modo que un editor pueda corregir la transcripción y exportar un PDF buscable.
- Integración en flujos OCR-D: el modelo puede reconocer polígonos de línea en un espacio de trabajo OCR-D, comparar dos lecturas sobre el mismo recorte y exportar un transcript completo con correcciones.
- Creación de lectores offline para escaneos propios: el usuario puede convertir sus propios JPEG, PNG, TIFF multipágina o páginas de PDF en un lector offline con coordenadas ALTO, sin conexión a internet.
- Investigación lingüística histórica: al preservar la ese larga (ſ), acentos y puntuación, el modelo facilita estudios de evolución ortográfica y tipográfica en sueco del siglo XIX.
- Comparación con Tesseract: el modelo permite contrastar sus lecturas con las de Tesseract sobre el mismo recorte, útil para evaluar calidad de OCR en prensa histórica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; el modelo funciona en CPU.
- Cabe en consumer GPU: sí, aunque no es necesario; por su tamaño (1,31 M de parámetros y repo de 0,4 GB) cabría en cualquier GPU consumer.
- Opciones de despliegue: paquete Python `folio_swedish_newspaper_ocr` (wheel), kits offline con Pillow y NumPy, integración con OCR-D, y ejemplos interactivos en navegador mediante Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas con otros modelos de OCR para prensa histórica sueca en la información proporcionada. Se puede mencionar Tesseract como referencia mencionada en la model card para comparar lecturas, pero no se ofrecen métricas comparativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Swedish Newspaper OCR | 1.312.303 | No disponible | No disponible | CC BY-SA 4.0 | Hugging Face |
| Tesseract | No disponible | No disponible | No disponible (comparación cualitativa en la model card) | No disponible en la información | No disponible en la información |
| foliokestrel/folio-finnish-newspaper-ocr (modelo base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta sueco (sv); no está entrenado para otros idiomas.
- Está especializado en prensa histórica del siglo XIX en tipografía fraktur; su rendimiento en otros tipos de documento o épocas no está documentado.
- No se han publicado benchmarks cuantitativos, por lo que no se puede evaluar su precisión frente a alternativas.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual; para uso comercial es necesario cumplir con esas condiciones.
- El modelo puede producir errores de transcripción, como el ejemplo de la model card donde lee "Öcger" en lugar de "Seger"; se recomienda revisión humana en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido de generación de texto inexistente, ni sobre limitaciones de contexto.
- El tamaño reducido (1,31 M de parámetros) implica capacidad limitada para manejar variaciones tipográficas o degradaciones severas de escaneo.
- La documentación y los kits offline están orientados a un flujo de trabajo específico (OCR-D, JSONL, PAGE), lo que puede requerir adaptación para integrarse en pipelines propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Ejemplo interactivo (anuncio de piano, 1894): https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/index.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Versión en sueco del ejemplo: https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/sv.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Dataset de páginas OCR buscables: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr
- Descarga de página 2 de Dagligt Allehanda (1823): https://huggingface.co/spaces/foliokestrel/swedish-newspaper-lines/resolve/04ae4818d271326b7e4e8a1bfba7559b161bc3a0/data/scans/bib13506739_18230220_144030_42_0002.jpg
- Lector interactivo del programa de concierto (1823): https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Transcripción de referencia: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/49b75d24ae401993465f98c891c91df01bcc2bbe/page-crops/pdf/reviewed/issue/notices/notices.json
- Kit offline de ejemplo (Dagligt 1823): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/3a6d4795ad1bc60aff3d20bfddda7bec4285bdf4/python/scan-reader/dagligt-1823-saved-ocr.zip?download=true
- Guía de corrección: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/3a6d4795ad1bc60aff3d20bfddda7bec4285bdf4/python/scan-reader/README.md#build-a-reader-from-saved-ocr
- Documentación de Python (líneas, TIFF, JSON): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/README.md
- Lector de 1823 en navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Guía para crear lectores desde escaneos: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/scan-reader/README.md
- Descarga del ejemplo Dagligt Allehanda: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/4aff443d95862dc442dfe2517c0efbe5e95e7b78/python/scan-reader/dagligt-allehanda-reader.zip?download=true
- Kit offline CPU (17,24 MB): https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr/blob/5ac887c3125d90d98f552aea02e20541240b6308/evaluation/selective-rereading/direct/README.md
- Página corregida de 1884: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr/blob/5ac887c3125d90d98f552aea02e20541240b6308/evaluation/selective-rereading/page-project/pdf/README.md
- Revisión de dos páginas de periódico sueco de 1823 en navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/pdf-review/practice/index.html
- Kit offline de revisión PDF: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/main/ocrd/library-pdf/review/swedish-pdf-review.zip?download=true
- Instrucciones del kit de revisión PDF: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/library-pdf/review/README.md
- Reconocimiento local en OCR-D: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/README.md
- Inspección y corrección en OCR-D: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/inspection/README.md
