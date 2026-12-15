# istupakov/canary-180m-flash-onnx

## Resumen

Canary 180M Flash ONNX es la exportación a formato ONNX del modelo NVIDIA Canary 180M Flash, realizada por el desarrollador istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en la arquitectura NeMo Conformer con decodificación AED (Attention Encoder-Decoder). Con 180 millones de parámetros, está diseñado para ser ligero y ejecutable en CPU, lo que lo hace adecuado para entornos con recursos limitados.

El modelo transcribe audio en inglés, francés, alemán y español, y además traduce voz entre el inglés y cada uno de los otros tres idiomas. Su relevancia actual radica en que ofrece una alternativa de código abierto (licencia CC-BY-4.0) para pipelines de ASR multilingüe que pueden desplegarse sin GPU dedicada, con soporte para aceleración por hardware opcional (CUDA, TensorRT, WebGPU, MLX) y cuantización INT8 pre-calculada.

La exportación ONNX facilita la integración en aplicaciones de producción mediante la librería onnx-asr, con soporte para detección de actividad de voz (VAD) y procesamiento de grabaciones largas de hasta casi 400 segundos por segmento a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (Attention Encoder-Decoder) |
| Parametros totales | 180 millones (modelo base NVIDIA Canary 180M Flash) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6.399.999 muestras a 16 kHz por segmento (aproximadamente 400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | Ingles, frances, aleman, espanol |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NeMo Conformer AED de NVIDIA, un modelo encoder-decoder con mecanismos de atención que combina capas convolucionales y de auto-atención. La exportación a ONNX conserva la arquitectura del checkpoint original de NVIDIA Canary 180M Flash, pero convierte los pesos a formato ONNX para su ejecución con onnx-asr. El modelo incluye un encoder que procesa la señal de audio y un decoder autorregresivo que genera la transcripción o traducción.

No se dispone de información detallada sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada. El modelo base es NVIDIA Canary 180M Flash, cuyo entrenamiento fue realizado por NVIDIA, pero los detalles específicos no están disponibles en la información consultada. La exportación ONNX incluye una variante cuantizada a INT8 que reduce el tamaño y acelera la inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, francés, alemán y español.
- Traducción automática del habla (AST) entre inglés y cada uno de los otros tres idiomas (inglés a francés/alemán/español y viceversa).
- Control de puntuación y mayúsculas mediante el parámetro `pnc` (se puede desactivar con `pnc=False`).
- Procesamiento de grabaciones largas mediante segmentación con VAD (Voice Activity Detection) usando Silero VAD, con marcas de tiempo de inicio y fin por segmento.
- Ejecución en CPU por defecto, con soporte opcional para aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) según la variante de exportación.
- Soporte de cuantización INT8 para reducir requisitos de memoria y latencia.
- Integración con la librería onnx-asr mediante una API sencilla (`load_model`, `recognize`, `with_vad`).

## Casos de uso

- Transcripción de reuniones y conferencias multilingües: el modelo puede transcribir audio en inglés, francés, alemán o español y, con VAD, segmentar grabaciones largas en intervalos con marcas de tiempo, lo que facilita la generación de actas o subtítulos.
- Subtitulado automático de vídeo: con una ventana de hasta casi 400 segundos por segmento y soporte para VAD, se puede procesar audio de vídeo y generar subtítulos en el idioma original o traducidos al inglés (o viceversa).
- Atención al cliente por voz: integrado en un pipeline de telefonía o chat de voz, el modelo transcribe las consultas del usuario en cualquiera de los cuatro idiomas y permite enrutar o responder en el idioma adecuado.
- Traducción de contenido audiovisual: para podcasts o vídeos en francés, alemán o español que necesiten versión en inglés (o al revés), el modelo realiza traducción directa del habla sin necesidad de un pipeline ASR + MT separado.
- Procesamiento en dispositivos con recursos limitados: al ejecutarse en CPU con cuantización INT8 y un tamaño de repositorio de 1,0 GB, es adecuado para entornos edge, servidores sin GPU o aplicaciones de escritorio.
- Generación de transcripciones para accesibilidad: en aplicaciones de documentación clínica, legal o educativa donde se requiera transcripción precisa con puntuación y mayúsculas (o sin ellas según configuración), el modelo ofrece una solución ligera y de código abierto.
- Análisis de llamadas y grabaciones de centros de contacto: con soporte multilingüe y VAD, se pueden procesar lotes de grabaciones para extraer texto y metadatos temporales sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un modelo de 180M de parámetros, en FP32 ocuparía aproximadamente 720 MB de pesos, y en INT8 alrededor de 180 MB, más overhead de activaciones y buffers.
- GPU recomendadas: no se especifican modelos concretos; el modelo está diseñado para ejecutarse en CPU por defecto, con aceleración opcional mediante CUDA, TensorRT, WebGPU o MLX según la variante de exportación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se proporcionan datos concretos de compatibilidad con modelos como RTX 4090.
- Opciones de despliegue: onnx-asr (librería principal), con soporte para ejecución en CPU y aceleración por hardware (CUDA, TensorRT, WebGPU, MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 180M Flash ONNX (este) | 180M | Hasta ~400 s por segmento (16 kHz) | en, de, es, fr | CC-BY-4.0 | ONNX |
| NVIDIA Canary 180M Flash (original) | 180M | No disponible | en, de, es, fr | CC-BY-4.0 | NeMo checkpoint |
| Whisper (small) | 244M | 30 s por ventana | Multilingüe (99 idiomas) | MIT | Varios (incl. ONNX) |
| Whisper (base) | 74M | 30 s por ventana | Multilingüe (99 idiomas) | MIT | Varios (incl. ONNX) |

Nota: los datos de Whisper se incluyen como referencia general de modelos comparables en la categoría ASR; no se dispone de benchmarks comparativos directos en la información proporcionada. La principal ventaja de Canary 180M Flash ONNX frente a Whisper es su capacidad de traducción directa del habla (AST) y su ventana de contexto mucho mayor por segmento (hasta ~400 s frente a 30 s). Su limitación es el menor número de idiomas soportados (4 frente a 99).

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos en la documentación proporcionada.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir transcripciones incorrectas o inventar texto en segmentos con ruido o silencio; se recomienda usar VAD para filtrar segmentos sin habla.
- Limitaciones de contexto o idioma: solo soporta cuatro idiomas (inglés, francés, alemán, español); no cubre otros idiomas. La ventana máxima por segmento es de aproximadamente 400 segundos a 16 kHz, y la memoria disponible puede requerir segmentos más cortos. El decoder puede alcanzar su límite de tokens antes de que termine el segmento.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener la licencia en redistribuciones.
- Caveats para producción: la exportación ONNX está pensada para onnx-asr; otras librerías pueden requerir conversiones adicionales. La cuantización INT8 puede degradar ligeramente la precisión frente a FP32. El rendimiento en hardware acelerado depende de la variante de exportación disponible (no todas las aceleraciones están garantizadas para todas las variantes).

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-180m-flash-onnx
- Modelo base NVIDIA Canary 180M Flash: https://huggingface.co/nvidia/canary-180m-flash
- Librería onnx-asr (GitHub): https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr (instalación y aceleración): https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión de Canary a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
