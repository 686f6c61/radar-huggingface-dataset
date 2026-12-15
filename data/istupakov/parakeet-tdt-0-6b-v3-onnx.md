# istupakov/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v3, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo original, desarrollado por NVIDIA, emplea una arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) y cuenta con aproximadamente 600 millones de parámetros. Su propósito es transcribir audio en 25 idiomas europeos con puntuación y capitalización automáticas.

La relevancia de esta versión radica en su portabilidad: al estar exportado a ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU, MLX y otras plataformas de aceleración sin depender del stack de NeMo. El repositorio ocupa 3,2 GB e incluye variantes en FP32 (por defecto) y una versión pre-cuantizada a INT8. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 6.399.999 muestras a 16 kHz por segmento (~400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NeMo Conformer, un transformer convolucional diseñado para tareas de reconocimiento de voz, combinado con decodificación TDT (Token-and-Duration Transducer). Esta variante de transducer predice conjuntamente el token y su duración, lo que permite alinear secuencias de audio y texto de forma más eficiente que los transducers clásicos. El modelo base fue entrenado por NVIDIA; los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada.

La exportación a ONNX realizada por istupakov preserva el comportamiento del modelo original y añade compatibilidad con la librería `onnx-asr`. El encoder admite segmentos de hasta 6.399.999 muestras a 16 kHz (justo por debajo de 400 segundos), aunque la memoria disponible puede requerir segmentos más cortos. Para grabaciones largas, el modelo puede combinarse con un VAD (Voice Activity Detection), como Silero VAD, para transcribir por segmentos y obtener marcas de inicio y fin en segundos. El modelo no permite selección manual del idioma: detecta el idioma automáticamente.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Puntuación y capitalización automáticas en la transcripción.
- Detección automática del idioma (no hay selección manual).
- Segmentación de audio mediante integración con VAD (Silero VAD) para grabaciones largas, con marcas temporales de inicio y fin.
- Ejecución multiplataforma gracias al formato ONNX: CPU, CUDA, TensorRT, WebGPU, MLX y otras opciones de aceleración.
- Cuantización INT8 pre-cuantizada para reducir requisitos de memoria y latencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente ASR).

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede transcribir audio en 25 idiomas europeos con puntuación automática, y mediante la integración con Silero VAD se pueden obtener segmentos con marcas temporales para generar actas o subtítulos alineados.
- Subtitulado y accesibilidad: generación de subtítulos para contenido audiovisual en múltiples idiomas europeos, con capitalización y puntuación que reducen el post-procesado necesario.
- Atención al cliente con transcripción de llamadas: integración en sistemas de telefonía para convertir grabaciones en texto con marcas de tiempo por segmento, facilitando el análisis de calidad y el cumplimiento normativo.
- Procesamiento de audio en el navegador o en el borde: la exportación ONNX permite ejecutar el modelo con WebGPU o en CPU sin GPU dedicada, adecuado para aplicaciones web o dispositivos con recursos limitados.
- Pipelines de transcripción batch en servidores: el modelo puede desplegarse con `onnx-asr` y aceleración CUDA o TensorRT para procesar grandes volúmenes de audio con la variante INT8, reduciendo costes de memoria.
- Investigación en ASR multilingüe: el modelo sirve como línea base reproducible en formato ONNX para experimentos con 25 idiomas europeos, con licencia CC-BY-4.0 que permite uso académico y comercial con atribución.
- Archivado y búsqueda de contenido hablado: transcripción de archivos de audio históricos o grabaciones largas (segmentadas con VAD) para habilitar búsqueda por texto en repositorios de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~0,6B parámetros en FP32 el peso del modelo ronda los 2,4 GB, y en INT8 aproximadamente 0,6 GB, aunque el consumo real depende de la longitud del segmento de audio y del backend.
- GPU recomendadas: no disponible en la información proporcionada; el modelo soporta aceleración CUDA y TensorRT, por lo que GPUs NVIDIA son la opción natural, pero no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con al menos 4 GB de VRAM en INT8 y 6-8 GB en FP32, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: `onnx-asr` (librería oficial de esta exportación), con soporte para CPU, CUDA, TensorRT, WebGPU, MLX y otras opciones de aceleración; también puede ejecutarse con ONNX Runtime directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (este) | ~0,6B | ~400 s por segmento | 25 europeos | CC-BY-4.0 | ONNX |
| NVIDIA Parakeet TDT 0.6B v3 (original) | ~0,6B | ~400 s por segmento | 25 europeos | CC-BY-4.0 | NeMo / checkpoint |
| Whisper (large-v3) | ~1,55B | 30 s por ventana | ~99 idiomas | MIT | PyTorch, ONNX, GGUF |
| Whisper (small) | ~244M | 30 s por ventana | ~99 idiomas | MIT | PyTorch, ONNX, GGUF |

La comparativa con Whisper es la más relevante por categoría (ASR multilingüe). Parakeet TDT 0.6B v3 ONNX ofrece una ventana de segmento mucho mayor (~400 s frente a 30 s de Whisper), pero cubre 25 idiomas europeos frente a los ~99 de Whisper large-v3. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No permite selección manual del idioma: la detección es automática, lo que puede ser problemático en audio con cambios de idioma o ruido.
- Cobertura limitada a 25 idiomas europeos; no soporta otros idiomas.
- El encoder admite hasta ~400 segundos por segmento, pero la memoria disponible puede obligar a usar segmentos más cortos; para audio largo se recomienda VAD.
- Es un modelo exclusivamente ASR: no soporta generación de texto, razonamiento, tool calling ni agentes.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico; no se han publicado métricas de WER en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución; conviene revisar los términos exactos antes de desplegar en producción.
- El repositorio ocupa 3,2 GB, lo que puede ser relevante en entornos con almacenamiento limitado.
- No se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
