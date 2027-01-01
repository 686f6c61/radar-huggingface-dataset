# alekshandru/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v3, publicada por el usuario alekshandru para su uso con la librería `onnx-asr`. El modelo original lo desarrolla NVIDIA y emplea una arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer), pensada para transcribir audio de forma precisa y con marcas de tiempo.

Resuelve la transcripción de voz en 25 idiomas europeos, incluyendo castellano, con puntuación y capitalización automáticas, sin necesidad de seleccionar el idioma manualmente. Al estar exportado a ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU, MLX y otros proveedores, lo que amplía su despliegue más allá del stack habitual de PyTorch/NeMo.

La relevancia práctica reside en que permite integrar un modelo ASR de 0,6 mil millones de parámetros en entornos de producción ligeros (CPU,边疆, GPU consumer o navegador) con cuantización INT8 y FP16, manteniendo el modelo base de NVIDIA bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer + decodificador TDT (Token-and-Duration Transducer) |
| Parámetros totales | 0,6 B (aproximado según el nombre del modelo base) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | segmentos de hasta 399 segundos por fragmento |
| Tipos de cuantización | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del modelo base NVIDIA `nvidia/parakeet-tdt-0.6b-v3`. La arquitectura se corresponde con NeMo Conformer combinada con un decodificador TDT, un tipo de transducer de secuencia que predice tokens y duraciones de emisión. El modelo procesa audio y devuelve transcripciones con puntuación y capitalización automáticas, sin selección manual de idioma.

Los datos concretos de entrenamiento (número de horas de audio, composición del dataset, uso de RLHF/DPO u otros refinamientos) no están disponibles en la información proporcionada. Sí se indica que la versión exportada recibió mejoras el 20 de diciembre de 2026 (mayor precisión de transcripción, cuantización INT8 mejorada y soporte FP16 mixto) y el 23 de diciembre de 2026 (corrección de una regresión de precisión INT8 en CPUs sin VNNI).

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, con detección automática de idioma (no permite selección manual).
- Puntuación y capitalización automáticas en la transcripción.
- Segmentos de audio de hasta 399 segundos; con VAD se pueden procesar grabaciones largas y obtener marcas de tiempo de inicio y fin en segundos.
- Integración opcional con Silero VAD para transcripción segmentada de audios largos.
- Ejecución en CPU, CUDA, TensorRT, WebGPU, MLX y otros proveedores de ejecución de ONNX.
- Cuantización INT8 recomendada para CPU y FP16 para CUDA.
- No dispone de otras capacidades (generación de texto, razonamiento, tool calling) propias de modelos de lenguaje.

## Casos de uso

- Transcripción de reuniones y llamadas: con el modelo y VAD de Silero se procesan grabaciones largas por segmentos, obteniendo texto con marcas de tiempo; es adecuado por su ventana de hasta 399 segundos por fragmento.
- Subtitulado de vídeo: la salida con puntuación y capitalización automática, junto con marcas de tiempo de los segmentos, facilita generar subtítulos en múltiples idiomas europeos.
- Atención al cliente con transcripción de llamadas: despliegue en CPU con cuantización INT8 para transcribir conversaciones telefónicas sin selección manual de idioma, útil en entornos multilingües.
- Dictado y notas de voz: integración en aplicaciones de escritorio o móvil mediante ONNX (WebGPU/MLX) para transcribir dictados del usuario en 25 idiomas.
- Análisis de contenido de audio a escala: ejecución en CPU con INT8 para procesar grandes volúmenes de grabaciones con coste bajo y sin GPU.
- Accesibilidad y búsqueda en archivos de audio: conversión de archivos de audio a texto buscable, segmentado con VAD, para indexar y consultar contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 4,6 GB (incluye los distintos formatos y precisiones del export ONNX).
- Inferencia en CPU con cuantización INT8: recomendada por la model card; no se especifica VRAM ni RAM exacta.
- Inferencia en CUDA con FP16 mixto: se soporta mediante `quantization="fp16"` y `CUDAExecutionProvider`; no se concretan GPUs recomendadas (A100, H100, RTX 4090, etc.).
- No se indica si cabe en GPUs consumer concretas.
- Opciones de despliegue: librería `onnx-asr` con proveedores CPU, CUDA, TensorRT, WebGPU y MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (este) | 0,6 B aprox. | segmentos de hasta 399 s | 25 europeos | CC-BY-4.0 | ONNX |
| NVIDIA Parakeet TDT 0.6B v3 (base) | 0,6 B aprox. | no disponible en la información | 25 europeos | no disponible en la información | NeMo (no disponible en la información) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No permite selección manual de idioma; la detección se realiza automáticamente.
- Solo cubre 25 idiomas europeos; otros idiomas no están soportados en la información proporcionada.
- Los segmentos de audio se limitan a 399 segundos; para grabaciones más largas es necesario segmentar o usar VAD.
- La memoria disponible puede obligar a usar segmentos más cortos que el límite de 399 s.
- Riesgo de errores de transcripción y sesgos propios del modelo base no cuantificado en la información disponible.
- La licencia CC-BY-4.0 exige atribución; conviene revisar los términos antes de uso comercial.
- Se documentó una regresión de precisión INT8 en CPUs sin VNNI, corregida el 23 de diciembre de 2026; verificar la versión del export utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/alekshandru/parakeet-tdt-0.6b-v3-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior del export: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/onnx-asr-v0.13
