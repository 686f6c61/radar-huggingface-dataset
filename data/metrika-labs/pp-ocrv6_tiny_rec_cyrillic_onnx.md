# metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx

## Resumen

PP-OCRv6_tiny_rec_cyrillic_onnx es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino del reconocedor PP-OCRv6_tiny de PaddlePaddle. Su función es convertir imágenes de texto en cadenas de caracteres, cubriendo tanto texto impreso como manuscrito en ruso y otras diez lenguas que emplean el alfabeto cirílico. Se distribuye en formato ONNX para inferencia rápida en CPU mediante RapidOCR.

El modelo forma parte de una familia de tres tamaños (tiny, small y medium) publicada por Metrika Labs, y esta variante concreta es la más ligera de todas. Está pensada para escenarios donde el coste computacional y la latencia importan más que la precisión máxima, como el procesamiento masivo de documentos escaneados o el despliegue en entornos sin GPU.

Su relevancia actual radica en la escasez de modelos OCR ligeros y bien entrenados para cirílico, especialmente para lenguas minoritarias de Asia Central y el Cáucaso (kazajo, uzbeko, tayiko, kirguís, tártaro, mongol, etc.). El modelo se entrenó con 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales e imágenes sintéticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto PP-OCRv6 (CNN + capa de reconocimiento CTC), no disponible el detalle exacto |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos ONNX ya optimizados para CPU) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otras lenguas cirílicas según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inference.onnx) |
| Entrada de imagen | 3 × 48 × 640 (alto × ancho recomendado) |
| Pipeline | image-to-text (reconocimiento de texto) |
| Modelo base | PaddlePaddle/PP-OCRv6_tiny_rec |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto del family PP-OCRv6 de PaddlePaddle, una arquitectura de detección y reconocimiento de texto optimizada para velocidad. La variante tiny es la más pequeña de la familia y se distribuye como grafo ONNX para ejecutarse con onnxruntime, lo que permite inferencia en CPU sin dependencias de PaddlePaddle. La entrada se normaliza a una forma de 3 × 48 × 640 píxeles.

Metrika Labs entrenó el modelo con 27 millones de ejemplos variados de texto impreso y manuscrito, incluyendo escaneos de documentos reales e imágenes sintéticas. La model card no detalla la composición exacta del dataset, el número de épocas ni si se emplearon técnicas de aumento de datos específicas. El ajuste cubre el alfabeto cirílico completo y amplía el vocabulario del modelo base para las once lenguas declaradas. El soporte de texto manuscrito se limita por ahora al ruso.

## Capacidades

- Reconocimiento de texto impreso en cirílico para once lenguas: ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol.
- Reconocimiento de texto manuscrito en ruso (letra clara; puede fallar con cursiva o escritura poco legible).
- Salida de texto con puntuación de confianza por línea reconocida.
- Funciona como componente de reconocimiento dentro de un pipeline OCR completo (detección + reconocimiento) con RapidOCR o PaddleOCR.
- Inferencia en CPU mediante onnxruntime, con soporte opcional de CUDA (NVIDIA) y DirectML (AMD/Intel).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de los modelos de lenguaje.

## Casos de uso

- Digitalización masiva de documentos escaneados en ruso: el modelo reconoce texto impreso en escaneos con ruido, defectos de impresión y distorsiones, adecuado para archivos administrativos o históricos.
- Procesamiento de documentos en lenguas de Asia Central: útil para digitalizar formularios, pasaportes o registros en kazajo, uzbeko, tayiko y kirguís, lenguas con pocos recursos OCR.
- Extracción de texto en entornos sin GPU: al ejecutarse en ONNX sobre CPU, permite desplegar OCR en servidores modestos, contenedores o dispositivos de borde.
- Reconocimiento de manuscrito ruso en formularios: puede leer letra clara en encuestas o fichas manuscritas, con la advertencia de que la cursiva compleja reduce la precisión.
- Pipeline de OCR para aplicaciones móviles o de escritorio: la variante tiny minimiza el tamaño del binario y la latencia, integrándose con RapidOCR en apps que necesitan OCR local.
- Preprocesamiento para sistemas de búsqueda documental: convertir imágenes de páginas en texto indexable para motores de búsqueda internos o archivos digitales.
- Automatización de la entrada de datos en facturas o albaranes en cirílico: combinado con un detector de texto, extrae líneas de texto para su posterior parseo estructurado.

## Benchmarks y rendimiento

La model card menciona dos benchmarks propios (uno multilingüe cirílico y otro específico de ruso) y enlaza el dataset `metrika-labs/ru-ocr-benchmark-hard`, pero no se incluyen cifras numéricas en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo tiny es muy ligero y no requiere más de 1 GB de VRAM en la práctica.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (onnxruntime-gpu) o GPU AMD/Intel con DirectML; no se necesita una A100 ni H100.
- Cabe en cualquier GPU de consumo, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: RapidOCR con onnxruntime, onnxruntime-gpu (CUDA) u onnxruntime-directml (AMD/Intel); también PaddleOCR con la variante no ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_tiny_rec_cyrillic_onnx | tiny | 11 lenguas cirílicas | ONNX | Apache 2.0 | Variante más ligera; manuscrito solo en ruso |
| PP-OCRv6_small_rec_cyrillic_onnx | small | 11 lenguas cirílicas | ONNX | Apache 2.0 | Mayor precisión, más coste |
| PP-OCRv6_medium_rec_cyrillic_onnx | medium | 11 lenguas cirílicas | ONNX | Apache 2.0 | La más precisa de la familia |
| PP-OCRv6_tiny_rec (base PaddlePaddle) | tiny | no disponible | Paddle | Apache 2.0 | Modelo base sin ajuste cirílico |

## Limitaciones y advertencias

- El manuscrito solo se soporta en ruso; otras lenguas cirílicas están limitadas a texto impreso.
- La escritura cursiva o poco legible puede producir errores de reconocimiento.
- Al ser la variante tiny, la precisión es inferior a la de las variantes small y medium de la misma familia; conviene evaluar el trade-off precisión/latencia antes de producción.
- No se documentan sesgos específicos, pero al entrenarse con escaneos reales puede heredar sesgos de los datasets de origen.
- Riesgo de alucinación bajo en sentido estricto (no es generativo), pero puede producir caracteres erróneos en imágenes de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados (HWR200, ru-ocr-benchmark-hard) si se redistribuye el modelo.
- La model card no detalla el vocabulario exacto ni el conjunto de caracteres soportado, lo que puede afectar a lenguas cirílicas no listadas.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- RapidOCR: https://github.com/RapidAI/RapidOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
