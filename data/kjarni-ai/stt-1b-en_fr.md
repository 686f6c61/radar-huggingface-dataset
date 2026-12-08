# kjarni-ai/stt-1b-en_fr

## Resumen

kjarni-ai/stt-1b-en_fr es un modelo de reconocimiento automático del habla (ASR) para inglés y francés, publicado por kjarni-ai como reempaquetado sin modificaciones del modelo kyutai/stt-1b-en_fr de Kyutai. Su propósito no es ofrecer un nuevo modelo acústico, sino servir los pesos originales a través de la librería nativa Kjarni, que permite ejecutar la transcripción de forma local sin Python, PyTorch ni CUDA.

El modelo es un sistema de streaming: emite cada palabra aproximadamente medio segundo después de ser pronunciada, junto con su marca de tiempo de inicio. Con cerca de 989 millones de parámetros y un tamaño de repositorio de 2,4 GB, está pensado para transcripción en tiempo real y para la generación de subtítulos con tiempos por palabra.

Es relevante para desarrolladores que necesitan ASR offline y de baja latencia en un entorno controlado, con despliegue en múltiples lenguajes de programación (Python, Rust, C#, C++, Go) y soporte de GPU mediante Vulkan, Metal o DirectX 12, sin dependencia de CUDA. La licencia es CC-BY-4.0 y la arquitectura subyacente es la de delayed streams modeling de Kyutai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Delayed streams modeling (Kyutai STT), pesos safetensors |
| Parámetros totales | 989.204.480 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, fr |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es kyutai/stt-1b-en_fr de Kyutai, basado en la técnica de delayed streams modeling, que permite emitir transcripciones en streaming con alineación temporal por palabra. Esta ficha no dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO; esa información no está incluida en la documentación proporcionada y debe consultarse en el modelo original.

La contribución de kjarni-ai es de empaquetado y distribución: los pesos se ofrecen sin cambios para su uso con la librería Kjarni, una implementación nativa que evita el runtime de Python y permite inferencia en CPU o GPU a través de Vulkan, Metal o DirectX 12. La innovación operativa destacable es la latencia de emisión de aproximadamente medio segundo por palabra y la capacidad de transcripción en vivo desde micrófono.

## Capacidades

- Reconocimiento automático del habla en inglés y francés, con detección automática del idioma sin indicación explícita.
- Transcripción en streaming con emisión de cada palabra unos 0,5 segundos después de ser pronunciada.
- Marcas de tiempo de inicio por palabra, aptas para generar subtítulos SRT y VTT.
- Transcripción en vivo desde micrófono mediante sesiones de streaming.
- Lectura de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Ejecución local offline sin Python, PyTorch ni CUDA.
- Aceleración por GPU mediante Vulkan, Metal o DirectX 12 (NVIDIA, AMD, Intel y Apple).
- API en Python, Rust, C#, C++ y Go, además de CLI y servidor WebSocket (`/v1/audio/live`).
- No soporta traducción ni idiomas distintos de inglés y francés; el modelo no informa del idioma detectado.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera SRT o VTT con tiempos por palabra, lo que permite alinear subtítulos con precisión en pipelines de postproducción para contenido en inglés o francés.
- Transcripción en vivo de reuniones: la emisión con ~0,5 s de latencia y la sesión `live` permiten mostrar texto a medida que se habla, con despliegue local para evitar enviar audio a servicios externos.
- Atención al cliente y análisis de llamadas: la transcripción offline con marcas de tiempo facilita la indexación y búsqueda de conversaciones grabadas sin depender de la nube.
- Aplicaciones de escritorio multiplataforma: al integrarse mediante C#, C++ o Rust sin runtime de Python, encaja en herramientas nativas que requieren ASR embebido.
- Accesibilidad: generación de subtítulos en tiempo real para personas con discapacidad auditiva en entornos presenciales o videollamadas.
- Procesamiento por lotes de archivos de audio: la CLI `kjarni transcribe` permite transcribir volúmenes de grabaciones en MP3, FLAC o M4A sin ffmpeg, útil para archivística y cumplimiento normativo.
- Despliegue en hardware heterogéneo: el soporte de Vulkan, Metal y DirectX 12 permite usar GPU de AMD, Intel o Apple donde no hay CUDA disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de pesos es de aproximadamente 2,4 GB, por lo que se requiere al menos esa cantidad de memoria más overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; el runtime admite GPU NVIDIA, AMD, Intel y Apple mediante Vulkan, Metal o DirectX 12.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de ~2,4 GB, aunque no hay confirmación oficial en la documentación proporcionada.
- Opciones de despliegue: CLI de Kjarni (`kjarni transcribe`, `kjarni listen`), librería Kjarni en Python, Rust, C#, C++ y Go, y servidor `kjarni serve` con WebSocket `/v1/audio/live`.
- Latencia: aproximadamente 0,5 segundos por palabra en streaming.
- Throughput: no disponible.
- Para entrada en vivo desde Python se recomienda GPU para mantener el ritmo del hablante.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/stt-1b-en_fr | ~989 M | en, fr | Sí (~0,5 s/palabra) | CC-BY-4.0 | safetensors |
| kyutai/stt-1b-en_fr | ~989 M | en, fr | Sí | no disponible en la información | no disponible en la información |
| Whisper large-v3 | no disponible en la información | multilingüe | No nativo | no disponible en la información | no disponible en la información |

La comparativa con Whisper u otros sistemas ASR no puede completarse con datos verificados a partir de la información proporcionada; los valores de esos modelos se indican como no disponibles para no introducir cifras sin respaldo.

## Limitaciones y advertencias

- Solo admite inglés y francés; cualquier otro idioma es rechazado, igual que la traducción.
- El modelo no informa del idioma detectado, aunque acepta `language="en"` o `"fr"` como restricción.
- Los pesos son idénticos al modelo original de Kyutai; las mejoras de rendimiento dependen del runtime Kjarni, no del modelo.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes: no se documentan métricas de robustez en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar autoría y conservar el aviso de licencia.
- La entrada en vivo exige que el hardware mantenga el ritmo del habla; sin GPU puede producirse retraso acumulado.
- No se documentan sesgos específicos ni evaluaciones de equidad en la información proporcionada.
- La librería Kjarni es un componente externo; la estabilidad en producción depende de su madurez y de la plataforma soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/stt-1b-en_fr
- Modelo base: https://huggingface.co/kyutai/stt-1b-en_fr
- Kyutai: https://kyutai.org
- Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Repositorio de delayed streams modeling: https://github.com/kyutai-labs/delayed-streams-modeling
- Paper de referencia (arXiv): https://arxiv.org/abs/2410.00037
