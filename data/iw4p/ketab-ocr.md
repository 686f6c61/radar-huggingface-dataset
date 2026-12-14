# iw4p/ketab-ocr

## Resumen

Ketab OCR es un sistema de reconocimiento óptico de caracteres (OCR) especializado en persa (farsi) para libros impresos, desarrollado por el usuario iw4p. A diferencia de los modelos OCR multilingües genéricos, está entrenado y optimizado específicamente para la tipografía, el vocabulario y las particularidades de la página impresa persa, incluyendo versos con vocales, notas al pie, tablas y pareados de poesía clásica. El componente central es un lector de líneas de texto de tan solo 5,6 millones de parámetros que procesa aproximadamente 50 líneas por segundo en la CPU de un portátil, lo que lo hace viable sin GPU.

El modelo se distribuye íntegramente en formato ONNX (con conversiones adicionales a Core ML para Apple) y forma parte de un paquete de Python (`ketab-ocr`) que orquesta un pipeline completo: detección de líneas de texto, análisis de maquetación de página, orden de lectura, detección de encabezados, notas al pie, tablas y figuras, y generación de salida en EPUB, HTML y PDF con capa de texto buscable. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

La versión 1.7.0 introduce un nuevo lector por defecto (`v10`) que reduce los errores en texto de navegador del 3,1 % al 2,0 %, en texto pequeño de pantalla del 4,1 % al 2,4 % y en fotos de móvil del 2,4 % al 1,5 %, manteniendo el mismo tamaño y velocidad que `v9`. El repositorio conserva todas las versiones anteriores para permitir fijar una versión concreta en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC basado en red neuronal convolucional (entrada imagen de línea [1,1,48,W], salida logprobs [1,W/4,182]); pipeline con detector de líneas PaddleOCR PP-OCRv5 mobile, layout RT-DETRv2 (Heron de Docling afinado), reconocedor inglés PP-OCRv5, emparejador de pareados (transformer pequeño) y SLANet+ para tablas |
| Parametros totales | 5,6 M (lector de líneas); resto de componentes con parámetros no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; el lector procesa una línea de texto con ancho variable (128, 256, 384, 512, 768, 1024, 1280 o 1600 píxeles en Core ML) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32; el autor indica que la precisión media (FP16) alteraba el texto en 13 de 200 líneas y rompía el modelo de layout, por lo que no se distribuye) |
| Idiomas soportados | persa (farsi) como idioma principal; reconocedor secundario para inglés en líneas pequeñas o borrosas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`models/v10.onnx` por defecto, más v9, v8, v7, v6, v5, v3, v4), safetensors para fine-tuning (`pytorch/<version>.safetensors`), Core ML (`.mlpackage`) para Apple |

## Arquitectura y entrenamiento

El lector de líneas de Ketab OCR es un modelo convolucional con decodificación CTC (Connectionist Temporal Classification) que recibe una imagen de una sola línea de texto en escala de grises (canal único, altura fija de 48 píxeles, ancho variable) y emite una secuencia de log-probabilidades sobre un alfabeto de 182 símbolos, en orden visual. En Core ML la salida tiene forma [1,W/4,182] y se conservan los primeros `ceil(widths/4)` pasos, donde el índice 0 es el token en blanco. Esta arquitectura ligera (5,6 M de parámetros) prioriza la velocidad en CPU sobre la capacidad bruta, lo que explica su rendimiento de ~50 líneas por segundo.

El pipeline completo combina varios modelos especializados: un detector de líneas de texto basado en PaddleOCR PP-OCRv5 mobile exportado a ONNX; un modelo de maquetación de página que es un fine-tune del modelo Heron (RT-DETRv2) de Docling, con 17 clases de región (texto, encabezado, nota al pie, imagen, tabla, etc.) y salida de hasta 300 cajas; un reconocedor inglés PP-OCRv5 para líneas diminutas o borrosas; un pequeño transformer que decide qué línea es la otra mitad de un pareado; y SLANet+ (exportación ONNX de rapid-table de RapidAI) para la estructura de tablas. El entrenamiento se realizó sobre páginas de libros escaneados reales, y el autor reporta métricas sobre conjuntos de validación propios con fuentes nunca vistas en entrenamiento (IDPL-PFOD, Arshasb, OpenITI, líneas de navegador, capturas de pantalla y fotos de móvil). No se detalla el número de tokens ni la composición exacta del dataset.

## Capacidades

- Reconocimiento de texto impreso persa (farsi) línea a línea, con salida en Unicode.
- Detección de líneas de texto y análisis de maquetación de página completa (texto, encabezados, notas al pie, imágenes, tablas).
- Determinación del orden de lectura y reconstrucción de la estructura del libro.
- Manejo de pareados de poesía clásica persa (identificación de la segunda mitad del verso).
- Reconocimiento de tablas con celdas, filas, columnas y celdas combinadas.
- Procesamiento de texto con vocales (harakat) en verso impreso denso, con una regresión conocida en la unión de palabras cuando el espacio impreso es muy estrecho.
- Lectura de capturas de pantalla, formularios, fotos de móvil, texto blanco sobre fondo oscuro e imágenes con varias líneas.
- Mejora específica en números: fechas, decimales, porcentajes, teléfonos, separadores de miles y ceros impresos como anillo.
- Reconocimiento secundario de inglés para líneas pequeñas o borrosas.
- Generación de salida en EPUB, HTML y PDF con capa de texto buscable.
- No dispone de tool calling, function calling ni razonamiento multi-paso; es un modelo puramente de visión a texto.

## Casos de uso

- Digitalización de libros persas escaneados: el pipeline completo convierte un PDF de un libro impreso en EPUB, HTML y PDF buscable, preservando encabezados, notas al pie y orden de lectura, gracias al detector de líneas y al modelo de maquetación.
- Creación de bibliotecas digitales buscables: instituciones con fondos en persa pueden procesar lotes de escaneos y obtener PDF con capa de texto indexable, usando el lector `v10` por su bajo error (3,39 % en IDPL-PFOD) y su velocidad en CPU.
- Extracción de texto de poesía clásica: el modelo de pareados y la conservación de espacios entre palabras en impresión ajustada permiten reconstruir la estructura de versos, aunque con la advertencia de unión ocasional de palabras en verso vocalizado denso.
- Procesamiento de documentos administrativos y formularios: la capacidad de leer capturas de pantalla, formularios y fotos de móvil, junto con la mejora en números (fechas, importes, teléfonos), lo hace adecuado para digitalizar recibos y registros.
- Digitalización de tablas en publicaciones: el modelo SLANet+ integrado extrae la cuadrícula de celdas y filas, útil para convertir tablas de libros técnicos o estadísticos en datos estructurados.
- Aplicaciones móviles y de escritorio en Apple: las conversiones Core ML (macOS 13+, iOS 16+) permiten integrar OCR persa en apps nativas sin conexión, con verificación de equivalencia frente a ONNX en cientos de líneas reales.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse a ~50 líneas por segundo en CPU de portátil, es viable desplegar la digitalización en infraestructura modesta o en el edge.

## Benchmarks y rendimiento

El autor reporta tasas de error sobre conjuntos de validación propios (líneas con fuentes no vistas en entrenamiento). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo OCR.

| Conjunto / escenario | v9 | v10 |
|---|---|---|
| Texto de navegador | 3,1 % | 2,0 % |
| Texto pequeño de pantalla | 4,1 % | 2,4 % |
| Fuentes web finas | 4,5 % | 2,1 % |
| Capturas de pantalla reducidas | 2,3 % | 1,2 % |
| Fotos de móvil | 2,4 % | 1,5 % |
| IDPL-PFOD | 3,65 % | 3,39 % |
| Arshasb, OpenITI y libros escaneados | sin cambio | sin cambio |

Datos adicionales reportados: con `v9` y altura de texto de 12 píxeles el error baja del 12,4 % (`v8`) al 9,0 %; en un conjunto propio de 1.200 líneas diversas, `v8` pasa del 7,6 % (paquete 1.3.0) al 2,8 % (paquete nuevo). En Core ML, el lector `v10` produce el mismo texto que ONNX en 300 de 300 líneas a su ancho real; el modelo de layout coincide en 82 de 82 regiones en 8 páginas; el emparejador de pareados acierta en 179 de 179 líneas; el reconocedor inglés coincide en 90 de 90 líneas; y el encoder de tablas tiene una diferencia de caja de 3e-6.

## Requisitos de hardware

- VRAM estimada: no aplica para el lector principal; funciona en CPU. El pipeline completo (detección de líneas, layout, tablas) puede ejecutarse en CPU, aunque el modelo de layout y el de tablas se benefician de GPU.
- GPU recomendadas: no especificadas por el autor; al ser modelos ONNX ligeros, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente para el pipeline completo. El lector de 5,6 M de parámetros no requiere GPU.
- Cabe en GPU consumer: sí, con amplio margen; el lector funciona incluso sin GPU.
- Opciones de despliegue: paquete Python `ketab-ocr` (pip), ONNX Runtime, Core ML en Apple (macOS 13+, iOS 16+), y exportación a otros runtimes ONNX.
- Latencia y throughput: ~50 líneas por segundo en CPU de portátil según el autor; latencia por línea no desglosada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Ketab OCR (este) | OCR de líneas + pipeline de libro | 5,6 M (lector) | Persa, inglés secundario | Apache-2.0 | ONNX, Core ML, safetensors | Libros impresos persas, maquetación completa |
| PaddleOCR PP-OCRv5 | OCR multilingüe | no disponible | Multilingüe | Apache-2.0 | ONNX, Paddle | OCR general, sin especialización en libro persa |
| Tesseract | OCR clásico | no disponible | Multilingüe | Apache-2.0 | Propio | OCR general, sin modelo de maquetación de libro |
| Docling (Heron) | Análisis de maquetación | no disponible | Multilingüe | MIT (Docling) | ONNX, PyTorch | Layout de documentos, no OCR de texto persa |

No se dispone de comparativas numéricas directas con estos modelos en la información proporcionada; las cifras de error del autor son sobre conjuntos propios y no permiten una comparación directa con PaddleOCR o Tesseract en persa.

## Limitaciones y advertencias

- Regresión conocida en `v10`: en verso vocalizado impreso de forma muy ajustada, a veces une dos palabras cuando el espacio impreso es muy estrecho.
- El alcance lingüístico principal es el persa; el inglés solo se cubre mediante un reconocedor secundario para líneas pequeñas o borrosas, no como OCR general.
- No se distribuye versión en FP16: el autor reporta que la precisión media alteraba el texto en 13 de 200 líneas y rompía el modelo de layout, por lo que solo se ofrece FP32, lo que aumenta el tamaño en disco (repositorio de 0,9 GB).
- Las métricas de error proceden de conjuntos de validación propios del autor, no de benchmarks independientes; deben interpretarse con cautela.
- Riesgo de alucinación bajo en OCR, pero posible confusión en glifos similares (por ejemplo, versiones antiguas confundían un cero dibujado como círculo pequeño con ۵).
- El pipeline de libro depende de varios modelos (detector, layout, tablas, pareados); errores en la detección de líneas o en la maquetación pueden propagarse a la salida final.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de los componentes de terceros incluidos (PaddleOCR, Docling/Heron, rapid-table) si los redistribuye por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iw4p/ketab-ocr
- Código fuente: https://github.com/iw4p/ketab-ocr
- Paquete PyPI: https://pypi.org/project/ketab-ocr/
- Docling (modelo Heron base del layout): no disponible en la información proporcionada
- PaddleOCR PP-OCRv5: no disponible en la información proporcionada
- RapidAI rapid-table (SLANet+): no disponible en la información proporcionada
