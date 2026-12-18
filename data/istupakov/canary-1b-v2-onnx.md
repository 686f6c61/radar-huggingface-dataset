# istupakov/canary-1b-v2-onnx

## Resumen

Canary 1B v2 ONNX es la exportación a formato ONNX del modelo NVIDIA Canary 1B v2, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en la arquitectura NeMo Conformer AED (Attention Encoder-Decoder), con aproximadamente 1.000 millones de parámetros. Su función principal es transcribir audio en 25 idiomas europeos y traducir voz entre inglés y cada uno de los otros 24 idiomas.

La relevancia de esta variante radica en su empaquetado en ONNX, lo que permite ejecutar el modelo en CPU, GPU (CUDA, TensorRT), WebGPU y MLX sin depender del stack completo de NeMo. Incluye cuantizaciones INT8 (recomendada para CPU) y FP16 mixta (para GPU), además de un grafo opcional de alineamiento CTC para estimar marcas temporales de tokens en pasos de 80 ms. El repositorio ocupa 16,8 GB e incluye soporte para segmentos de audio de hasta 399 segundos y segmentación mediante VAD (Silero VAD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (encoder-decoder con atención) |
| Parametros totales | ~1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixta |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos de encoder, decoder y alineamiento CTC opcional) |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Canary 1B v2, un sistema NeMo Conformer AED que combina un encoder Conformer con un decoder autoregresivo con atención. La exportación a ONNX mantiene la misma arquitectura y pesos que el modelo original, pero reorganiza los grafos para su ejecución mediante `onnx-asr`. La versión de diciembre de 2026 añade caché KV en el decoder, cuantización INT8 mejorada y soporte FP16 mixto (FP16 en embeddings del encoder y en la caché KV del decoder).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta variante es el grafo opcional de alineamiento CTC, que estima fronteras de tokens en pasos de 80 ms para transcripciones con marcas temporales, sin necesidad de descargar un modelo distinto (comparte encoder y decoder con la variante estándar).

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Traducción automática del habla (AST) entre inglés y los otros 24 idiomas.
- Puntuación y capitalización automáticas, desactivables mediante `pnc=False`.
- Marcas temporales de tokens mediante grafo CTC opcional (pasos de 80 ms); no disponibles en modo traducción.
- Segmentación de audio largo mediante VAD (Silero VAD) con marcas de inicio y fin en segundos.
- Ejecución en CPU, CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Soporte de cuantización INT8 y FP16 mixta para reducir huella de memoria.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo transcribe audio en cualquiera de los 25 idiomas soportados y puede segmentar grabaciones largas mediante VAD, gestionando segmentos de hasta 399 segundos.
- Subtitulado automático con marcas temporales: usando la variante `nemo-canary-1b-v2-timestamps`, se obtienen fronteras de tokens en pasos de 80 ms, adecuadas para generar subtítulos sincronizados.
- Traducción de voz en atención al cliente: permite transcribir una llamada en español y traducirla al inglés (o viceversa) en una sola pasada, facilitando soporte multilingüe sin pipeline separado de ASR y MT.
- Procesamiento en el navegador o en dispositivos sin GPU: la exportación ONNX con cuantización INT8 y soporte WebGPU permite ejecutar ASR en entornos cliente o servidores sin acelerador dedicado.
- Pipelines de análisis de contenido audiovisual: integración en sistemas que indexan podcasts, vídeos o archivos de audio en varios idiomas europeos, con la ventaja de una licencia CC-BY-4.0 permisiva para uso comercial.
- Sistemas de accesibilidad en tiempo real: transcripción de audio en aplicaciones de asistencia para personas con discapacidad auditiva, aprovechando la ejecución en CPU con INT8 para despliegue en hardware modesto.
- Archivo y documentación de entrevistas: transcripción de grabaciones largas con segmentación VAD y salida con puntuación y capitalización para generar actas o informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 16,8 GB, pero cada variante de cuantización (FP32, INT8, FP16) tiene un tamaño menor que no se detalla en la información proporcionada.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte para CUDA, TensorRT, WebGPU y MLX, con FP16 mixta recomendada para GPU.
- Cabe en GPU consumer: no disponible; la cuantización INT8 está recomendada para CPU, lo que sugiere que el modelo puede ejecutarse sin GPU dedicada.
- Opciones de despliegue: librería `onnx-asr` (con extras `cpu`, `hub`), proveedores de ejecución CUDA, TensorRT, WebGPU y MLX; VAD opcional mediante Silero VAD.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 1B v2 ONNX (este) | ~1B | segmentos hasta 399 s | 25 europeos | CC-BY-4.0 | ONNX |
| NVIDIA Canary 1B v2 | ~1B | no disponible | 25 europeos | CC-BY-4.0 | NeMo/checkpoint |
| Whisper large-v3 | ~1,55B | 30 s por ventana | ~99 | MIT | múltiples (incl. ONNX) |
| SeamlessM4T v2 | no disponible | no disponible | ~100 | CC-BY-NC-4.0 | múltiples |

La comparativa se limita a los datos disponibles; no se han proporcionado métricas de rendimiento que permitan comparar calidad entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; como todo modelo ASR generativo, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto: cada segmento puede tener hasta 399 segundos, pero la memoria disponible puede obligar a segmentos más cortos; el decoder puede alcanzar su límite de tokens antes de terminar el segmento.
- La traducción no devuelve marcas temporales de tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir los términos de atribución.
- La versión FP16 y las marcas temporales requieren `onnx-asr >= 0.14.0`.
- El modelo cubre únicamente 25 idiomas europeos; no soporta otros idiomas.
- La disponibilidad de aceleración por hardware depende de la variante de exportación y del proveedor de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-1b-v2-onnx
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de conversión: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Versión anterior: https://huggingface.co/istupakov/canary-1b-v2-onnx/tree/onnx-asr-v0.13
