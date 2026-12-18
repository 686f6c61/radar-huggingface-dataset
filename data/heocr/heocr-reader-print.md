# HeOCR/heocr-reader-print

## Resumen

heocr-reader-print v1.1 es un modelo OCR especializado en hebreo impreso histórico, desarrollado por HeOCR. Su tarea es el reconocimiento de una única línea de texto impreso (image-to-text) en hebreo antiguo: imprenta antigua, literatura, texto con niqqud (puntuación vocálica) y escritura Rashi. Se integra en la herramienta heocr, donde Tesseract localiza las líneas de la página y este modelo las lee, conservando el texto de Tesseract cuando la confianza del modelo es baja.

La arquitectura combina capas convolucionales con un codificador transformer y salida CTC, con 15,3 millones de parámetros entrenados desde cero. El modelo recibe una línea en escala de grises de 48 píxeles de alto y cualquier anchura, y devuelve los caracteres en orden visual de izquierda a derecha con sus niqqud. La versión v1.1 es una copia int8 de v1.0 (misma red y entrenamiento, aproximadamente la mitad de tamaño) para distribuirse dentro del paquete heocr.

Es relevante porque cubre un nicho poco atendido: digitalización de escaneos de libros y publicaciones periódicas de finales del siglo XIX y principios del XX, incluido el Talmud de Vilna con sus comentarios, donde los OCR generalistas tienen un rendimiento pobre por la tipografía, el niqqud y la escritura Rashi. Se ejecuta en CPU con ONNX Runtime y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + codificador transformer con salida CTC |
| Parametros totales | 15,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de línea, anchura arbitraria) |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime 1.32.0, MatMul, una escala por canal de salida); v1.0 en 16 bits |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-print-v1.1.onnx`, 16.630.109 bytes; v1.0: 30.638.224 bytes) |

## Arquitectura y entrenamiento

La red está formada por convoluciones seguidas de un codificador transformer con cabeza CTC, entrenada desde cero (no continúa ningún otro modelo). La entrada es una línea de impresión en gris de 48 píxeles de alto con valores de píxel normalizados como `1 - pixel/255`, de anchura arbitraria, en una línea o en lote. La salida son caracteres en orden visual de izquierda a derecha, con niqqud; heocr se encarga de reordenarlos en orden de lectura. El archivo incluye metadatos con el alfabeto (`heocr.crnn.alphabet`) y el umbral de confianza (`heocr.crnn.min_confidence`, 0,927; 0,80 para impresión con niqqud).

Los datos de entrenamiento proceden de: líneas del dataset de Rivok Labs (`Rivok/tesseract-heb-rivok-v2-lines`, CC BY-SA 4.0) con imágenes de escaneos de dominio público de Wikimedia Commons y textos de Wikisource hebreo; líneas de `HeOCR/hebrew-print-line-pairs` (CC BY-SA 4.0) con escaneos de dominio público en Israel de Internet Archive y Wikimedia Commons y textos de Project Ben-Yehuda y Wikisource; actas plenarias de la Knesset y boletines oficiales israelíes (Reshumot), excluidos de derechos de autor por la ley israelí; hojas impresas propias de HeOCR (imágenes CC0, textos mayoritariamente CC BY 4.0); líneas generadas con fuentes abiertas; y 123.032 líneas del Talmud de Vilna (Romm), de las cuales 21.007 son líneas de Guemará con texto del Talmud Bavli de Wikisource hebreo vía Sefaria (CC BY-SA 4.0) y 102.025 son líneas de Rashi, Rashbam y Tosafot con textos de dominio público de la edición de Vilna de Sefaria. No se distribuye ninguna fuente con el modelo.

## Capacidades

- Reconocimiento OCR de una línea de texto impreso en hebreo (image-to-text), en orden visual de izquierda a derecha.
- Soporte de niqqud (puntuación vocálica) y de escritura Rashi además de la escritura cuadrada.
- Manejo de imprenta antigua, literatura y ediciones históricas, incluido el Talmud de Vilna con comentarios.
- Entrada de anchura arbitraria y procesamiento por lotes de líneas.
- Ejecución en CPU con ONNX Runtime (sin GPU obligatoria).
- Integración con Tesseract mediante umbral de confianza: el texto de Tesseract se conserva cuando la confianza del modelo cae por debajo del límite.
- No dispone de tool calling, modo de razonamiento, visión general ni capacidades de agente; su única función es el reconocimiento de líneas.

## Casos de uso

- Digitalización de libros y publicaciones periódicas de finales del siglo XIX y principios del XX: el modelo lee líneas de escaneos históricos con tipografía antigua y niqqud, un escenario para el que fue entrenado y donde los OCR generalistas fallan.
- Procesamiento del Talmud de Vilna con comentarios: reconoce líneas de Guemará, Rashi, Rashbam y Tosafot en escritura Rashi, lo que permite indexar y buscar ediciones escaneadas.
- Construcción de corpus de texto hebreo histórico: al integrarse en heocr, se pueden convertir lotes de PDF escaneados de bibliotecas en texto plano con niqqud para investigación lingüística o histórica.
- OCR asistido con respaldo de Tesseract: en pipelines donde Tesseract ya segmenta líneas, este modelo actúa como lector de respaldo y se descarta su salida cuando la confianza es inferior a 0,927 (o 0,80 en texto con niqqud), reduciendo errores en líneas difíciles.
- Digitalización de documentos oficiales israelíes históricos: el entrenamiento incluye actas de la Knesset y boletines oficiales, por lo que es adecuado para archivar y buscar este tipo de publicaciones.
- Despliegue en entornos sin GPU: al ser un modelo ONNX de 16,6 MB que corre en CPU, puede embeberse en aplicaciones de escritorio o servidores modestos para OCR de líneas en tiempo real.
- Extracción de texto de ediciones de Project Ben-Yehuda y Wikisource: útil para alinear escaneos con transcripciones existentes o para completar textos incompletos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que v1.1 lee igual que v1.0 con una diferencia de unos pocos caracteres en las líneas de desarrollo de HeOCR, pero se trata de una comprobación de desarrollo, no de un resultado en conjunto reservado. No hay cifras publicadas para este archivo por separado; las métricas de heocr (versión 0.4.4, con el tipo de impresión especificado) se publican en la página de benchmarks de HeOCR y corresponden al sistema completo, no a este archivo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- Tamaño en disco: 16,6 MB (v1.1) o 30,6 MB (v1.0).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (requisito de la cuantización int8: versión 1.32.0), o el paquete heocr (desde 0.4.10 el modelo v1.1 viene incluido; en versiones 0.4.2–0.4.8.4 se descarga con `heocr --download-model heocr_lines_print`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-print v1.1 | OCR de línea hebreo histórico (CNN + transformer + CTC) | 15,3 M | no aplica (imagen de línea) | Apache 2.0 | Hugging Face, incluido en heocr |
| HeOCR lines modern | OCR de línea hebreo moderno | no disponible | no aplica | no disponible | Hugging Face |
| Tesseract (modelo hebreo) | OCR de página completo | no disponible | no aplica | Apache 2.0 | open source |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada. La diferencia funcional principal es el dominio: heocr-reader-print está entrenado para imprenta histórica con niqqud y escritura Rashi, mientras que HeOCR lines modern apunta a documentos de oficina modernos y Tesseract cubre la página completa pero con menor especialización en tipografía histórica hebrea.

## Limitaciones y advertencias

- No está hecho para documentos de oficina modernos ni para escritura manuscrita.
- Puntos débiles conocidos: impresión desvaída; palabras con niqqud junto a texto pequeño sin niqqud en la misma línea, donde se pierden los puntos; confusión entre ג y נ, y entre ה y ח en impresión desgastada.
- No hay resultado publicado en un conjunto reservado para este archivo por separado; las métricas de heocr corresponden al sistema completo.
- El modelo solo lee líneas: la segmentación de página y el orden de lectura dependen de heocr y Tesseract.
- La salida está en orden visual de izquierda a derecha; si se usa fuera de heocr, hay que reordenar al orden de lectura del hebreo.
- La cuantización int8 requiere ONNX Runtime 1.32.0 para reproducir el comportamiento esperado.
- Los datos de entrenamiento incluyen material CC BY-SA 4.0 (Rivok Labs, Wikisource hebreo, Sefaria), por lo que conviene revisar las obligaciones de atribución si se redistribuyen derivados del modelo o de los datos.
- El modelo se publica bajo Apache 2.0, sin restricciones conocidas para uso comercial, pero no se han publicado evaluaciones de sesgo ni de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-print
- Repositorio heocr: https://github.com/HeOCR/heocr
- Benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset Rivok: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Modelo HeOCR lines modern: https://huggingface.co/HeOCR/heocr-lines-modern
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
