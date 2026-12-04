# jpgatts/Nemotron-3-Diarization-GGUF

## Resumen

Nemotron 3 Diarization es un modelo de diarización de hablantes desarrollado por NVIDIA, orientado a la detección de actividad de voz y a la segmentación de quién habla en cada momento dentro de una señal de audio. Este repositorio concreto, publicado por el usuario jpgatts, no es el modelo original, sino una conversión a formato GGUF del checkpoint oficial de NVIDIA, pensada para su uso con el motor transcribe.cpp. La conversión no altera los pesos ni el entrenamiento: solo cambia el contenedor de fichero.

El modelo base cuenta con 99.259.800 parámetros (aproximadamente 99 millones), lo que lo sitúa en la categoría de modelos ligeros especializados en tareas de audio. Su pipeline declarado es voice-activity-detection y está etiquetado como speaker-diarization, lo que refleja su doble función: detectar tramos de voz activa y asignar cada tramo a un hablante concreto. Es relevante para desarrolladores que necesitan diarización local, sin dependencias de servicios en la nube, sobre todo en entornos donde el coste por minuto de audio o la privacidad son críticos.

La conversión se distribuye en cuantización Q8_0 con un tamaño de repositorio de 0,1 GB, lo que facilita su despliegue en máquinas modestas. La licencia es OpenMDW 1.1, una licencia de pesos abiertos de NVIDIA. El modelo está pensado para integrarse en pipelines de transcripción que necesiten separar interlocutores antes o después del reconocimiento automático del habla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarización de hablantes; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 99.259.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (128 tensores en Q8_0, 229 en F32); el repositorio base admite conversión BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | GGUF (fichero `Nemotron-3-Diarization-Q8_0.gguf`, 108.664.352 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza como modelo de diarización de hablantes y detección de actividad de voz. El repositorio de conversión no aporta datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el autor declara explícitamente que el modelo, su entrenamiento y su evaluación son de NVIDIA y que esta conversión solo cambia el formato de fichero.

El proceso de conversión sí está documentado con precisión: se parte del checkpoint `Nemotron-3-Diarization.nemo` de NVIDIA en la revisión `f667ed73aee57d40cc39428eb768b4fd87a0a29e`, se genera un GGUF en BF16 mediante el script `scripts/convert-nemotron3_diar.py` del pull request 175 de transcribe.cpp y después se cuantiza a Q8_0 con `transcribe-quantize --quant Q8_0`. No hubo entrenamiento ni fine-tuning. La innovación técnica destacable de este repositorio es, por tanto, la propia conversión a GGUF y su integración en la familia `nemotron3_diar` de transcribe.cpp.

## Capacidades

- Diarización de hablantes: identifica y separa los distintos interlocutores presentes en una señal de audio.
- Detección de actividad de voz (VAD): localiza los tramos con voz activa frente a silencios o ruido.
- Segmentación temporal: produce tramos con marcas de inicio y fin asociadas a cada hablante.
- Integración en pipelines de transcripción: sirve como etapa previa o paralela al reconocimiento automático del habla.
- Ejecución local: al estar en GGUF y ser un modelo de ~99 M de parámetros, puede ejecutarse en CPU o GPU sin servicios externos.
- Compatibilidad con transcribe.cpp: requiere una versión de transcribe.cpp que incluya la familia `nemotron3_diar` (pull request 175).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo segmenta el audio por interlocutor y permite que el pipeline de ASR etiquete cada frase con quién la pronunció, útil en actas automáticas y resúmenes.
- Subtitulado de entrevistas y podcasts: al separar voces, se pueden generar subtítulos con etiquetas de hablante y mejorar la legibilidad en contenido con múltiples participantes.
- Análisis de llamadas de atención al cliente: la diarización permite distinguir agente y cliente para calcular tiempos de habla, solapamientos y turnos de conversación en grabaciones de contact center.
- Investigación en ciencias sociales y lingüística: segmentación automática de corpus orales para estudios de turnos de palabra, interrupciones y patrones conversacionales.
- Sistemas de reunión y videoconferencia: detección de voz activa para activar micrófonos, silenciar ruido o resaltar al hablante en herramientas colaborativas.
- Preprocesado para modelos de reconocimiento del habla: la VAD reduce el audio a procesar, ahorrando cómputo y mejorando la precisión del ASR al eliminar silencios.
- Archivado y búsqueda de audio: indexación de grabaciones por hablante para permitir búsquedas del tipo "qué dijo esta persona" en grandes volúmenes de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero GGUF Q8_0 ocupa 108.664.352 bytes (unos 104 MiB), por lo que la VRAM necesaria para cargarlo es mínima, del orden de unos pocos cientos de MiB incluyendo buffers de inferencia.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4060 o superiores; también puede ejecutarse en CPU.
- GPU recomendadas: no se especifican en la información disponible; dado el tamaño, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente.
- Opciones de despliegue: transcribe.cpp con soporte para la familia `nemotron3_diar` (pull request 175). El repositorio advierte que una versión de transcribe.cpp sin esa familia no carga el fichero, y que este GGUF no es el de NVIDIA para NeMo-Speech.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, la categoría de diarización de hablantes incluye herramientas como pyannote.audio y modelos de NVIDIA para NeMo, pero no se aportan aquí parámetros, contexto ni rendimiento de esas alternativas que permitan una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nemotron 3 Diarization (GGUF, este repo) | 99.259.800 | no disponible | OpenMDW 1.1 | GGUF Q8_0 |
| Alternativas de diarización | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio es una conversión no oficial: no está hecho, revisado ni respaldado por NVIDIA. Para límites, sesgos y evaluación hay que remitirse a la model card original de NVIDIA incluida en `nvidia/README.md`.
- Requiere una versión de transcribe.cpp que incluya la familia `nemotron3_diar`; las versiones publicadas sin esa familia no cargan el fichero.
- No es compatible con el GGUF de NVIDIA para NeMo-Speech.cpp; son formatos y runtimes distintos.
- No se documentan en la información disponible los sesgos conocidos, el riesgo de alucinación ni las limitaciones de idioma del modelo base.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el repositorio incluye `LICENSE`, `NOTICE` y los avisos de origen en `nvidia/`.
- Al ser una cuantización Q8_0, puede haber diferencias menores de precisión frente al checkpoint original en BF16, aunque no se cuantifican en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jpgatts/Nemotron-3-Diarization-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3-Diarization
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Pull request 175 de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/pull/175
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
