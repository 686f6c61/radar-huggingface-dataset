# HeOCR/heocr-lines-n2

## Resumen

HeOCR lines n2 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto hebreo impreso antiguo. Lo desarrolla HeOCR, un proyecto centrado en la digitalización de documentos hebreos históricos, y se distribuye como un único archivo ONNX de unos 61 MB (15,3 millones de parámetros). El modelo resuelve un problema concreto: leer una línea de impresión hebrea de finales del siglo XIX y principios del XX, incluyendo texto con niqqud (puntuación vocálica), algo que los motores OCR genéricos suelen manejar mal.

La arquitectura combina capas convolucionales con un codificador transformer y una salida CTC, entrenada desde cero sobre unos 13 millones de muestras de líneas. Es el lector de líneas que el corrector (Proofreader) de HeOCR utiliza en ordenador, y está pensado para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU.

Es relevante para proyectos de preservación digital de patrimonio hebreo, ya que cubre un nicho (impresión antigua con y sin niqqud) que las soluciones comerciales generalistas no atienden bien, y lo hace con licencia Apache 2.0 sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + codificador transformer con salida CTC (CRNN) |
| Parametros totales | 15,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de una línea de altura fija de 48 px y anchura variable) |
| Tipos de cuantizacion | no disponible (se distribuye un único archivo ONNX) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento con licencias propias (CC BY-SA 4.0, CC0, dominio público) |
| Formato de pesos | ONNX (`heocr_lines_n2.onnx`, 61.181.345 bytes) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional recurrente (CRNN) con un codificador de tipo transformer y una cabeza de salida CTC. Procesa una línea de imagen en escala de grises de 48 píxeles de alto y anchura arbitraria, con valores de píxel normalizados como `1 - pixel/255`. La salida es una secuencia de caracteres en el orden en que aparecen en la página (de izquierda a derecha), incluyendo los signos de niqqud; la conversión al orden de lectura lógico corre a cargo del consumidor. El archivo ONNX incluye metadatos con el alfabeto (`heocr.crnn.alphabet`), la altura de línea y el umbral de confianza (`heocr.crnn.min_confidence`, 0,93).

Se entrenó desde cero (no continúa ningún modelo previo) en diciembre de 2026 sobre unos 13 millones de muestras de líneas. Las fuentes de datos incluyen el dataset de líneas de Rivok Labs (CC BY-SA 4.0, con imágenes de escaneos de dominio público de Wikimedia Commons y textos de Wikisource hebreo), el dataset propio de pares línea-texto de HeOCR (imágenes de impresiones de dominio público en Israel y textos de Project Ben-Yehuda y Wikisource), actas plenarias de la Knesset y boletines oficiales israelíes (excluidos de copyright por la ley israelí), hojas impresas propias de HeOCR y líneas generadas sintéticamente con fuentes abiertas. Las líneas se aumentaron (recorte, redimensionado, desgaste, desenfoque, inclinación) para el entrenamiento.

## Capacidades

- Reconocimiento de texto (OCR) de una línea de impresión hebrea, de izquierda a derecha.
- Manejo de niqqud (puntuación vocálica) en el texto reconocido.
- Soporte de impresión antigua en escritura cuadrada, con y sin niqqud.
- Procesamiento por lotes de líneas (una línea o un batch).
- Ejecución en CPU mediante ONNX Runtime.
- Salida con umbral de confianza configurable (0,93 por defecto) para filtrar lecturas dudosas.
- No soporta tool calling, agentes, visión general, audio ni razonamiento multi-paso; es exclusivamente un modelo image-to-text de líneas.

## Casos de uso

- Digitalización de libros y periódicos hebreos de finales del siglo XIX y principios del XX: el modelo está entrenado específicamente para este tipo de impresión y reconoce el niqqud, lo que lo hace adecuado para proyectos de preservación que necesitan texto fiel al original.
- Corrección y revisión de OCR en pipelines de patrimonio: con el umbral de confianza de 0,93, se puede integrar en el corrector de HeOCR para marcar líneas de baja confianza y enviarlas a revisión humana.
- Procesamiento de actas de la Knesset y boletines oficiales israelíes: al haber sido entrenado con este material, puede emplearse para hacer buscables documentos oficiales históricos.
- Extracción de texto de reimpresiones y ediciones antiguas de dominio público: útil para bibliotecas digitales que quieren indexar textos de Project Ben-Yehuda o Wikisource a partir de escaneos.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar unos 61 MB, encaja en servidores modestos o incluso en estaciones de trabajo de digitalización.
- Segmentación y lectura por líneas en flujos de OCR completo: combinado con un detector de líneas, sirve como etapa de reconocimiento para reconstruir páginas completas de publicaciones periódicas antiguas.
- Investigación en OCR histórico: su licencia Apache 2.0 sobre los pesos permite usarlo como base o componente en estudios académicos sobre reconocimiento de escrituras semíticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay un resultado publicado sobre un conjunto de evaluación reservado (held-out); HeOCR solo publica cifras de páginas que no participaron ni en el entrenamiento ni en la selección del modelo, y esas cifras no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; el modelo está pensado para CPU con ONNX Runtime. El archivo ONNX ocupa unos 61 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Cabe en cualquier equipo de consumo: es un modelo de 15,3 millones de parámetros que se ejecuta en un procesador ordinario.
- Opciones de despliegue: ONNX Runtime (principal), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR lines n2 | 15,3 M | línea de altura 48 px, anchura variable | OCR de línea hebrea antigua con niqqud | Apache 2.0 (pesos) | Hugging Face (ONNX) |
| HeOCR lines modern | no disponible | no disponible | OCR de línea hebrea moderna | no disponible | Hugging Face |
| HeOCR lines print | no disponible | no disponible | OCR de línea en escritura Rashi | no disponible | Hugging Face |

Los dos modelos de la misma familia (modern y print) se citan en la model card como alternativas para dominios distintos: documentos de oficina modernos y escritura Rashi, respectivamente. No se dispone de datos de benchmarks ni de parámetros de esos modelos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No está hecho para documentos de oficina modernos; para eso existe HeOCR lines modern.
- No reconoce escritura manuscrita.
- Vio muy poco de escritura Rashi; para ese caso debe usarse HeOCR lines print.
- Puntos débiles conocidos: impresión desvaída; una palabra con niqqud junto a texto pequeño sin niqqud en la misma línea, donde los puntos pueden perderse; confusión entre ג y נ, y entre ה y ח en impresión desgastada.
- La salida está en orden de página (izquierda a derecha), no en orden lógico de lectura; la conversión es responsabilidad del consumidor.
- No hay resultado publicado sobre conjunto reservado, por lo que el rendimiento real en dominios no vistos no está cuantificado.
- Algunas líneas de entrenamiento provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no está verificado, lo que puede afectar a la redistribución de los datos (no de los pesos).
- Riesgo de alucinación: como todo modelo generativo de secuencias, puede producir caracteres incorrectos en líneas de baja calidad; el umbral de confianza de 0,93 ayuda a filtrarlos, pero no los elimina.
- Los pesos son Apache 2.0, pero los datos de entrenamiento conservan sus licencias (CC BY-SA 4.0, CC0, dominio público), lo que conviene revisar si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-lines-n2
- HeOCR lines modern: https://huggingface.co/HeOCR/heocr-lines-modern
- HeOCR lines print: https://huggingface.co/HeOCR/heocr-lines-print
- Dataset Rivok/tesseract-heb-rivok-v2-lines: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR/hebrew-print-line-pairs: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
