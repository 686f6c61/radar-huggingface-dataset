# metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx

## Resumen

PP-OCRv6 Medium Cyrillic (ONNX) es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste del modelo base PaddlePaddle/PP-OCRv6_medium_rec. Se distribuye en formato ONNX para inferencia rápida en CPU mediante RapidOCR, y cubre once idiomas que emplean el alfabeto cirílico, entre ellos ruso, kazajo, bielorruso, ucraniano, búlgaro y serbio. El modelo forma parte de la familia PP-OCRv6 de PaddlePaddle, orientada a reconocimiento de texto ligero y de baja latencia.

El modelo resuelve el problema del reconocimiento de texto impreso y manuscrito en documentos reales con distorsiones, defectos de impresión e imágenes de baja calidad, un escenario habitual en digitalización de archivos y procesamiento de documentos en entornos de habla rusa y de Asia Central. Frente a los reconocedores genéricos de PaddleOCR, este ajuste amplía el vocabulario y la cobertura a alfabetos cirílicos menos representados, lo que lo hace relevante para pipelines de digitalización multilingüe en producción.

Con un tamaño de repositorio de 0,1 GB, el modelo está pensado para despliegues en CPU sin GPU dedicada, aunque también admite aceleración mediante ONNX Runtime con CUDA o DirectML. Su licencia Apache 2.0 facilita la integración comercial. La entrada del reconocedor es una imagen normalizada de 3×48×640 píxeles, según la configuración de ejemplo de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de la familia PP-OCRv6 (PaddleOCR); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 3×48×640 píxeles (shape de reconocimiento) |
| Tipos de cuantizacion | modelo ya exportado a ONNX (cuantización específica no disponible); el tag base_model:quantized sugiere una versión cuantizada respecto al original |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (la model card menciona además macedonio, bashkir, osetio, chuvasio, checheno, yakuto y avar) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (archivo inference.onnx) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle, exportado a ONNX para su uso con RapidOCR. La arquitectura concreta (backbone, módulo de secuencia y cabeza de decodificación) no se detalla en la información disponible; PP-OCRv6 es una familia de modelos ligeros de reconocimiento de texto, y esta variante "medium" se sitúa entre las versiones tiny y de mayor tamaño de la familia. La entrada se normaliza a una imagen de 3 canales y 48 píxeles de alto, con un ancho de 640 en la configuración recomendada.

Según la model card, los modelos fueron entrenados por Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos de documentos reales e imágenes sintéticas. No se especifica el número de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a OCR). El modelo base es PaddlePaddle/PP-OCRv6_medium_rec, sobre el que se realizó el ajuste para cirílico.

## Capacidades

- Reconocimiento de texto impreso en once idiomas cirílicos: ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol.
- Reconocimiento de texto manuscrito, limitado actualmente al ruso; lee bien la escritura clara pero puede fallar con cursiva o caligrafía poco legible.
- Funcionamiento robusto ante distorsiones, defectos de impresión e imágenes de baja calidad, según los benchmarks del autor.
- Salida de texto con puntuación de confianza por línea reconocida.
- Integración en pipelines completos de detección y reconocimiento mediante RapidOCR (detección estándar de PP-OCRv6 más reconocimiento cirílico).
- Inferencia en CPU mediante ONNX Runtime, con soporte opcional de CUDA (NVIDIA) y DirectML (AMD/Intel).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modalidades de audio o visión general; su función es exclusivamente image-to-text para OCR.

## Casos de uso

- Digitalización de archivos y documentos históricos en ruso y otras lenguas cirílicas: el modelo reconoce texto impreso con defectos de impresión y baja calidad, adecuado para escanear fondos documentales sin GPU dedicada.
- Procesamiento de facturas y formularios en entornos de habla rusa: se integra en pipelines de RapidOCR para extraer líneas de texto con puntuación de confianza, lo que permite filtrar extracciones dudosas antes de pasarlas a un sistema de contabilidad.
- Digitalización de documentos en Asia Central: la cobertura de kazajo, uzbeko, kirguís, tayiko y tártaro permite procesar documentación administrativa multilingüe con un único modelo.
- Lectura de manuscritos en ruso: útil para digitalizar notas y formularios manuscritos claros, con la advertencia de que la cursiva o caligrafía compleja puede generar errores.
- Extracción de texto en aplicaciones móviles o de escritorio sin GPU: el formato ONNX y el tamaño reducido del repositorio (0,1 GB) permiten ejecutar el reconocimiento en CPU en dispositivos de gama baja.
- Automatización de la indexación de documentos escaneados para motores de búsqueda internos: el modelo convierte imágenes en texto que luego se indexa, con cobertura multilingüe cirílica en una sola pasada.
- Preprocesamiento para sistemas de traducción o análisis de documentos: el texto reconocido en cirílico puede alimentar etapas posteriores de traducción, resumen o clasificación documental.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados en benchmarks de OCR cirílico multilingüe y en ruso (conjunto ru-ocr-benchmark-hard), pero los valores numéricos no están disponibles en el texto proporcionado. El ejemplo cualitativo incluido muestra una comparación entre variantes: para la imagen de muestra, PP-OCRv6 Medium reconoce "Мир меняется быстро" con puntuación 0,9882, mientras que PP-OCRv6 Tiny produce "Пир меняется быстро" con 0,8412.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo está diseñado para CPU y su tamaño de repositorio es de 0,1 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; opcionalmente admite aceleración con NVIDIA (onnxruntime-gpu, CUDA) o AMD/Intel (onnxruntime-directml).
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU sin aceleración.
- Opciones de despliegue: RapidOCR con ONNX Runtime (CPU, CUDA o DirectML); la variante PaddlePaddle del mismo modelo está pensada para GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6 Medium Cyrillic (ONNX) | Reconocedor OCR PP-OCRv6 | 11 idiomas cirílicos | ONNX | apache-2.0 | Optimizado para CPU con RapidOCR |
| PP-OCRv6 Tiny Cyrillic (ONNX) | Reconocedor OCR PP-OCRv6 | Cirílico | ONNX | apache-2.0 | Variante más pequeña y rápida; menor precisión según el ejemplo de la model card |
| PP-OCRv6 Medium Cyrillic (PaddlePaddle) | Reconocedor OCR PP-OCRv6 | Cirílico | PaddlePaddle | apache-2.0 | Misma variante medium, recomendada para GPU |
| PP-OCRv6 Medium (base, PaddlePaddle) | Reconocedor OCR PP-OCRv6 | No especificado | PaddlePaddle | no disponible | Modelo base sin ajuste cirílico |

No se dispone de datos de benchmarks numéricos para comparar el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo está soportado en ruso; en el resto de idiomas cirílicos la cobertura manuscrita no está garantizada.
- Puede cometer errores con escritura cursiva o caligrafía poco legible, incluso en ruso.
- Es un modelo exclusivamente de reconocimiento de texto: no realiza detección de regiones de texto por sí solo, sino que se integra en un pipeline con un detector (por ejemplo, el detector estándar de PP-OCRv6 en RapidOCR).
- La cobertura lingüística se limita a lenguas que usan cirílico; no reconoce alfabetos latinos, árabes ni otros sistemas de escritura.
- No se detallan sesgos específicos del modelo; como OCR, su precisión depende de la calidad de la imagen y de la tipografía, y puede degradarse con fuentes decorativas o imágenes muy ruidosas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base PaddlePaddle/PP-OCRv6_medium_rec y de los datasets de entrenamiento citados (por ejemplo, AntiplagiatCompany/HWR200) antes de un despliegue en producción.
- Los datos de benchmarks publicados en la model card son gráficas sin valores numéricos en el texto disponible, por lo que no es posible verificar cuantitativamente el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub de Metrika Labs: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Variante Tiny (ONNX): https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante Medium (PaddlePaddle, GPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante Tiny (PaddlePaddle): https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio original de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio de RapidOCR: https://github.com/RapidAI/RapidOCR
