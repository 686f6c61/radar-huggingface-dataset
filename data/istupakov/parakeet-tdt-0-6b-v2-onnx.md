# istupakov/parakeet-tdt-0.6b-v2-onnx

## Resumen

Parakeet TDT 0.6B v2 ONNX es una exportación a formato ONNX del modelo NVIDIA Parakeet TDT 0.6B v2, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en arquitectura NeMo Conformer-TDT con 0,6 mil millones de parámetros, especializado en transcripción de inglés con puntuación y capitalización automáticas.

El modelo resuelve la necesidad de ejecutar transcripción de voz de alta calidad en entornos donde no se dispone de GPU NVIDIA o donde se prefiere un runtime ligero basado en ONNX Runtime, incluyendo CPU, CUDA, TensorRT, WebGPU y MLX. La exportación ofrece variantes en FP32, FP16 mixto e INT8, lo que permite ajustar el equilibrio entre precisión y consumo de memoria según el hardware disponible.

Su relevancia actual radica en que facilita el despliegue de un modelo ASR de referencia (Parakeet TDT 0.6B v2) fuera del ecosistema NeMo, con soporte para segmentos de hasta 399 segundos y detección de actividad de voz (VAD) para grabaciones largas. La versión actualizada en diciembre de 2026 mejora la precisión de transcripción e incorpora cuantización INT8 y soporte FP16 mixto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Transducer) exportado a ONNX |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32 (por defecto), FP16 mixto, INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Libreria | onnx-asr |
| Tamano del repositorio | 7,7 GB |
| Modelo base | nvidia/parakeet-tdt-0.6b-v2 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet TDT 0.6B v2, un modelo de reconocimiento automático del habla basado en la arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer). La arquitectura Conformer combina capas de atención multi-cabeza con convoluciones, lo que permite capturar dependencias locales y globales en la señal de audio. El decodificador TDT predice conjuntamente tokens y duraciones, lo que acelera la decodificación frente a transducers convencionales.

La exportación a ONNX realizada por istupakov no modifica los pesos del modelo original, sino que convierte el checkpoint de NeMo a grafos ONNX ejecutables con ONNX Runtime. La versión de diciembre de 2026 incorpora una exportación FP16 mixta que mantiene las entradas y salidas en sus tipos originales, además de una cuantización INT8 mejorada. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens de audio procesados ni si se aplicaron técnicas de RLHF o ajuste fino supervisado en el modelo base.

## Capacidades

- Transcripcion de voz en ingles con puntuacion y capitalizacion automaticas.
- Procesamiento de segmentos de audio de hasta 399 segundos de duracion.
- Integracion con modelos VAD (por ejemplo, Silero VAD) para transcribir grabaciones largas y obtener marcas temporales de inicio y fin de cada segmento.
- Ejecucion en multiples backends mediante ONNX Runtime: CPU, CUDA, TensorRT, WebGPU y MLX.
- Soporte de cuantizacion FP32, FP16 mixto e INT8 para adaptar el modelo al hardware disponible.
- No se mencionan capacidades de traduccion, multilingue, tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo puede procesar grabaciones de hasta 399 segundos por segmento y, combinado con Silero VAD, dividir automaticamente audio largo en fragmentos con marcas temporales, lo que facilita la generacion de actas con timestamps.
- Subtitulado de video en ingles: la puntuacion y capitalizacion automaticas reducen el postprocesado necesario para generar subtitulos legibles a partir de pistas de audio.
- Atencion al cliente con analitica de voz: al ejecutarse en CPU mediante ONNX Runtime con cuantizacion INT8, permite transcribir llamadas en servidores sin GPU dedicada para alimentar sistemas de analisis de calidad o busqueda en grabaciones.
- Aplicaciones de escritorio y navegador: el soporte de WebGPU y MLX habilita la transcripcion local en clientes sin enviar audio a la nube, util en escenarios de privacidad.
- Pipelines de accesibilidad: integracion en herramientas que convierten voz a texto en tiempo casi real para personas con discapacidad auditiva, aprovechando la baja latencia de la decodificacion TDT.
- Procesamiento por lotes de archivos de audio: la exportacion ONNX permite desplegar el modelo con ONNX Runtime en contenedores ligeros para transcribir grandes volumenes de grabaciones en ingles sin depender del stack NeMo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo tiene 0,6B parametros, por lo que en FP32 ocuparia aproximadamente 2,4 GB de pesos, en FP16 unos 1,2 GB y en INT8 unos 0,6 GB, sin contar activaciones ni buffers de runtime.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte para CUDA, TensorRT, WebGPU y MLX, lo que cubre GPUs NVIDIA, Apple Silicon y aceleracion en navegador.
- Cabe en GPU de consumo: si, dado el tamano de 0,6B parametros y las variantes FP16 e INT8; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, WebGPU, MLX) a traves de la libreria `onnx-asr`; instalacion con `pip install "onnx-asr[cpu,hub]"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/parakeet-tdt-0.6b-v2-onnx | 0,6B | Segmentos de hasta 399 s | Ingles | CC-BY-4.0 | ONNX |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6B | no disponible | Ingles | no disponible en la informacion | NeMo |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base de NVIDIA, del que esta exportacion deriva directamente. No se dispone en la informacion proporcionada de datos de rendimiento ni de otros modelos ASR comparables con especificaciones verificables.

## Limitaciones y advertencias

- Solo soporta ingles; no se menciona capacidad multilingue.
- La duracion maxima por segmento es de 399 segundos; grabaciones mas largas requieren segmentacion previa o el uso de VAD.
- La memoria disponible puede obligar a usar segmentos mas cortos que el maximo teorico.
- El modelo base es de NVIDIA y esta exportacion es un trabajo de terceros (istupakov); la licencia CC-BY-4.0 exige atribucion en usos derivados.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en acentos o audio ruidoso.
- Al ser una exportacion ONNX, el rendimiento depende del proveedor de ejecucion seleccionado (CPU, CUDA, TensorRT, WebGPU, MLX) y de la cuantizacion aplicada.
- No se detallan requisitos minimos de hardware ni metricas de latencia para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentacion de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guia de instalacion y aceleracion por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guia de conversion desde NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Version anterior del repositorio: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx/tree/onnx-asr-v0.13
