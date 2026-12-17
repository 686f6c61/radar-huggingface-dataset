# istupakov/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por el equipo de Sber (ai-sage) y convertido por el usuario istupakov para su uso con la librería onnx-asr. El modelo transcribe voz a texto en 21 idiomas, con especial énfasis en ruso, inglés y lenguas de la Comunidad de Estados Independientes (kazajo, kirguís, uzbeko, tártaro, bashkir, etc.), además de varios idiomas europeos como español, francés, alemán, italiano, neerlandés, polaco y portugués.

La arquitectura subyacente es un modelo RNN-T (Recurrent Neural Network Transducer) con un encoder compartido entre dos cabezas de decodificación: una cabeza "raw" que produce transcripción literal y una cabeza "E2E" que añade capitalización, puntuación y normalización de texto. La exportación ONNX permite ejecutar inferencia en CPU, CUDA, TensorRT, WebGPU o MLX sin depender de PyTorch, lo que facilita el despliegue en producción y en entornos con recursos limitados.

Es relevante ahora porque ofrece una alternativa open source (licencia MIT) para transcripción multilingüe con soporte de cuantización INT8 y FP16, segmentación de grabaciones largas de hasta 400 segundos por segmento y detección de actividad de voz (VAD) integrada, todo ello con un pipeline sencillo mediante la librería onnx-asr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Recurrent Neural Network Transducer) con encoder compartido y dos cabezas (raw y E2E) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 (mixed FP16 para CUDA) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un RNN-T, una arquitectura de reconocimiento del habla que combina un encoder acústico con un predictor y una red conjunta para decodificar secuencias de tokens de forma autorregresiva. En esta versión multilingüe, el encoder es compartido entre dos cabezas de decodificación: la cabeza "raw" (`gigaam-multilingual-v2-rnnt`) produce la transcripción sin procesar, mientras que la cabeza "E2E" (`gigaam-multilingual-v2-e2e-rnnt`) añade capitalización, puntuación y normalización de texto directamente en la salida. El modelo base es `ai-sage/GigaAM-Multilingual-v2`, desarrollado por Sber.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta exportación no incluye esos datos; únicamente documenta el proceso de conversión a ONNX y las opciones de cuantización. La innovación técnica destacable de esta exportación es la posibilidad de ejecutar inferencia con distintos backends (CPU, CUDA, TensorRT, WebGPU, MLX) y la reducción de memoria en TensorRT para grabaciones largas mediante FP16 mixto, además del soporte de VAD (Silero VAD) para segmentar audio y obtener marcas temporales.

## Capacidades

- Transcripción de voz a texto en 21 idiomas, con selección automática de idioma o especificación manual (un código o combinación con guion, por ejemplo `ru-en`).
- Dos variantes de salida: raw (texto literal) y E2E (con capitalización, puntuación y normalización).
- Detección de actividad de voz (VAD) integrada mediante Silero VAD para segmentar grabaciones largas y obtener timestamps de inicio y fin.
- Procesamiento de segmentos de audio de hasta 400 segundos de duración (la memoria disponible puede requerir segmentos más cortos).
- Cuantización INT8 para CPU y FP16 mixto para CUDA/TensorRT.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU, MLX.
- Alias de idioma: `kz` equivale a kazajo (`kk`).
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo puede procesar audio en ruso, inglés, español y otros idiomas con selección automática de idioma, y con VAD segmentar la grabación para obtener marcas temporales por intervención.
- Subtitulado automático de vídeo: la variante E2E genera texto con puntuación y capitalización, adecuada para subtítulos listos para publicar sin postprocesado extenso.
- Atención al cliente por voz: integración en pipelines de ASR para transcribir llamadas en tiempo real o diferido, con cuantización INT8 para reducir coste en CPU.
- Archivado y búsqueda de audio: transcripción de grabaciones largas (hasta 400 s por segmento) para indexar contenido y permitir búsqueda textual sobre audio histórico.
- Aplicaciones en dispositivos edge: la exportación ONNX con backend WebGPU o MLX permite ejecutar ASR en navegador o en hardware Apple sin dependencias de PyTorch.
- Investigación lingüística en lenguas de la CEI: cobertura de kazajo, kirguís, uzbeko, tártaro, bashkir, georgiano, armenio y otras lenguas menos representadas en modelos ASR comerciales.
- Pipelines de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos con requisitos de licencia permisiva (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 9,4 GB, lo que incluye múltiples variantes de cuantización. La cuantización INT8 reduce el tamaño y se recomienda para CPU; FP16 mixto reduce el uso de memoria en CUDA/TensorRT.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte para CUDA, TensorRT 10, WebGPU y MLX.
- Cabe en GPU consumer: no disponible como dato explícito, pero la existencia de exportaciones INT8 y FP16 sugiere viabilidad en GPUs con memoria moderada; no se confirma qué modelos concretos.
- Opciones de despliegue: onnx-asr (librería principal), con proveedores CPU, CUDAExecutionProvider, TensorrtExecutionProvider, WebGPU y MLX. Instalación mediante `pip install "onnx-asr[cpu,hub]"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas como Whisper, Wav2Vec 2.0 o MMS. A continuación se indica únicamente lo que se conoce de este modelo frente a categorías genéricas:

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX | no disponible | segmentos hasta 400 s | 21 | MIT | ONNX |
| Whisper (referencia genérica) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se han proporcionado datos suficientes para completar una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación en ASR: no se documenta en la model card; en modelos RNN-T existe riesgo de transcripciones erróneas en audio ruidoso o con acentos no representados.
- Limitación de contexto: los segmentos de audio están limitados a 400 segundos; grabaciones más largas requieren segmentación con VAD o división manual.
- Limitación de idioma: aunque cubre 21 idiomas, el énfasis está en ruso y lenguas de la CEI; el rendimiento en español, francés o alemán no está cuantificado en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base `ai-sage/GigaAM-Multilingual-v2` por si hubiera condiciones adicionales.
- Caveat de producción: la selección de idioma se aplica a todo el lote (`one setting applies to the whole batch`), lo que impide mezclar idiomas dentro de un mismo batch sin procesarlos por separado.
- La cuantización INT8 puede degradar la precisión respecto a FP32; no se documentan métricas de degradación.
- El soporte de TensorRT 10 requiere configurar `trt_fp16_enable=True` para reducir memoria en grabaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
- Versión anterior del repositorio: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx/tree/onnx-asr-v0.13
