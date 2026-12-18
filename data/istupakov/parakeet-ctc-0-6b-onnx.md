# istupakov/parakeet-ctc-0.6b-onnx

## Resumen

Parakeet CTC 0.6B ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet CTC 0.6B, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo original de NVIDIA emplea una arquitectura NeMo Conformer-CTC de aproximadamente 600 millones de parámetros y está especializado en transcripción de audio en inglés mediante un decodificador CTC.

La exportación a ONNX elimina la dependencia del stack NeMo y permite ejecutar la inferencia en múltiples backends (CPU, CUDA, TensorRT, WebGPU, MLX) con un consumo de recursos menor, lo que facilita su despliegue en producción y en entornos sin GPU dedicada. La versión actualizada en diciembre de 2026 incorpora mejoras de precisión en la transcripción, cuantización INT8 y soporte FP16 mixto.

Es relevante para desarrolladores que necesitan un sistema ASR en inglés de alta calidad, con licencia permisiva (CC-BY-4.0) y capacidad de procesar grabaciones largas (hasta 399 segundos por segmento) con detección de actividad de voz (VAD) integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-CTC (transformer convolucional con decodificador CTC) |
| Parametros totales | aproximadamente 600 millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo ASR); segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet CTC 0.6B, un modelo NeMo Conformer-CTC. La arquitectura Conformer combina bloques de atención multi-cabeza con convoluciones profundas, lo que le permite capturar tanto dependencias globales como patrones locales en la señal de audio. El decodificador CTC (Connectionist Temporal Classification) permite alinear secuencias de audio y texto sin necesidad de segmentación previa, simplificando el pipeline de transcripción.

La exportación a ONNX realizada por istupakov conserva la arquitectura y los pesos del modelo original de NVIDIA, pero los convierte a grafos ONNX optimizados para inferencia con `onnx-asr`. La versión de diciembre de 2026 incluye mejoras de precisión en la transcripción, cuantización INT8 para reducir el tamaño del modelo y acelerar la inferencia en CPU, y una exportación FP16 mixta que mantiene los tipos originales de entradas y salidas para inferencia en CUDA. No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens de audio utilizados ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a modelos ASR).

## Capacidades

- Transcripción automática de voz en inglés con decodificador CTC.
- Procesamiento de grabaciones largas: cada segmento puede alcanzar hasta 399 segundos.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir segmentos de habla y obtener marcas temporales de inicio y fin en segundos.
- Inferencia en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX (según la variante de exportación).
- Cuantización configurable: FP32 por defecto, INT8 recomendado para CPU, FP16 mixto para CUDA.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio generativo, etc.), al ser un modelo específico de ASR.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo puede procesar grabaciones largas segmentadas con VAD, generando transcripciones con marcas temporales de inicio y fin de cada intervención, lo que facilita la generación de actas y la búsqueda posterior en el texto.
- Subtitulado automático de vídeo en inglés: integrado en un pipeline de procesamiento de medios, el modelo transcribe la pista de audio y, combinado con las marcas temporales del VAD, permite alinear los subtítulos con el vídeo.
- Atención al cliente con análisis de llamadas: el modelo transcribe grabaciones de llamadas en inglés para su posterior análisis de sentimiento, extracción de entidades o cumplimiento normativo, aprovechando su licencia CC-BY-4.0 para uso comercial.
- Sistemas de búsqueda por voz: en aplicaciones de búsqueda o asistentes de voz en inglés, el modelo convierte la consulta hablada en texto para alimentar un motor de búsqueda o un sistema de recuperación de información.
- Documentación clínica o legal por dictado: transcripción de dictados en inglés en entornos profesionales donde se requiere precisión y la posibilidad de ejecutar el modelo en CPU (con cuantización INT8) sin depender de GPU dedicada.
- Investigación en procesamiento del habla: como modelo de referencia para experimentos de ASR en inglés, benchmarking de pipelines ONNX o comparación de backends de inferencia (CPU vs CUDA vs TensorRT).
- Despliegue en dispositivos sin GPU: gracias a la exportación ONNX con cuantización INT8 y soporte de WebGPU/MLX, el modelo puede ejecutarse en portátiles, navegadores o dispositivos Apple Silicon para transcripción local sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0.6B parámetros, en FP32 el modelo ocupa aproximadamente 2.4 GB, en FP16 unos 1.2 GB y en INT8 unos 0.6 GB (estimación basada en el número de parámetros, no en datos publicados).
- GPU recomendadas: no se especifican en la información disponible; el modelo soporta CUDA y TensorRT, por lo que es compatible con GPUs NVIDIA (A100, H100, RTX 4090, etc.) a través de `CUDAExecutionProvider`.
- Cabe en GPU consumer: sí, por tamaño (0.6B parámetros) es apto para GPUs consumer con suficiente VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: `onnx-asr` (librería principal), con backends CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos ASR ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet CTC 0.6B ONNX (este) | ~0.6B | segmentos de hasta 399 s | inglés | CC-BY-4.0 | ONNX |
| NVIDIA Parakeet CTC 0.6B (original) | ~0.6B | no disponible | inglés | CC-BY-4.0 | NeMo |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Al ser un modelo ASR, no tiene capacidades de generación de texto, razonamiento, código ni tool calling.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados, habla solapada o vocabulario especializado; no se han publicado métricas de WER en la información disponible.
- La longitud máxima por segmento es de 399 segundos; grabaciones más largas deben segmentarse, y la memoria disponible puede requerir segmentos más cortos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y respetar los términos de la licencia.
- La cuantización INT8 reduce el tamaño y acelera la inferencia en CPU, pero puede degradar ligeramente la precisión respecto a FP32.
- El soporte de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación y del backend configurado; no todas las combinaciones están disponibles.
- El repositorio ocupa 7.7 GB, lo que puede ser relevante para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-ctc-0.6b-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior del modelo: https://huggingface.co/istupakov/parakeet-ctc-0.6b-onnx/tree/onnx-asr-v0.13
