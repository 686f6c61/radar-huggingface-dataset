# istupakov/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por el equipo de Sber (ai-sage) y empaquetado por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo transcribe audio en 21 idiomas, con especial énfasis en ruso e inglés, y está diseñado para ejecutarse en CPU, GPU y aceleradores diversos mediante los distintos proveedores de ejecución de ONNX Runtime.

La arquitectura es un encoder compartido con dos cabeceras RNN-T: una cabecera "raw" que produce transcripción literal y una cabecera "E2E" que añade mayúsculas, puntuación y normalización de texto. El modelo base es `ai-sage/GigaAM-Multilingual-v2`, y esta exportación ofrece variantes en FP32, FP16 e INT8, además de soporte para TensorRT, CUDA, WebGPU y MLX.

Su relevancia actual radica en que permite desplegar un sistema ASR multilingüe de calidad en entornos sin GPU dedicada, con segmentos de hasta 400 segundos y detección de actividad de voz (VAD) integrada, todo bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder compartido con cabeceras RNN-T (raw y E2E) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | Segmentos de audio de hasta 400 segundos |
| Tipos de cuantización | FP32 (por defecto), FP16 (mixta), INT8 |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 10.2 GB |
| Librería | onnx-asr |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura RNN-T (Recurrent Neural Network Transducer) con un encoder compartido entre dos cabeceras de decodificación. La cabecera "raw" emite la transcripción sin procesar, mientras que la cabecera "E2E" añade capitalización, puntuación y normalización de texto de forma integrada. Esta separación permite elegir entre salida literal y salida formateada según las necesidades del pipeline.

La exportación ONNX mantiene las entradas y salidas en sus tipos originales en la variante FP16 mixta, y ofrece optimizaciones específicas como la corrección de una regresión de precisión en INT8 sobre CPUs sin instrucciones VNNI (diciembre de 2026) y la reducción del uso de memoria en TensorRT para grabaciones largas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción automática de voz en 21 idiomas con selección automática de idioma o especificación manual (código único o combinación con guion, por ejemplo `ru-en`).
- Dos modos de salida: transcripción literal (cabecera raw) y transcripción con mayúsculas, puntuación y normalización (cabecera E2E).
- Procesamiento de segmentos de audio de hasta 400 segundos de duración.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir segmentos de voz y obtener marcas temporales de inicio y fin en segundos.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX.
- Soporte de cuantización INT8 para inferencia en CPU y FP16 mixta para CUDA.
- Alias de idioma: `kz` es alias de kazajo (`kk`).
- Una configuración de idioma se aplica a todo el lote.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo puede procesar grabaciones largas divididas en segmentos de hasta 400 segundos, con VAD para detectar turnos de habla y obtener marcas temporales, lo que facilita la generación de actas con minutado.
- Subtitulado automático multilingüe: gracias a los 21 idiomas soportados y la selección automática de idioma, se puede integrar en pipelines de generación de subtítulos para vídeo en plataformas con audiencia internacional.
- Atención al cliente por voz: la cabecera E2E con puntuación y normalización produce texto listo para alimentar sistemas de análisis de sentimiento o motores de búsqueda sin postprocesado adicional.
- Transcripción en dispositivos sin GPU: la cuantización INT8 y el soporte de CPU permiten desplegar el modelo en servidores modestos o portátiles, reduciendo costes de infraestructura frente a soluciones que exigen GPU dedicada.
- Procesamiento de audio en navegador: el soporte de WebGPU permite ejecutar la transcripción en el cliente, útil para aplicaciones de dictado o accesibilidad que requieren privacidad de los datos.
- Análisis de llamadas en centros de contacto: la combinación de VAD y marcas temporales permite segmentar conversaciones por intervención y aplicar análisis posteriores (cumplimiento, calidad, detección de fraude).
- Investigación en ASR multilingüe: al estar bajo licencia MIT y en formato ONNX, sirve como referencia reproducible para comparar técnicas de cuantización o para fine-tuning sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 10.2 GB e incluye múltiples variantes de precisión, por lo que el consumo real depende de la variante cargada (FP32, FP16 o INT8).
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta CUDA y TensorRT, por lo que es compatible con GPUs NVIDIA. También soporta WebGPU y MLX (Apple Silicon).
- Cabe en GPU de consumo: sí, especialmente en variantes INT8 y FP16, aunque no se detallan modelos concretos.
- Opciones de despliegue: `onnx-asr` (con proveedores CPU, CUDA, TensorRT, WebGPU, MLX), integrable con Silero VAD.
- Latencia y throughput estimados: no disponible.
- Nota: con TensorRT 10 se recomienda activar `trt_fp16_enable=True` para reducir el uso de memoria en grabaciones largas, incluso al cargar la exportación FP16.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, el modelo compite en la categoría de ASR multilingüe open source con alternativas como Whisper (OpenAI) o modelos de la familia GigaAM monolingües, pero no se han aportado métricas que permitan una comparación cuantitativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX | no disponible | Segmentos de hasta 400 s | MIT | ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la documentación proporcionada.
- Riesgo de alucinación: no se documenta; en ASR, el riesgo se manifiesta como transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: aunque soporta 21 idiomas, el énfasis del modelo está en ruso e inglés; el rendimiento en el resto de idiomas puede variar y no se aportan métricas por idioma. Los segmentos están limitados a 400 segundos y la memoria disponible puede exigir segmentos más cortos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: la variante INT8 tuvo una regresión de precisión en CPUs sin VNNI, corregida en diciembre de 2026; conviene verificar la versión cargada. La configuración de idioma se aplica a todo el lote, lo que impide mezclar idiomas dentro de un mismo lote. El uso de TensorRT 10 requiere activar explícitamente FP16 para reducir memoria en grabaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
- Versión anterior (onnx-asr-v0.13): https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx/tree/onnx-asr-v0.13
