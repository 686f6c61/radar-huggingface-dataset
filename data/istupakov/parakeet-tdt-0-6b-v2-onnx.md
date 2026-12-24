# istupakov/parakeet-tdt-0.6b-v2-onnx

## Resumen

Parakeet TDT 0.6B v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v2, realizada por el desarrollador istupakov para su uso con la librería onnx-asr. Resuelve la transcripción de audio en inglés con puntuación y capitalización automáticas, y su relevancia radica en que permite ejecutar un modelo ASR de calidad estado del arte en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del stack de NeMo.

El modelo base emplea una arquitectura NeMo Conformer-TDT (Token-and-Duration Transducer) con aproximadamente 600 millones de parámetros. La exportación ofrece variantes FP32, FP16 mixta e INT8, lo que reduce el tamaño y facilita el despliegue en entornos con recursos limitados. El repositorio ocupa 8,4 GB e incluye todas las variantes de precisión.

La versión actualizada el 23 de diciembre de 2026 corrige una regresión de precisión en INT8 sobre CPUs sin instrucciones VNNI, y la del 20 de diciembre de 2026 mejoró la precisión de transcripción y añadió soporte de FP16 mixto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32, FP16 (mixta), INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (safetensors no disponible; repo de 8,4 GB con variantes ONNX) |

## Arquitectura y entrenamiento

El modelo subyacente es un Conformer con decodificador TDT (Token-and-Duration Transducer), una variante del transducer que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso de decodificación y mejora la eficiencia frente a CTC o transducers clásicos. La exportación a ONNX conserva esta arquitectura y la hace ejecutable mediante onnx-asr con distintos execution providers (CPU, CUDA, TensorRT, WebGPU, MLX).

Los datos de entrenamiento del modelo base no están detallados en la información disponible; se trata de una exportación del checkpoint nvidia/parakeet-tdt-0.6b-v2, por lo que el entrenamiento, la composición del dataset y si hubo RLHF/DPO corresponden al modelo original de NVIDIA y no se especifican aquí. La innovación técnica destacable de esta ficha es la cuantización INT8 optimizada para CPU (con corrección específica para CPUs sin VNNI) y la exportación FP16 mixta que mantiene entradas y salidas en sus tipos originales para inferencia en CUDA.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y capitalización automáticas.
- Procesamiento de segmentos de audio de hasta 399 segundos por segmento.
- Integración con VAD (por ejemplo, Silero VAD) para transcribir grabaciones largas y obtener marcas de inicio y fin en segundos.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX (disponibilidad según variante de exportación).
- Cuantización seleccionable (FP32, FP16, INT8) para equilibrar tamaño y precisión.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo procesa segmentos de hasta 399 segundos y, combinado con Silero VAD, permite transcribir grabaciones largas con marcas temporales de inicio y fin por segmento.
- Subtitulado y generación de actas: la puntuación y capitalización automáticas reducen el postprocesado necesario para producir texto legible a partir de audio en inglés.
- Atención al cliente con análisis de llamadas: la inferencia en CPU con INT8 permite desplegar transcripción en servidores sin GPU y analizar grabaciones de soporte a posteriori.
- Pipelines de accesibilidad: integración en aplicaciones que convierten voz en texto en tiempo casi real usando WebGPU o MLX en dispositivos locales.
- Procesamiento por lotes de archivos de audio: la exportación ONNX con onnx-asr facilita ejecutar transcripciones masivas en entornos contenedorizados sin dependencias de NeMo.
- Investigación en ASR: sirve como referencia reproducible para comparar cuantizaciones (FP32 frente a FP16 e INT8) y backends de ejecución sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de ~0,6B parámetros en FP32 ocupa aproximadamente 2,4 GB de pesos, en FP16 unos 1,2 GB y en INT8 unos 0,6 GB, a lo que se suman los buffers de inferencia.
- GPU recomendadas: no especificadas en la información disponible; la exportación soporta CUDAExecutionProvider y TensorRT, por lo que es compatible con GPU NVIDIA (A100, H100, RTX 4090 y similares) según el provider configurado.
- Consumer GPU: cabe en GPU de consumo por tamaño de pesos, aunque no hay lista oficial de modelos validados.
- Opciones de despliegue: onnx-asr (CPU, CUDA, TensorRT, WebGPU, MLX), con instalación `pip install "onnx-asr[cpu,hub]"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6B | Segmentos de hasta 399 s | Ingles | CC-BY-4.0 | Hugging Face, onnx-asr |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | no disponible | Ingles | no disponible | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos ASR (por ejemplo, Whisper o similares) no está respaldada por datos en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas.
- Es un modelo ASR puro: no genera texto libre, no razona ni ejecuta herramientas.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de voces; no hay métricas publicadas en la información disponible.
- Los segmentos están limitados a 399 segundos; grabaciones más largas requieren segmentación o VAD.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y al modelo base.
- La cuantización INT8 puede degradar la precisión en CPUs sin VNNI; la versión del 23 de diciembre de 2026 corrige una regresión concreta, pero conviene validar en el hardware objetivo.
- El tamaño del repositorio (8,4 GB) incluye todas las variantes; descargar solo la precisión necesaria reduce el consumo de disco.
- No se documentan requisitos de memoria para segmentos de 399 segundos; la memoria disponible puede obligar a usar segmentos más cortos.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior (onnx-asr-v0.13): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx/tree/onnx-asr-v0.13
