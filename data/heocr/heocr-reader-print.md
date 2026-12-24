# HeOCR/heocr-reader-print

## Resumen

heocr-reader-print v1.1 es un modelo pequeño de reconocimiento óptico de caracteres (OCR) especializado en una sola línea de texto hebreo impreso antiguo: imprenta histórica, literatura y texto con niqqud (puntuación vocálica), tanto en escritura cuadrada como en escritura Rashi. Lo desarrolla HeOCR, el proyecto autor de la herramienta homónima de digitalización de libros hebreos, y se distribuye como un único archivo ONNX de 16,6 MB.

El modelo resuelve un problema concreto del pipeline de HeOCR: Tesseract detecta las líneas en la página y este modelo las transcribe; cuando la confianza de la transcripción cae por debajo de un umbral, HeOCR conserva el texto de Tesseract. Está entrenado desde cero sobre 15,3 millones de parámetros y acepta una línea de 48 píxeles de alto con anchura arbitraria, produciendo caracteres en orden de página.

Es relevante ahora porque la versión 1.1 es una copia cuantizada a int8 de la 1.0 (misma red y mismo entrenamiento, aproximadamente la mitad de tamaño) pensada para incluirse dentro del paquete `heocr` sin necesidad de descarga adicional. Su licencia Apache 2.0 y su ejecución sobre CPU con ONNX Runtime lo hacen adecuado para digitalización masiva de fondos históricos en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (convoluciones) + encoder transformer con salida CTC |
| Parametros totales | 15,3 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen: línea de 48 px de alto, anchura arbitraria) |
| Tipos de cuantizacion | v1.1: int8 (cuantización dinámica de ONNX Runtime 1.32.0, int8 con signo, solo MatMul, una escala por canal de salida); v1.0: 16 bits |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-print-v1.1.onnx`, 16.630.109 bytes; v1.0: 30.638.224 bytes) |

## Arquitectura y entrenamiento

La red combina capas convolucionales con un encoder transformer y una cabeza de salida CTC (Connectionist Temporal Classification). Se entrenó desde cero, sin continuar ningún modelo previo. La entrada es una línea de texto en escala de grises de 48 píxeles de altura con valores normalizados como `1 - pixel/255`, de anchura variable, en modo línea única o lote. La salida son los caracteres en el orden en que aparecen en la página (izquierda a derecha), con niqqud; HeOCR se encarga de reordenarlos en orden de lectura. El archivo incluye en sus metadatos el alfabeto (`heocr.crnn.alphabet`) y el límite de confianza (`heocr.crnn.min_confidence`, 0,927; HeOCR usa 0,80 para texto puntuado).

Los datos de entrenamiento proceden de varias fuentes: líneas del dataset de Rivok Labs (`Rivok/tesseract-heb-rivok-v2-lines`, CC BY-SA 4.0, imágenes de escaneos de dominio público de Wikimedia Commons y textos de Wikisource hebrea); líneas de `HeOCR/hebrew-print-line-pairs` (CC BY-SA 4.0, escaneos de dominio público en Israel de Internet Archive y Wikimedia Commons, textos de Project Ben-Yehuda y Wikisource); actas plenarias de la Knesset y boletines oficiales de Israel (Reshumot), excluidos de derechos de autor por la legislación israelí; hojas impresas propias de HeOCR fotografiadas y escaneadas (imágenes CC0 1.0, textos mayoritariamente CC BY 4.0); y líneas generadas sintéticamente con fuentes abiertas y textos de dominio público de Project Ben-Yehuda. Además, se incluyeron 123.032 líneas del Talmud de Vilna (Romm), de las cuales 21.007 son líneas de Guemará con texto del Talmud Bavli de Wikisource hebrea vía Sefaria (CC BY-SA 4.0).

## Capacidades

- Reconocimiento de una línea de texto hebreo impreso, con salida de caracteres en orden de página.
- Soporte de niqqud (puntuación vocálica) en texto puntuado.
- Escritura cuadrada y escritura Rashi.
- Procesamiento de lotes de líneas de anchura arbitraria y altura fija de 48 píxeles.
- Salida con metadatos de alfabeto y umbral de confianza para integrarse en un sistema de decisión con respaldo (texto de Tesseract por debajo del umbral).
- Ejecución sobre CPU con ONNX Runtime, sin GPU.
- No soporta texto moderno de oficina ni escritura manual (para eso existe HeOCR lines modern).

## Casos de uso

- Digitalización de fondos históricos de bibliotecas: el modelo transcribe líneas de libros y publicaciones periódicas de finales del siglo XIX y principios del XX, ámbito para el que fue entrenado explícitamente, en pipelines de OCR masivo sobre ONNX Runtime en CPU.
- Edición del Talmud de Vilna: se entrenó con 123.032 líneas del Talmud de Vilna (Romm) con comentarios, de modo que puede integrarse en proyectos de digitalización de ediciones talmúdicas con texto complejo.
- Transmisión de texto puntuado con niqqud: para corpus bíblicos o litúrgicos anotados, el modelo emite los caracteres vocálicos, con umbral de confianza ajustado a 0,80 en texto puntuado.
- Integración en la herramienta `heocr`: desde la versión 0.4.10 el modelo forma parte del paquete y se activa con `--ocr-model pointed`, `modern-literature` u `old-print`, siendo un componente del pipeline que combina detección de líneas de Tesseract con lectura línea a línea.
- Revisión asistida en proyectos de crowdsourcing: el umbral de confianza permitido (0,927 por defecto) marca líneas dudosas para que los revisores humanos las corrijan, reduciendo el volumen de revisión manual.
- Procesamiento en equipos sin GPU: el archivo de 16,6 MB y la cuantización int8 permiten desplegar OCR hebreo en servidores modestos o en entornos embebidos con ONNX Runtime, sin dependencias de servicios en la nube.
- Digitalización de documentos oficiales históricos: actas de la Knesset y boletines Reshumot formaron parte del entrenamiento, lo que cubre el formato de estos documentos legales hebreos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conjunto retardado (held-out) para este archivo concreto. La model card indica que, en las líneas de desarrollo de HeOCR, v1.1 lee igual que v1.0 salvo por unos pocos caracteres, y que HeOCR solo publica cifras de páginas que no participaron en el entrenamiento ni en la selección del modelo, y para sistemas completos en lugar de archivos individuales. Las mediciones de `heocr 0.4.4` con el tipo de imprenta indicado (`old-print`, `modern-literature` o `pointed`) sobre conjuntos retardados registrados de imprenta antigua y literaria están en la página de benchmarks de HeOCR (https://heocr.org/en/benchmarks.html), pero corresponden al sistema completo, no a este archivo.

## Requisitos de hardware

- VRAM para inferencia: no aplicable de forma estricta; el archivo pesa 16,6 MB (v1.1, int8) o 30,6 MB (v1.0, 16 bits), por lo que la memoria requerida es mínima.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en un procesador corriente con ONNX Runtime.
- Compatibilidad con GPU de consumo: sí, cualquier GPU, por el tamaño y por la impedancia del modelo; la model card no enumera GPU concretas.
- Opciones de despliegue: ONNX Runtime (1.32.0 para el trazado de cuantización); integrado en el paquete `heocr` (versión 0.4.10 o superior sin descarga; 0.4.2–0.4.8.4 mediante `--download-model heocr_lines_print`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| heocr-reader-print v1.1 | 15,3 M | No aplica (línea de 48 px de alto) | Caracteres hebreos con niqqud, orden de página | Apache 2.0 | Especializado en imprenta hebrea histórica (cuadrada y Rashi) |
| HeOCR lines modern | No disponible | No disponible | Texto hebreo moderno | No disponible | Orientado a documentos de oficina modernos; el modelo actual no está hecho para ello |
| Tesseract (heb) | No disponible | No aplica | Texto hebreo | Apache 2.0 (no confirmado en la información disponible) | Usado por `heocr` para detección de líneas y como respaldo textual; el modelo actual se combina con él |

## Limitaciones y advertencias

- No está hecho para documentos de oficina modernos ni para escritura manual; para texto moderno existe `HeOCR lines modern`.
- Puntos débiles conocidos: impresión descolorida; palabras puntuadas junto a texto sin puntuación de pequeño tamaño en la misma línea (donde se pierden los puntos vocálicos); confusión entre ג y נ, y entre ה y ח en impresión desgastada.
- No hay resultados de conjunto retardado publicados para este archivo; las cifras de la página de benchmarks corresponden al sistema `heocr` completo.
- Riesgo de alucinación: inherente a los modelos CTC de OCR; la mitigación prevista es el umbral `heocr.crnn.min_confidence` (0,927; 0,80 en texto puntuado), que descarta la salida del modelo y conserva la de Tesseract.
- Restricción de idioma: solo hebreo (código `he`), en imprenta.
- Licencia: Apache 2.0 para el modelo; los datos de entrenamiento incluyen material CC BY-SA 4.0 (Rivok Labs, Wikisource hebrea, Sefaria) y CC BY 4.0, cuyas condiciones de atribución conviene revisar si se redistribuyen derivados.
- Fecha de creación registrada en Hugging Face: 2026-12-04; el repositorio indica un tamaño de 0,0 GB, coherente con un único archivo pequeño.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-print
- Modelo de texto moderno citado: https://huggingface.co/HeOCR/heocr-lines-modern
- Repositorio heocr: https://github.com/HeOCR/heocr
- Página de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset Rivok Labs: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebrea: https://he.wikisource.org
- Wikisource hebrea, Talmud Bavli: https://he.wikisource.org/wiki/תלמוד_בבלי
- Project Ben-Yehuda: https://benyehuda.org
