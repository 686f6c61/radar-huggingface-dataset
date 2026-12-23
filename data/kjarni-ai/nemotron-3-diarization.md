# kjarni-ai/Nemotron-3-Diarization

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificación de "quién habla y cuándo") desarrollado por NVIDIA y redistribuido sin modificaciones por kjarni-ai en un formato empaquetado para la librería Kjarni. Su función es etiquetar cada segmento y cada palabra de una transcripción generada por modelos ASR como Whisper, Qwen3-ASR o Parakeet con el hablante correspondiente, soportando hasta ocho voces distintas en una misma grabación.

El modelo emplea una arquitectura Streaming Sortformer, una variante de diarización en streaming basada en transformers que permite procesar audio de forma incremental. Con aproximadamente 99,2 millones de parámetros y un tamaño de repositorio de 0,4 GB, está diseñado para ejecutarse de forma completamente local y offline, sin necesidad de NeMo, PyTorch ni CUDA, lo que reduce significativamente la huella de despliegue en entornos de producción.

Su relevancia actual radica en que cubre una carencia habitual en pipelines de transcripción: la atribución de hablantes. Al integrarse de forma nativa con motores ASR ligeros y ofrecer bindings en Python, Rust, C#, C++ y Go, permite construir sistemas de transcripción con diarización en aplicaciones de escritorio, dispositivos con recursos limitados y flujos de trabajo sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (diarización en streaming basada en transformer) |
| Parámetros totales | 99.226.504 (~99,2 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el tamaño de repo de 0,4 GB sugiere pesos en precisión reducida, pero no se detalla) |
| Idiomas soportados | no disponible (el modelo opera sobre características de audio, no sobre texto; la salida lingüística depende del modelo ASR asociado) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Nemotron-3-Diarization |
| Pipeline | voice-activity-detection |
| Librería | kjarni |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 718 |
| Fecha de creación | 2026-12-04 |
| Última actualización | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo se basa en Streaming Sortformer, una arquitectura de diarización de hablantes orientada a procesamiento en streaming. Este enfoque permite identificar y segmentar voces de forma incremental sobre el audio entrante, en lugar de requerir la grabación completa antes de emitir una decisión. El modelo soporta hasta ocho hablantes simultáneos y numera a los locutores desde 0 en el orden en que aparecen por primera vez, manteniendo su identificador cuando reaparecen tras una pausa.

La información disponible no detalla el número de tokens de audio empleados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Sí se indica que el modelo es un finetune de nvidia/Nemotron-3-Diarization redistribuido sin cambios por kjarni-ai, y que la integración con Kjarni añade lógica de post-procesado: cuando se especifica un número exacto de hablantes (`num_speakers`), el sistema conserva las voces escuchadas durante más tiempo si se detectan más de las indicadas, o recurre a ECAPA-TDNN para separar voces por su timbre si se detectan menos. También se asigna un hablante a cada palabra, de modo que un turno que cambia de voz a mitad de segmento se divide en el punto exacto del cambio.

## Capacidades

- Diarización de hablantes en streaming con soporte de hasta ocho voces simultáneas.
- Etiquetado de hablante a nivel de segmento y a nivel de palabra, con división automática de turnos cuando el locutor cambia dentro de un mismo segmento.
- Integración con transcripciones de Whisper, Qwen3-ASR y Parakeet dentro de Kjarni.
- Generación de subtítulos SRT y WebVTT con el nombre del hablante en cada cue.
- Restricción opcional del número de hablantes mediante `num_speakers`, con resolución de conflictos por duración de voz o por similitud de timbre (ECAPA-TDNN).
- Ejecución local y offline sin NeMo, PyTorch ni CUDA.
- Bindings nativos en Python, Rust, C#, C++ (C++23) y Go.
- Detección de actividad de voz (el pipeline del Hub es voice-activity-detection).

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo etiqueta cada intervención con su hablante, permitiendo generar actas con atribución correcta de declaraciones en grabaciones de hasta ocho participantes.
- Subtitulado de vídeo con identificación de locutor: la salida WebVTT y SRT incluye el nombre del hablante en cada cue, útil para contenido formativo, podcasts y vídeos corporativos.
- Sistemas de atención al cliente con grabación de llamadas: permite separar automáticamente las voces de agente y cliente para análisis de calidad, cumplimiento normativo y auditoría de conversaciones.
- Aplicaciones de escritorio offline: al no requerir CUDA ni PyTorch, el modelo puede empaquetarse en herramientas locales de transcripción para periodistas, investigadores o profesionales que trabajan sin conectividad.
- Análisis de contenido audiovisual a escala: integrado en pipelines con Whisper o Qwen3-ASR, permite procesar archivos de audio en lote y obtener transcripciones diarizadas para indexación y búsqueda.
- Investigación en ciencias sociales y análisis de discurso: la atribución precisa de turnos y palabras facilita el estudio de interacciones, tiempos de habla y dinámicas conversacionales en corpus de audio.
- Accesibilidad: la generación de transcripciones con identificación de hablante mejora la comprensión de contenido audiovisual para personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~99,2 M de parámetros y un repositorio de 0,4 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se especifica la precisión exacta de los pesos.
- GPU recomendadas: no disponible. Por su tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,4 GB), aunque no se detalla el modelo mínimo recomendado.
- Opciones de despliegue: librería Kjarni (nativa, sin NeMo, PyTorch ni CUDA), con bindings en Python, Rust, C#, C++ y Go. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Nemotron-3-Diarization | ~99,2 M | no disponible | openmdw-1.1 | Hugging Face, vía Kjarni |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos de diarización (p. ej. pyannote, NeMo diarization) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El modelo base nvidia/Nemotron-3-Diarization es el referente directo, y la versión de kjarni-ai se diferencia por el empaquetado para ejecución local sin dependencias de NeMo, PyTorch ni CUDA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo de diarización sobre características de audio, podría presentar sesgos en función de la voz, el acento o el idioma del hablante, pero no se documentan.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo principal es la atribución incorrecta de hablantes en grabaciones con voces similares, solapamientos o ruido.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de audio procesable ni los idiomas cubiertos. La salida lingüística depende del modelo ASR asociado (Whisper, Qwen3-ASR o Parakeet).
- Restricciones de licencia: licencia openmdw-1.1 (etiquetada como "other" en el Hub). Es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial y redistribución.
- Caveats para producción: el modelo está pensado para ejecutarse dentro de Kjarni; su uso fuera de esa librería requeriría adaptar el formato de pesos y el pipeline de inferencia. La documentación no detalla el rendimiento en condiciones de ruido, solapamiento de voces o más de ocho hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Guía de uso sin NeMo ni PyTorch: https://kjarni.ai/blog/nemotron-diarization-without-nemo/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding Go: https://github.com/kjarni-ai/kjarni-go
- Modelo ECAPA-TDNN: https://huggingface.co/kjarni-ai/ecapa-voxceleb
- Instalación: https://kjarni.ai/install.sh
- Paper referenciado: arXiv:2611.12246
