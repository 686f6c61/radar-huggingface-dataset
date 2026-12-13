# metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx

## Resumen

PP-OCRv6_medium_rec_cyrillic_onnx es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, tanto impreso como manuscrito, publicado por Metrika Labs. Se trata de la variante de tamaño medio de la familia PP-OCRv6 de PaddlePaddle, exportada a formato ONNX y ajustada (fine-tuning) sobre un corpus multilingüe cirílico. El modelo resuelve la tarea de image-to-text: recibe un recorte de imagen con una línea de texto y devuelve la transcripción junto con una puntuación de confianza. Es relevante porque cubre once idiomas que usan el alfabeto cirílico (ruso, kazajo, bielorruso, uzbeco, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol) con un modelo ligero (repo de 0,1 GB) optimizado para inferencia en CPU mediante RapidOCR y onnxruntime.

La arquitectura subyacente es la de un reconocedor PP-OCRv6, un modelo secuencial ligero pensado para velocidad, no un transformer generativo de gran tamaño. El ajuste se realizó sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales e imágenes sintéticas. Al estar en ONNX y ser compatible con RapidOCR, se puede desplegar sin PaddlePaddle, lo que reduce la fricción de integración en pipelines de producción.

Su interés práctico está en el procesamiento de documentos en ecosistemas cirílicos (facturas, formularios, digitalización de archivos, extracción de datos), un nicho donde los OCR genéricos occidentales suelen rendir peor. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 (reconocedor secuencial ligero de PaddleOCR), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen con forma [3, 48, 640] (alto 48 px, ancho hasta 640 px) |
| Tipos de cuantizacion | no disponible (el repo es ONNX; se desconoce si incluye variantes cuantizadas) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otros que usan cirílico segun la model card: macedonio, bashkir, osetio, chuvasio, checheno, yakut, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`inference.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle, una arquitectura ligera diseñada para extracción de características de imagen y decodificación secuencial de texto, optimizada para latencia baja en CPU. No es un transformer generativo ni un modelo multimodal; su tarea es estrictamente image-to-text sobre recortes de línea de texto. La variante "medium" corresponde al tamaño intermedio de la familia, que también incluye versiones small y tiny.

Según la model card, Metrika Labs entrenó los modelos sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos e imágenes sintéticas. No se detalla la composición exacta del dataset, el número de tokens de entrenamiento (no aplica en el mismo sentido que en LLM), ni si se emplearon técnicas de RLHF o DPO (no procede para un OCR). El modelo base es PaddlePaddle/PP-OCRv6_medium_rec, sobre el que se realizó el ajuste para el alfabeto cirílico. La exportación a ONNX permite inferencia con onnxruntime, incluyendo aceleración por CUDA o DirectML.

## Capacidades

- Reconocimiento de texto impreso en cirílico para once idiomas declarados y otros adicionales.
- Reconocimiento de texto manuscrito, actualmente solo en ruso y con buen rendimiento en escritura clara; puede fallar con cursiva o caligrafía poco legible.
- Salida de transcripción por línea junto con puntuación de confianza por segmento.
- Integración con pipelines de detección + reconocimiento mediante RapidOCR y PaddleOCR.
- Inferencia en CPU (onnxruntime) y aceleración opcional en GPU NVIDIA (CUDA) o AMD/Intel (DirectML).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de LLM; es un modelo especializado de OCR.

## Casos de uso

- Digitalización de archivos y documentos históricos en cirílico: el modelo transcribe líneas de texto de escaneos de baja calidad, distorsiones y defectos de impresión, lo que lo hace adecuado para proyectos de preservación documental en ruso, ucraniano o serbio.
- Extracción de datos de facturas y formularios: combinado con un detector PP-OCRv6, se puede segmentar y reconocer campos en documentos comerciales de países de la CEI y los Balcanes, con salida estructurada por línea y confianza.
- Procesamiento por lotes en servidores sin GPU: al estar en ONNX y funcionar con onnxruntime en CPU, permite desplegar OCR masivo en infraestructura convencional con bajo coste.
- Digitalización de manuscritos en ruso: para escritura clara (por ejemplo, formularios rellenados a mano), el modelo ofrece reconocimiento útil, aunque no es fiable con cursiva.
- Integración en aplicaciones móviles o de escritorio: el tamaño reducido del repo (0,1 GB) y el formato ONNX facilitan el empaquetado en clientes ligeros que necesiten OCR cirílico sin conexión.
- Enriquecimiento de bases de datos documentales multilingües: permite indexar y buscar texto en kazajo, tártaro, kirguís o mongol, idiomas con menos cobertura en OCR comerciales.
- Preprocesado para pipelines de NLP: la transcripción generada puede alimentar sistemas de traducción, búsqueda o análisis posteriores en ecosistemas cirílicos.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmarks (benchmark multilingüe cirílico y benchmark en ruso) y enlaza al dataset `metrika-labs/ru-ocr-benchmark-hard`, pero no se proporcionan cifras numéricas en el texto disponible. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repo ocupa 0,1 GB y el modelo es ligero, por lo que cabe holgadamente en cualquier GPU consumer. No se dispone de cifra exacta de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA compatible con onnxruntime-gpu (por ejemplo, RTX 4090, A100, H100) o GPU AMD/Intel vía DirectML. Para CPU, cualquier procesador moderno es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: RapidOCR con onnxruntime (CPU), onnxruntime-gpu (CUDA), onnxruntime-directml (AMD/Intel), o PaddleOCR con la variante PaddlePaddle del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la familia PP-OCRv6 está optimizada para velocidad en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas cirílicos | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic_onnx (este) | OCR reconocedor PP-OCRv6 medium | 11+ | ONNX | Apache 2.0 | Optimizado para CPU con RapidOCR |
| PP-OCRv6_small_rec_cyrillic_onnx | OCR reconocedor PP-OCRv6 small | 11+ | ONNX | Apache 2.0 | Menor tamaño, menor precisión esperada |
| PP-OCRv6_tiny_rec_cyrillic_onnx | OCR reconocedor PP-OCRv6 tiny | 11+ | ONNX | Apache 2.0 | El más ligero de la familia |
| PP-OCRv6_medium_rec_cyrillic | OCR reconocedor PP-OCRv6 medium | 11+ | PaddlePaddle | Apache 2.0 | Recomendado para GPU con PaddlePaddle |
| Tesseract OCR (ruso) | OCR genérico | ruso y otros | propio | Apache 2.0 | No especializado en manuscrito ni en cirílico amplio |

No se dispone de datos comparativos de rendimiento numérico entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El reconocimiento de manuscrito solo está soportado en ruso; para otros idiomas cirílicos el manuscrito no está cubierto.
- Incluso en ruso, el modelo puede fallar con cursiva o caligrafía poco legible.
- Es un modelo de OCR, no un LLM: no razona, no sigue instrucciones ni soporta tool calling.
- Riesgo de errores en imágenes de baja calidad, distorsiones o defectos de impresión, aunque el modelo está entrenado para esos casos.
- No se detallan sesgos específicos ni composición del dataset, por lo que no se puede evaluar la representatividad por dominio o registro.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base PaddlePaddle/PP-OCRv6_medium_rec.
- El uso en producción requiere un detector de texto previo (por ejemplo, el detector estándar de PP-OCRv6) para segmentar líneas antes del reconocimiento.
- No se han publicado cifras de benchmarks ni de latencia en la información disponible, lo que dificulta estimar el rendimiento real sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Variante small ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Variante tiny ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante medium PaddlePaddle: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
