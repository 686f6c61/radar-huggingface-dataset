# istupakov/canary-1b-v2-onnx

## Resumen

Canary 1B v2 ONNX es la exportación a formato ONNX del modelo NVIDIA Canary 1B v2, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en la arquitectura NeMo Conformer AED (Attention Encoder-Decoder), con aproximadamente 1.000 millones de parámetros. Su función principal es transcribir audio en 25 idiomas europeos y traducir voz entre el inglés y los otros 24 idiomas del conjunto.

La relevancia de esta variante radica en que permite ejecutar el modelo sin depender del stack de NVIDIA NeMo ni de PyTorch, mediante ONNX Runtime, lo que facilita el despliegue en CPU, CUDA, TensorRT, WebGPU y MLX. Incluye cuantizaciones FP32, INT8 y FP16 mixta, además de un grafo opcional de alineamiento CTC para obtener marcas temporales de tokens en pasos de 80 ms. El repositorio ocupa 18,6 GB e incluye los distintos grafos y precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (encoder Conformer + decoder autoregresivo) |
| Parametros totales | ~1.000 millones (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32, INT8, FP16 mixto |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Libreria de inferencia | onnx-asr (>= 0.14.0 para FP16 y timestamps) |
| Modelo base | nvidia/canary-1b-v2 |
| Tamano del repositorio | 18,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Canary 1B v2 de NVIDIA, emplea una arquitectura NeMo Conformer AED: un encoder Conformer que procesa el audio y un decoder autoregresivo que genera los tokens de texto, ya sea en el idioma de origen (transcripción) o en un idioma destino (traducción). La exportación a ONNX mantiene esta estructura y añade un grafo opcional de alineamiento CTC que estima las fronteras temporales de cada token en pasos de 80 ms.

La exportación de istupakov introduce mejoras de despliegue: caché KV en el decoder, soporte de FP16 mixto (FP16 en embeddings del encoder y en la caché KV del decoder) y cuantización INT8 optimizada, con una corrección en diciembre de 2026 para CPUs sin instrucciones VNNI. Los detalles concretos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos.
- Traducción automática del habla entre inglés y los otros 24 idiomas del conjunto.
- Control opcional de puntuación y mayúsculas mediante el parámetro `pnc=False`.
- Marcas temporales de tokens mediante el grafo de alineamiento CTC opcional (solo en transcripción, no en traducción).
- Segmentación de audio largo mediante integración con Silero VAD (`onnx_asr.load_vad("silero-vad")`).
- Procesamiento de segmentos de hasta 399 segundos de duración.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX.
- Soporte de cuantización INT8 y FP16 mixto para reducir huella de memoria y latencia.
- No dispone de capacidades de visión, audio generativo ni tool calling; es un modelo exclusivamente ASR/AST.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa segmentos de hasta 399 segundos y, combinado con Silero VAD, puede dividir grabaciones largas en intervenciones con marcas de inicio y fin en segundos, lo que facilita la generación de actas con hablantes segmentados.
- Subtitulado automático multilingüe: con el grafo de timestamps CTC se obtienen fronteras de token en pasos de 80 ms, adecuadas para generar subtítulos SRT en cualquiera de los 25 idiomas soportados.
- Traducción de voz en atención al cliente: el modo de traducción permite convertir audio en inglés a texto en francés, alemán, español u otro idioma del conjunto, y viceversa, integrándose en flujos de soporte multilingüe.
- Despliegue en dispositivos sin GPU: la cuantización INT8 y la ejecución vía ONNX Runtime en CPU permiten transcribir audio en portátiles o servidores sin acelerador, con un modelo de ~1.000 millones de parámetros.
- Pipelines de análisis de contenido audiovisual: la exportación ONNX se integra en servicios escritos en Python sin necesidad de instalar PyTorch ni NeMo, reduciendo el tamaño de las imágenes de contenedor.
- Investigación en ASR multilingüe: al estar bajo CC-BY-4.0 y en formato ONNX, sirve como referencia reproducible para comparar precisiones entre FP32, INT8 y FP16 en distintos hardware.
- Transcripción en navegador o en Apple Silicon: el soporte de WebGPU y MLX permite ejecutar el modelo en entornos cliente o en equipos con chip Apple, algo inviable con el stack original de NeMo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1.000 millones de parámetros, FP32 ronda los 4 GB de pesos, INT8 aproximadamente 1 GB y FP16 mixto alrededor de 2 GB, sin contar activaciones ni caché KV.
- GPU recomendadas: no se especifican modelos concretos en la información; la librería soporta CUDA y TensorRT, por lo que son aplicables GPUs NVIDIA con esos backends.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4-8 GB de VRAM en INT8 o FP16 mixto, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: `onnx-asr` con ejecución en CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 1B v2 ONNX (este) | ~1.000 M | Segmentos hasta 399 s | 25 europeos | CC-BY-4.0 | ONNX |
| nvidia/canary-1b-v2 | ~1.000 M | Segmentos hasta 399 s | 25 europeos | CC-BY-4.0 | NeMo/PyTorch |
| Whisper large-v3 | ~1.550 M | Segmentos de 30 s | ~99 | MIT | PyTorch, ONNX, GGUF |
| Whisper large-v3-turbo | ~809 M | Segmentos de 30 s | ~99 | MIT | PyTorch, ONNX, GGUF |

La diferencia clave frente al modelo base es el formato: la variante ONNX elimina la dependencia de NeMo y PyTorch. Frente a Whisper, Canary cubre menos idiomas pero soporta segmentos mucho más largos (399 s frente a 30 s) y ofrece traducción de voz integrada entre inglés y los 24 idiomas europeos.

## Limitaciones y advertencias

- Cobertura lingüística restringida a 25 idiomas europeos; no soporta idiomas asiáticos, africanos ni otros fuera de ese conjunto.
- La traducción solo funciona entre inglés y los otros 24 idiomas; no hay traducción directa entre dos idiomas no ingleses.
- Los timestamps de tokens solo están disponibles en transcripción, no en traducción.
- La duración máxima de segmento es de 399 segundos; grabaciones más largas requieren segmentación previa o VAD.
- El decoder puede alcanzar su límite de tokens antes de terminar el segmento, lo que puede truncar transcripciones.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo teórico.
- La cuantización INT8 requirió una corrección específica para CPUs sin VNNI; en hardware muy antiguo conviene validar la precisión.
- FP16 y timestamps requieren `onnx-asr >= 0.14.0`.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no es una licencia permisiva sin condiciones.
- No se han publicado benchmarks en la información disponible, por lo que la calidad comparativa debe validarse empíricamente.
- Riesgo de alucinación inherente a modelos generativos de ASR/AST, especialmente en audio con ruido o acentos no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-1b-v2-onnx
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de conversión de Canary: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Versión anterior: https://huggingface.co/istupakov/canary-1b-v2-onnx/tree/onnx-asr-v0.13
