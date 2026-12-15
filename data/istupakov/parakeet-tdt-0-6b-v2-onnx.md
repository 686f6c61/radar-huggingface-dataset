# istupakov/parakeet-tdt-0.6b-v2-onnx

## Resumen

Parakeet TDT 0.6B v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v2, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo transcribe audio en inglés con puntuación y capitalización automáticas, y está pensado para ejecutarse en CPU, CUDA, TensorRT, WebGPU, MLX y otras plataformas de aceleración sin depender del stack de NeMo.

El modelo original emplea una arquitectura NeMo Conformer-TDT (Token-and-Duration Transducer) con aproximadamente 0,6 mil millones de parámetros, lo que lo sitúa en la categoría de modelos ASR de tamano medio con buena relación calidad/coste de inferencia. Esta versión ONNX mantiene el comportamiento del modelo base y anade variantes cuantizadas en INT8 para reducir el consumo de memoria y acelerar la inferencia.

Su relevancia actual radica en que permite desplegar un ASR de calidad producción en entornos donde PyTorch/NeMo no es viable (navegador vía WebGPU, dispositivos Apple vía MLX, servidores ligeros en CPU), con soporte de segmentación mediante VAD para grabaciones largas de hasta casi 400 segundos por segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 B (modelo base NVIDIA Parakeet TDT 0.6B v2) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 6.399.999 muestras a 16 kHz por segmento (~400 s); segmentos mas cortos segun memoria disponible |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (repo de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un NeMo Conformer-TDT, una arquitectura híbrida que combina bloques Conformer (convolución + auto-atención) con un decodificador de transductor TDT (Token-and-Duration Transducer). El TDT predice conjuntamente el token y su duración, lo que permite decodificar sin necesidad de un modelo de lenguaje externo y con menor latencia que un transductor clásico. Esta exportación ONNX reproduce la topología del checkpoint `nvidia/parakeet-tdt-0.6b-v2` sin cambios de arquitectura.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original de NVIDIA y no se reproducen en la model card de la exportación. La innovación destacable de esta versión es la exportación a ONNX con soporte de cuantización INT8 y la integración con `onnx-asr`, que habilita decodificación con VAD (Silero VAD) para obtener marcas temporales de inicio y fin de cada segmento de habla.

## Capacidades

- Reconocimiento automático del habla en inglés con puntuación y capitalización automáticas.
- Transcripción de audio de larga duración mediante segmentación con VAD (Silero VAD) y salida con timestamps de inicio y fin en segundos.
- Inferencia en CPU, CUDA, TensorRT, WebGPU y MLX (disponibilidad según variante de exportación).
- Carga de variante FP32 o INT8 pre-cuantizada mediante el parámetro `quantization="int8"`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio en inglés con puntuación automática y, combinado con un VAD, devuelve segmentos con marcas temporales, lo que facilita la generación de actas y subtítulos alineados.
- Subtitulado y accesibilidad: integrado en pipelines de vídeo, transcribe pistas de audio en inglés y produce texto con puntuación listo para generar ficheros SRT/VTT.
- Atención al cliente con grabaciones: al ejecutarse en CPU vía ONNX, permite transcribir grabaciones de call center en servidores sin GPU, reduciendo costes de infraestructura.
- Aplicaciones web en el navegador: la exportación ONNX con soporte WebGPU permite transcripción local en el cliente sin enviar audio a servidores, útil para privacidad en herramientas de dictado.
- Dictado y notas de voz en dispositivos Apple: la variante MLX habilita transcripción local en macOS/iOS con latencia baja y sin conexión.
- Indexación y búsqueda de archivos de audio: la salida con timestamps por segmento permite construir índices de búsqueda sobre grabaciones largas (hasta ~400 s por segmento, encadenables con VAD).
- Pipelines de análisis de contenido: transcripción previa a tareas de resumen o clasificación en inglés, donde el ASR actúa como primer eslabón del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~0,6 B de parámetros; en FP32 ocupa aproximadamente 2,4 GB de pesos, y en INT8 alrededor de 0,6 GB. La memoria real depende del segmento de audio procesado (hasta ~400 s por segmento).
- GPU recomendadas: cualquier GPU con soporte CUDA o TensorRT; para INT8, GPUs con aceleración de enteros (A100, H100, RTX 4090, L4, T4).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en FP32 y con 2 GB o más en INT8 (por ejemplo RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: `onnx-asr` (CPU, CUDA, TensorRT, WebGPU, MLX), ONNX Runtime; no se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI porque es un modelo ASR, no un LLM.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6 B | ~400 s por segmento (16 kHz) | en | CC-BY-4.0 | ONNX |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6 B | ~400 s por segmento (16 kHz) | en | CC-BY-4.0 | NeMo checkpoint |
| Whisper large-v3 (referencia) | ~1,55 B | 30 s por ventana | multilingue | MIT | PyTorch/ONNX/GGUF |
| Whisper small (referencia) | ~244 M | 30 s por ventana | multilingue | MIT | PyTorch/ONNX/GGUF |

La comparativa con Whisper se incluye como referencia de categoría; no se dispone de datos de benchmarks en la información proporcionada para comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas.
- Es un modelo ASR puro: no genera texto libre, no razona y no soporta tool calling.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada; conviene usar VAD para segmentar y filtrar.
- El límite de ~400 s por segmento a 16 kHz (6.399.999 muestras) puede requerir segmentación adicional según la memoria disponible en el entorno de despliegue.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener el aviso de licencia.
- La precisión de la cuantización INT8 puede degradar ligeramente la calidad de transcripción frente a FP32; no se han publicado métricas comparativas en la información disponible.
- El modelo base es de NVIDIA; esta exportación es de terceros (istupakov), por lo que la reproducibilidad de resultados depende de la versión de `onnx-asr` y de ONNX Runtime utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Aceleración hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
