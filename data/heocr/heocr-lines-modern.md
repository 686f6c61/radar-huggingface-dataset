# HeOCR/heocr-lines-modern

## Resumen

HeOCR lines modern es un modelo OCR especializado en el reconocimiento de líneas de texto impreso en hebreo moderno. Lo desarrolla HeOCR, un proyecto centrado en la digitalización de documentos hebreos, y está pensado para integrarse como componente de su propio paquete de software `heocr`, donde Tesseract se encarga de la detección de líneas y este modelo de su lectura. El modelo no busca sustituir a Tesseract, sino complementarlo: cuando la confianza de la predicción supera un umbral, se usa el texto del modelo; en caso contrario, se conserva el de Tesseract.

Técnicamente es una red neuronal convolucional seguida de un codificador transformer de 6 capas con salida CTC, con 8,4 millones de parámetros almacenados en 16 bits. Se distribuye como un único fichero ONNX de 16,9 MB y se ejecuta en CPU convencional mediante ONNX Runtime, sin necesidad de GPU. Acepta una línea de imagen en escala de grises de 48 píxeles de alto y anchura variable, y devuelve la secuencia de caracteres en orden de aparición en la página, de izquierda a derecha.

Su relevancia radica en su tamaño reducido y su enfoque práctico: está entrenado desde cero sobre datos de dominio público y corpus hebreos con licencias abiertas, y se publica bajo Apache 2.0. Está pensado para escaneos y copias limpias de documentos modernos (cartas, formularios, informes, boletines oficiales), no para fotografías, impresión antigua ni escritura manuscrita. La model card advierte de que aún no hay resultados sobre un conjunto de evaluación reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + transformer encoder de 6 capas con salida CTC |
| Parametros totales | 8,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de altura fija 48 px y anchura variable) |
| Tipos de cuantizacion | pesos almacenados en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento con licencias propias (CC BY-SA 4.0, CC0, dominio público) |
| Formato de pesos | ONNX (`heocr_lines_modern.onnx`, 16.933.302 bytes) |

## Arquitectura y entrenamiento

La red combina capas convolucionales con un codificador transformer de 6 capas y una cabeza de salida CTC (Connectionist Temporal Classification), lo que permite alinear secuencias de caracteres con imágenes de anchura variable sin segmentación explícita. El modelo tiene 8,4 millones de parámetros almacenados en 16 bits y se entrenó desde cero, sin partir de ningún otro modelo. La entrada es una imagen de una línea de texto impreso en escala de grises de 48 píxeles de alto, con valores de píxel normalizados como `1 - pixel/255`, y admite una línea o un lote. La salida son caracteres en el orden en que aparecen en la página, de izquierda a derecha; es el paquete `heocr` el que los reordena al orden de lectura hebreo.

El entrenamiento se realizó en diciembre de 2026 sobre 14 millones de muestras de líneas procedentes de varias fuentes: el dataset de líneas de Rivok Labs (CC BY-SA 4.0, imágenes de escaneos de dominio público de Wikimedia Commons y textos de Wikisource hebreo), los pares línea-texto de HeOCR (CC BY-SA 4.0, con textos de Project Ben-Yehuda y Wikisource), actas plenarias de la Knesset y boletines oficiales del Estado de Israel (excluidos de copyright por la ley israelí), hojas impresas propias de HeOCR (imágenes CC0) y líneas generadas sintéticamente con fuentes abiertas. Las líneas se modificaron para el entrenamiento (recorte, redimensionado, desgaste, desenfoque e inclinación). Cada línea se comprobó contra las páginas de test de HeOCR antes del entrenamiento. El fichero ONNX incluye en sus metadatos el alfabeto (`heocr.crnn.alphabet`) y el umbral de confianza (`heocr.crnn.min_confidence`, 0,929), por debajo del cual `heocr` conserva el texto de Tesseract.

## Capacidades

- Reconocimiento de texto impreso en hebreo moderno a nivel de línea, incluyendo números, puntuación y texto en inglés incrustado.
- Entrada de imagen en escala de grises de 48 píxeles de alto y anchura arbitraria, con soporte de una línea o un lote.
- Salida de caracteres en orden de aparición en la página (izquierda a derecha), delegando el reordenamiento al orden de lectura hebreo al paquete `heocr`.
- Integración con un flujo híbrido OCR: Tesseract detecta las líneas y este modelo las lee; si la confianza cae por debajo de 0,929, se mantiene el texto de Tesseract.
- Ejecución en CPU convencional mediante ONNX Runtime, sin requisitos de GPU.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente image-to-text.
- No está diseñado para escritura manuscrita, impresión antigua ni tipografía puntiaguda como uso principal.

## Casos de uso

- Digitalización de boletines oficiales y publicaciones del Estado de Israel: el modelo lee líneas de texto impreso moderno en escaneos limpios, y el flujo híbrido con Tesseract permite conservar el texto de respaldo cuando la confianza es baja, algo útil en documentos legales donde la fidelidad es crítica.
- Procesamiento de formularios y cartas administrativas: al aceptar líneas de anchura variable y reconocer números y puntuación, puede extraer campos de formularios escaneados y correspondencia oficial en hebreo moderno.
- Archivística y bibliotecas digitales: para corpus de textos hebreos de dominio público (Project Ben-Yehuda, Wikisource), el modelo permite generar capas de texto buscables sobre escaneos ya digitalizados, con la ventaja de que sus datos de entrenamiento proceden en gran parte de esas mismas fuentes.
- Extracción de texto en pipelines de digitalización masiva: su tamaño de 16,9 MB y su ejecución en CPU permiten desplegarlo en servidores sin GPU o incluso en entornos locales, procesando lotes de líneas de forma económica.
- Verificación cruzada de cifras: el flujo `heocr` marca los números que el modelo y Tesseract leen de forma distinta, lo que resulta útil en contextos donde los importes o referencias numéricas deben revisarse contra la página original.
- Integración en herramientas de escritorio o CLI: al distribuirse como fichero ONNX único con ONNX Runtime, puede incorporarse en aplicaciones de línea de comandos o de escritorio para OCR de hebreo sin dependencias pesadas.
- Preprocesamiento para búsqueda y análisis de texto: convertir escaneos de prensa o informes modernos en texto plano para indexación, análisis lingüístico o minería de datos sobre corpus hebreos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no hay un resultado sobre un conjunto de evaluación reservado y que las cifras se añadirán cuando se midan sobre páginas que no participaron en el entrenamiento ni en la selección del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta soporte ni necesidad de GPU.
- Cabe en GPU de consumo: sí, en principio, por su tamaño (16,9 MB y 8,4 millones de parámetros), aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (vía el paquete `heocr`, a partir de la versión posterior a 0.4.1, con `heocr --download-model heocr_lines_modern`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR lines modern | 8,4 M | no disponible (línea de imagen) | sin resultados publicados | Apache 2.0 | Hugging Face, integrado en `heocr` |
| Tesseract (heb) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | ampliamente disponible |
| Otros modelos OCR de línea hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación más directa es con Tesseract, con el que el modelo coopera en el flujo de `heocr` en lugar de competir: Tesseract detecta líneas y aporta texto de respaldo, mientras que este modelo lee las líneas y su confianza decide qué texto se conserva.

## Limitaciones y advertencias

- No hay resultados sobre un conjunto de evaluación reservado; el rendimiento real en producción aún no está cuantificado públicamente.
- Puntos débiles conocidos: en escaneos tenues y copias de mala calidad confunde letras de forma similar (ח, ה y ת; ו y י; ב y כ).
- Puede leer mal un número y mostrarse seguro; el flujo `heocr` marca los números discrepantes con Tesseract, pero conviene verificar contra la página cuando importan.
- No está diseñado para fotografías, impresión antigua, tipografía puntiaguda como uso principal ni escritura manuscrita.
- Algunas líneas de entrenamiento proceden de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no está verificado.
- Los pesos son Apache 2.0, pero las líneas de entrenamiento conservan sus propias licencias (CC BY-SA 4.0, CC0, dominio público); deben respetarse las atribuciones indicadas en `CREDITS.heocr_lines_modern.txt`.
- El modelo está pensado para integrarse en el paquete `heocr`; su uso aislado requiere gestionar manualmente la entrada, el alfabeto y el umbral de confianza almacenados en los metadatos del ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-lines-modern
- Repositorio del proyecto heocr: https://github.com/HeOCR/heocr
- Dataset Rivok Labs de líneas hebreas: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset de pares línea-texto de HeOCR: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
