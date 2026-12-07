# metrika-labs/PP-OCRv6_medium_rec_cyrillic

## Resumen

PP-OCRv6_medium_rec_cyrillic es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino (fine-tuning) del modelo base PP-OCRv6_medium_rec de PaddlePaddle. Resuelve el problema de la transcripción automática de texto impreso y manuscrito en alfabeto cirílico, un nicho tradicionalmente mal cubierto por los motores OCR genéricos, que suelen estar optimizados para latín e inglés.

El modelo forma parte de una familia de dos variantes (Tiny y Medium) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Está entrenado sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales de documentos e imágenes sintéticas, y cubre once idiomas con alfabeto cirílico: ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol.

Es relevante ahora porque la digitalización de documentos en lenguas eslavas y de Asia Central sigue siendo un cuello de botella en archivística, administración pública y procesamiento de facturas, y porque el modelo se ofrece tanto en formato PaddlePaddle para GPU como en ONNX para inferencia rápida en CPU mediante RapidOCR. El repositorio ocupa 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de la familia PP-OCRv6 (PaddleOCR); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por linea de texto; ventana de imagen, no de tokens) |
| Tipos de cuantizacion | no disponible (existe variante ONNX para CPU) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otros idiomas con alfabeto cirilico segun la model card: macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (nativo); ONNX en repositorio separado |
| Tamano del repositorio | 0,1 GB |
| Tarea (pipeline) | image-to-text (reconocimiento de texto) |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec |
| Descargas | 209 |
| Fecha de creacion | 2026-09-30 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del reconocedor PP-OCRv6_medium_rec de PaddlePaddle, un componente de reconocimiento de texto (rec) dentro del pipeline OCR de dos etapas de PaddleOCR: detección de líneas de texto (det) y reconocimiento de cada línea recortada. La arquitectura concreta de la red (número de capas, mecanismo de atención, etc.) no se detalla en la información disponible, más allá de pertenecer a la familia PP-OCRv6, orientada a inferencia rápida y ligera.

El entrenamiento se realizó sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos con imágenes sintéticas. Esta composición busca robustez ante distorsiones, defectos de impresión e imágenes de baja calidad, según los benchmarks que el autor reporta en la model card. No se especifica en la información proporcionada si hubo fases de RLHF, DPO ni el desglose exacto de tokens o proporción sintético/real del dataset. Una limitación declarada explícitamente es que el soporte de escritura manuscrita se restringe al ruso: lee bien manuscritos claros pero puede fallar con cursiva o trazos poco legibles.

## Capacidades

- Reconocimiento de texto impreso en once idiomas con alfabeto cirílico (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol), además de otros idiomas cirílicos mencionados en la model card.
- Reconocimiento de texto manuscrito, limitado al ruso y con mejor rendimiento en escritura clara que en cursiva.
- Robustez ante distorsiones, defectos de impresión y baja calidad de imagen, según los benchmarks del autor.
- Salida de texto con puntuación de confianza por línea reconocida (`rec_texts` y `rec_scores`).
- Integración con el pipeline completo de PaddleOCR (detección + reconocimiento) y con RapidOCR en formato ONNX.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente perceptivo de image-to-text.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de archivos y documentos administrativos en ruso y otras lenguas cirílicas: el modelo reconoce líneas de texto escaneadas con defectos de impresión, lo que lo hace adecuado para digitalizar fondos documentales históricos o expedientes en papel.
- Procesamiento de facturas y formularios en países de Asia Central y Europa del Este: combinado con la detección de PP-OCRv6, permite extraer campos de texto de facturas kazajas, uzbekas o rusas para su volcado a sistemas contables.
- OCR en dispositivos sin GPU: la variante ONNX con RapidOCR permite ejecutar el reconocimiento en CPU con latencia baja, útil para aplicaciones de escritorio o servidores sin acelerador.
- Extracción de texto de capturas de pantalla y fotos de documentos en aplicaciones móviles: el tamaño reducido del repositorio (0,1 GB) facilita su empaquetado en apps que procesan imágenes de documentos en ruso o ucraniano.
- Lectura de manuscritos rusos en entornos educativos o de investigación: aunque limitado a escritura clara, permite transcribir apuntes y formularios manuscritos en ruso para su posterior indexación.
- Indexación y búsqueda full-text de corpus multilingües cirílicos: el modelo alimenta pipelines de búsqueda sobre bibliotecas digitales en serbio, búlgaro o mongol, donde los motores OCR genéricos rinden peor.
- Automatización de la digitalización de matrículas y señalética en regiones cirílicas: el reconocimiento de texto corto y ruidoso encaja con la robustez declarada ante imágenes de baja calidad.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmark (benchmark-cyrillic.png y benchmark-russian.png) y enlaza el dataset `metrika-labs/ru-ocr-benchmark-hard`, pero los valores numéricos no están incluidos en la información textual proporcionada. El único dato concreto disponible es un ejemplo cualitativo de la propia model card:

| Ejemplo | Texto esperado | Prediccion | Score |
|---|---|---|---|
| PP-OCRv6 Medium | Мир меняется быстро | Мир меняется быстро | 0,9882 |
| PP-OCRv6 Tiny | Мир меняется быстро | Пир меняется быстро | 0,8412 |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo OCR. Para métricas de precisión sobre texto ruso, consúltese el dataset de benchmark enlazado.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que la inferencia en FP32 requiere muy poca memoria (del orden de cientos de MB, incluyendo el runtime de PaddlePaddle).
- GPU recomendadas: cualquier GPU con soporte CUDA para PaddlePaddle; el modelo es lo bastante ligero para ejecutarse en GPUs de consumo como RTX 3060, RTX 4090 o superiores, así como en A100/H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, con margen amplio; también en CPU mediante la variante ONNX con RapidOCR.
- Opciones de despliegue: PaddleOCR (PaddlePaddle, GPU), RapidOCR (ONNX, CPU), y descarga vía `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas cirilicos | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic (este) | no disponible | 11+ | PaddlePaddle, ONNX | Apache 2.0 | Ajuste fino de Metrika Labs sobre PP-OCRv6_medium_rec |
| PP-OCRv6_tiny_rec_cyrillic | no disponible | 11+ | PaddlePaddle, ONNX | Apache 2.0 | Variante Tiny del mismo autor; menor precision en el ejemplo cualitativo (0,8412 frente a 0,9882) |
| PaddlePaddle/PP-OCRv6_medium_rec (base) | no disponible | No especializado en cirilico | PaddlePaddle | no disponible en la informacion | Modelo base sin ajuste fino cirilico |
| Tesseract OCR | no disponible | Soporte cirilico via modelos de idioma | Propio | Apache 2.0 | Motor OCR clasico; no comparable en arquitectura ni en robustez ante distorsiones segun los benchmarks del autor |

No se dispone de datos numéricos de rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El soporte de escritura manuscrita se limita al ruso; otros idiomas cirílicos solo se cubren en texto impreso.
- El reconocimiento de cursiva o manuscritos poco legibles puede producir errores, según advierte el propio autor.
- Es un modelo de reconocimiento de líneas de texto: requiere un detector previo (PP-OCRv6_medium_det u otro) para funcionar sobre documentos completos.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento (27 millones de ejemplos, mezcla de escaneos reales y sintéticos), lo que dificulta evaluar su comportamiento en dominios muy alejados de los documentos de entrenamiento.
- Riesgo de alucinación de caracteres en imágenes ruidosas: como todo OCR, puede sustituir grafemas similares (el ejemplo de la model card muestra "Пир" en lugar de "Мир" en la variante Tiny).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de origen (por ejemplo, HWR200) si se redistribuyen datos derivados.
- El tamaño del repositorio (0,1 GB) y el número de descargas (209) sugieren un modelo reciente y de adopción todavía limitada; conviene validar su rendimiento en el dominio concreto antes de desplegarlo en producción.
- No se especifican requisitos de versión de PaddleOCR ni de PaddlePaddle, lo que puede provocar incompatibilidades con versiones antiguas del framework.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante ONNX para CPU: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante Tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Variante Tiny ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Coleccion Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub del autor: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio original de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio de RapidOCR: https://github.com/RapidAI/RapidOCR
