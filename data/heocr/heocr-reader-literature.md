# HeOCR/heocr-reader-literature

## Resumen

heocr-reader-literature v1.0 (antes `heocr-lines-n2`) es un modelo OCR especializado en el reconocimiento de una línea de texto hebreo impreso antiguo, incluyendo material con niqqud (puntuación vocálica). Lo desarrolla HeOCR y constituye el lector de líneas que su herramienta HeOCR Proofreader emplea en escritorio. Resuelve el problema del reconocimiento de impresos hebreos de finales del siglo XIX y principios del XX en escritura cuadrada, un dominio escasamente cubierto por los OCR genéricos.

Técnicamente es una red convolucional seguida de un codificador transformer con salida CTC, de 15,3 millones de parámetros, entrenada desde cero (no deriva de ningún otro modelo). La entrada es una imagen de una sola línea de 48 píxeles de alto, con valores de píxel invertidos (`1 - pixel/255`), ancho arbitrario y soporte de lotes. Se distribuye como un único archivo ONNX de 61.181.345 bytes y se ejecuta en CPU convencional mediante ONNX Runtime, lo que lo hace muy ligero para integrarse en pipelines de digitalización.

Su relevancia actual radica en la combinación de tamaño reducido, dependencia mínima (solo ONNX Runtime) y especialización en un nicho difícil: impresos hebreos históricos con vocales. La model card advierte explícitamente de que no está diseñado para documentos de oficina modernos ni para escritura manuscrita, y que el script Rashi apenas está representado en sus datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Convoluciones + codificador transformer con salida CTC (CRNN híbrido) |
| Parámetros totales | 15,3 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de una línea de imagen, ancho arbitrario) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento con licencias propias |
| Formato de pesos | ONNX (`heocr_lines_n2.onnx`, 61.181.345 bytes) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente convolucional (CRNN) en la que la parte recurrente se sustituye por un codificador transformer, con una cabeza de salida CTC. Recibe una imagen de línea en escala de grises de 48 píxeles de alto y produce la secuencia de caracteres en el orden en que aparecen en la página, de izquierda a derecha, incluyendo los signos de niqqud. El propio modelo no reordena la salida a orden de lectura: esa tarea corresponde al llamador. En los metadatos del archivo ONNX se incluyen el alfabeto (`heocr.crnn.alphabet`), la altura de línea y el umbral de confianza (`heocr.crnn.min_confidence`, 0,93).

El entrenamiento se realizó desde cero con 13 millones de muestras de líneas en diciembre de 2026, procedentes de cuatro fuentes principales: el dataset de líneas de Rivok Labs (CC BY-SA 4.0, imágenes de escaneos de dominio público de Wikimedia Commons y textos de Wikisource hebreo), el dataset de pares línea-texto de HeOCR (CC BY-SA 4.0, escaneos de dominio público en Israel del Internet Archive y Wikimedia Commons, con textos de Project Ben-Yehuda y Wikisource), actas del pleno de la Knesset y boletines oficiales del Estado de Israel (excluidos de copyright por la ley israelí) y hojas impresas propias de HeOCR fotografiadas y escaneadas (imágenes CC0 1.0). Las líneas se aumentaron mediante recorte, redimensionado, desgaste, desenfoque e inclinación. Cada línea se verificó contra las páginas de test de HeOCR antes del entrenamiento y ninguna se descartó por pertenecer a ellas.

## Capacidades

- Reconocimiento de texto impreso hebreo en escritura cuadrada, con y sin niqqud, en una sola línea de imagen.
- Procesamiento de imágenes de altura fija (48 píxeles) y ancho arbitrario, en modo línea única o por lotes.
- Salida de caracteres en orden de página (izquierda a derecha), con los signos vocálicos incluidos.
- Ejecución en CPU convencional mediante ONNX Runtime, sin necesidad de GPU.
- Umbral de confianza configurable a través de los metadatos del modelo (0,93 por defecto).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de imagen a texto.
- Capacidad multilingüe limitada al hebreo; no se documentan otros idiomas.

## Casos de uso

- Digitalización de libros y periódicos hebreos de finales del siglo XIX y principios del XX: el modelo está entrenado específicamente con impresos de ese periodo en escritura cuadrada, con y sin niqqud, por lo que es adecuado para proyectos de preservación de colecciones históricas digitalizadas.
- Reconocimiento de textos litúrgicos y bíblicos con puntuación vocálica: al conservar el niqqud en la salida, permite generar transcripciones que mantienen la información fonética necesaria en ediciones vocalizadas.
- Integración en pipelines de OCR por líneas: dado que procesa una línea por inferencia y admite lotes, encaja en flujos que segmentan la página en líneas y pasan cada una al modelo, con el reordenado a cargo del sistema llamador.
- Extracción de texto de actas y boletines oficiales israelíes: parte de los datos de entrenamiento provienen de la Knesset y de Reshumot, lo que lo hace apto para digitalizar documentación administrativa histórica.
- Herramienta de corrección o proofreading en escritorio: es el lector de líneas que emplea HeOCR Proofreader en ordenador, por lo que puede usarse como componente de verificación o asistencia a la transcripción manual.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar solo 61 MB, permite desplegar el reconocimiento en infraestructura modesta o en entornos de borde.
- Enriquecimiento de corpus de investigación lingüística: la salida con niqqud y el umbral de confianza permiten filtrar transcripciones dudosas y construir corpus anotados de hebreo histórico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un resultado publicado sobre un conjunto de evaluación reservado (held-out) y que HeOCR solo publica cifras de páginas que no participaron en el entrenamiento ni en la selección del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se documentan; al tratarse de un modelo de 15,3 millones de parámetros y 61 MB, cualquier GPU moderna podría ejecutarlo, pero no es un requisito.
- ¿Cabe en GPU de consumo? Sí, con holgura; el archivo ONNX ocupa aproximadamente 0,1 GB y el modelo es de tamaño muy reducido.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de imagen a texto de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-literature v1.0 | OCR hebreo histórico por líneas (CNN + transformer + CTC) | 15,3 M | Línea de 48 px de alto, ancho arbitrario | Apache 2.0 | ONNX en Hugging Face |
| HeOCR lines modern | OCR hebreo de documentos modernos | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| HeOCR lines print | OCR hebreo de impresos, incluido script Rashi | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

La model card remite a los modelos hermanos de HeOCR para documentos modernos y para script Rashi, pero no proporciona sus especificaciones ni resultados comparativos. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No está diseñado para documentos de oficina modernos; para ese caso el autor remite a HeOCR lines modern.
- No reconoce escritura manuscrita.
- El script Rashi está muy poco representado en los datos de entrenamiento; el autor recomienda usar HeOCR lines print para ese tipo de letra.
- Puntos débiles conocidos: impresión desvaída o desgastada; pérdida de niqqud cuando una palabra vocalizada aparece junto a texto pequeño sin vocalizar en la misma línea; confusión entre ג y נ, y entre ה y ח en impresos deteriorados.
- El modelo devuelve los caracteres en orden de página, no en orden de lectura; el reordenado es responsabilidad del sistema que lo integra.
- No hay resultados publicados sobre un conjunto de evaluación reservado, por lo que el rendimiento real en colecciones nuevas no está cuantificado.
- Algunas líneas de entrenamiento provienen de reimpresiones de 1932 a 1936 cuyo estatus de copyright en Estados Unidos no está verificado, según la propia model card.
- Los pesos son Apache 2.0, pero las líneas de entrenamiento conservan sus licencias originales (CC BY-SA 4.0, CC0, CC BY 4.0, entre otras); conviene revisar LICENSE, NOTICE y CREDITS.heocr_lines_n2.txt antes de un uso comercial.
- El umbral de confianza por defecto (0,93) puede requerir ajuste según el dominio de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-literature
- HeOCR lines modern: https://huggingface.co/HeOCR/heocr-lines-modern
- HeOCR lines print: https://huggingface.co/HeOCR/heocr-lines-print
- Dataset Rivok Labs (líneas hebreas): https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR de pares línea-texto: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
