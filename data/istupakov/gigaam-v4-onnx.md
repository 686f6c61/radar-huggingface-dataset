# istupakov/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v4, desarrollado originalmente por el equipo de ai-sage (Sber) y convertido por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo transcribe audio en ruso e inglés y está diseñado para ejecutarse en CPU, CUDA, TensorRT, WebGPU y MLX, lo que facilita su despliegue en entornos sin GPU dedicada o con aceleración heterogénea.

La relevancia de esta versión radica en que ofrece variantes con decodificadores CTC y RNN-T, cada una con cabezas "raw" (texto sin normalizar) y "e2e" (con mayúsculas, puntuación y normalización), compartiendo un mismo encoder. Además, soporta cuantización INT8 y FP16 mixta, y permite segmentos de hasta 400 segundos con integración opcional de VAD (detección de actividad de voz) para grabaciones largas.

El repositorio ocupa 6,3 GB e incluye los pesos exportados en múltiples precisiones. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder compartido con decodificadores CTC y RNN-T) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixta |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es GigaAM v4 de ai-sage, un sistema ASR con encoder compartido y dos familias de decodificadores: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). Cada familia dispone de dos cabezas: "raw", que produce transcripción literal sin normalización, y "e2e", que añade mayúsculas, puntuación y normalización de texto. Esta separación permite elegir entre una salida más fiel al audio o una salida lista para publicación.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La exportación a ONNX la realiza istupakov mediante la guía de conversión de `onnx-asr`, con checkpoints `v4_ctc` y `v4_rnnt`. Las actualizaciones de diciembre de 2026 corrigen una regresión de precisión INT8 en CPUs sin VNNI y reducen el uso de memoria de TensorRT para grabaciones largas, además de añadir soporte FP16 mixto.

## Capacidades

- Transcripción de audio a texto en ruso e inglés.
- Variantes CTC y RNN-T con cabezas raw y e2e (puntuación, mayúsculas, normalización).
- Segmentos de audio de hasta 400 segundos por segmento.
- Integración con VAD (Silero VAD) para transcribir grabaciones largas y obtener marcas temporales de inicio y fin en segundos.
- Ejecución en CPU, CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cuantización INT8 recomendada para inferencia en CPU y FP16 mixta para CUDA.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso o inglés: el modelo procesa segmentos de hasta 400 segundos y, combinado con Silero VAD, divide grabaciones largas en tramos con marcas temporales, lo que permite generar actas o subtítulos con timestamps.
- Subtitulado de vídeo en producción: la cabeza e2e aporta puntuación y mayúsculas, reduciendo el postprocesado necesario para publicar subtítulos legibles.
- Atención al cliente con grabaciones de llamadas: la variante INT8 en CPU permite desplegar transcripción en servidores sin GPU, con latencia adecuada para procesamiento por lotes de llamadas grabadas.
- Búsqueda y análisis de contenido audiovisual: transcribir archivos de audio y almacenar el texto indexable para búsqueda semántica o cumplimiento normativo.
- Integración en pipelines de datos: la librería `onnx-asr` y el formato ONNX facilitan incrustar el modelo en servicios Python o en entornos con aceleración CUDA/TensorRT.
- Transcripción en dispositivos con WebGPU o MLX: las exportaciones permiten ejecutar el modelo en navegadores o en hardware Apple Silicon sin depender de un servidor central.
- Generación de conjuntos de datos etiquetados: la variante raw sirve para obtener transcripciones literales que luego se normalizan con herramientas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 6,3 GB, pero cada variante y precisión tiene un tamaño menor. INT8 reduce el tamaño y se recomienda para CPU; FP16 mixta para CUDA.
- GPU recomendadas: no se especifican modelos concretos; se mencionan proveedores CUDA y TensorRT 10 (con `trt_fp16_enable=True` para reducir memoria en grabaciones largas).
- Cabe en GPU de consumo: no confirmado en la información disponible; la existencia de variantes INT8 y FP16 mixta sugiere viabilidad en GPUs con memoria moderada, pero no se dan cifras.
- Opciones de despliegue: `onnx-asr` (librería principal), con proveedores CPU, CUDA, TensorRT, WebGPU y MLX; integración con Silero VAD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, GigaAM v4 compite en el espacio de ASR ruso con modelos como Whisper (OpenAI) o Vosk, pero no se han aportado cifras que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GigaAM v4 ONNX | no disponible | segmentos de hasta 400 s | MIT | Hugging Face (ONNX) |
| Whisper (referencia) | no disponible en esta ficha | no disponible | MIT | múltiples formatos |
| Vosk (referencia) | no disponible en esta ficha | no disponible | Apache 2.0 | múltiples formatos |

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no hay indicación de otros idiomas.
- No se han publicado benchmarks que permitan evaluar su precisión frente a alternativas.
- La calidad en audio con ruido, acentos marcados o solapamiento de hablantes no está documentada.
- Riesgo de alucinación en segmentos con silencio o ruido no verbal; se recomienda usar VAD para filtrar.
- La cuantización INT8 puede degradar la precisión en CPUs sin VNNI (corregido en la actualización del 23 de diciembre de 2026, pero conviene verificar la versión).
- Los segmentos de más de 400 segundos requieren división previa o VAD; la memoria disponible puede obligar a segmentos más cortos.
- Licencia MIT: uso comercial permitido, pero sin garantías del autor.
- El modelo es una exportación de terceros (istupakov) del modelo original de ai-sage; la responsabilidad de la precisión recae en la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
- Versión anterior del repositorio: https://huggingface.co/istupakov/gigaam-v4-onnx/tree/onnx-asr-v0.13
