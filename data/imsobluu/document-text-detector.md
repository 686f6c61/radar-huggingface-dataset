# imsobluu/document-text-detector

## Resumen

Document Text Detector es un modelo convolucional de segmentación de texto para imágenes de documentos y escenas, publicado por el usuario imsobluu en Hugging Face. El modelo recibe una imagen en escala de grises y devuelve un mapa de probabilidad de 352 × 256 píxeles que indica la presencia de texto, lo que lo sitúa en la fase de detección de un pipeline OCR clásico.

El modelo se distribuye exclusivamente en formato ONNX y está pensado para ejecutarse en CPU mediante ONNX Runtime, con un único hilo intra-op y otro inter-op. Su reducido tamaño (112 KB en la variante int8 y 343 KB en fp32) lo hace apto para entornos con recursos muy limitados, aunque el propio autor lo etiqueta como candidato experimental y advierte de que la precisión en producción y la latencia extremo a extremo no han sido verificadas de forma independiente.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación temprana, con cero descargas y cero likes en el momento de la consulta, entrenado mediante destilación desde las máscaras de un profesor PP-OCRv5 mobile detection. No debe confundirse con un modelo OCR completo: solo exporta mapas de probabilidad, no texto reconocido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) de segmentación; detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | int8 (por defecto) y fp32 |
| Idiomas soportados | no disponible (modelo de detección de texto, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime) |

Especificaciones adicionales de entrada y salida:

| Parámetro | Valor |
|---|---|
| Entrada | Float32 NCHW, [1, 1, 352, 256] (escala de grises) |
| Salida | Mapa de probabilidad de 256 × 352 |
| Tamaño int8 | 111.976 bytes |
| Tamaño fp32 | 342.946 bytes |
| Runtime | ONNX Runtime CPU, 1 hilo intra-op y 1 hilo inter-op |
| Python requerido | 3.12 |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un detector convolucional en escala de grises, sin detallar el número de capas, los canales ni la función de activación. La entrada es un tensor NCHW de un solo canal con resolución fija 352 × 256, y la salida es un mapa de probabilidad de la misma resolución espacial, típico de una arquitectura encoder-decoder de segmentación semántica binaria.

El entrenamiento se realizó por destilación desde las máscaras generadas por PP-OCRv5 mobile detection como profesor. El proceso constó de 18 épocas de entrenamiento y 14 épocas de refinamiento, con calibración estática sobre 128 imágenes para la variante int8. El conjunto de datos empleado fue de 592 imágenes de entrenamiento y 162 imágenes de validación agrupadas. Ni los datos de entrenamiento ni el estado del optimizador se incluyen en el repositorio. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Detección de regiones de texto en imágenes de documentos y escenas, devolviendo un mapa de probabilidad por píxel.
- Procesamiento en escala de grises, lo que reduce el coste computacional frente a entradas RGB.
- Ejecución en CPU pura mediante ONNX Runtime, sin necesidad de GPU.
- Variante int8 calibrada estáticamente para despliegues con restricciones de memoria.
- Exportación de mapas en formato NumPy (`.npy`) mediante el script `infer.py`.
- No incluye reconocimiento de texto (OCR), solo localización de regiones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la imagen de entrada.
- No se documentan capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Preprocesado en pipelines OCR: el mapa de probabilidad puede usarse para recortar regiones candidatas antes de pasarlas a un motor de reconocimiento como Tesseract o PaddleOCR, reduciendo el área a procesar.
- Digitalización de documentos escaneados en entornos sin GPU: al ejecutarse en CPU con un modelo de 112 KB, puede integrarse en servidores modestos o dispositivos edge para localizar texto en facturas o formularios.
- Filtrado previo en sistemas de archivo: detectar si una imagen contiene texto antes de aplicar un OCR más costoso, ahorrando cómputo en lotes grandes de imágenes.
- Anotación asistida: generar máscaras preliminares que un humano revise y corrija, acelerando la creación de datasets de detección de texto.
- Análisis de escenas para accesibilidad: localizar regiones con texto en fotografías para resaltarlas o describirlas en herramientas de apoyo a personas con discapacidad visual.
- Investigación en destilación de modelos: servir como caso de estudio de destilación desde PP-OCRv5 mobile detection a una red convolucional minúscula, evaluando la relación entre tamaño y F1.

## Benchmarks y rendimiento

Los únicos datos publicados son el F1 de cajas de línea de la variante int8 frente a las regiones del profesor, a IoU 0,50:

| Conjunto | F1 (int8, IoU 0,50) |
|---|---|
| Runsheets | 84,6 % |
| Otras escenas | 76,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de detección de texto de referencia. La latencia extremo a extremo no está verificada según el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier CPU moderna: el artefacto int8 ocupa 112 KB y el fp32 343 KB.
- Opciones de despliegue: ONNX Runtime CPU (documentado), con posibilidad teórica de usar otros runtimes compatibles con ONNX no verificada por el autor.
- Latencia y throughput: no disponibles; el autor indica que la latencia extremo a extremo permanece sin verificar.
- Requisitos de software: Python 3.12 y las dependencias de `requirements.txt` del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| imsobluu/document-text-detector | CNN de segmentación de texto (ONNX) | 112 KB (int8) / 343 KB (fp32) | 352 × 256 grayscale | Apache 2.0 | Hugging Face, 0 descargas |
| PP-OCRv5 mobile detection | Detector de texto (profesor) | no disponible en la información | no disponible | no disponible en la información | Hugging Face (PaddlePaddle) |
| Modelos OCR completos (p. ej. Tesseract, PaddleOCR) | Pipeline detección + reconocimiento | variable | variable | variable | amplia |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de este modelo frente a otros detectores en la información proporcionada. PP-OCRv5 mobile detection aparece únicamente como fuente de las máscaras de entrenamiento, no como baseline evaluado.

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta explícitamente como candidato para evaluación offline, no para producción.
- Precisión en producción sin verificar de forma independiente; el F1 reportado se mide contra las regiones del profesor, no contra etiquetas humanas.
- Solo exporta mapas de probabilidad; no realiza reconocimiento de texto, por lo que no sustituye a un OCR completo.
- Entrada de resolución fija 352 × 256 y un solo canal; imágenes de otra relación de aspecto requieren redimensionado previo.
- La rotación EXIF no se gestiona: el llamador debe proporcionar píxeles ya orientados.
- Dataset de entrenamiento pequeño (592 imágenes) y no incluido en el repositorio, lo que dificulta la reproducibilidad.
- Riesgo de sesgo hacia los dominios presentes en el conjunto de entrenamiento (runsheets y escenas genéricas); comportamiento en otros dominios no documentado.
- Sin datos sobre alucinación en sentido generativo (no genera texto), pero sí riesgo de falsos positivos y negativos en la máscara.
- Licencia Apache 2.0 permite uso comercial, pero los materiales de terceros conservan sus propias licencias; conviene revisar la procedencia de PP-OCRv5.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsobluu/document-text-detector
- Repositorio GitHub: https://github.com/imsobluu/document-text-detector
- Modelo profesor PP-OCRv5 mobile detection: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Licencia Apache 2.0: https://huggingface.co/imsobluu/document-text-detector/blob/main/LICENSE
