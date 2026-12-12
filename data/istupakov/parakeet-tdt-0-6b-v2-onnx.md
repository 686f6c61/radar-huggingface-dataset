# istupakov/parakeet-tdt-0.6b-v2-onnx

## Resumen

Parakeet TDT 0.6B v2 ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v2, realizada por el desarrollador independiente istupakov para su uso con la librería onnx-asr. El modelo original lo desarrolla NVIDIA y emplea una arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer), diseñada para transcribir audio en inglés con puntuación y capitalización automáticas.

La relevancia de esta ficha concreta reside en el formato: al estar exportado a ONNX, permite ejecutar inferencia en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del stack de NeMo/PyTorch, lo que simplifica el despliegue en producción y en entornos heterogéneos. Incluye una variante cuantizada a INT8 lista para usar y se integra con detección de actividad de voz (VAD) para transcribir grabaciones largas segmentando el audio.

El modelo base cuenta con aproximadamente 0,6 mil millones de parámetros y está orientado exclusivamente al inglés. La licencia CC-BY-4.0 permite uso comercial con atribución. Es una opción práctica para pipelines de transcripción que necesitan un equilibrio entre calidad y huella de cómputo moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decoder TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (aprox., segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (export pre-cuantizado) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 3,2 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | nvidia/parakeet-tdt-0.6b-v2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo Conformer, un transformer convolucional que combina capas de auto-atención con convoluciones para capturar dependencias locales y globales en la señal de audio. Sobre el encoder se sitúa un decoder de tipo TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, lo que permite un alineamiento eficiente y transcripción con puntuación y capitalización automáticas. Esta exportación es una conversión del checkpoint original de NVIDIA, por lo que las características de entrenamiento corresponden al modelo base nvidia/parakeet-tdt-0.6b-v2.

No se detallan en la información disponible el número de horas de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o ajuste fino específico. La model card únicamente indica que transcribe inglés con puntuación y capitalización automáticas y que la conversión a ONNX sigue la guía de NeMo para modelos Conformer/FastConformer/Parakeet.

## Capacidades

- Reconocimiento automático del habla en inglés con transcripción de audio a texto.
- Puntuación y capitalización automáticas en la salida.
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- Ejecución en múltiples backends mediante ONNX Runtime: CPU, CUDA, TensorRT, WebGPU y MLX (disponibilidad según variante de exportación).
- Variante cuantizada INT8 para reducir requisitos de memoria y acelerar inferencia.
- Integración con VAD (por ejemplo, Silero VAD) para segmentar audio largo y obtener marcas temporales de inicio y fin por segmento.
- API sencilla mediante la librería onnx-asr (`load_model`, `recognize`, `with_vad`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado en ASR.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo convierte audio en texto con puntuación automática; combinado con VAD se pueden obtener marcas temporales por intervención, útiles para actas y búsqueda posterior.
- Subtitulado automático de vídeo en inglés: la salida con puntuación y capitalización reduce el post-procesado necesario antes de generar ficheros de subtítulos.
- Atención al cliente y análisis de llamadas: transcripción de grabaciones para extraer texto indexable y alimentar sistemas de analítica o búsqueda, ejecutándose en CPU si no hay GPU disponible.
- Dictado y notas de voz: integración en aplicaciones de escritorio o móviles mediante ONNX Runtime (incluido WebGPU/MLX) para transcripción local sin enviar audio a la nube.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos anglófonos.
- Procesamiento por lotes de archivos de audio largos: el uso de VAD permite segmentar y transcribir horas de audio con marcas de tiempo por segmento, adecuado para archivos históricos o corpus de investigación.
- Despliegue en entornos con recursos limitados: la variante INT8 y la ejecución en CPU permiten servir ASR en servidores sin GPU o en dispositivos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 0,6 B de parámetros, la variante FP32 ocupa del orden de 2,4 GB de pesos y la INT8 alrededor de 0,6 GB, aunque el consumo real depende del backend y del tamaño de los lotes de audio.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría esperar buen rendimiento en GPUs de consumo como RTX 3060/4070/4090 y en GPUs de datacenter (A100, H100) mediante CUDA o TensorRT.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con suficiente memoria para los pesos (la variante INT8 reduce el requisito).
- Opciones de despliegue: onnx-asr con ONNX Runtime (CPU, CUDA, TensorRT, WebGPU, MLX). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| istupakov/parakeet-tdt-0.6b-v2-onnx (este) | ~0,6 B | en | ONNX (FP32/INT8) | CC-BY-4.0 | Export ONNX con onnx-asr, VAD integrado |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6 B | en | NeMo/PyTorch | CC-BY-4.0 | Modelo base original de NVIDIA |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no está pensado para otros idiomas.
- Es un modelo especializado en ASR: no realiza generación de texto libre, razonamiento, código ni tool calling.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario técnico poco frecuente; no se documentan tasas de error (WER) en la información disponible.
- No se documentan sesgos específicos; como todo sistema ASR entrenado con datos mayoritariamente de una variedad lingüística, puede presentar peor rendimiento en determinados acentos o dialectos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución correspondiente al modelo original de NVIDIA y a la exportación.
- El rendimiento y la disponibilidad de aceleración (CUDA, TensorRT, WebGPU, MLX) dependen de la variante de exportación y del backend de ONNX Runtime.
- Para audio largo es recomendable usar VAD; sin segmentación, la calidad y la gestión de memoria pueden degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr (instalación y aceleración por hardware): https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX para modelos NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
