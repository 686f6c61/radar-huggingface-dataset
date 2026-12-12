# istupakov/parakeet-ctc-0.6b-onnx

## Resumen

Parakeet CTC 0.6B ONNX es la exportación al formato ONNX del modelo NVIDIA Parakeet CTC 0.6B, realizada por el desarrollador independiente istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura NeMo Conformer CTC, diseñado para transcribir audio en inglés mediante un decodificador CTC. El modelo original es de NVIDIA; esta variante es una conversión que facilita su despliegue en entornos de inferencia ONNX Runtime.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo ASR de 0,6 mil millones de parámetros en producción sin depender del stack completo de NeMo, con soporte para cuantización INT8, aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) y segmentación mediante VAD para grabaciones largas. El repositorio ocupa 3,1 GB e incluye pesos en FP32 y una exportación pre-cuantizada a INT8.

El modelo está orientado exclusivamente al inglés y se distribuye bajo licencia CC-BY-4.0, lo que permite uso comercial con atribución. Su tamaño contenido y su formato ONNX lo hacen adecuado para despliegues en CPU y GPU de gama media, así como para integraciones en aplicaciones de transcripción en tiempo real o por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer CTC (transformer convolucional) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet CTC 0.6B, un modelo de reconocimiento del habla construido sobre la arquitectura NeMo Conformer, que combina capas convolucionales y mecanismos de auto-atención para capturar dependencias locales y globales en la señal de audio. El decodificador es de tipo CTC (Connectionist Temporal Classification), lo que permite alinear secuencias de audio con transcripciones sin necesidad de segmentación previa a nivel de fonema. Esta exportación concreta convierte los pesos originales de NeMo a grafos ONNX para su ejecución con ONNX Runtime a través de onnx-asr.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original de NVIDIA y no se reproducen en la model card de esta exportación. La innovación técnica destacable de esta variante es la disponibilidad de una exportación INT8 pre-cuantizada y la integración con VAD (detección de actividad de voz) para transcribir grabaciones largas segmentando el audio y devolviendo marcas temporales de inicio y fin en segundos.

## Capacidades

- Transcripción de voz a texto en inglés mediante decodificación CTC.
- Reconocimiento de audio en formato WAV a través de la API de onnx-asr.
- Carga de pesos en FP32 o INT8 según la variante seleccionada.
- Segmentación de grabaciones largas mediante VAD (por ejemplo, Silero VAD), con salida de tiempos de inicio y fin por segmento.
- Aceleración por hardware: CPU por defecto, con soporte para CUDA, TensorRT, WebGPU, MLX y otras opciones según la variante de exportación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción por lotes de reuniones y entrevistas: el modelo procesa archivos WAV y, combinado con VAD, segmenta grabaciones largas devolviendo marcas temporales por intervención, lo que facilita la generación de actas con tiempos.
- Subtitulado automático de vídeo en inglés: la salida CTC con tiempos por segmento permite alinear subtítulos con el audio en pipelines de postproducción.
- Atención al cliente y análisis de llamadas: transcripción de conversaciones telefónicas en inglés para su posterior análisis de sentimiento o extracción de entidades, ejecutándose en CPU con la variante INT8 para reducir costes.
- Integración en aplicaciones de escritorio o web: al ser ONNX, puede desplegarse con WebGPU o MLX en entornos sin GPU dedicada, habilitando dictado por voz en aplicaciones locales.
- Búsqueda y indexación de archivos de audio: transcripción masiva de un archivo de audio corporativo para permitir búsqueda por texto sobre el contenido hablado.
- Investigación en ASR: sirve como línea base reproducible en ONNX para comparar técnicas de decodificación, cuantización o VAD sin depender del stack NeMo.
- Despliegue en dispositivos con recursos limitados: la variante INT8 y el tamaño de 0,6B permiten inferencia en CPU de gama media para transcripción en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 0,6B en FP32 se estima un consumo en torno a 2,5-3 GB, y en INT8 alrededor de 0,7-1 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la información; por tamaño, cabría en RTX 3060/4060, RTX 4090, A100 y H100, así como en GPUs integradas vía WebGPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP32 y menos en INT8.
- Opciones de despliegue: onnx-asr (CPU, CUDA, TensorRT, WebGPU, MLX), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Contexto audio |
|---|---|---|---|---|---|
| istupakov/parakeet-ctc-0.6b-onnx | 0,6B | en | ONNX | CC-BY-4.0 | no disponible |
| nvidia/parakeet-ctc-0.6b (original) | 0,6B | en | NeMo | CC-BY-4.0 | no disponible |
| Whisper large-v3 (referencia) | 1,55B | multilingue | varios | MIT | 30 s por ventana |
| Whisper small (referencia) | 244M | multilingue | varios | MIT | 30 s por ventana |

La comparación con Whisper se ofrece como referencia de categoría (ASR); no se dispone de datos de rendimiento comparativo en la información proporcionada. La ventaja principal de esta variante frente al modelo original de NVIDIA es el formato ONNX y la cuantización INT8, que simplifican el despliegue fuera del ecosistema NeMo.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Al ser una exportación de otro modelo, su comportamiento y posibles sesgos heredan los del modelo original de NVIDIA, no evaluados en esta ficha.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico no visto en entrenamiento; no se aportan métricas de WER.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y respetar los términos.
- La información sobre ventana de audio, latencia y throughput no está disponible, lo que dificulta planificar despliegues en tiempo real.
- El soporte de aceleración por hardware depende de la variante de exportación y de la disponibilidad de proveedores en ONNX Runtime; no todas las opciones (CUDA, TensorRT, WebGPU, MLX) están garantizadas para este modelo concreto.
- El repositorio tiene pocas descargas y likes (671 y 1 en el momento de la consulta), por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/parakeet-ctc-0.6b-onnx
- Modelo base original: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr (instalación y aceleración): https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión de NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
