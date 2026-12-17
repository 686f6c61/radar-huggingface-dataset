# HeOCR/heocr-lines-n2

## Resumen

heocr-lines-n2 (denominado ahora `heocr-reader-literature v1.0`) es un modelo OCR especializado en el reconocimiento de líneas de texto hebreo impreso antiguo, incluyendo impresión literaria de finales del siglo XIX y principios del XX, con y sin niqqud (puntuación vocálica hebrea). Lo desarrolla HeOCR y se distribuye como un único archivo ONNX de 61,2 MB con 15,3 millones de parámetros, entrenado desde cero.

El modelo resuelve un problema concreto: la lectura automática de líneas de libros y publicaciones periódicas históricas en escritura hebrea cuadrada, un nicho mal cubierto por los OCR genéricos. Su relevancia radica en que está diseñado para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU, lo que facilita su integración en herramientas de corrección y digitalización de archivos históricos.

La arquitectura combina capas convolucionales con un encoder transformer y salida CTC, con una entrada de imagen en escala de grises de 48 píxeles de alto y ancho variable. El modelo no está pensado para documentos modernos de oficina ni para escritura manuscrita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Convoluciones + encoder transformer con salida CTC |
| Parámetros totales | 15,3 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de ancho variable, una línea) |
| Tipos de cuantización | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr_lines_n2.onnx`, 61.181.345 bytes) |

## Arquitectura y entrenamiento

El modelo es una red CRNN (convoluciones seguidas de un encoder transformer) con decodificación CTC. La entrada es una imagen en escala de grises de una sola línea de texto, de 48 píxeles de alto y ancho arbitrario, con los valores de píxel transformados como `1 - pixel/255`. La salida son los caracteres en el orden en que aparecen en la página, de izquierda a derecha, incluyendo el niqqud; convertir esa secuencia al orden de lectura es responsabilidad del usuario. El archivo ONNX incluye en sus metadatos el alfabeto (`heocr.crnn.alphabet`), la altura de línea y el umbral de confianza (`heocr.crnn.min_confidence`, 0,93).

Se entrenó desde cero (no continúa ningún otro modelo) con 13 millones de muestras de líneas en diciembre de 2026. Las fuentes de datos incluyen el dataset de líneas de Rivok Labs (CC BY-SA 4.0), el dataset `HeOCR/hebrew-print-line-pairs` (CC BY-SA 4.0), actas plenarias de la Knesset y gacetas oficiales del Estado de Israel (excluidas de copyright por la ley israelí), hojas impresas propias de HeOCR (imágenes CC0, textos CC BY 4.0 o CC0) y líneas generadas sintéticamente con fuentes abiertas. Las líneas se modificaron para el entrenamiento (recorte, redimensionado, desgaste, desenfoque e inclinación). No se publica ningún resultado en un conjunto de validación retenido.

## Capacidades

- Reconocimiento de texto (OCR) sobre una línea de impresión hebrea antigua en escritura cuadrada.
- Manejo de niqqud (puntuación vocálica hebrea) en la salida.
- Procesamiento de imágenes de ancho variable, tanto de una línea como de un lote.
- Ejecución en CPU mediante ONNX Runtime.
- Soporte de umbral de confianza configurable (0,93 por defecto) para filtrar transcripciones dudosas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.

## Casos de uso

- Digitalización de libros y publicaciones periódicas históricas: el modelo lee líneas de impresión de finales del XIX y principios del XX, con o sin niqqud, lo que permite reconstruir el texto de escaneos de dominio público de Wikimedia Commons o del Internet Archive.
- Corrección asistida de transcripciones (proofreading): integrado en la herramienta HeOCR Proofreader, el modelo genera una transcripción por línea y el umbral de confianza permite señalar las líneas que requieren revisión humana.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar 61 MB, puede desplegarse en máquinas modestas para digitalizar grandes volúmenes de páginas escaneadas.
- Extracción de texto de gacetas oficiales y actas históricas: el modelo se entrenó con actas de la Knesset y gacetas oficiales israelíes, por lo que es adecuado para procesar este tipo de documentos legales históricos.
- Construcción de corpus de hebreo histórico para investigación lingüística: la salida preserva el niqqud y el orden de los caracteres en la página, lo que facilita la creación de corpus anotados para estudios filológicos.
- Integración en pipelines de OCR de varias etapas: como lector de líneas, puede combinarse con un detector de líneas previo para procesar páginas completas, encajando en flujos de digitalización de archivos bibliotecarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un resultado publicado en un conjunto de validación retenido y que HeOCR solo publica cifras de páginas que no participaron en el entrenamiento ni en la selección del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime (61 MB de pesos).
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en cualquier equipo: al ser un modelo de 15,3 millones de parámetros en formato ONNX, funciona en un procesador convencional.
- Opciones de despliegue: ONNX Runtime (librería declarada en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| heocr-lines-n2 | 15,3 M | Línea de imagen, 48 px de alto, ancho variable | Apache 2.0 | Hugging Face (ONNX) |
| HeOCR lines modern | No disponible | No disponible | No disponible | Hugging Face |
| HeOCR lines print | No disponible | No disponible | No disponible | Hugging Face |

La model card menciona dos modelos hermanos de HeOCR: `heocr-lines-modern`, destinado a documentos modernos de oficina, y `heocr-lines-print`, recomendado para escritura Rashi. No se dispone de datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- No está hecho para documentos modernos de oficina (para eso existe `heocr-lines-modern`) ni para escritura manuscrita.
- Escritura Rashi: el modelo vio muy poco de ella; se recomienda usar `heocr-lines-print` en su lugar.
- Puntos débiles conocidos: impresión desgastada; palabras con niqqud junto a texto pequeño sin niqqud en la misma línea (donde los puntos pueden perderse); confusión entre ג y נ, y entre ה y ח en impresión desgastada.
- No hay resultados publicados en un conjunto de validación retenido, por lo que el rendimiento real en producción no está verificado de forma independiente.
- La salida está en orden de página (izquierda a derecha); convertirla al orden de lectura hebreo es responsabilidad del usuario.
- La licencia de los pesos es Apache 2.0, pero las líneas de entrenamiento conservan sus propias licencias (CC BY-SA 4.0, CC0, CC BY 4.0, etc.), lo que puede afectar a la redistribución de datos derivados.
- Algunas líneas de entrenamiento provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no está verificado.
- Riesgo de alucinación en caracteres: con el umbral de confianza por defecto (0,93) pueden quedar errores en texto desgastado.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-lines-n2
- Dataset Rivok Labs: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Modelo hermano (moderno): https://huggingface.co/HeOCR/heocr-lines-modern
- Modelo hermano (print/Rashi): https://huggingface.co/HeOCR/heocr-lines-print
- Hebrew Wikisource: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
