# metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx

## Resumen

PP-OCRv6_small_rec_cyrillic_onnx es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino del modelo base PaddlePaddle/PP-OCRv6_small_rec. Se distribuye en formato ONNX para inferencia rápida en CPU mediante RapidOCR, lo que lo hace adecuado para entornos sin GPU dedicada.

El modelo resuelve la tarea de image-to-text: dada una imagen recortada de una línea de texto, devuelve la transcripción correspondiente. Está entrenado sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedente de escaneos reales de documentos e imágenes sintéticas, con cobertura de ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, macedonio, tártaro, kirguís, mongol y otras lenguas que usan el alfabeto cirílico.

Su relevancia radica en cubrir un nicho poco atendido por los modelos OCR dominantes (mayoritariamente centrados en latín y chino) con un modelo ligero, cuantizado y de licencia permisiva Apache 2.0, pensado para despliegue en producción sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de la familia PP-OCRv6 (PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de imagen, no de lenguaje) |
| Tipos de cuantizacion | ONNX (cuantizacion no especificada en la informacion disponible) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn y otras lenguas con alfabeto cirilico |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`inference.onnx`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PP-OCRv6 de PaddlePaddle, una saga de modelos ligeros de reconocimiento de texto diseñados para inferencia de alta velocidad. La arquitectura concreta (backbone, cabeza de reconocimiento y mecanismo de decodificación) no se detalla en la información proporcionada; se trata de un modelo de reconocimiento de líneas de texto que opera sobre imágenes normalizadas a una forma de entrada de `[3, 48, 640]` según la configuración de ejemplo de RapidOCR.

El entrenamiento fue realizado por Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos con imágenes sintéticas. No se especifica en la información disponible si se emplearon técnicas de RLHF, DPO u otras estrategias de alineación, ni el número exacto de tokens o pasos de entrenamiento. El modelo base es `PaddlePaddle/PP-OCRv6_small_rec`, sobre el que se ha realizado un ajuste específico para alfabeto cirílico.

## Capacidades

- Reconocimiento de texto impreso en alfabeto cirílico para múltiples lenguas (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol, entre otras).
- Reconocimiento de texto manuscrito, actualmente limitado al ruso; lee bien la escritura clara pero puede fallar en cursiva o caligrafía poco legible.
- Salida con puntuación de confianza por cada línea reconocida (`txts` y `scores` en la API de RapidOCR).
- Integración con el pipeline completo de PaddleOCR y RapidOCR (detección + reconocimiento).
- Inferencia en CPU mediante ONNX Runtime, con soporte opcional para GPU NVIDIA (CUDA) y GPU AMD/Intel (DirectML).
- No dispone de capacidades de generación de texto libre, razonamiento, tool calling ni agentes: es un modelo puramente de visión para OCR.

## Casos de uso

- Digitalización de documentos administrativos en ruso y otras lenguas cirílicas: el modelo reconoce líneas de texto en escaneos de facturas, contratos o formularios, integrándose en pipelines de extracción documental sobre servidores sin GPU gracias a su formato ONNX.
- Procesamiento de archivos históricos y archivos soviéticos: su cobertura de alfabetos cirílicos (incluidos tártaro, kirguís o mongol) permite transcribir documentos multilingües de la región postsoviética con un único modelo.
- Automatización de entrada de datos en back-office: sustituye la transcripción manual de documentos escaneados en flujos de contabilidad o gestión documental, con puntuaciones de confianza para marcar revisiones humanas en los casos dudosos.
- Lectura de manuscritos en ruso para formularios y notas: aunque limitado a escritura clara, cubre casos de formularios rellenados a mano en ruso donde se requiere OCR rápido en CPU.
- Digitalización de matrículas, carteles y señalización en países de habla cirílica: el modelo reconoce texto corto en imágenes de baja calidad o con defectos de impresión, según los benchmarks publicados por el autor.
- Integración en aplicaciones móviles o de escritorio con RapidOCR: el tamaño reducido y el formato ONNX permiten desplegar OCR cirílico local sin depender de servicios en la nube, con inferencia en CPU mediante `onnxruntime` o `onnxruntime-directml`.

## Benchmarks y rendimiento

La model card incluye dos gráficas de benchmarks (una comparativa multilingüe cirílica y otra específica de ruso) y enlaza al dataset `metrika-labs/ru-ocr-benchmark-hard`, pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al ser un modelo pequeño de la familia PP-OCRv6_small en formato ONNX, está diseñado para inferencia en CPU.
- GPU recomendadas: no se especifican modelos concretos; la documentación menciona soporte para GPU NVIDIA vía `onnxruntime-gpu` (CUDA) y para GPU AMD o Intel vía `onnxruntime-directml`.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna con soporte CUDA o DirectML, aunque no se detallan requisitos mínimos.
- Opciones de despliegue: RapidOCR con ONNX Runtime (recomendado para CPU), PaddleOCR (recomendado para GPU con PaddlePaddle), y las variantes `onnxruntime-gpu` y `onnxruntime-directml`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PP-OCRv6_small_rec_cyrillic_onnx (este modelo) | no disponible | no aplica | Apache 2.0 | Hugging Face (ONNX, RapidOCR) |
| PP-OCRv6_small_rec_cyrillic | no disponible | no aplica | Apache 2.0 | Hugging Face (PaddlePaddle, GPU) |
| PP-OCRv6_tiny_rec_cyrillic_onnx | no disponible | no aplica | Apache 2.0 | Hugging Face (ONNX, variante más ligera) |
| PP-OCRv6_medium_rec_cyrillic_onnx | no disponible | no aplica | Apache 2.0 | Hugging Face (ONNX, variante más grande) |

La comparativa se limita a las variantes de la misma familia publicadas por Metrika Labs (tiny, small y medium, en ONNX y PaddlePaddle), ya que no se dispone de datos de modelos OCR cirílicos alternativos en la información proporcionada. La diferencia entre variantes es el compromiso entre tamaño y precisión, no detallado numéricamente en la información disponible.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo está soportado en ruso; para otras lenguas cirílicas el modelo está orientado a texto impreso.
- El manuscrito en ruso funciona bien con escritura clara, pero puede cometer errores en cursiva o caligrafía poco legible.
- No se dispone de métricas numéricas de precisión en el texto proporcionado; las gráficas de benchmark no incluyen valores legibles.
- El modelo es de reconocimiento de líneas de texto, no de detección: requiere un modelo de detección previo (el pipeline estándar de PP-OCRv6) para procesar documentos completos.
- La cuantización aplicada al modelo ONNX no está especificada, por lo que no se puede evaluar la posible pérdida de precisión frente a la versión PaddlePaddle.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de licencia en productos derivados.
- No se especifican sesgos conocidos ni riesgos de alucinación en la información disponible; al ser un modelo OCR, el riesgo principal es la transcripción errónea de caracteres en imágenes de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Colección Cyrillic OCR en Hugging Face: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub del proyecto: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Variante medium ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante tiny ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante small PaddlePaddle: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
