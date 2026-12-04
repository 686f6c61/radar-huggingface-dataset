# HeOCR/heocr-lines-print

## Resumen

HeOCR lines print es un modelo OCR especializado en el reconocimiento de líneas de texto hebreo impreso antiguo. Lo desarrolla HeOCR, un proyecto centrado en la digitalización de documentos hebreos históricos, y se distribuye como un único archivo ONNX de unos 30,6 MB. El modelo resuelve el problema de transcribir líneas de imprenta hebrea de finales del siglo XIX y principios del XX, incluyendo texto con niqqud (puntuación vocálica) y escritura Rashi, casos que los motores OCR genéricos como Tesseract abordan con dificultad.

La arquitectura combina capas convolucionales con un codificador transformer y una salida CTC, con 15,3 millones de parámetros almacenados en 16 bits. Se entrenó desde cero, sin partir de ningún otro modelo, sobre 16 millones de muestras de líneas en diciembre de 2026. Está pensado para integrarse en el pipeline de la herramienta `heocr`, donde Tesseract localiza las líneas en la página y este modelo las transcribe, conservando el texto de Tesseract cuando la confianza del modelo cae por debajo de un umbral configurable.

Su relevancia actual radica en la escasez de modelos OCR abiertos específicos para hebreo histórico con niqqud y para el Talmud de Vilna con sus comentarios. La licencia Apache 2.0 de los pesos facilita su uso comercial, aunque los datos de entrenamiento conservan licencias propias que conviene revisar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Convoluciones + codificador transformer con salida CTC (CRNN híbrido) |
| Parámetros totales | 15,3 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de una línea de altura fija, anchura variable) |
| Tipos de cuantización | Pesos almacenados en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 (pesos) |
| Formato de pesos | ONNX (`heocr_lines_print.onnx`, 30.638.224 bytes) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente convolucional (CRNN) con un codificador transformer y decodificación CTC. Recibe una línea de texto en escala de grises de 48 píxeles de alto y anchura arbitraria, con los valores de píxel normalizados como `1 - pixel/255`, y emite la secuencia de caracteres de izquierda a derecha, incluyendo los signos de niqqud. El archivo ONNX incluye en sus metadatos el alfabeto (`heocr.crnn.alphabet`) y el umbral de confianza (`heocr.crnn.min_confidence`, 0,927; para texto con niqqud se emplea 0,80).

El entrenamiento se realizó desde cero sobre 16 millones de muestras en diciembre de 2026. Los datos provienen de varias fuentes: el dataset de líneas de Rivok Labs (CC BY-SA 4.0, imágenes de escaneos de dominio público de Wikimedia Commons y textos de Wikisource hebreo), el dataset propio de pares línea-texto de HeOCR (CC BY-SA 4.0, con textos de Project Ben-Yehuda y Wikisource), actas de la Knesset y gacetas oficiales israelíes (exentas de copyright por la ley israelí), hojas impresas propias fotografiadas y escaneadas (imágenes CC0), y líneas generadas sintéticamente con fuentes abiertas. Destacan 123.032 líneas del Talmud de Vilna (Romm): 21.007 líneas de Guemará y 102.025 líneas de Rashi, Rashbam y Tosafot con textos de dominio público de Sefaria. Las líneas se aumentaron mediante recorte, redimensionado, desgaste, desenfoque e inclinación.

## Capacidades

- Reconocimiento de texto (OCR) de una línea de imprenta hebrea, con salida de caracteres en orden de lectura.
- Transcripción con niqqud (puntuación vocálica) para impresión antigua y textos litúrgicos.
- Soporte de escritura cuadrada y escritura Rashi.
- Procesamiento por lotes de líneas y anchura de entrada variable.
- Ejecución en CPU convencional mediante ONNX Runtime, sin necesidad de GPU.
- Integración con Tesseract dentro del pipeline `heocr`: Tesseract detecta líneas y este modelo las transcribe, con retroceso al texto de Tesseract cuando la confianza es baja.
- Gestión de umbrales de confianza diferenciados para texto con y sin niqqud.
- No soporta tool calling, agentes, visión general ni audio; es exclusivamente image-to-text de líneas.

## Casos de uso

- Digitalización de libros y publicaciones periódicas hebreas de finales del siglo XIX y principios del XX: el modelo está entrenado específicamente con escaneos de esa época, incluyendo desgaste y desenfoque, lo que reduce los errores frente a OCR genéricos.
- Transcripción del Talmud de Vilna con comentarios: las 123.032 líneas de entrenamiento de Guemará, Rashi, Rashbam y Tosafot lo hacen adecuado para proyectos de digitalización de ediciones talmúdicas.
- Procesamiento de textos con niqqud: biblias, sidurim y literatura litúrgica donde la puntuación vocálica es esencial y los motores OCR estándar la pierden.
- Digitalización de actas parlamentarias y gacetas oficiales israelíes: el modelo se entrenó con líneas de la Knesset y de Reshumot, por lo que puede integrarse en pipelines de archivo institucional.
- Construcción de corpus para investigación lingüística: la salida con niqqud y el umbral de confianza permiten filtrar transcripciones fiables para estudios de hebreo histórico.
- Integración en flujos de archivo con `heocr`: ejecución en CPU con ONNX Runtime, sin GPU, permite desplegar el modelo en servidores modestos o en procesos por lotes sobre grandes colecciones de PDF.
- Revisión asistida de OCR existente: el mecanismo de confianza (0,927 general, 0,80 con niqqud) permite usar el modelo solo en líneas dudosas y conservar el texto de Tesseract en el resto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que aún no existe un resultado publicado sobre un conjunto de evaluación reservado y que las cifras se añadirán cuando estén disponibles, procedentes únicamente de páginas que no participaron en el entrenamiento ni en la selección del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se documentan; al tratarse de un modelo de 15,3 millones de parámetros y 30,6 MB, no requiere GPU.
- Cabe en cualquier equipo de consumo: el archivo ocupa unos 30,6 MB y la inferencia se realiza en procesador convencional.
- Opciones de despliegue: ONNX Runtime, integrado en la herramienta `heocr` (versión posterior a 0.4.1 o instalación desde GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR lines print | 15,3 M | Línea de altura 48 px, anchura variable | OCR de línea hebrea impresa antigua | Apache 2.0 | ONNX en Hugging Face |
| HeOCR lines modern | No disponible | No disponible | OCR de línea hebrea moderna | No disponible | Referenciado en la model card |
| Tesseract (modelos hebreos) | No disponible | No aplica | OCR de página completa | Apache 2.0 | Motor OCR genérico |

La model card menciona HeOCR lines modern como alternativa para documentos de oficina modernos y sitúa a Tesseract como motor de detección de líneas y de retroceso. No se dispone de datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- No está diseñado para documentos de oficina modernos; para ese caso el autor remite a HeOCR lines modern.
- No reconoce escritura manuscrita.
- Puntos débiles conocidos: impresión desvaída; pérdida de niqqud cuando una palabra con puntos aparece junto a texto pequeño sin puntos en la misma línea; confusión entre ג y נ, y entre ה y ח en impresión desgastada.
- No hay resultados publicados sobre un conjunto de evaluación reservado, por lo que el rendimiento real en producción no está cuantificado.
- Riesgo de alucinación inherente a los modelos CTC: puede producir caracteres plausibles en zonas ilegibles; el umbral de confianza mitiga este riesgo solo si el pipeline lo respeta.
- Idiomas: únicamente hebreo.
- Licencia de los pesos Apache 2.0, pero los datos de entrenamiento conservan licencias propias (CC BY-SA 4.0 de Rivok Labs, Wikisource y Sefaria; CC0 en imágenes propias; exención de copyright en documentos oficiales israelíes), lo que puede condicionar la redistribución de datos derivados.
- Algunas líneas provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no está verificado.
- El modelo no distribuye las fuentes tipográficas usadas en la generación sintética.
- Uso comercial permitido por la licencia de los pesos, con la advertencia de revisar las licencias de los datos de entrenamiento si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-lines-print
- Repositorio de la herramienta heocr: https://github.com/HeOCR/heocr
- Modelo HeOCR lines modern: https://huggingface.co/HeOCR/heocr-lines-modern
- Dataset Rivok Labs de líneas: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR de pares línea-texto: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
- Talmud Bavli en Wikisource hebreo: https://he.wikisource.org/wiki/תלמוד_בבלי
