# metrika-labs/PP-OCRv6_tiny_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_tiny_rec_cyrillic_safetensors es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino del modelo base PaddlePaddle/PP-OCRv6_tiny_rec. Se distribuye en formato safetensors y está pensado para la tarea image-to-text dentro del ecosistema PaddleOCR, permitiendo reconocer texto impreso y manuscrito en ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol, entre otras lenguas que emplean el alfabeto cirílico.

El modelo es extremadamente ligero: apenas 623.096 parámetros totales, lo que lo sitúa en la categoría de modelos "tiny" optimizados para inferencia rápida, incluso en CPU. Esta orientación lo hace relevante para pipelines de digitalización documental a gran escala, donde el coste computacional y la latencia por página son factores críticos. Metrika Labs lo entrenó sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos e imágenes sintéticas.

Su relevancia actual radica en la escasez de modelos OCR cirílicos ligeros y abiertos con licencia permisiva (Apache 2.0), y en su integración directa con PaddleOCR y con la variante ONNX para RapidOCR. La versión aquí descrita corresponde al checkpoint en safetensors, orientado a inferencia con GPU mediante PaddlePaddle, mientras que existe una variante ONNX hermana recomendada para CPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de la familia PP-OCRv6 (CNN + cabeza de reconocimiento CTC/attention, según PaddleOCR) |
| Parametros totales | 623.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; la longitud de secuencia depende de la altura de normalización de imagen, típicamente 48 px) |
| Tipos de cuantizacion | no disponible (existe variante ONNX para CPU; cuantizaciones específicas no documentadas) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otras lenguas cirílicas mencionadas en la model card: macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante ONNX disponible en repo hermano) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de reconocimiento de texto de PP-OCRv6, la familia de modelos ligeros de PaddlePaddle para OCR. Se trata de una red convolucional con una cabeza de reconocimiento de secuencias (típicamente CTC) que procesa la imagen de la línea de texto normalizada a una altura fija y produce la transcripción carácter a carácter. Al ser un modelo "tiny", prioriza la velocidad y el bajo consumo de recursos sobre la precisión máxima, lo que se refleja en sus 623.096 parámetros.

El entrenamiento fue realizado por Metrika Labs mediante ajuste fino del checkpoint PaddlePaddle/PP-OCRv6_tiny_rec sobre 27 millones de ejemplos de texto impreso y manuscrito, combinando escaneos reales de documentos con imágenes sintéticas que incluyen distorsiones, defectos de impresión y baja calidad. La model card indica que el soporte de escritura manuscrita se limita actualmente al ruso; el modelo lee bien la letra clara pero puede fallar con cursiva o caligrafía poco legible. No se documentan detalles sobre uso de RLHF, DPO ni composición exacta del dataset más allá de la cifra total de ejemplos.

## Capacidades

- Reconocimiento de texto impreso en cirílico para once idiomas declarados y otras lenguas cirílicas adicionales.
- Reconocimiento de texto manuscrito en ruso (con limitaciones en cursiva y caligrafía difícil).
- Integración nativa con PaddleOCR como modelo de reconocimiento dentro de un pipeline de detección + reconocimiento.
- Salida con puntuación de confianza por línea reconocida (`rec_scores`).
- Funcionamiento en modo GPU vía PaddlePaddle y en modo CPU vía la variante ONNX con RapidOCR.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen a texto.
- No dispone de modo "thinking", visión general, audio ni capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización masiva de documentos en cirílico: el modelo reconoce líneas de texto en escaneos de actas, contratos o formularios, integrándose en un pipeline PaddleOCR con detección `PP-OCRv6_small_det` para extraer texto estructurado de archivos PDF o imágenes.
- Procesamiento de archivos históricos y administrativos en ruso y lenguas de la CEI: su cobertura multilingüe cirílica permite abordar corpus de Kazajistán, Bielorrusia, Uzbekistán, Tayikistán, Ucrania, Bulgaria, Serbia, Mongolia y regiones de Rusia con lenguas minoritarias.
- Extracción de texto en aplicaciones móviles o de escritorio con recursos limitados: al tener solo 623.096 parámetros y una variante ONNX, puede ejecutarse en CPU en dispositivos sin GPU, lo que lo hace adecuado para apps de escaneo offline.
- Preprocesamiento para pipelines de NLP: convertir imágenes de documentos en texto antes de pasarlo a modelos de lenguaje, buscadores o sistemas de gestión documental, reduciendo el coste frente a soluciones OCR propietarias.
- Automatización de back-office: lectura de facturas, albaranes o correspondencia en cirílico dentro de flujos RPA, con la puntuación de confianza para filtrar líneas dudosas y derivarlas a revisión humana.
- Indexación y búsqueda en repositorios escaneados: generar transcripciones para motores de búsqueda interna o sistemas de gestión del conocimiento en organizaciones que operan en mercados de habla cirílica.
- Digitalización de manuscritos rusos claros: aunque limitado, permite transcribir notas y formularios manuscritos legibles en ruso, con revisión humana recomendada para caligrafía compleja.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmarks (benchmark multilingüe cirílico y benchmark en ruso) y enlaza al dataset `metrika-labs/ru-ocr-benchmark-hard`, pero no se proporcionan tablas numéricas con métricas concretas en la información disponible. El único dato cuantitativo citado es un ejemplo cualitativo: en la muestra "Мир меняется быстро", el modelo Medium obtiene una puntuación de 0,9989 y el Tiny de 0,8984 (con un error de reconocimiento en esta última variante).

No se han publicado resultados de benchmarks numéricos (precisión, CER, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, inferior a 1 GB, dado el tamaño de 623.096 parámetros; cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte CUDA para PaddlePaddle (A100, H100, RTX 4090, RTX 3090, T4, etc.); el modelo no aprovecha la capacidad de GPU grandes y su rendimiento está limitado por el preprocesamiento de imagen.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en iGPU; también funciona en CPU mediante la variante ONNX con RapidOCR.
- Opciones de despliegue: PaddleOCR (GPU, vía PaddlePaddle), RapidOCR con ONNX (CPU), y potencialmente otros runtimes ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; por el tamaño del modelo se espera latencia muy baja por línea de texto, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6_tiny_rec_cyrillic (este) | 623.096 | Cirílico (11+ lenguas) | safetensors, ONNX | Apache 2.0 | Hugging Face |
| PP-OCRv6_medium_rec_cyrillic | no disponible | Cirílico (11+ lenguas) | safetensors, ONNX | Apache 2.0 | Hugging Face (Metrika Labs) |
| PP-OCRv6_tiny_rec (base PaddlePaddle) | no disponible | Multilingüe general | PaddlePaddle | Apache 2.0 | Hugging Face / PaddleOCR |
| Tesseract (cirílico) | no aplica (motor clásico) | Múltiples | Motor propio | Apache 2.0 | GitHub |

El modelo Medium de la misma familia ofrece mayor precisión a costa de más parámetros (véase el ejemplo de la model card, donde Medium acierta y Tiny falla). El modelo base PP-OCRv6_tiny_rec de PaddlePaddle es multilingüe general, mientras que este ajuste está especializado en cirílico. Tesseract es una alternativa clásica de código abierto, pero con arquitectura y filosofía distintas.

## Limitaciones y advertencias

- El reconocimiento de escritura manuscrita solo está soportado en ruso; en otras lenguas cirílicas el modelo está pensado para texto impreso.
- Puede fallar con cursiva, caligrafía poco legible o texto manuscrito complejo, como muestra el ejemplo de la model card donde la variante Tiny comete un error.
- Al ser un modelo "tiny", su precisión es inferior a la variante Medium de la misma familia; conviene evaluar el trade-off precisión/velocidad según el caso de uso.
- Riesgo de errores en imágenes con distorsiones severas, defectos de impresión o baja resolución; la puntuación de confianza debe usarse para filtrar resultados dudosos en producción.
- No es un modelo de lenguaje: no genera texto libre, no razona, no soporta tool calling ni agentes; su única función es transcribir imágenes de líneas de texto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base PaddlePaddle/PP-OCRv6_tiny_rec y de los datasets empleados (por ejemplo, HWR200) para confirmar compatibilidad.
- No se documentan sesgos específicos, pero como todo sistema OCR puede tener un rendimiento desigual entre lenguas y calidades de imagen.
- Para producción en CPU se recomienda usar la variante ONNX con RapidOCR, no este checkpoint safetensors, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_safetensors
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Variante ONNX (RapidOCR, CPU): https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante Medium (PaddlePaddle, GPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante Medium ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de escritura manuscrita HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
