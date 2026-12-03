# foliokestrel/folio-dutch-newspaper-ocr

## Resumen

Folio Dutch newspaper OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para líneas y párrafos de periódicos históricos neerlandeses impresos entre los siglos XVII y XIX. Lo desarrolla el usuario foliokestrel y se distribuye bajo licencia CC BY-SA 4.0. Deriva del modelo foliokestrel/folio-swedish-newspaper-ocr mediante ajuste fino sobre un corpus específico de líneas de periódicos neerlandeses (foliokestrel/kb-impact-dutch-newspaper-ocr-lines).

El modelo resuelve un problema concreto: la transcripción fiable de tipografía histórica neerlandesa, preservando la ortografía original, mayúsculas y puntuación, y expandiendo la s larga y ligaduras tipográficas habituales. Con 1.315.513 parámetros es un modelo muy compacto, diseñado para ejecutarse en CPU y en el navegador, lo que facilita su uso en entornos de digitalización de archivos sin infraestructura GPU.

Es relevante ahora porque ofrece una alternativa ligera y de código abierto a Tesseract para fondos documentales neerlandeses, con una tasa de error de caracteres notablemente inferior en las pruebas publicadas por el autor. Se distribuye en formato ONNX (con pesos PyTorch congelados en safetensors) e incluye herramientas de línea, párrafo y detección de líneas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal para image-to-text; definición incluida en el repo) |
| Parámetros totales | 1.315.513 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta una línea de ancho variable) |
| Tipos de cuantización | No disponible (export ONNX y pesos safetensors) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model.onnx) y safetensors (pesos PyTorch congelados) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de una red de image-to-text para reconocimiento de líneas, con una definición de red incluida en el repositorio y un export a ONNX que acepta una sola línea de ancho variable. El modelo base es foliokestrel/folio-swedish-newspaper-ocr, sobre el que se realizó un ajuste fino con el dataset foliokestrel/kb-impact-dutch-newspaper-ocr-lines.

El entrenamiento se orienta a tipografía de periódicos neerlandeses de los siglos XVII a XIX. El modelo preserva la ortografía histórica, mayúsculas y puntuación cuando las reconoce, y expande la s larga y ligaduras tipográficas comunes. El paquete incluye además un modelo de detección de líneas neerlandés y un modelo de lenguaje histórico opcional para lectura asistida. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de líneas individuales de texto impreso histórico en neerlandés.
- Transcripción de párrafos completos, con salida JSON que incluye ubicación, lectura visual y lectura asistida por lenguaje.
- Acepta imágenes en escala de grises y en color.
- Preserva ortografía histórica, mayúsculas y puntuación reconocidas.
- Expande la s larga y ligaduras tipográficas comunes.
- Detección automática de líneas (modelo de layout neerlandés incluido).
- Lectura asistida opcional mediante un modelo de lenguaje histórico.
- Ejecución en CPU y en navegador (edición offline que abre TIFF locales).
- Exportación a PAGE XML y flujos de revisión y corrección.
- Soporte de línea de comandos y API de Python mediante wheel instalable.

## Casos de uso

- Digitalización de hemerotecas históricas: procesar páginas de periódicos neerlandeses de los siglos XVII-XIX línea a línea para generar transcripciones buscables, aprovechando su bajo coste computacional en CPU.
- Corrección y proofreading de OCR: usar la hoja de revisión descargable y la cola de revisión que ordena párrafos según la discrepancia entre dos lecturas OCR para priorizar la corrección manual.
- Edición en PAGE XML: integrar las lecturas del modelo en editores PAGE XML con contornos de origen y dos alternativas OCR por línea, facilitando flujos de archivo digital.
- Procesamiento offline en el navegador: abrir TIFF locales y obtener lecturas visuales y asistidas sin conexión, útil para investigadores que trabajan con escaneos propios.
- Extracción de metadatos de cabeceras y avisos: transcribir titulares, lugares y fechas (por ejemplo, el ejemplo incluido de 1883) para enriquecer catálogos y bases de datos de prensa.
- Investigación lingüística histórica: obtener transcripciones que preservan grafías antiguas y ligaduras para estudios de evolución ortográfica del neerlandés.
- Digitalización de libros impresos antiguos: el autor documenta su uso en páginas de 1630-1796 con resultados de CER del 10,24% en líneas y 4,90% en párrafos.
- Pipeline de OCR con Tesseract: combinar el modelo con el archivo de idioma neerlandés histórico de Tesseract para exportación a PDF buscable o comparación de lecturas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 recortes de 38 páginas y cinco títulos no vistos (6.018 caracteres de referencia):

| Lector | Ediciones de caracteres | CER | Líneas exactas |
|---|---:|---:|---:|
| Folio Dutch newspaper OCR | 321 | 5,33% | 89/200 |
| Tesseract Dutch | 1.419 | 23,58% | 28/200 |

En libros impresos antiguos (91 páginas adicionales de 11 títulos, 1630-1796):

| Lector | Ediciones en 78 líneas | CER líneas | Ediciones en 112 párrafos | CER párrafos |
|---|---:|---:|---:|---:|
| Folio Dutch newspaper OCR | 191 | 10,24% | 2.381 | 4,90% |
| Tesseract Dutch | 328 | No disponible | 3.139 | No disponible |

El autor indica además que, en 37 líneas de cuatro títulos adicionales, el lector de márgenes amplios redujo los errores de recorte amplio de 229 a 185. Solo un párrafo de Folio coincidió con la referencia completa del archivo en la prueba de libros.

## Requisitos de hardware

- El ejemplo incluido (modelo, lector de CPU, avisos) ocupa 5,3 MB antes de instalar dependencias de Python.
- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU y en el navegador, sin necesidad de GPU.
- VRAM estimada: no disponible; al ser un modelo de 1,3 M de parámetros, la huella de memoria es mínima.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier equipo de consumo, incluido un portátil o un navegador.
- Opciones de despliegue: ONNX Runtime, wheel de Python (folio-dutch-line, folio-dutch-body), lector en navegador estático de Hugging Face Spaces, edición offline en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Folio Dutch newspaper OCR | 1.315.513 | nl | CC BY-SA 4.0 | OCR de líneas y párrafos históricos, CPU/navegador | Hugging Face, ONNX + safetensors |
| Tesseract Dutch (nativo) | No disponible | nl | No disponible | OCR generalista | Referencia comparada; archivo de idioma histórico en HF |
| foliokestrel/folio-swedish-newspaper-ocr | No disponible | sv | No disponible | OCR de periódicos históricos suecos (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta neerlandés; no está pensado para otros idiomas.
- Los márgenes verticales amplios en el recorte aumentan los errores de carácter en los cinco títulos evaluados; conviene seleccionar líneas ajustadas.
- El modelo puede omitir o fusionar filas en el layout automático; el autor documenta cómo redibujar contornos o indicar el número de filas visibles.
- En libros impresos antiguos el rendimiento baja: solo un párrafo coincidió con la referencia completa del archivo.
- La licencia CC BY-SA 4.0 impone compartir igual las obras derivadas y exige atribución; revisar compatibilidad para uso comercial.
- Riesgo de alucinación en la lectura asistida por lenguaje: el autor advierte de discrepancias y recomienda revisión manual.
- La evaluación de la cola de revisión se vio afectada por seis referencias de archivo repetidas; el autor reporta resultados con y sin ellas.
- No se documentan sesgos específicos ni datos de entrenamiento detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Lector de líneas en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/
- Ejemplo de cabecera de 1643: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?example=1643
- Dataset: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Archivo de idioma Tesseract histórico: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
