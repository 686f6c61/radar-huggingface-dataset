# lumesec/diar_streaming_sortformer_4spk-v2.1-gguf

## Resumen

Streaming Sortformer 4-Speaker v2.1 en formato GGUF es una conversión y cuantización del modelo de diarización de hablantes de NVIDIA, orientado a la tarea de identificar quién habla y cuándo en una señal de audio con hasta cuatro interlocutores. El modelo original lo desarrolla NVIDIA Corporation y esta versión la publica LumeSec Technologies GmbH para su uso en la aplicación LumeSec Minutes, con inferencia en dispositivo. La conversión mantiene los pesos sin cambios más allá de la cuantización y se distribuye en formato GGUF Q8_0.

El modelo base es un sistema de diarización en streaming basado en la familia Sortformer, que resuelve el problema de la diarización end-to-end sin depender de un pipeline separado de segmentación y clustering. Con 117.711.368 parámetros y un tamaño de repositorio de 0,1 GB, está pensado para ejecutarse en hardware modesto, incluidos dispositivos de usuario final, lo que lo hace relevante para aplicaciones de transcripción y actas de reuniones que necesitan separar voces en tiempo real sin enviar audio a la nube.

La ficha se centra en la versión GGUF publicada por lumesec, que hereda las características del modelo original de NVIDIA y añade el formato de pesos optimizado para inferencia local. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarizacion end-to-end en streaming, basada en transformer; detalles no disponibles) |
| Parametros totales | 117.711.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Sortformer de NVIDIA, un enfoque de diarización de hablantes end-to-end que ordena y asigna hablantes directamente a partir de la señal de audio, en lugar de encadenar detección de actividad de voz, segmentación y clustering. La variante "streaming" está diseñada para procesar audio de forma incremental, lo que permite obtener etiquetas de hablante con baja latencia mientras la conversación está en curso. La variante "4spk" está limitada a un máximo de cuatro hablantes simultáneos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los incluye. La conversión a GGUF y la cuantización Q8_0 las realiza LumeSec; los pesos por lo demás no se modifican respecto al modelo original de NVIDIA. No se documentan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Diarización de hablantes: identifica quién habla y cuándo, con soporte para hasta cuatro hablantes.
- Procesamiento en streaming: diseñado para etiquetar hablantes de forma incremental sobre audio en curso.
- Inferencia en dispositivo: el formato GGUF Q8_0 permite ejecución local sin depender de servicios en la nube.
- Integración en aplicaciones de actas y transcripción: pensado para el producto LumeSec Minutes.
- Verificación de integridad: los ficheros están fijados por revisión y verificados por SHA-256 en la aplicación.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes, ya que es un modelo especializado en diarización.

## Casos de uso

- Actas de reuniones en local: el modelo separa hasta cuatro voces en una reunión y permite etiquetar cada intervención en la transcripción, ejecutándose en el dispositivo del usuario gracias al formato GGUF Q8_0 y su reducido tamaño.
- Transcripción con atribución de hablante: se combina con un motor ASR para producir transcripciones donde cada segmento queda asociado a un hablante, útil en entornos con requisitos de privacidad.
- Análisis de entrevistas: en entrevistas de investigación o periodísticas con pocos interlocutores, el modelo permite medir tiempos de habla y turnos de palabra sin subir el audio a un servidor.
- Reuniones clínicas o legales: en contextos con datos sensibles, la inferencia local evita el envío de audio a terceros, y la diarización facilita la revisión posterior por hablante.
- Sistemas de subtitulado en vivo: al ser un modelo de streaming, puede alimentar subtítulos que indiquen el hablante activo con baja latencia en aplicaciones de accesibilidad.
- Integración en pipelines de transcripción existentes: al estar en GGUF, se puede cargar con runtimes compatibles dentro de una aplicación de escritorio o móvil que ya procese audio localmente.
- Control de calidad de grabaciones: permite detectar solapamientos de voz o identificar cuántos hablantes participan en una grabación antes de procesarla con otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 117,7 millones de parámetros en Q8_0, el peso de los pesos ronda los 120 MB; la VRAM adicional depende del búfer de audio y del runtime, pero en conjunto es muy reducida.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- GPU consumer: cabe holgadamente en GPU consumer (por ejemplo, series RTX 30/40) e incluso es viable en CPU.
- Opciones de despliegue: runtimes compatibles con GGUF; la model card menciona la aplicación LumeSec Minutes. No se detallan otros motores (llama.cpp, Ollama, vLLM) para este modelo concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| lumesec/diar_streaming_sortformer_4spk-v2.1-gguf | 117,7 M | no disponible | Diarizacion streaming 4 hablantes | NVIDIA Open Model License | GGUF Q8_0 |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | no disponible | no disponible | Diarizacion streaming 4 hablantes | NVIDIA Open Model License | safetensors (original) |
| Alternativas de diarizacion | no disponible | no disponible | Diarizacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Limitado a un máximo de cuatro hablantes; conversaciones con más participantes no se modelan correctamente.
- Es un modelo especializado en diarización: no genera texto ni realiza otras tareas.
- No se dispone de información sobre sesgos, idiomas soportados ni robustez ante acentos o ruido.
- Riesgo de confusión entre hablantes con voces similares o en solapamientos, inherente a la tarea; no cuantificado en la información disponible.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar sus términos antes de desplegarlo en producción.
- Esta versión GGUF la mantiene un tercero (LumeSec), no NVIDIA; la integridad se verifica por SHA-256 en la aplicación del autor, pero la responsabilidad de la conversión recae en LumeSec.
- No se documentan requisitos de contexto ni límites de duración de audio en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lumesec/diar_streaming_sortformer_4spk-v2.1-gguf
- Modelo base: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Aplicación LumeSec Minutes: https://lumesec.ai/minutes
