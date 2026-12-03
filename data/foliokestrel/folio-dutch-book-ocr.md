# foliokestrel/folio-dutch-book-ocr

## Resumen

Folio Dutch Book OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para líneas y párrafos de libros neerlandeses antiguos. Lo desarrolla el autor independiente foliokestrel y deriva del checkpoint foliokestrel/folio-dutch-newspaper-ocr, del que hereda la arquitectura y el runtime. Su función es transcribir texto impreso horizontal de una región de imagen suministrada, preservando mayúsculas, puntuación y ortografía histórica, y expandiendo la s larga y las ligaduras tipográficas habituales.

El modelo se distribuye principalmente como checkpoint ONNX que se ejecuta en CPU, con un paquete Python que incluye el runtime, la normalización y un modelo de layout de Tesseract para neerlandés. Con 1.315.513 parámetros totales y un repositorio de 0,2 GB, está pensado para despliegues ligeros y offline, no para inferencia en GPU a gran escala.

Es relevante ahora porque aborda un nicho poco cubierto: la digitalización de patrimonio bibliográfico neerlandés anterior al siglo XX, donde los OCR genéricos fallan por la tipografía, las ligaduras y la ortografía histórica. El autor publica además kits de calibración, evaluación y corrección que permiten adaptar el lector a un volumen concreto entrenando en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint ONNX derivado de foliokestrel/folio-dutch-newspaper-ocr) |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo image-to-text por region, no conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandés (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model.onnx), safetensors, paquete wheel Python |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el checkpoint se ejecuta mediante ONNX Runtime en CPU y que deriva de foliokestrel/folio-dutch-newspaper-ocr. El pipeline declarado es image-to-text: recibe una región de imagen (una línea o un párrafo recortado) y devuelve la transcripción. El comando de párrafo incorpora detección de líneas y devuelve tanto la lectura como las cajas de línea, con coordenadas en píxeles relativas a la imagen normalizada por orientación y bordes derecho e inferior exclusivos.

El entrenamiento se apoya en los datasets foliokestrel/kb-impact-dutch-book-ocr y foliokestrel/kb-impact-dutch-newspaper-ocr-lines, orientados a libros y prensa neerlandeses históricos. La model card documenta un procedimiento de adaptación por volumen: con 32 líneas corregidas del libro de 1630, los errores de carácter bajaron de 1.527 a 1.104 en 24 páginas separadas; en el volumen de 1791, de 366 a 280, aunque contando guiones equivalentes la mejora se redujo a seis ediciones. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de texto impreso horizontal en líneas recortadas y párrafos de libros neerlandeses antiguos.
- Preservación de mayúsculas, puntuación y ortografía histórica.
- Expansión de la s larga y de ligaduras tipográficas comunes.
- Detección de líneas en modo párrafo, devolviendo lectura y cajas de línea.
- Ejecución en CPU mediante ONNX Runtime, con funcionamiento offline tras la instalación.
- Procesamiento por lotes de múltiples ficheros, preservando el orden de fotogramas TIFF.
- Soporte de flujos de corrección: exportación a PAGE XML, PDF con texto buscable y EPUB reflowable.
- Herramienta opcional de alineación de palabras para resaltados sobre palabras impresas.
- Selección de palabras de baja confianza para revisión (en la evaluación, 418 de 661 palabras marcadas eran incorrectas).
- No se documentan tool calling, capacidades de agente, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de libros neerlandeses anteriores al siglo XX: el modelo transcribe líneas y párrafos recortados preservando la ortografía histórica, lo que lo hace adecuado para proyectos de patrimonio bibliográfico que necesitan fidelidad tipográfica.
- Creación de PDF con texto buscable: a partir de recortes de líneas numeradas de un PDF escaneado, el modelo genera transcripciones que se exportan como PDF buscable, permitiendo búsqueda y copia sobre escaneos.
- Exportación a PAGE XML para pipelines académicos: el flujo documentado permite exportar las líneas revisadas en PAGE XML, formato estándar en proyectos de humanidades digitales y bibliotecas.
- Edición de lectura en EPUB: la model card describe la conversión de una selección de cuatro hojas de la constitución de 1806 en un ebook reflowable, con cada transcripción enlazada a su escaneo.
- Corrección asistida por palabras de baja confianza: el kit de revisión selecciona palabras de baja confianza para que un humano las verifique, lo que reduce el esfuerzo de proofreading en lotes grandes.
- Adaptación a un volumen concreto: con 32 líneas corregidas y entrenamiento en CPU, el modelo se ajusta a la tipografía de un libro específico, con reducciones de error documentadas en los volúmenes de 1630 y 1791.
- Calibración comparativa de lectores OCR: el kit de comparación enfrenta el modelo con Tesseract neerlandés sobre páginas ya transcritas, útil para decidir qué lector usar en un proyecto.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| 46 líneas comprobadas de la edición de Multatuli de 1879 | Tesseract: 56 ediciones de carácter; Folio: 77 ediciones de carácter |
| Paneles de libros neerlandeses anteriores | Folio hizo menos ediciones que Tesseract en ambos paneles |
| Adaptación con 32 líneas corregidas, libro de 1630 (24 páginas) | Ediciones de carácter: de 1.527 a 1.104 |
| Adaptación con 32 líneas corregidas, volumen de 1791 | Ediciones de carácter: de 366 a 280 (seis ediciones de mejora contando guiones equivalentes) |
| Revisión de 58 párrafos nuevos de dos títulos reservados | 418 de 661 palabras de baja confianza seleccionadas eran incorrectas |
| Alineación de palabras | 257 tokens solo en referencia; la alineación de caracteres preservó todos los caracteres en 133 de ellos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que no es un modelo de lenguaje general.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica en el flujo documentado (ejecución en CPU).
- GPU recomendadas: no disponibles; el modelo no está pensado para GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,2 GB y el checkpoint tiene 1,3 millones de parámetros.
- Opciones de despliegue: paquete wheel Python con runtime CPU, ONNX Runtime, script read_book.py y editor offline.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foliokestrel/folio-dutch-book-ocr | 1.315.513 | no disponible | nl | CC BY-SA 4.0 | Hugging Face, ONNX + wheel |
| foliokestrel/folio-dutch-newspaper-ocr (modelo base) | no disponible | no disponible | nl | no disponible | Hugging Face |
| Tesseract neerlandés (referencia de comparación en la model card) | no disponible | no aplica | nl | no disponible | Motor OCR genérico |

La model card compara el modelo con Tesseract neerlandés en líneas de libros históricos: en la edición de Multatuli de 1879, Tesseract hizo 56 ediciones de carácter frente a 77 de Folio, mientras que Folio hizo menos ediciones en los dos paneles de libros anteriores. No se dispone de comparativas con otros modelos OCR especializados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta neerlandés (nl); no se documentan otros idiomas.
- Diseñado para texto impreso horizontal; las páginas con varias columnas o notas marginales requieren localizar cada región de texto por separado.
- En la evaluación de 1879, Tesseract superó a Folio en número de ediciones de carácter (56 frente a 77), por lo que el rendimiento depende de la época y la tipografía.
- La adaptación por volumen requiere corrección manual previa (por ejemplo, 32 líneas corregidas) y entrenamiento en CPU; la mejora puede ser marginal al contar variantes equivalentes, como ocurrió en el volumen de 1791.
- Riesgo de omisiones: la auditoría de alineación detectó 257 tokens presentes solo en la referencia, por lo que conviene revisar contra el escaneo completo para distinguir texto ausente de diferencias de puntuación y espaciado.
- Licencia CC BY-SA 4.0: impone atribución y compartir igual, lo que puede condicionar el uso comercial y la distribución de obras derivadas.
- No se documentan sesgos específicos ni riesgos de alucinación en el sentido de modelos generativos, pero la selección de palabras de baja confianza no es perfecta (418 de 661 eran incorrectas, lo que implica que una parte de las marcadas era correcta).
- No hay información sobre cuantizaciones, latencia ni throughput para planificar producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-book-ocr
- Lector de libros neerlandés en el navegador: https://foliokestrel-folio-find.static.hf.space/books-nl/index.html
- Editor de tres páginas para PDF: https://foliokestrel-folio-find.static.hf.space/books-nl/pdf-lines/index.html
- Configuración de PDF y ejemplo: proofreading/pdf-lines/README.md
- Editor offline: proofreading/pdf-lines/editor/README.md
- Exportación a PAGE XML: proofreading/pdf-lines/page-xml/README.md
- PDF buscable y ejemplo: proofreading/pdf-lines/searchable/README.md
- Resaltados por posición de palabra: proofreading/pdf-lines/searchable/word-placement/README.md
- Edición de lectura y EPUB: proofreading/reading-edition/README.md
- Ejemplos, convenciones de coordenadas y paquete fuente: python/README.md
- Texto fuente y salidas de ejemplo: examples/readings.json
- Comparación de lectores: calibration/compare-readers/README.md
- Escaneos, referencias y puntuaciones de 1879: evaluation/multatuli-1879/README.md
- Preparación de correcciones: calibration/correction-desk/README.md
- Kit de calibración en CPU: https://huggingface.co/foliokestrel/folio-dutch-book-ocr/resolve/main/calibration/book-calibration.zip
- Guía de entrenamiento: calibration/GUIDE.md
- Comparación con 8, 16 y 32 líneas corregidas: calibration/correction-count/README.md
- Kit de revisión: proofreading/book-word-review-kit.zip
- Instrucciones y entradas de evaluación: proofreading/README.md
- Auditoría de alineación: proofreading/alignment-audit/README.md
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
