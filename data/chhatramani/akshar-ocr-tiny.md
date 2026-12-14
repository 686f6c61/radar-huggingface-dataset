# chhatramani/akshar-ocr-tiny

## Resumen

AksharOCR-Tiny es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea, desarrollado por Chhatramani Yadav, especializado en texto manuscrito e impreso en nepalí (Devanagari), inglés, líneas bilingües mixtas y notación científica. Con aproximadamente 7 millones de parámetros, es un reconocedor extremadamente ligero diseñado para ejecutarse en CPU, navegador o dispositivos móviles mediante ONNX.

El modelo resuelve un problema concreto: la ausencia de herramientas OCR ligeras y de código abierto para Devanagari manuscrito y notación matemática. A diferencia de los OCR genéricos entrenados solo en caracteres latinos, AksharOCR-Tiny incorpora reglas de legalidad para matras y halantas en el decodificador, lo que reduce errores en escritura devanagari. Su licencia Apache 2.0 y su tamaño reducido lo hacen adecuado para integrarse en pipelines de digitalización de cuadernos, formularios y documentos educativos en contextos con recursos limitados.

La entrada es una línea de texto en escala de grises con forma `[1, 1, 64, W]` (tinta oscura) y la salida son logits CTC de forma `[1, W/4, K]`, donde la clase 0 es el blank. Requiere emparejarse con un detector de líneas de texto para procesar páginas completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN stem depthwise-separable + encoder Transformer de 6 capas (d=256) + cabeza CTC |
| Parametros totales | ~7M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada variable en ancho W, altura fija 64 px) |
| Tipos de cuantizacion | FP32 e INT8 (ONNX) |
| Idiomas soportados | ne (nepalí/Devanagari), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`akshar-ocr.onnx` FP32, `akshar-ocr.int8.onnx` INT8) |

## Arquitectura y entrenamiento

El modelo combina un stem CNN depthwise-separable que reduce la altura de 64 a 4 píxeles y divide el ancho entre 4 preservando la posición vertical, seguido de un encoder Transformer de 6 capas con dimensión 256 y una cabeza CTC. La decodificación puede ser greedy o mediante búsqueda por haz CTC restringida por script con un modelo de lenguaje de n-gramas de caracteres (`char_lm.json`), que impone legalidad de matras y halantas en Devanagari.

Los datos de entrenamiento son líneas sintéticas renderizadas a partir de fuentes abiertas (OFL) sobre corpus de texto nepalí e inglés, con aumentación de tipo cuaderno y fotografía, más palabras manuscritas en hindi de IIIT-INDIC-HW-WORDS (CC BY 4.0). Los conjuntos de evaluación (Sarvam Indic OCR Bench e IAM) se mantuvieron fuera del entrenamiento. La curación de datos se realizó con multi-agentes según el autor.

## Capacidades

- Reconocimiento de texto manuscrito e impreso en nepalí (Devanagari) e inglés.
- Manejo de líneas bilingües mixtas nepalí-inglés.
- Reconocimiento de notación científica y matemática.
- Decodificación CTC greedy o con búsqueda por haz restringida por script y modelo de lenguaje de caracteres.
- Ejecución en navegador, móvil y CPU gracias a los formatos ONNX FP32 e INT8.
- No dispone de tool calling, capacidades de agente, visión general ni modo de razonamiento.

## Casos de uso

- Digitalización de cuadernos escolares: el modelo reconoce líneas manuscritas en nepalí e inglés, emparejado con un detector de líneas, para convertir apuntes en texto estructurado en entornos educativos con recursos limitados.
- Procesamiento de formularios y documentos administrativos en nepalí: al soportar texto impreso Devanagari, puede extraer campos de líneas individuales en pipelines de digitalización documental.
- OCR en navegador sin servidor: la variante INT8 ONNX permite ejecutar el reconocimiento íntegramente en el cliente web, útil para aplicaciones de privacidad donde los documentos no deben salir del dispositivo.
- Extracción de notación científica en apuntes de matemáticas y ciencias: el modelo está entrenado para notación científica, lo que facilita la transcripción de fórmulas y expresiones en cuadernos.
- Aplicaciones móviles offline de lectura asistida: con ~7M de parámetros y cuantización INT8, cabe en dispositivos móviles de gama baja para asistir a usuarios con dificultades de lectura.
- Pipelines de investigación lingüística: permite transcribir corpus manuscritos en nepalí para análisis posteriores, con la ventaja de ser de código abierto y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las métricas CER/WER se encuentran en `metrics.json` y `eval_results.json` del repositorio, pero no se incluyen cifras en la información proporcionada. El autor advierte de no comparar directamente métricas a nivel de bloque con métricas a nivel de línea.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 y aproximadamente 20-30 MB en INT8, dado el tamaño de ~7M de parámetros.
- GPU recomendadas: no requiere GPU; está diseñado para CPU, navegador y móvil.
- Cabe en cualquier GPU consumer (incluso integradas) y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (CPU, Web, móvil); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AksharOCR-Tiny | ~7M | no disponible (ancho variable) | ne, en | Apache 2.0 | ONNX |
| Tesseract OCR | no disponible | no aplica | multilingüe | Apache 2.0 | binario nativo |
| EasyOCR | no disponible | no aplica | multilingüe | Apache 2.0 | PyTorch |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La ventaja diferencial de AksharOCR-Tiny es su tamaño (~7M) y su especialización en Devanagari manuscrito con reglas de legalidad de matras y halantas, frente a OCR genéricos de mayor tamaño.

## Limitaciones y advertencias

- Modelo muy pequeño (~7M), por lo que su precisión en escritura manuscrita compleja puede ser inferior a la de modelos mayores; no se publican cifras de CER/WER en la información disponible.
- Requiere un detector de líneas externo para procesar páginas completas; no realiza detección de layout.
- Solo soporta nepalí (Devanagari) e inglés; no cubre otros idiomas.
- Riesgo de alucinación en decodificación con modelo de lenguaje de caracteres si el texto de entrada es ruidoso o ambiguo.
- Entrenado principalmente con datos sintéticos y un corpus de palabras manuscritas en hindi; puede generalizar peor a dominios no vistos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre precisión en producción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/akshar-ocr-tiny
