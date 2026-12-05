# diarizeapp/nemotron-3-diarization-onnx

## Resumen

Nemotron-3-Diarization-ONNX es la exportación a ONNX Runtime del modelo de diarización de hablantes Nemotron-3-Diarization, desarrollado originalmente por NVIDIA y redistribuido por el usuario diarizeapp. La diarización de hablantes resuelve el problema de determinar "quién habla y cuándo" en audio real, una tarea fundamental para transcribir reuniones, generar subtítulos con etiquetas de hablante o analizar llamadas. El modelo base sigue la estela de Sortformer y Streaming Sortformer, y es capaz de seguir hasta ocho hablantes que pueden solaparse en el tiempo.

La arquitectura es un transformer de 31 capas con frontend log-mel y un upsampler subpíxel, que produce probabilidades por hablante a resolución de 10 ms. El mismo checkpoint soporta inferencia en streaming (con latencias de buffer tan bajas como 80 ms, aunque la configuración mínima recomendada es de 0,32 s) y en modo offline con un buffer de 30,4 s. La exportación ONNX mantiene el núcleo acústico sin estado, de modo que la gestión del estado de streaming (caché AOSC y cola FIFO) queda del lado del runtime.

La relevancia de esta variante concreta es práctica: al estar en formato ONNX, puede ejecutarse con ONNX Runtime en CPU o GPU sin depender del stack completo de NeMo, lo que facilita su integración en servicios de producción ligeros. La licencia openmdw-1.1 permite uso comercial, y el repo ocupa 0,9 GB. No se han publicado cifras de descargas ni de idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas con frontend log-mel y upsampler subpíxel (estilo Sortformer / Streaming Sortformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; buffer de entrada configurable: 80 ms mínimo, 0,32 s recomendado en streaming, 30,4 s en modo offline; duración ilimitada con inferencia por chunks |
| Tipos de cuantización | no disponible (se distribuye en ONNX float32; el repo base apunta a una versión cuantizada de nvidia/Nemotron-3-Diarization) |
| Idiomas soportados | no disponible (la diarización es independiente del idioma en la práctica, pero no se documenta) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX (`diarizer.onnx` + `diarizer.onnx.data`); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema de diarización end-to-end que combina un frontend de características log-mel con un transformer de 31 capas y un upsampler subpíxel que eleva la resolución temporal hasta los 10 ms por frame. La salida es una matriz `speaker_probs` de forma `[batch, frames, 8]`, con ocho canales de hablante ordenados según el orden de primera aparición de cada voz en el audio, siguiendo el esquema de resolución de permutación de Sortformer. Esta ordenación por llegada evita el problema clásico de asignación de etiquetas entre segmentos.

Para streaming, el modelo adopta la Arrival-Order Speaker Cache (AOSC) y la cola FIFO de Streaming Sortformer: la caché conserva información de hablantes de chunks anteriores para mantener la identidad a lo largo del tiempo, y la cola FIFO aporta contexto de frames recientes en cada paso. El checkpoint exportado a ONNX es un núcleo acústico sin estado; la lógica de estado y chunking reside en el runtime. La validación de la exportación reporta una diferencia máxima absoluta de 3,117e-03 frente al forward del modelo original sobre una sonda de 10 s. No se dispone de detalles sobre el volumen de tokens de audio, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o ajuste fino con preferencias.

## Capacidades

- Diarización de hablantes end-to-end con hasta ocho hablantes simultáneos, incluyendo solapamientos.
- Inferencia en streaming con latencia de buffer configurable desde 80 ms (mínimo recomendado 0,32 s) y en modo offline con buffer de 30,4 s.
- Resolución temporal de salida configurable en múltiplos de 10 ms.
- Duración de audio ilimitada mediante inferencia por chunks.
- Etiquetado de hablante a nivel de palabra cuando se combina con transcripción (flujo `transcribe --diarize` en NeMo-Speech.cpp).
- Detección de actividad de voz implícita en la clasificación por frames de audio.
- Ejecución con ONNX Runtime en CPU y GPU (proveedores CUDA y CPU).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-step.

## Casos de uso

- Transcripción de reuniones con etiquetas de hablante: el modelo se ejecuta sobre el audio completo en modo offline (buffer de 30,4 s) y asigna cada segmento transcrito a un hablante, lo que permite generar actas con intervenciones atribuidas.
- Subtitulado en directo: con la configuración de streaming de 0,32 s de buffer, el modelo puede etiquetar hablantes en tiempo casi real para retransmisiones o videoconferencias.
- Análisis de llamadas de atención al cliente: la diarización separa agente y cliente en grabaciones de centros de contacto, habilitando métricas de tiempo de habla por rol y detección de solapamientos.
- Búsqueda y auditoría de archivos de audio: procesar un archivo histórico con inferencia por chunks permite indexar quién habla en cada momento sin límite de duración.
- Investigación en ciencias sociales y lingüística: cuantificar turnos de palabra, interrupciones y solapamientos en corpus de entrevistas o debates con hasta ocho participantes.
- Integración en pipelines de ASR con ONNX Runtime: al ser un núcleo sin estado, se puede desplegar en un microservicio que recibe audio de 16 kHz mono y devuelve probabilidades por frame, combinándolo con un motor ASR independiente.
- Herramientas de accesibilidad: generación de transcripciones con identificación de interlocutor para personas con discapacidad auditiva, ejecutables en local con NeMo-Speech.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo base remite a sus propias tablas de evaluación, pero no se incluyen cifras en el material proporcionado. El único dato de rendimiento disponible es la validación de la exportación ONNX: diferencia máxima absoluta de 3,117e-03 frente al forward del modelo original en una sonda de 10 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,9 GB, por lo que el peso en memoria en float32 es del orden de esa cifra más el estado de streaming.
- GPU recomendadas: no documentadas; al ejecutarse con ONNX Runtime, es compatible con cualquier GPU soportada por el proveedor CUDAExecutionProvider (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; también funciona en CPU con CPUExecutionProvider.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), NeMo-Speech.cpp para ejecución nativa local, y el stack NVIDIA NeMo Speech para entrenamiento y ajuste fino.
- Latencia y throughput: no disponibles; la latencia de buffer mínima es de 80 ms y la recomendada de 0,32 s en streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes máx. | Contexto / buffer | Formato | Licencia |
|---|---|---|---|---|---|
| diarizeapp/nemotron-3-diarization-onnx | Diarización end-to-end (Sortformer) | 8 | 80 ms a 30,4 s según configuración | ONNX | openmdw-1.1 |
| nvidia/Nemotron-3-Diarization | Diarización end-to-end (Sortformer) | 8 | 80 ms a 30,4 s | safetensors (NeMo) | openmdw-1.1 |
| pyannote/speaker-diarization (familia) | Pipeline de diarización | no disponible | no disponible | PyTorch | no disponible |
| Modelos de diarización clásicos (clustering + embeddings) | Pipeline modular | variable | no disponible | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico con alternativas; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- El modelo está diseñado para un máximo de ocho hablantes; con más participantes la asignación de canales puede degradarse.
- La ordenación de hablantes por primera aparición implica que las etiquetas son relativas al audio procesado, no identidades persistentes entre archivos distintos.
- El núcleo ONNX es sin estado: la implementación del streaming (AOSC y cola FIFO) debe gestionarla el desarrollador, y una gestión incorrecta puede romper la continuidad de identidades.
- La exportación introduce un error numérico de hasta 3,117e-03 frente al modelo original, aceptable para la mayoría de usos pero relevante en aplicaciones de muy alta precisión.
- No hay información sobre sesgos por acento, género, edad o idioma; la diarización puede rendir peor en audio con ruido, reverberación o voces muy similares.
- Riesgo de confusión de hablantes en solapamientos densos o con cambios de turno muy rápidos.
- La licencia openmdw-1.1 permite uso comercial según la model card, pero conviene revisar sus términos completos antes de desplegar en producción.
- El repo tiene 0 descargas y 1 like en el momento de la consulta: es una exportación de terceros, no oficial de NVIDIA, por lo que el soporte y las actualizaciones no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/nemotron-3-diarization-onnx
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Blog de NVIDIA sobre Nemotron Diarization: https://huggingface.co/blog/nvidia/nemotron-diarization
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- Repositorio NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guía CLI de diarización: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/cli.md#diarize-audio
- Repositorio NVIDIA NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
