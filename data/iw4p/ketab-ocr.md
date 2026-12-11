# iw4p/ketab-ocr

## Resumen

Ketab OCR es un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto persa (farsi) impreso, desarrollado por el usuario iw4p y publicado bajo licencia Apache-2.0. A diferencia de los OCR genéricos, está diseñado específicamente para digitalizar libros escaneados: no solo reconoce líneas de texto, sino que detecta la estructura de la página (encabezados, notas al pie, pareados, tablas, imágenes con pies de foto) y produce como salida EPUB, HTML y PDF con capa de texto buscable. El componente central es un lector de 5,6 millones de parámetros que funciona en CPU de portátil a unas 50 líneas por segundo.

El modelo se distribuye como un conjunto de archivos ONNX (y conversiones Core ML para Apple) que cubren distintas etapas del pipeline: detección de líneas de texto, análisis de layout, reconocimiento de texto persa, emparejamiento de pareados, reconocimiento de tablas y un lector auxiliar para inglés. La versión 1.4.0 introduce el lector por defecto `v9`, con mejoras sustanciales en texto pequeño (error del 9,0 % frente al 12,4 % de `v8` a 12 píxeles de altura) y en líneas de capturas, formularios y fotos de móvil (2,8 % de error frente al 7,6 % anterior en un conjunto de 1.200 líneas).

El proyecto es relevante para digitalización de patrimonio bibliográfico persa y para pipelines de conversión de libros escaneados a formatos reflowables, un caso de uso poco cubierto por los OCR multilingües generalistas. Tanto el código como el paquete de Python (`pip install ketab-ocr`) están disponibles abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC basado en red neuronal (ONNX); pipeline con detector de líneas PaddleOCR PP-OCRv5 mobile, layout RT-DETRv2 (Heron de Docling afinado), SLANet+ para tablas y un transformer pequeño para pareados |
| Parametros totales | 5,6 M (lector de texto); el resto de componentes del pipeline no especifica recuento en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada por imagen de línea de texto; anchos de entrada de 128 a 1600 px en Core ML) |
| Tipos de cuantizacion | FP32 (ONNX y Core ML); el autor indica que no distribuye FP16 porque alteraba el texto en 13 de 200 líneas y rompía el modelo de layout |
| Idiomas soportados | Persa (farsi); lector auxiliar para inglés (`book/english.onnx`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX; Core ML (`.mlpackage`); safetensors para fine-tuning (`pytorch/<version>.safetensors`) |

## Arquitectura y entrenamiento

El lector principal es un modelo ligero de reconocimiento de texto con decodificación CTC: recibe una imagen de una sola línea de texto y emite logprobs por paso temporal (forma `[1, W/4, 182]` en la exportación Core ML, con índice 0 como blank y el resto mapeado al alfabeto `v9_alphabet.json`). El pipeline completo combina varios modelos independientes: un detector de líneas derivado de PaddleOCR PP-OCRv5 mobile exportado a ONNX, un modelo de layout basado en Heron (RT-DETRv2 de Docling) afinado por el autor para regiones de página (texto, encabezado, nota al pie, imagen, tabla), un modelo de tablas SLANet+ tomado del export ONNX de rapid-table de RapidAI sin modificar, y un transformer pequeño que decide qué línea es la otra mitad de un pareado.

El entrenamiento se apoya en páginas reales de libros escaneados (la versión `v5` fue la primera entrenada con páginas reales, y `v9` se evalúa contra IDPL-PFOD y conjuntos propios de 1.200 líneas). La model card no detalla el número de tokens ni la composición exacta del dataset, ni menciona RLHF/DPO, por lo que esos datos no están disponibles. Las innovaciones destacables son la preservación de espacios entre palabras en impresión compacta y de números volados de notas al pie (desde `v7`), la mejora en números, fechas, decimales, porcentajes y ceros dibujados como anillo (desde `1.3.0`), y la salida estructurada a EPUB/HTML/PDF buscable (desde `1.2.0`).

## Capacidades

- Reconocimiento de texto persa impreso línea a línea, con salida Unicode.
- Lectura de texto pequeño: a 12 px de altura el error es del 9,0 % en `v9`.
- Procesamiento de capturas de pantalla, formularios, fotos de móvil, texto blanco sobre fondo oscuro e imágenes con varias líneas (cada una leída y unida con salto de línea).
- Análisis de layout de página: regiones de texto, encabezados, notas al pie, imágenes, tablas y orden de lectura.
- Detección y reconstrucción de tablas con celdas, filas, columnas y celdas combinadas.
- Emparejamiento de pareados (poesía persa) mediante un transformer sobre las líneas de la página.
- Generación de tabla de contenidos y conversión a EPUB, HTML y PDF con texto buscable.
- Lector auxiliar para líneas inglesas pequeñas o borrosas.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso; el modelo es puramente image-to-text.

## Casos de uso

- Digitalización de libros persas escaneados: `ketab-ocr book.pdf -o out/` convierte un PDF escaneado en EPUB, HTML y PDF buscable, preservando encabezados, notas al pie y orden de lectura gracias al modelo de layout.
- Creación de bibliotecas digitales buscables: el PDF de salida con capa de texto permite indexar y buscar en corpus de libros persas que antes solo existían como imágenes.
- Extracción de tablas de documentos impresos: el modelo SLANet+ reconstruye la rejilla de celdas, filas y columnas, útil para digitalizar datos tabulares de publicaciones antiguas.
- Procesamiento de poesía persa: el modelo de pareados identifica la segunda mitad de cada verso, lo que permite estructurar correctamente poemarios escaneados.
- Lectura de formularios y capturas en aplicaciones: el paquete lee formularios, fotos de móvil y capturas con varias líneas, adecuado para apps de digitalización en escritorio o móvil.
- OCR en dispositivos Apple: las conversiones Core ML (macOS 13+, iOS 16+) permiten integrar la lectura en apps nativas sin conexión, con FP32 para mantener la fidelidad del texto.
- Fine-tuning para dominios concretos: los pesos en safetensors (`pytorch/<version>.safetensors`) permiten adaptar el lector a tipografías o colecciones específicas.

## Benchmarks y rendimiento

| Metrica | v9 | v8 | Contexto |
|---|---|---|---|
| Error a 12 px de altura de texto | 9,0 % | 12,4 % | Texto pequeño |
| Error en conjunto propio de 1.200 líneas (capturas, formularios, fotos) | 2,8 % (paquete 1.4.0) | 7,6 % (paquete 1.3.0) | Líneas diversas |
| Fidelidad Core ML vs ONNX (lector v9) | 300/300 líneas | — | Mismo texto |
| Fidelidad Core ML vs ONNX (layout) | 82/82 regiones en 8 páginas | — | Mismas regiones |
| Fidelidad Core ML vs ONNX (pareados) | 179/179 líneas | — | Mismo emparejamiento |
| Fidelidad Core ML vs ONNX (lector inglés) | 90/90 líneas | — | Mismo texto |
| Fidelidad Core ML vs ONNX (tablas) | 10/10 tablas, diferencia de caja 3e-6 | — | Misma estructura |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU de portátil: el lector de 5,6 M de parámetros procesa unas 50 líneas por segundo en CPU, según el autor.
- VRAM estimada: no disponible; al ejecutarse en CPU y en formato ONNX FP32, el consumo de memoria es moderado (repo de 0,8 GB en total).
- GPU recomendadas: no se especifican; el pipeline está pensado para CPU. En Apple, los modelos Core ML pueden ejecutarse en CPU o GPU, aunque el autor recomienda `MLComputeUnits.cpuOnly` para el lector inglés y los modelos de tablas por diferencias de precisión.
- Cabe en cualquier equipo de consumo: no requiere GPU dedicada.
- Opciones de despliegue: paquete Python `ketab-ocr` (ONNX Runtime), exportaciones Core ML para macOS 13+ e iOS 16+, y safetensors para fine-tuning con PyTorch.
- Latencia y throughput: aproximadamente 50 líneas por segundo en CPU de portátil; no se detallan más cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ketab OCR | OCR de líneas + layout + tablas | Persa, inglés auxiliar | Imagen de línea (128-1600 px de ancho) | Apache-2.0 | ONNX, Core ML, PyPI |
| PaddleOCR PP-OCRv5 | OCR general | Multilingüe | Imagen de línea | Apache-2.0 | ONNX, PaddlePaddle |
| Docling (Heron/RT-DETRv2) | Layout de documento | Multilingüe | Imagen de página | MIT (Docling) | ONNX, Python |
| Tesseract | OCR clásico | Multilingüe (incl. persa) | Imagen de página | Apache-2.0 | Nativo, múltiples bindings |

La comparación directa de precisión con estas alternativas no está disponible en la información proporcionada; el autor solo aporta métricas internas frente a versiones previas del propio modelo.

## Limitaciones y advertencias

- El modelo está especializado en persa impreso; el rendimiento en otros idiomas o en escritura manuscrita no está documentado.
- Riesgo de confusión en números: versiones antiguas (`v4`) leían un cero dibujado como círculo pequeño como ۵; las versiones recientes lo corrigen, pero conviene fijar una versión concreta en producción.
- La cuantización a FP16 no se distribuye porque alteraba el texto en 13 de 200 líneas y rompía el modelo de layout; usar FP32.
- En Core ML, el lector inglés y los modelos de tablas deben ejecutarse en CPU para obtener resultados idénticos a ONNX; la GPU de Apple usa aritmética de menor precisión.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar coberturas tipográficas o dialectales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los componentes derivados (PaddleOCR, Docling, rapid-table) que el autor declara como Apache-2.0 en la tabla de archivos.
- El modelo no es un LLM: no soporta razonamiento, tool calling ni generación libre de texto; su ámbito es exclusivamente OCR y estructuración de documentos.

## Enlaces

- Hugging Face: https://huggingface.co/iw4p/ketab-ocr
- Repositorio GitHub: https://github.com/iw4p/ketab-ocr
- Paquete PyPI: https://pypi.org/project/ketab-ocr/
- Docling (Heron/RT-DETRv2): no disponible en la información proporcionada
- PaddleOCR PP-OCRv5: no disponible en la información proporcionada
- RapidAI rapid-table: no disponible en la información proporcionada
