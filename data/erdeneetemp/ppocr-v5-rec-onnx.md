# erdeneetemp/ppocr-v5-rec-onnx

## Resumen

PP-OCRv5 mobile recognition (ONNX) es una conversión a formato ONNX de los modelos de reconocimiento de líneas de texto de PaddleOCR PP-OCRv5 en su variante mobile, para los alfabetos coreano e inglés. Lo publica el usuario erdeneetemp, no PaddlePaddle, y su motivación declarada es que PaddlePaddle no distribuye versiones ONNX de estos dos modelos concretos. El paquete contiene dos carpetas independientes, `ppocr-v5-korean/` y `ppocr-v5-english/`, cada una con un `model.onnx` y su `dict.txt`.

El modelo resuelve una única tarea: leer una línea de texto ya recortada de una imagen. No incluye detección de líneas; para localizarlas hay que usar por separado PP-OCRv5_mobile_det. La entrada es un tensor `float32 [N, 3, 48, W]` con la imagen normalizada a altura 48 y canales en orden BGR, y la salida es una matriz de probabilidades por paso que se decodifica con CTC voraz.

Es relevante para equipos que despliegan OCR en producción sin querer arrastrar el runtime de PaddlePaddle: al estar en ONNX opset 14, el modelo se ejecuta con ONNX Runtime en CPU, GPU o entornos embebidos, y los pesos son idénticos a los originales (solo cambia el formato). La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR PP-OCRv5 (variante mobile), exportada a ONNX opset 14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa una línea de texto por inferencia, ancho variable `W` |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | coreano (ko) e inglés (en), en dos modelos separados |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) más diccionario de caracteres `dict.txt` |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento de texto basado en CTC, típico de la familia PP-OCR: recibe una imagen de línea normalizada a altura 48 píxeles y produce, para cada paso horizontal (ancho dividido entre 8), una distribución de probabilidad sobre `C = len(dict) + 2` clases, donde el índice 0 es el blank de CTC, a continuación los caracteres del diccionario y finalmente un espacio. La decodificación es voraz: se toma la clase más probable por paso, se fusionan repeticiones y se eliminan los blanks.

La conversión la realizó el autor con `paddle2onnx` 2.1.0 y `paddlepaddle` 3.0.0, aplicando constant folding, a partir de los checkpoints `PaddlePaddle/korean_PP-OCRv5_mobile_rec` (commit `c02ecaf`) y `PaddlePaddle/en_PP-OCRv5_mobile_rec` (commit `267c36e`). Los pesos no se han modificado; el `dict.txt` proviene del campo `PostProcess.character_dict` del `inference.yml` de cada modelo original. No se documentan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo ajuste con RLHF o DPO, algo poco habitual en modelos OCR.

## Capacidades

- Reconocimiento de líneas de texto impreso en coreano e inglés a partir de imágenes recortadas.
- Salida a nivel de carácter con alineación implícita vía CTC, apta para reconstruir la cadena leída.
- Procesamiento por lotes: la dimensión `N` de la entrada permite pasar varias líneas a la vez.
- Entrada de ancho variable, lo que permite adaptar la resolución horizontal al contenido de la línea.
- Ejecución sin PaddlePaddle, únicamente con ONNX Runtime.
- No incluye detección de texto: requiere un modelo de detección aparte (PP-OCRv5_mobile_det).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente perceptivo de image-to-text.
- No dispone de capacidades de visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de documentos coreanos e ingleses: se recortan las líneas con un detector como PP-OCRv5_mobile_det y se pasan por lotes al reconocedor para obtener texto plano indexable.
- Extracción de datos de facturas y formularios: el modelo lee campos de una sola línea (importes, fechas, nombres) con una latencia baja al ser variante mobile, adecuado para pipelines de alta concurrencia.
- OCR en el navegador o en el borde: al ser ONNX, puede ejecutarse con ONNX Runtime Web o en dispositivos embebidos sin dependencias de Python ni de Paddle.
- Procesamiento de carteles y señalética en inglés en aplicaciones móviles: el modelo inglés cubre texto impreso de uso general con un coste computacional reducido.
- Enriquecimiento de archivos escaneados en coreano para motores de búsqueda internos: se combina detección más reconocimiento y se almacena el texto resultante con metadatos de página y línea.
- Servicios de traducción asistida: el reconocedor extrae el texto coreano de capturas o fotos y lo entrega a un traductor posterior, manteniendo el orden de lectura que fija el detector.
- Automatización de archivo histórico en inglés: lectura de microfilm o escaneos de baja calidad tras un preprocesado de imagen, con la ventaja de que el modelo mobile tolera resoluciones modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas; al ser una variante mobile de reconocimiento de líneas, el consumo es bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluidas RTX 3060, RTX 4090, A100 y H100; también es viable en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier modelo con al menos unos pocos GB de memoria; no se documenta el mínimo exacto.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), ONNX Runtime Web para navegador y cualquier runtime compatible con ONNX opset 14.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Contexto de uso | Disponibilidad |
|---|---|---|---|---|---|
| erdeneetemp/ppocr-v5-rec-onnx (este) | ko, en | ONNX | Apache 2.0 | Línea de texto recortada | Hugging Face |
| PaddlePaddle/korean_PP-OCRv5_mobile_rec | ko | Paddle (inference.json/pdiparams) | Apache 2.0 | Línea de texto recortada | Hugging Face |
| PaddlePaddle/en_PP-OCRv5_mobile_rec | en | Paddle | Apache 2.0 | Línea de texto recortada | Hugging Face |
| PaddlePaddle/PP-OCRv5_mobile_det_onnx | no aplica (detección) | ONNX | Apache 2.0 | Detección de líneas | Hugging Face |

La diferencia principal frente a los originales de PaddlePaddle es el formato: este paquete evita depender de PaddlePaddle y funciona con ONNX Runtime. En parámetros, contexto y rendimiento no se dispone de datos comparativos publicados.

## Limitaciones y advertencias

- Solo reconoce texto, no lo localiza: sin un detector previo no es utilizable de extremo a extremo.
- Cobertura lingüística limitada a coreano e inglés; no se documenta soporte de otros alfabetos ni de escritura manuscrita.
- El orden de canales debe ser BGR y la normalización `(pixel / 255 - 0.5) / 0.5`; un preprocesado distinto degrada la precisión sin aviso.
- La decodificación CTC voraz puede introducir errores en líneas con caracteres poco frecuentes o tipografías atípicas; no se documentan métricas de precisión.
- Riesgo de alucinación bajo en sentido estricto, pero sí de sustituciones de caracteres en imágenes ruidosas o de baja resolución.
- El repositorio no contiene LICENSE ni NOTICE en la información disponible, pese a que la model card los menciona; conviene verificar antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni de validación por terceros.
- El tamaño del repo figura como 0.0 GB, lo que puede indicar que los pesos no están realmente subidos o que la métrica no se ha calculado; verificar la integridad de los archivos antes de depender de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erdeneetemp/ppocr-v5-rec-onnx
- Modelo base coreano: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec
- Modelo base inglés: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec
- Detector ONNX recomendado: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- ONNX Runtime: https://onnxruntime.ai/
