# istupakov/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v4, desarrollado originalmente por el equipo de GigaChat (ai-sage) y convertido a ONNX por el usuario istupakov para su uso con la librería onnx-asr. El modelo transcribe audio en ruso e inglés y está pensado para ejecutarse en entornos de producción con distintos backends de aceleración (CPU, CUDA, TensorRT, WebGPU, MLX).

La exportación ofrece cuatro variantes que comparten un mismo codificador: dos tipos de decodificador (CTC y RNN-T) y dos cabezas por cada uno, una "raw" y otra "E2E" que añade capitalización, puntuación y normalización de texto. El modelo se distribuye con licencia MIT, con cuantizaciones FP32 (por defecto), INT8 (recomendada para CPU) y FP16 mixta (para CUDA/TensorRT).

Es relevante porque permite desplegar un ASR de calidad en ruso e inglés sin depender de frameworks de Python pesados, con soporte para grabaciones largas (segmentos de hasta 400 segundos) y detección de actividad de voz (VAD) para obtener marcas temporales por segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base GigaAM v4; decodificadores CTC y RNN-T sobre codificador compartido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (segmentos de audio de hasta 400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixta |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 5.7 GB |
| Libreria | onnx-asr |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base GigaAM v4 ni los datos de entrenamiento (número de horas de audio, composición del dataset, uso de técnicas como RLHF o DPO). Sí se indica que la exportación ONNX expone un codificador compartido con dos familias de decodificador: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). Cada familia tiene dos cabezas: una "raw" que devuelve la transcripción sin procesar y una "E2E" que añade capitalización, puntuación y normalización de texto.

La exportación incluye una versión FP16 mixta que mantiene las entradas y salidas del modelo en sus tipos originales, pensada para inferencia en CUDA y TensorRT. Con TensorRT 10 se recomienda activar `trt_fp16_enable=True` en las opciones del `TensorrtExecutionProvider` para reducir el consumo de memoria en grabaciones largas. También se ofrece una cuantización INT8 orientada a inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés.
- Cuatro variantes de decodificador: CTC raw (`gigaam-v4-ctc`), CTC E2E (`gigaam-v4-e2e-ctc`), RNN-T raw (`gigaam-v4-rnnt`) y RNN-T E2E (`gigaam-v4-e2e-rnnt`).
- Las cabezas E2E añaden capitalización, puntuación y normalización de texto.
- Procesamiento de grabaciones largas: cada segmento puede alcanzar hasta 400 segundos, sujeto a la memoria disponible.
- Integración con VAD (por ejemplo, Silero VAD) para transcribir únicamente segmentos con voz y obtener marcas de inicio y fin en segundos.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU, MLX y otros, según la variante de exportación.
- No se documentan capacidades de traducción, diarización de hablantes ni identificación de idioma automática.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar grabaciones largas segmentadas (hasta 400 segundos por segmento) y, combinado con Silero VAD, devolver cada intervención con sus tiempos de inicio y fin, lo que facilita la generación de actas con marcas temporales.
- Subtitulado de vídeo: usando la variante E2E (`gigaam-v4-e2e-ctc` o `gigaam-v4-e2e-rnnt`) se obtiene texto con puntuación y mayúsculas, adecuado para generar subtítulos listos para publicar sin postprocesado lingüístico adicional.
- Atención al cliente con grabaciones de audio: la cuantización INT8 permite desplegar el modelo en CPU en servidores sin GPU, transcribiendo llamadas en ruso o inglés para su posterior análisis o indexación.
- Sistemas de búsqueda sobre audio: combinando la transcripción con VAD se pueden indexar segmentos con sus marcas temporales, de modo que una búsqueda textual devuelva el instante exacto del audio donde aparece el término.
- Pipelines de accesibilidad: integración en aplicaciones que convierten voz en texto en tiempo casi real sobre GPU consumer mediante la exportación FP16 y CUDA, o sobre navegador mediante WebGPU.
- Procesamiento por lotes de archivos de audio en inglés: el soporte de inglés permite transcribir contenido mixto ruso-inglés en un mismo pipeline sin cambiar de modelo.
- Despliegue en dispositivos con recursos limitados: la variante INT8 y el formato ONNX permiten ejecutar la transcripción en equipos sin GPU dedicada, con un consumo de memoria reducido frente a FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 5.7 GB e incluye las cuatro variantes en varias precisiones; el tamaño en memoria de una variante concreta dependerá de la precisión elegida (FP32, FP16 mixta o INT8).
- GPU recomendadas: no se especifican modelos concretos. La model card menciona soporte para CUDA y TensorRT, con la recomendación de usar FP16 mixta en CUDA y `trt_fp16_enable=True` en TensorRT 10 para reducir memoria en grabaciones largas.
- CPU: la cuantización INT8 está recomendada para inferencia en CPU.
- Otros backends: WebGPU y MLX, sujetos a la disponibilidad de cada variante de exportación.
- Opciones de despliegue: librería `onnx-asr` (instalación con `pip install "onnx-asr[cpu,hub]"`), con proveedores de ejecución de ONNX Runtime (CPU, CUDA, TensorRT) y VAD opcional mediante Silero VAD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v4 ONNX (este) | no disponible | segmentos de hasta 400 s | ru, en | MIT | ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no se documenta cobertura de otros idiomas.
- No se detallan sesgos conocidos ni el comportamiento del modelo ante acentos, ruido o audio de baja calidad.
- Riesgo de alucinación en ASR: no se documenta el comportamiento ante silencios o audio no verbal; se recomienda usar VAD para evitar transcripciones espurias en segmentos sin voz.
- La longitud máxima por segmento es de 400 segundos, pero la memoria disponible puede obligar a segmentos más cortos.
- La licencia MIT permite uso comercial, pero se recomienda revisar también las condiciones del modelo base ai-sage/GigaAM-v4.
- La disponibilidad de aceleración (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación concreta.
- No se proporcionan métricas de calidad (WER, CER) en la información disponible, por lo que la evaluación en producción debe hacerse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
- Versión anterior de la exportación: https://huggingface.co/istupakov/gigaam-v4-onnx/tree/onnx-asr-v0.13
