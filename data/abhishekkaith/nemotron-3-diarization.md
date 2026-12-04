# abhishekkaith/Nemotron-3-Diarization

## Resumen

Nemotron 3 Diarization es un modelo de pesos abiertos de diarización de hablantes ("quién habló y cuándo") desarrollado por NVIDIA, diseñado para audio del mundo real con soporte tanto de inferencia en streaming como offline. El modelo sigue la estela de Sortformer y Streaming Sortformer, resolviendo la permutación de hablantes mediante la ordenación de sus canales de salida según el orden de primera llegada de cada hablante en el audio de entrada. Maneja hasta ocho hablantes simultáneos.

Técnicamente adopta la Arrival-Order Speaker Cache (AOSC) y una cola FIFO para la inferencia en streaming: la AOSC retiene información de hablantes de fragmentos anteriores para preservar identidades a lo largo del tiempo, mientras que la cola FIFO aporta contexto de tramas recientes en cada paso de procesamiento. Un único checkpoint soporta latencias de buffer de entrada tan bajas como 80 ms, aunque la configuración mínima recomendada es de 0,32 s, y la configuración de estilo offline emplea un buffer de 30,4 s.

La relevancia actual del modelo radica en que unifica streaming y procesamiento offline en un solo checkpoint con resolución de salida configurable en múltiplos de 10 ms y duración de audio ilimitada mediante inferencia por fragmentos. La ficha corresponde a una copia no modificada del repositorio oficial `nvidia/Nemotron-3-Diarization` en la revisión `52a432672732425e4c19765b9fec9b5810e6f4ba`, publicada por el usuario abhishekkaith.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer con Streaming Sortformer (AOSC + cola FIFO); diarizacion de hablantes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | buffer de entrada configurable: 80 ms minimo, 0,32 s recomendado, 30,4 s en modo offline; duracion ilimitada con inferencia por fragmentos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma en principio) |
| Licencia | openmdw-1.1 |
| Formato de pesos | no disponible (repositorio de 0,2 GB; runtime NeMo `.nemo` referenciado en la model card) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Sortformer, un transformer de diarización que resuelve el problema de permutación de hablantes ordenando los canales de salida según la primera llegada de cada hablante en el audio. Para el modo streaming incorpora la Arrival-Order Speaker Cache (AOSC), que conserva información de hablantes de fragmentos previos, junto con una cola FIFO que proporciona contexto de tramas recientes en cada paso. La resolución de salida es configurable en múltiplos de 10 ms y el procesamiento por fragmentos permite audio de duración ilimitada.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque remite al paper de investigación (arXiv:2611.12246) para los detalles de arquitectura, entrenamiento y evaluación. Tampoco se especifica si hubo RLHF/DPO ni otras innovaciones de entrenamiento más allá del esquema de cache y cola descrito. El modelo se distribuye como un único checkpoint que cubre tanto el modo streaming como el offline.

## Capacidades

- Diarización de hablantes ("quién habló y cuándo") con soporte de hasta ocho hablantes.
- Inferencia en streaming con latencia de buffer configurable (mínimo 80 ms, recomendado 0,32 s).
- Inferencia offline con buffer de 30,4 s.
- Duración de audio ilimitada mediante inferencia por fragmentos.
- Resolución de salida configurable en múltiplos de 10 ms.
- Etiquetado de hablantes a nivel de palabra cuando se combina con transcripción (`nemo-speech transcribe --diarize --json`).
- Detección de actividad de voz (pipeline declarado: voice-activity-detection).
- Entrada en múltiples formatos: fichero WAV individual, lista de ficheros, arrays numpy o manifiesto JSONL.
- Ejecución local mediante runtime nativo en C++ (NeMo-Speech.cpp) o mediante NVIDIA NeMo Speech en Python.

## Casos de uso

- Transcripción de reuniones con atribución de hablantes: el modelo añade etiquetas de hablante a nivel de palabra sobre la transcripción, permitiendo generar actas donde cada intervención queda atribuida a su participante.
- Subtitulado y análisis de reuniones en tiempo real: con latencias de buffer desde 0,32 s y soporte de streaming, puede integrarse en pipelines de videoconferencia para identificar al hablante activo mientras se produce el audio.
- Análisis de llamadas de atención al cliente: la diarización permite separar las intervenciones del agente y del cliente, habilitando métricas de tiempo de habla, turnos y cumplimiento de guiones.
- Generación de datos etiquetados para entrenamiento de ASR: el modelo puede procesar grandes volúmenes de audio offline (buffer de 30,4 s, duración ilimitada por fragmentos) para producir anotaciones de hablante que alimenten el entrenamiento de modelos de reconocimiento de voz.
- Investigación en lingüística y ciencias sociales: el etiquetado automático de turnos de habla facilita el análisis de corpus de conversaciones multi-participante con hasta ocho hablantes.
- Indexación y búsqueda de archivos de audio: la diarización permite segmentar y etiquetar archivos largos de audio (podcasts, entrevistas, grabaciones de reuniones) para su posterior búsqueda por hablante.
- Despliegue en dispositivos locales: el runtime NeMo-Speech.cpp permite ejecutar la diarización de forma nativa en C++ sin depender de Python, útil en entornos con recursos limitados o requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, pero no se especifica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible en la model card. El ejemplo de carga usa `map_location='cuda'`, lo que sugiere ejecución en GPU, pero no se enumeran modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: NVIDIA NeMo Speech (Python 3.12+, Cython, PyTorch reciente, `nemo-toolkit[asr]`) y NeMo-Speech.cpp (runtime nativo en C++ con comandos `nemo-speech diarize` y `nemo-speech transcribe --diarize --json`).
- Latencia y throughput estimados: latencia de buffer de entrada desde 80 ms (recomendado 0,32 s); no se publican cifras de throughput ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / buffer | Hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Diarization | no disponible | 80 ms a 30,4 s (configurable); duracion ilimitada por fragmentos | hasta 8 | openmdw-1.1 | Hugging Face (NVIDIA y copia) |
| Sortformer (predecesor) | no disponible | offline | no disponible | no disponible | no disponible |
| Streaming Sortformer (predecesor) | no disponible | streaming (AOSC + FIFO) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni el impacto en distintos acentos, idiomas o calidades de audio.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de asignación errónea de hablantes, especialmente con voces similares o solapamientos.
- Límite de ocho hablantes simultáneos; no se especifica el comportamiento con más participantes.
- No se detallan los idiomas soportados ni el rendimiento por idioma.
- La licencia openmdw-1.1 permite uso comercial según la model card ("ready for commercial or non-commercial use"), pero conviene revisar los términos completos de la licencia antes de un despliegue en producción.
- La copia corresponde a un repositorio de terceros (abhishekkaith) que replica el oficial sin cambios; no es una release oficial y sus autores no la respaldan.
- No se especifican requisitos de hardware ni consumo de memoria, lo que dificulta la planificación de despliegues.
- El modelo está orientado exclusivamente a diarización y VAD; no genera transcripciones por sí mismo (el etiquetado a nivel de palabra requiere combinarlo con un ASR).

## Enlaces

- Repositorio Hugging Face (copia): https://huggingface.co/abhishekkaith/Nemotron-3-Diarization
- Repositorio oficial: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Revisión replicada: https://huggingface.co/nvidia/Nemotron-3-Diarization/tree/52a432672732425e4c19765b9fec9b5810e6f4ba
- Blog de NVIDIA: https://huggingface.co/blog/nvidia/nemotron-diarization
- Paper de investigación: https://arxiv.org/abs/2611.12246
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guía de diarización de NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/cli.md#diarize-audio
- NVIDIA NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Licencia openmdw-1.1: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Referencias adicionales citadas en los tags: arXiv:2409.06656, arXiv:2507.18446, arXiv:2605.15442, arXiv:2507.09226, arXiv:2408.13106
