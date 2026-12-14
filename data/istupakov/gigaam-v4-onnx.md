# istupakov/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla GigaAM v4, desarrollado originalmente por el equipo de Sber (ai-sage). Esta versión, publicada por el usuario istupakov, empaqueta los pesos en ONNX para su uso con la librería onnx-asr, lo que permite ejecutar la inferencia sin depender de PyTorch y facilita el despliegue en entornos de producción ligeros.

El modelo está especializado en transcripción de audio en ruso e inglés, con variantes CTC y RNN-T, cada una con cabeceras "raw" y "E2E". Las cabeceras E2E añaden capitalización, puntuación y normalización de texto, mientras que las raw ofrecen la salida directa del decodificador. El repositorio ocupa 2,4 GB e incluye exportaciones en FP32 e INT8.

Es relevante para desarrolladores que necesiten ASR en ruso con un pipeline ONNX portable, aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) y soporte de VAD para grabaciones largas. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GigaAM v4, encoder compartido con decodificadores CTC y RNN-T) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6.400.319 muestras a 16 kHz por segmento (aproximadamente 400 segundos de audio) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base GigaAM v4 emplea una arquitectura de reconocimiento del habla con un encoder compartido y dos tipos de decodificador: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). Cada decodificador dispone de dos cabeceras: raw, que produce la transcripción directa, y E2E, que añade capitalización, puntuación y normalización de texto. Esta exportación ONNX replica esa estructura y expone cuatro identificadores de modelo: `gigaam-v4-ctc`, `gigaam-v4-e2e-ctc`, `gigaam-v4-rnnt` y `gigaam-v4-e2e-rnnt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación o refinamiento (RLHF, DPO) en la información proporcionada. La exportación a ONNX se realiza mediante la guía de conversión de onnx-asr con los checkpoints `v4_ctc` o `v4_rnnt`, generando las cabeceras raw y E2E en FP32; los ficheros INT8 se distribuyen pre-cuantizados en el repositorio.

## Capacidades

- Transcripción automática de voz en ruso e inglés.
- Dos modos de decodificación: CTC y RNN-T, seleccionables según el caso de uso.
- Cabeceras E2E con capitalización, puntuación y normalización de texto; cabeceras raw para salida directa.
- Procesamiento de segmentos de audio de hasta aproximadamente 400 segundos a 16 kHz.
- Integración con VAD (por ejemplo, silero-vad) para transcribir grabaciones largas y obtener marcas de inicio y fin por segmento.
- Ejecución en CPU por defecto, con aceleración opcional mediante CUDA, TensorRT, WebGPU y MLX (la disponibilidad depende del modelo y la variante de exportación).
- Cuantización INT8 para reducir requisitos de memoria y mejorar el rendimiento en producción.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar audio de hasta 400 segundos por segmento y, combinado con VAD, dividir grabaciones largas en fragmentos con marcas temporales, lo que facilita la generación de actas con puntuación y mayúsculas mediante la cabecera E2E.
- Subtitulado automático de vídeo: la salida con puntuación y normalización de la variante E2E reduce el postprocesado necesario para generar subtítulos legibles en ruso o inglés.
- Atención al cliente y análisis de calidad: la transcripción de llamadas permite alimentar sistemas de análisis de sentimiento o extracción de entidades; la licencia MIT y el formato ONNX simplifican el despliegue en infraestructura propia.
- Dictado y asistentes de voz: la inferencia en CPU con onnx-asr permite integrar el modelo en aplicaciones de escritorio o servidores sin GPU, usando la variante INT8 para reducir latencia y memoria.
- Búsqueda y indexación de archivos de audio: la transcripción por segmentos con VAD permite indexar contenido hablado y habilitar búsqueda por texto en archivos de audio o vídeo.
- Procesamiento por lotes en pipelines de datos: la exportación ONNX y la posibilidad de acelerar con TensorRT o CUDA permiten ejecutar la transcripción a gran escala en servidores con GPU.
- Sistemas de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de habla rusa o inglesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2,4 GB e incluye variantes FP32 e INT8, por lo que la variante INT8 reduce el consumo de memoria frente a FP32.
- GPU recomendadas: no se especifican modelos concretos; la documentación de onnx-asr menciona aceleración mediante CUDA, TensorRT, WebGPU y MLX, cuya disponibilidad depende del modelo y la variante de exportación.
- Compatibilidad con GPU de consumo: no disponible; la ejecución por defecto es en CPU, lo que sugiere que el modelo puede funcionar sin GPU, aunque no se detallan requisitos mínimos.
- Opciones de despliegue: onnx-asr (CPU por defecto), con aceleración opcional mediante CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no se ha documentado cobertura de otros idiomas.
- El rendimiento en habla con ruido, acentos marcados o solapamiento de hablantes no está documentado.
- La ventana de procesamiento por segmento está limitada a aproximadamente 400 segundos a 16 kHz; para grabaciones más largas es necesario segmentar con VAD.
- La cuantización INT8 puede degradar la precisión de la transcripción frente a FP32; no se han publicado métricas comparativas.
- La exportación a ONNX no genera automáticamente ficheros INT8; estos se distribuyen pre-cuantizados y deben validarse en el caso de uso concreto.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base ai-sage/GigaAM-v4 por si existieran restricciones adicionales no reflejadas en esta ficha.
- Riesgo de alucinación o errores en pasajes de audio de baja calidad; no se han publicado tasas de error (WER) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istupakov/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
