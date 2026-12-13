# imsobluu/english-line-ocr

## Resumen

English Line OCR es un modelo experimental de reconocimiento óptico de caracteres (OCR) para líneas individuales de texto en inglés, publicado por el usuario imsobluu en Hugging Face. Se trata de una adaptación del reconocedor mobile de PP-OCRv5 de PaddlePaddle, exportado a formato ONNX y afinado con quantización (QAT) para su ejecución en CPU mediante ONNX Runtime. El modelo resuelve una tarea acotada: recibir un recorte de una sola línea de texto ya localizada y devolver la cadena de caracteres correspondiente mediante decodificación CTC voraz.

La relevancia del modelo es limitada y su propio autor lo etiqueta como candidato experimental para evaluación offline. El artefacto pesa apenas 2.198.929 bytes (unos 2,1 MB), lo que lo hace extremadamente ligero y apto para entornos con recursos muy restringidos. Sin embargo, la precisión en producción y la latencia extremo a extremo permanecen sin verificar según la propia model card, y el conjunto de evaluación reutiliza grupos de desarrollo, por lo que las cifras reportadas no constituyen una medida fiable de error de transcripción general.

No se dispone de información sobre arquitectura detallada, número de parámetros, longitud de contexto ni idiomas soportados más allá del inglés implícito en el nombre y la descripción. El modelo no incluye detección de texto: requiere que el llamante proporcione el recorte de línea ya orientado correctamente, ya que la rotación EXIF queda fuera del alcance del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR basado en PP-OCRv5 mobile (PaddlePaddle), exportado a ONNX; decodificación CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen con forma ['dynamic', 3, 48, 'dynamic']) |
| Tipos de cuantizacion | Variante QAT (quantization-aware training); única variante publicada |
| Idiomas soportados | Inglés (implícito en el nombre y la descripción); no se declara lista formal |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (models/english-line-ocr-qat.onnx, 2.198.929 bytes) |

## Arquitectura y entrenamiento

El modelo deriva de los pesos y el vocabulario de caracteres de PaddlePaddle en PP-OCRv5 mobile recognition, bajo licencia Apache 2.0. La arquitectura subyacente es la del reconocedor mobile de PP-OCRv5, un modelo de visión para image-to-text que procesa una imagen de entrada en formato Float32 NCHW con altura fija de 48 píxeles y anchura dinámica, y produce texto mediante decodificación CTC voraz. El autor no detalla la topología interna (capas, atención, etc.) en la información disponible.

El ajuste fino empleó quantización-aware training con pérdida CTC y destilación en FP32 sobre 1009 líneas procedentes de cadenas sintéticas y etiquetas de plantilla. La evaluación reportada es de 233/259 coincidencias exactas sobre etiquetas de plantilla, pero los grupos de desarrollo fueron reutilizados, de modo que el error de transcripción general queda sin medir. El repositorio contiene un resumen de entrenamiento y los artefactos de inferencia, pero los datos de entrenamiento y el estado del optimizador quedan fuera del repositorio.

## Capacidades

- Reconocimiento de texto en inglés sobre un único recorte de línea ya localizado y orientado correctamente.
- Entrada de imagen Float32 en formato NCHW con altura fija de 48 píxeles y anchura dinámica.
- Salida de texto mediante decodificación CTC voraz.
- Ejecución en CPU con ONNX Runtime, configurado con un hilo intra-op y un hilo inter-op.
- No incluye detección de texto, segmentación de líneas ni corrección de rotación EXIF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- Capacidades multilingües no documentadas; el alcance declarado es inglés.

## Casos de uso

- Digitalización de formularios con campos de una sola línea: tras un paso previo de detección y recorte de cada campo, el modelo transcribe el contenido de cada línea de forma individual, aprovechando su tamaño de 2,1 MB para ejecutarse en CPU.
- Procesamiento por lotes offline de documentos escaneados: el modelo puede integrarse en un pipeline que recorte líneas y las envíe secuencialmente a ONNX Runtime, sin necesidad de GPU.
- Extracción de texto en dispositivos con recursos muy limitados: su peso reducido permite desplegarlo en entornos edge o contenedores mínimos donde otros modelos OCR no caben.
- Prototipado rápido de pipelines OCR: sirve como componente de reconocimiento sustituible mientras se valida la detección y el preprocesado de líneas.
- Verificación de etiquetas de plantilla: útil para comparar transcripciones automáticas contra etiquetas conocidas en tareas de control de calidad, dado que el autor reporta 233/259 coincidencias exactas en ese escenario.
- Evaluación comparativa de reconocedores ligeros: al ser un artefacto ONNX pequeño, puede usarse como línea base en pruebas de latencia y precisión frente a otros reconocedores.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Coincidencias exactas sobre etiquetas de plantilla | 233/259 | Grupos de desarrollo reutilizados; no representa error general |
| Error de transcripción general | no medido | El autor indica que permanece sin medir |
| Latencia extremo a extremo | no verificada | El autor indica que no está verificada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; el autor especifica ejecución en CPU.
- ¿Cabe en GPU de consumo? No se documenta soporte GPU; el artefacto es de 2,1 MB y está pensado para CPU.
- Opciones de despliegue: ONNX Runtime (CPU, un hilo intra-op y un hilo inter-op), con script `infer.py` sobre Python 3.12 y verificación mediante `SHA256SUMS`.
- Latencia y throughput estimados: no disponibles; el autor declara que la latencia extremo a extremo no está verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| English Line OCR (imsobluu) | no disponible | Imagen NCHW, altura 48, anchura dinámica | Apache 2.0 | Hugging Face, ONNX |
| PaddlePaddle en_PP-OCRv5_mobile_rec | no disponible | Reconocedor de líneas PP-OCRv5 | Apache 2.0 | Hugging Face |
| Alternativas OCR ligeras (p. ej. TrOCR small, EasyOCR) | no disponible en la información proporcionada | no disponible | varía | varía |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no validado para producción.
- Precisión en producción y latencia extremo a extremo sin verificar.
- El conjunto de evaluación reutiliza grupos de desarrollo, por lo que la cifra de 233/259 no mide el error de transcripción general.
- No incluye detección de texto ni corrección de rotación EXIF; el llamante debe proporcionar el recorte de línea ya orientado.
- Alcance limitado al inglés; no se documentan otros idiomas.
- Entrenado sobre 1009 líneas sintéticas y de plantilla, lo que puede no representar la variabilidad de documentos reales y aumentar el riesgo de errores en dominios no vistos.
- Los datos de entrenamiento y el estado del optimizador no están en el repositorio, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero los materiales de terceros conservan sus propias licencias; conviene revisar la procedencia de PaddlePaddle.
- No se documentan sesgos específicos; al ser un OCR de inglés, puede heredar sesgos de los datos sintéticos y de plantilla empleados.

## Enlaces

- Hugging Face: https://huggingface.co/imsobluu/english-line-ocr
- Repositorio GitHub: https://github.com/imsobluu/english-line-ocr
- Modelo de procedencia (PaddlePaddle en_PP-OCRv5_mobile_rec): https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec
- Licencia: https://huggingface.co/imsobluu/english-line-ocr/blob/main/LICENSE
