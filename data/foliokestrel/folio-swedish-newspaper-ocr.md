# foliokestrel/folio-swedish-newspaper-ocr

## Resumen

Folio Swedish Newspaper OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en prensa histórica sueca del siglo XIX, desarrollado por el usuario foliokestrel. Se trata de un modelo de lectura de líneas de texto (pipeline image-to-text) con tan solo 1,31 millones de parámetros, diseñado para transcribir tipografía fraktur y preservar la ortografía diplomática del original, incluyendo la s larga (ſ), acentos y puntuación.

El modelo deriva de `foliokestrel/folio-finnish-newspaper-ocr` y se ha entrenado con datos de Riksarkivet (archivo nacional sueco) y un conjunto de procedencia de líneas propio. Su principal valor es que funciona íntegramente en CPU, lo que lo hace adecuado para digitalización masiva de archivos periodísticos sin necesidad de GPU. Incluye además herramientas de segmentación de página, exportación a JSONL/ALTO y flujos de corrección manual para revisión de pruebas.

La relevancia actual radica en su enfoque de bajo coste computacional para patrimonio documental: permite a bibliotecas y archivos procesar escaneos originales (como los de Kungliga biblioteket) y generar ediciones buscables y corregibles localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lectura de líneas, image-to-text) |
| Parametros totales | 1.312.303 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen por línea) |
| Tipos de cuantizacion | ONNX (formato de despliegue); no se detallan otros |
| Idiomas soportados | sueco (sv) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna (tipo de red, capas, mecanismo de atención) en la información proporcionada. El modelo es un lector de líneas de imagen que produce texto, con 1,31 millones de parámetros, lo que sugiere una red compacta optimizada para inferencia en CPU.

El entrenamiento se realizó a partir del modelo base `foliokestrel/folio-finnish-newspaper-ocr` (ajuste o adaptación al sueco) y utilizó los conjuntos de datos `Riksarkivet/swedish_fraktur` y `foliokestrel/swedish-fraktur-line-provenance`. No se indican el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El modelo está orientado a la transcripción diplomática (preservación de grafías originales) y se acompaña de herramientas de segmentación de página y exportación a formatos ALTO/JSONL.

## Capacidades

- Transcripción de líneas de texto de prensa sueca del siglo XIX en tipografía fraktur.
- Preservación de ortografía diplomática: s larga (ſ), acentos y puntuación original.
- Lectura de rectángulos verificados en escaneos originales de periódicos (101 páginas de Kungliga biblioteket según la model card).
- Segmentación de página: detección de líneas y coordenadas (ejemplo con 65 rectángulos detectados en una página de 1823).
- Salida en JSONL con coordenadas (izquierda, arriba, derecha, abajo) por línea.
- Exportación a ALTO y generación de PDF buscable mediante kits offline.
- Flujo de corrección manual (proofreading) con comparación entre lecturas y exportación de correcciones.
- Soporte de imágenes JPEG, PNG, TIFF multipágina y páginas seleccionadas de PDF.
- Inferencia en CPU (x86-64 Linux, Python 3.10 a 3.14).
- No se menciona soporte de tool calling, agentes, visión general ni modo de razonamiento.

## Casos de uso

- Digitalización masiva de archivos periodísticos: el modelo procesa líneas de escaneos históricos en CPU, lo que permite a bibliotecas y archivos transcribir grandes volúmenes sin infraestructura GPU, preservando la ortografía original para estudios filológicos.
- Generación de periódicos buscables: a partir de escaneos JPEG, PNG o TIFF, el modelo produce JSONL con coordenadas por línea que se pueden convertir en PDF buscable, facilitando la consulta de fondos históricos.
- Revisión y corrección de OCR (proofreading): los kits offline permiten comparar la lectura del modelo con transcripciones de referencia y exportar correcciones, integrándose en flujos de control de calidad de proyectos de digitalización.
- Investigación en humanidades digitales: la preservación de la s larga y acentos permite analizar la evolución ortográfica del sueco del siglo XIX sin normalización previa.
- Integración en pipelines OCR-D: el modelo puede reconocer polígonos de línea en espacios de trabajo OCR-D, comparar dos lecturas contra el recorte y exportar transcripciones completas con correcciones.
- Procesamiento de anuncios y avisos clasificados: el ejemplo de la model card (un anuncio de piano en *Nya Dagligt Allehanda* de 1894) muestra que el modelo agrupa tokens complejos como ampersands y palabras compuestas, útil para extraer información de anuncios históricos.
- Búsqueda en colecciones periodísticas: el lector offline con coordenadas ALTO permite construir índices de búsqueda sobre escaneos propios, como el programa de conciertos de 1823 de *Dagligt Allehanda*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye ejemplos cualitativos (por ejemplo, la lectura `n fuliſtändigt inredd byggnad, innehål=` en un recorte de 1861, y la discrepancia `Wellingtons Öcger` frente a la referencia `Wellingtons Seger`), pero no tablas comparativas con métricas como CER o WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere VRAM.
- GPU recomendadas: no aplica; el despliegue documentado es en CPU (x86-64 Linux, Python 3.10 a 3.14).
- Cabe en consumer GPU: sí, aunque el caso de uso principal es CPU; el tamaño del repo es de 0,5 GB.
- Opciones de despliegue: paquete Python propio (`folio-swedish-ocr`) con comandos `example`, `page` y `page --jsonl`; formato ONNX para inferencia; kits offline basados en Pillow y NumPy; integración con OCR-D.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la información proporcionada. Como referencia estructural, el modelo base es `foliokestrel/folio-finnish-newspaper-ocr` (mismo autor, orientado al finés), pero no se detallan sus métricas ni parámetros. No se identifican en la información otros modelos comparables de OCR de prensa histórica sueca.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-swedish-newspaper-ocr | 1.312.303 | no aplica (línea) | no disponible | cc-by-sa-4.0 | Hugging Face |
| folio-finnish-newspaper-ocr | no disponible | no aplica (línea) | no disponible | no disponible | Hugging Face |
| Tesseract (mencionado como comparación cualitativa) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se limita a prensa sueca del siglo XIX, por lo que el rendimiento fuera de ese dominio (otras épocas, tipografías o idiomas) no está garantizado.
- Riesgo de alucinación: como todo modelo OCR, puede producir lecturas incorrectas; la model card muestra un error concreto (`Öcger` en lugar de `Seger`), lo que refuerza la necesidad de revisión humana.
- Limitaciones de contexto o idioma: solo soporta sueco (sv); no hay soporte multilingüe ni de texto moderno documentado.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es necesario evaluar su compatibilidad con usos comerciales y con la combinación con otros datos.
- Caveats para producción: el modelo está pensado para CPU y líneas individuales; la segmentación de página y la exportación dependen de herramientas auxiliares (kits offline, OCR-D). No se han publicado métricas de precisión (CER/WER), por lo que no se recomienda su uso en producción sin validación previa sobre el corpus objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Visor de ejemplo (anuncio de piano, 1894): https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/index.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Versión en sueco del ejemplo: https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/sv.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Dataset de páginas buscables: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr
- Descarga de la página 2 de *Dagligt Allehanda* (1823): https://huggingface.co/spaces/foliokestrel/swedish-newspaper-lines/resolve/04ae4818d271326b7e4e8a1bfba7559b161bc3a0/data/scans/bib13506739_18230220_144030_42_0002.jpg
- Visor del programa de conciertos (1823): https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Transcripción de referencia: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/49b75d24ae401993465f98c891c91df01bcc2bbe/page-crops/pdf/reviewed/issue/notices/notices.json
- Ejemplo trabajado (proofreading): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/3a6d4795ad1bc60aff3d20bfddda7bec4285bdf4/python/scan-reader/dagligt-1823-saved-ocr.zip?download=true
- Guía de proofreading: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/3a6d4795ad1bc60aff3d20bfddda7bec4285bdf4/python/scan-reader/README.md#build-a-reader-from-saved-ocr
- Lector de 1823 en el navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Crear un lector desde escaneos: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/scan-reader/README.md
- Descarga del ejemplo de 1823: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/4aff443d95862dc442dfe2517c0efbe5e95e7b78/python/scan-reader/dagligt-allehanda-reader.zip?download=true
- Kit offline de CPU: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr/blob/5ac887c3125d90d98f552aea02e20541240b6308/evaluation/selective-rereading/direct/README.md
- Página de 1884 corregida: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr/blob/5ac887c3125d90d98f552aea02e20541240b6308/evaluation/selective-rereading/page-project/pdf/README.md
- Práctica de proofreading en navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/pdf-review/practice/index.html
- Kit de revisión de PDF: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/library-pdf/review/swedish-pdf-review.zip?download=true
- Instrucciones del kit de PDF: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/library-pdf/review/README.md
- Reconocimiento local en OCR-D: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/README.md
- Inspección en OCR-D: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/ocrd/inspection/README.md
- Documentación de líneas, TIFF y JSON: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/README.md
