# istupakov/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3, publicada por el desarrollador istupakov para su uso con la librería onnx-asr. El modelo original lo desarrolla NVIDIA y esta exportación permite ejecutarlo en entornos ligeros sin depender del stack completo de NeMo, incluyendo CPU, CUDA, TensorRT, WebGPU y MLX.

El modelo transcribe 25 idiomas europeos (incluido el castellano) con puntuación y capitalización automáticas, y no permite la selección manual del idioma: la detección es implícita. Con 0,6 mil millones de parámetros y una arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer), ofrece un equilibrio entre precisión y coste computacional adecuado para despliegues en producción.

Su relevancia actual radica en que combina un modelo de ASR multilingüe de tamaño medio con una distribución en ONNX cuantizable a INT8, lo que facilita la inferencia en hardware modesto y su integración en pipelines de transcripción sin infraestructura GPU dedicada. El repositorio acumula más de 85.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (600 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; procesa segmentos de audio, con soporte de VAD para grabaciones largas) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (exportación pre-cuantizada) |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (variantes FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NeMo Conformer, un transformer convolucional diseñado para reconocimiento del habla, combinado con un decodificador TDT (Token-and-Duration Transducer). El decodificador TDT predice conjuntamente el token de salida y su duración, lo que permite un alineamiento más eficiente que los transductores clásicos y reduce el número de pasos de decodificación. El modelo cuenta con 600 millones de parámetros.

La exportación a ONNX la realiza istupakov a partir del checkpoint original nvidia/parakeet-tdt-0.6b-v3, siguiendo la guía de conversión de NeMo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias. La model card indica que el modelo produce puntuación y capitalización automáticas y que no admite selección manual de idioma.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos, incluido el castellano.
- Detección automática del idioma sin selección manual.
- Puntuación y capitalización automáticas en la salida.
- Procesamiento de grabaciones largas mediante integración con VAD (por ejemplo, silero-vad), que devuelve segmentos con marcas de inicio y fin en segundos.
- Ejecución en CPU y aceleración por hardware: CUDA, TensorRT, WebGPU y MLX, según la variante de exportación.
- Cuantización a INT8 para reducir requisitos de memoria y mejorar el rendimiento.
- Integración sencilla mediante la librería onnx-asr con una API mínima (`load_model` y `recognize`).

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte audio multi-hablante en texto con puntuación automática, y con VAD se obtienen marcas temporales por segmento para generar actas o subtítulos sincronizados.
- Subtitulado de vídeo y generación de ficheros de subtítulos: la salida con puntuación y capitalización y los tiempos por segmento que aporta el VAD facilitan la creación de subtítulos listos para publicar.
- Atención al cliente y análisis de llamadas: la transcripción multilingüe permite procesar conversaciones en varios idiomas europeos y alimentar sistemas de análisis de sentimiento o control de calidad.
- Búsqueda y indexación de archivos de audio: convertir grabaciones de podcasts, entrevistas o archivos históricos a texto indexable para motores de búsqueda internos.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos con recursos limitados, gracias a la variante INT8 y a la ejecución en CPU.
- Despliegue en el borde (edge): al ser ONNX cuantizable a INT8, puede ejecutarse en dispositivos sin GPU dedicada o con WebGPU/MLX en navegador o hardware Apple.
- Pipelines de documentación clínica o legal: transcripción de dictados y audiencias en varios idiomas con marcas temporales para revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 600 M de parámetros, la variante FP32 ronda los 2,4 GB de pesos y la INT8 aproximadamente la mitad, aunque estas cifras son estimaciones a partir del tamaño del modelo y no datos publicados.
- GPU recomendadas: no especificadas en la información; la model card menciona aceleración por CUDA y TensorRT, lo que permite usar GPUs NVIDIA compatibles, además de WebGPU y MLX.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y la disponibilidad de cuantización INT8, aunque no se detallan modelos concretos.
- Opciones de despliegue: onnx-asr (CPU, CUDA, TensorRT, WebGPU, MLX); también es posible exportar a ONNX siguiendo la guía de conversión de NeMo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (este) | 600 M | 25 europeos | ONNX (FP32/INT8) | CC-BY-4.0 |
| NVIDIA Parakeet TDT 0.6B v3 (original) | 600 M | 25 europeos | NeMo | CC-BY-4.0 |
| Whisper large-v3 | 1.550 M | ~99 | varios (incl. GGUF) | MIT |
| Whisper small | 244 M | ~99 | varios | MIT |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativos en la información proporcionada. La ventaja principal de esta exportación frente al modelo original es la portabilidad del formato ONNX y la cuantización INT8.

## Limitaciones y advertencias

- No permite seleccionar manualmente el idioma; la detección es automática, lo que puede provocar errores en audio con cambio de idioma o ruido.
- Solo cubre 25 idiomas europeos; no soporta otros idiomas fuera de esa lista.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario técnico específico.
- No se dispone de información sobre sesgos demográficos o acústicos del modelo original.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y mantener la licencia.
- Para grabaciones largas es necesario integrar un VAD; sin él, el rendimiento en audios extensos puede degradarse.
- Las cifras de memoria y latencia no están publicadas y deben validarse en el entorno de despliegue concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión de NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
