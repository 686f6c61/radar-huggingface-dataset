# istupakov/whisper-base-onnx

## Resumen

`istupakov/whisper-base-onnx` es una exportación a ONNX Runtime del modelo de reconocimiento automático del habla OpenAI Whisper Base, publicada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo original es un transformer encoder-decoder de unos 74 millones de parámetros, entrenado por OpenAI para transcripción de audio en múltiples idiomas y detección automática del idioma.

La relevancia de esta ficha radica en que ofrece una versión optimizada para inferencia en producción sin dependencias de PyTorch: pesos en formato ONNX con soporte de cuantización INT8 (recomendada para CPU) y FP16 (para CUDA), lo que reduce el tamaño del repo a 1,2 GB y facilita el despliegue en entornos con recursos limitados. La versión de diciembre de 2026 incorpora mejoras en transcripción y detección de idioma, además de soporte FP16 en CUDA.

El modelo cubre 99 idiomas, incluyendo castellano, catalán, euskera y gallego, y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) |
| Parametros totales | ~74 millones (modelo base original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 30 segundos por ventana |
| Tipos de cuantizacion | FP32 (por defecto), INT8 (recomendada para CPU), FP16 (CUDA) |
| Idiomas soportados | 99 idiomas, incluyendo es, ca, eu, gl, en, zh, de, ru, fr, ja, pt, ar, hi, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado con onnx-asr / onnxruntime) |

## Arquitectura y entrenamiento

El modelo subyacente es OpenAI Whisper Base, un transformer encoder-decoder con aproximadamente 74 millones de parámetros. El encoder procesa espectrogramas mel de audio de hasta 30 segundos y el decoder genera tokens de texto autoregresivamente en modo beam search. La exportación a ONNX mantiene esta arquitectura y añade optimizaciones específicas para ONNX Runtime: cuantización INT8 para CPU y FP16 para CUDA (con KV cache en FP16 en el decoder).

No se dispone de información detallada sobre el proceso de entrenamiento del modelo original en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO). La model card indica que la versión de diciembre de 2026 incluye mejoras en transcripción y detección de idioma respecto a la versión anterior `onnx-asr-v0.13`. La exportación no soporta TensorRT en el modo beam search.

## Capacidades

- Transcripción automática de voz a texto en 99 idiomas.
- Detección automática del idioma del audio (`recognize()` sin especificar idioma).
- Transcripción forzada en un idioma concreto (`recognize(..., language="en")`).
- Segmentación de grabaciones largas mediante integración con VAD (por ejemplo, `silero-vad`), devolviendo marcas de inicio y fin en segundos.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana.
- Inferencia en CPU (FP32 o INT8) y en GPU CUDA (FP16).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede procesar grabaciones largas combinado con un VAD que divide el audio en segmentos de hasta 30 segundos, devolviendo texto con marcas temporales de inicio y fin, útil para generar actas o subtítulos sincronizados.
- Subtitulado automático de vídeo en múltiples idiomas: la detección automática de idioma permite procesar contenido sin conocer previamente la lengua del audio, y la cuantización INT8 facilita ejecutarlo en servidores sin GPU.
- Atención al cliente con transcripción de llamadas: al ser un modelo de 74 millones de parámetros y licencia Apache 2.0, puede desplegarse en instancias CPU para transcribir llamadas en tiempo casi real y alimentar sistemas de análisis de calidad.
- Dictado y entrada de voz en aplicaciones: la inferencia en CPU con INT8 permite integrar el modelo en aplicaciones de escritorio o móviles con requisitos moderados de memoria (el repo completo ocupa 1,2 GB, y la versión INT8 es aún menor).
- Generación de actas y búsqueda sobre archivos de audio: combinado con VAD, se pueden transcribir archivos extensos y almacenar el texto con timestamps para búsqueda posterior.
- Pipelines de accesibilidad: transcripción de contenido audiovisual para personas con discapacidad auditiva, con soporte para 99 idiomas y sin coste de licencia para uso comercial.
- Análisis de contenido multilingüe a escala: el soporte de 99 idiomas y la detección automática permiten procesar corpus de audio heterogéneos sin preprocesamiento manual del idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de ~74 millones de parámetros, la huella es reducida. En FP32 los pesos ocupan aproximadamente 300 MB; en INT8, alrededor de 75-100 MB; en FP16, unos 150 MB. A esto hay que sumar el espacio de activaciones y el KV cache del decoder.
- GPU recomendadas: cualquier GPU compatible con CUDA Execution Provider de ONNX Runtime; el modelo es lo suficientemente pequeño para ejecutarse en GPUs consumer como RTX 3060, RTX 4090 o superiores. En entornos de servidor, A100 o H100 son válidas pero sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1-2 GB de VRAM libre en FP16 o FP32.
- Opciones de despliegue: `onnx-asr` (librería oficial de la exportación), ONNX Runtime con `CPUExecutionProvider` o `CUDAExecutionProvider`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a ASR). TensorRT no está soportado en el modo beam search.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/whisper-base-onnx | ~74 M | 30 s por segmento | 99 | Apache 2.0 | ONNX |
| openai/whisper-base | ~74 M | 30 s por segmento | 99 | Apache 2.0 | PyTorch (safetensors/bin) |
| openai/whisper-small | ~244 M | 30 s por segmento | 99 | Apache 2.0 | PyTorch |
| openai/whisper-tiny | ~39 M | 30 s por segmento | 99 | Apache 2.0 | PyTorch |

La diferencia principal frente a `openai/whisper-base` es el formato: la versión ONNX elimina la dependencia de PyTorch y añade cuantización INT8/FP16 para inferencia optimizada. Frente a `whisper-small` y `whisper-tiny`, el modelo base ofrece un equilibrio entre precisión y tamaño, aunque no se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto inventado en segmentos con silencio, ruido o audio ininteligible; se recomienda usar VAD para filtrar silencios.
- Límite de contexto: cada segmento de audio no puede superar los 30 segundos; para grabaciones largas es obligatorio segmentar con VAD u otro mecanismo.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero el modelo hereda los sesgos del entrenamiento original de Whisper.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modo beam search no soporta TensorRT; para CUDA se debe usar FP16 con `CUDAExecutionProvider`; la cuantización INT8 puede degradar ligeramente la precisión frente a FP32.
- Idiomas de bajos recursos: aunque se listan 99 idiomas, la calidad en idiomas con poca representación en el entrenamiento de Whisper puede ser inferior; no se proporcionan métricas por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/whisper-base-onnx
- Modelo base original: https://huggingface.co/openai/whisper-base
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#openai-whisper-with-onnxruntime-export
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Versión anterior: https://huggingface.co/istupakov/whisper-base-onnx/tree/onnx-asr-v0.13
