# HeOCR/heocr-reader-modern

## Resumen

heocr-reader-modern (anteriormente `heocr-lines-modern`) es un modelo OCR especializado en el reconocimiento de lineas de texto impreso en hebreo moderno. Lo desarrolla HeOCR, un proyecto centrado en la digitalizacion de documentos hebreos, y resuelve un problema muy concreto: leer lineas sueltas de escaneos que contienen caracteres hebreos, numeros, signos de puntuacion y texto en ingles. No es un OCR de pagina completa, sino un componente que trabaja en conjuncion con Tesseract, que se encarga de localizar las lineas en la pagina.

El modelo tiene 8,4 millones de parametros y se distribuye como un unico fichero ONNX de 16,9 MB almacenado en 16 bits. La arquitectura combina capas convolucionales con un encoder transformer de 6 capas y una salida CTC. Se entreno desde cero en diciembre de 2026 sobre 14 millones de muestras de lineas y esta pensado para ejecutarse en CPU convencional mediante ONNX Runtime, sin necesidad de GPU.

Su relevancia practica radica en que ya viene integrado en el paquete `heocr` a partir de la version 0.4.2 (y en la rueda 0.4.4), activado por defecto para escaneos ordinarios. El modelo relee las lineas detectadas por Tesseract y conserva el texto de Tesseract cuando su propia confianza cae por debajo de un umbral (0,929). La licencia es Apache 2.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + encoder transformer de 6 capas con salida CTC |
| Parametros totales | 8,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de una linea de ancho variable, 48 px de alto) |
| Tipos de cuantizacion | pesos almacenados en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | hebreo (he), con numeros, puntuacion y texto en ingles incrustado |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr_lines_modern.onnx`, 16.933.302 bytes) |

## Arquitectura y entrenamiento

El modelo es una red CRNN: capas convolucionales que procesan la imagen de la linea seguida de un encoder transformer de 6 capas, con una cabeza de salida CTC. La entrada es una linea de texto en escala de grises de 48 pixeles de alto, con valores de pixel normalizados como `1 - pixel/255`, de ancho arbitrario y admite una linea o un lote. La salida son caracteres en el orden fisico de la pagina (izquierda a derecha); es `heocr` quien los reordena segun la direccion de lectura hebrea. El fichero incluye en sus metadatos el alfabeto (`heocr.crnn.alphabet`) y el limite de confianza (`heocr.crnn.min_confidence`, 0,929).

Se entreno desde cero (no continua ningun modelo previo) con 14 millones de muestras en diciembre de 2026. Los datos proceden de: el dataset de lineas de Rivok Labs (CC BY-SA 4.0, imagenes de escaneos de dominio publico de Wikimedia Commons y textos de Wikisource hebreo); los pares de lineas impresas de HeOCR (CC BY-SA 4.0, escaneos de dominio publico en Israel del Internet Archive y Wikimedia, textos de Project Ben-Yehuda y Wikisource); actas plenarias de la Knesset y boletines oficiales israelies (Reshumot, excluidos de copyright por la ley israeli); hojas impresas propias fotografiadas y escaneadas (imagenes CC0, textos mayoritariamente CC BY 4.0); y lineas generadas sinteticamente con fuentes abiertas. Las lineas se aumentaron para el entrenamiento (recorte, redimensionado, desgaste, desenfoque e inclinacion). Cada linea se verifico contra las paginas de test de HeOCR antes del entrenamiento.

## Capacidades

- Reconocimiento de texto impreso en hebreo moderno a nivel de linea, incluyendo numeros, signos de puntuacion y palabras en ingles.
- Entrada de imagen en escala de grises de 48 px de alto, con ancho variable y soporte de lotes.
- Salida de caracteres en orden fisico de izquierda a derecha, delegando la reordenacion de lectura a `heocr`.
- Integracion con Tesseract: este localiza las lineas y el modelo las relee, conservando el texto de Tesseract cuando la confianza del modelo es inferior a 0,929.
- Senalizacion de numeros leidos de forma discrepante entre el modelo y Tesseract, para revision manual.
- Ejecucion en CPU convencional mediante ONNX Runtime, sin GPU.
- No soporta tool calling, agentes, vision general ni audio; su alcance es exclusivamente OCR de lineas impresas.

## Casos de uso

- Digitalizacion de boletines oficiales y gazetas: el modelo lee lineas de Reshumot y publicaciones oficiales israelies, un dominio presente en sus datos de entrenamiento, integrado en el pipeline de `heocr` sobre escaneos limpios.
- Procesamiento de formularios y cartas administrativas: relee las lineas detectadas por Tesseract en documentos modernos impresos, manteniendo el texto original cuando la confianza es baja, lo que reduce errores en campos con numeros.
- Archivo y preservacion de prensa historica moderna: para escaneos de dominio publico de Wikimedia Commons y el Internet Archive, el modelo aporta una segunda lectura sobre la de Tesseract.
- Extraccion de texto de actas y registros parlamentarios: las actas de la Knesset forman parte del entrenamiento, por lo que el modelo esta ajustado al estilo tipografico de esos documentos.
- Verificacion cruzada en pipelines de control de calidad: la funcionalidad de senalar numeros discrepantes entre el modelo y Tesseract permite construir flujos de revision donde solo se revisan manualmente las lineas conflictivas.
- Despliegue ligero en servidores sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar 16,9 MB, encaja en entornos de digitalizacion masiva con recursos limitados o en procesos por lotes.
- Integracion como componente en herramientas propias: al distribuirse como fichero ONNX con metadatos de alfabeto y umbral, puede incorporarse en aplicaciones que ya dispongan de un detector de lineas distinto de Tesseract.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este fichero de forma aislada. La model card indica explicitamente que no existe un resultado held-out para este archivo por si solo: HeOCR solo publica cifras de paginas que no participaron en el entrenamiento ni en la seleccion del modelo, y para sistemas completos. Las cifras de `heocr` 0.4.4 (que usa este modelo por defecto en escaneos ordinarios) estan en la pagina de benchmarks de HeOCR, pero corresponden al sistema en su conjunto, no a este fichero.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles ni necesarias; el modelo no requiere aceleracion por GPU.
- GPU de consumo: irrelevante para su uso previsto; puede ejecutarse en cualquier procesador convencional.
- Opciones de despliegue: ONNX Runtime (via directa) o el paquete `heocr` (integrado desde la version 0.4.2, incluido en la rueda 0.4.4; descarga manual con `heocr --download-model heocr_lines_modern`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Huella en disco: 16.933.302 bytes (aproximadamente 16,9 MB) para el fichero ONNX.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de este modelo ni de alternativas comparables (por ejemplo, otros OCR especializados en hebreo o modelos OCR multilingues) que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No esta disenado para fotografias, impresion antigua, impresion con puntos (puntuado) como uso principal ni escritura manuscrita.
- En escaneos tenues y copias de mala calidad confunde letras de forma similar: ח, ה y ת; ו y י; ב y כ.
- Puede leer un numero de forma incorrecta y mostrarse seguro; `heocr` senala los numeros leidos de forma distinta por el modelo y Tesseract, pero el resto de numeros tambien conviene contrastarlos con la pagina cuando sean criticos.
- El umbral de confianza es 0,929; por debajo de el, el sistema conserva el texto de Tesseract, lo que implica que la calidad final depende parcialmente de ese OCR de respaldo.
- Alcance limitado al hebreo moderno impreso; no cubre otros idiomas ni generacion de texto general.
- Parte de las lineas de entrenamiento provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no esta verificado, lo que puede ser relevante para usos con requisitos estrictos de procedencia.
- Los pesos son Apache 2.0, pero las lineas de entrenamiento conservan sus propias licencias (CC BY-SA 4.0, CC0, CC BY 4.0, dominio publico), lo que conviene revisar si se redistribuyen datos derivados.
- No hay resultados held-out publicados para este fichero de forma aislada, por lo que su rendimiento debe evaluarse a traves del sistema `heocr` completo o con una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-modern
- Repositorio del proyecto heocr: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset Rivok Labs: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR de pares de lineas impresas: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
