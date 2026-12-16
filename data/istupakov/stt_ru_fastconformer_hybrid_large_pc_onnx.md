# istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx

## Resumen

`istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx` es la exportación a ONNX del modelo NVIDIA FastConformer-Hybrid Large para reconocimiento automático del habla (ASR) en ruso, publicada por el desarrollador istupakov dentro del ecosistema `onnx-asr`. El modelo original es `nvidia/stt_ru_fastconformer_hybrid_large_pc`, y esta versión lo reempaqueta en formato ONNX con variantes de precisión FP32, FP16 e INT8, además de dos cabezas de decodificación: CTC y RNN-T.

Resuelve la transcripción de audio en ruso con puntuación y mayúsculas automáticas, y su relevancia radica en que permite desplegar un modelo ASR de calidad de producción sin depender del stack de NeMo, usando ONNX Runtime con aceleración por CPU, CUDA, TensorRT, WebGPU o MLX. La actualización de diciembre de 2026 mejora la transcripción por lotes y la precisión en INT8, y añade soporte FP16 mixto para inferencia en CUDA.

El repositorio ocupa 2,9 GB e incluye los pesos exportados de un modelo FastConformer-Hybrid Large, con segmentos de audio de hasta 399 segundos por tramo y soporte opcional de VAD (Silero VAD) para grabaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Hybrid (NeMo Conformer), con cabezas CTC y RNN-T |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (audio: segmentos de hasta 399 segundos) |
| Tipos de cuantizacion | FP32 (por defecto), FP16 (mixto), INT8 |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (variantes CTC y RNN-T) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-Hybrid de NVIDIA, una arquitectura Conformer (convolución + atención) optimizada para ASR que combina dos cabezas de decodificación: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). La exportación a ONNX conserva ambas ramas, de modo que el usuario puede elegir el decodificador según sus necesidades de latencia y precisión. El checkpoint original se exporta por defecto con la rama RNN-T; la rama CTC debe seleccionarse explícitamente durante la conversión.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta exportación no documenta el proceso de entrenamiento, solo el de conversión a ONNX. La innovación técnica destacable de esta versión es el pipeline de exportación con `onnx-asr`, que permite cuantización INT8 para CPU, FP16 mixto para CUDA y despliegue en múltiples proveedores de ejecución (CUDA, TensorRT, WebGPU, MLX).

## Capacidades

- Reconocimiento automático del habla en ruso con puntuación y mayúsculas automáticas.
- Dos modos de decodificación: CTC (más rápido, menor uso de memoria) y RNN-T (mayor precisión).
- Transcripción de grabaciones largas mediante segmentación de hasta 399 segundos por tramo.
- Integración con VAD (Silero VAD) para detectar segmentos de voz y obtener marcas temporales de inicio y fin en segundos.
- Inferencia por lotes mejorada en la versión de diciembre de 2026.
- Ejecución en CPU, CUDA, TensorRT, WebGPU y MLX según la variante y el proveedor disponibles.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo procesa segmentos de hasta 399 segundos y, combinado con Silero VAD, devuelve marcas temporales por intervención, lo que permite generar actas con hablantes separados por segmento.
- Subtitulado automático de vídeo en ruso: la salida con puntuación y mayúsculas reduce el postprocesado necesario para generar subtítulos listos para publicar.
- Atención al cliente y análisis de calidad: transcripción de grabaciones de call center en ruso para alimentar sistemas de análisis de sentimiento o cumplimiento, ejecutándose en CPU con cuantización INT8 sin necesidad de GPU.
- Búsqueda y indexación de archivos de audio: transcripción masiva por lotes de archivos de audio en ruso para construir índices de texto buscable en archivos históricos o repositorios de podcast.
- Sistemas embebidos y edge: la variante INT8 y la exportación ONNX permiten desplegar el modelo en dispositivos sin GPU o con GPU de consumo, usando ONNX Runtime con WebGPU o CPU.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde el ruso es el idioma principal, aprovechando la decodificación CTC para menor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,9 GB en FP32, y la variante INT8 reduce el tamaño y se recomienda para CPU.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte para CUDA y TensorRT, lo que abarca GPUs NVIDIA desde consumer hasta datacenter (A100, H100, RTX 4090, etc.) sin cifras publicadas.
- Cabe en GPU de consumo: sí, en principio cualquier GPU NVIDIA con soporte CUDA y memoria suficiente para los pesos en FP16 o INT8; no se publican requisitos mínimos exactos.
- Opciones de despliegue: `onnx-asr` (con proveedores CPU, CUDA, TensorRT, WebGPU, MLX), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput: no disponibles; la model card solo indica que la actualización de diciembre de 2026 mejora la transcripción por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx | no disponible | segmentos de hasta 399 s | ru | CC-BY-4.0 | ONNX |
| nvidia/stt_ru_fastconformer_hybrid_large_pc | no disponible | no disponible | ru | no disponible | NeMo (checkpoint original) |
| Whisper large-v3 (OpenAI) | no disponible | 30 s por ventana | multilingüe | MIT | safetensors, GGUF, ONNX (comunidad) |

El modelo comparado más directo es el checkpoint original de NVIDIA, del que esta exportación deriva y que requiere el stack de NeMo para su ejecución. Frente a Whisper large-v3, este modelo está especializado únicamente en ruso y ofrece segmentos de audio mucho más largos (399 s frente a 30 s por ventana), aunque no se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no es un modelo multilingüe.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está verificado en esta ficha.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico no visto en entrenamiento; no hay datos publicados sobre tasas de error (WER).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y mantener la licencia en obras derivadas.
- La segmentación de audio está limitada a 399 segundos por tramo; grabaciones más largas requieren VAD o segmentación manual, y la memoria disponible puede obligar a tramos más cortos.
- La rama RNN-T es la exportada por defecto en el checkpoint original; usar CTC requiere seleccionarla explícitamente en la conversión.
- El soporte de aceleración depende de la variante y del proveedor de ejecución disponible; no todas las combinaciones (WebGPU, MLX, TensorRT) están garantizadas para todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx
- Modelo base: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
