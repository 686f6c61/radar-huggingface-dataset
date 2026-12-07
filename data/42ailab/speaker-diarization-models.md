# 42ailab/Speaker-Diarization-Models

## Resumen

Speaker Diarization Models es un paquete de modelos ONNX para diarizacion de hablantes (identificar "quien habla y cuando" en una grabacion con multiples voces) desarrollado por 42ailab. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y empaquetado de pesos abiertos de terceros: la segmentacion proviene de pyannote/segmentation-3.0 (licencia MIT) y los embeddings de voz de WeSpeaker (licencia Apache-2.0), con un pipeline de despliegue inspirado en avencera/speakrs. El objetivo es ejecutar la diarizacion de forma completamente local, sin nube, en macOS, Windows y Linux.

El modelo resuelve un problema concreto: las transcripciones automaticas indican que se dijo, pero no quien lo dijo. En reuniones, entrevistas, podcasts o grabaciones de atencion al cliente esta distincion es critica. El paquete encadena tres etapas (segmentacion, extraccion de voiceprints y clustering) y genera etiquetas de hablante por segmento.

La relevancia actual radica en su caracter offline y su licencia permisiva combinada (MIT + Apache 2.0), que permite integrarlo en productos comerciales sin depender de servicios en la nube. El repositorio ocupa 0,4 GB y se distribuye en formato ONNX, lo que facilita el despliegue multiplataforma con aceleracion opcional (CoreML en Apple Silicon, CUDA en NVIDIA) o en CPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: segmentacion neuronal (pyannote/segmentation-3.0) + embeddings de hablante (WeSpeaker) + clustering |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos convertidos a ONNX; no se detallan niveles de cuantizacion) |
| Idiomas soportados | zh, en (segun metadatos; la tarea es acustica y depende del modelo de transcripcion asociado) |
| Licencia | MIT + Apache 2.0 (licencia combinada; el campo `license` figura como "other") |
| Formato de pesos | ONNX (archivo `segmentation-3.0.onnx` entre otros) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo propio: reutiliza pesos abiertos y los convierte a ONNX. La primera etapa es un modelo de segmentacion de pyannote (segmentation-3.0) que detecta tramos con voz y puntos de cambio de hablante. La segunda extrae vectores de voiceprint con WeSpeaker para cada segmento corto. La tercera aplica clustering sobre esos vectores para agrupar segmentos de la misma persona y asignar etiquetas (Hablante 1, Hablante 2, etc.).

El trabajo de 42ailab consiste en la conversion, el empaquetado y la verificacion de que la calidad no se degrada tras la conversion, ademas de seleccionar rutas de aceleracion por plataforma: CoreML para Apple Silicon, CUDA para GPU NVIDIA y ejecucion en CPU sin GPU dedicada. No se documentan datos de entrenamiento propios, numero de tokens ni procesos de RLHF/DPO, ya que el modelo es una build de despliegue de modelos preexistentes.

## Capacidades

- Diarizacion de hablantes: identifica quien habla en cada segmento de una grabacion multi-voz.
- Deteccion de actividad de voz (VAD) mediante la etapa de segmentacion.
- Deteccion de puntos de cambio de hablante dentro de una conversacion.
- Extraccion de embeddings de hablante (voiceprints) para agrupar voces similares.
- Ejecucion 100% local y offline en macOS, Windows y Linux.
- Aceleracion opcional: CoreML en Apple Silicon, CUDA en NVIDIA y fallback a CPU.
- Integracion con transcripcion: se usa junto a un modelo ASR (el autor cita Qwen3-ASR) para anadir la dimension de hablante.
- No transcribe por si mismo: es un modelo de mejora sobre la transcripcion.

## Casos de uso

- Actas de reunion: procesar la grabacion, diarizar y cruzar las etiquetas con la transcripcion para organizar las notas por participante y ver la posicion de cada parte.
- Entrevistas y podcasts: separar conductor de invitado para preparar transcripciones y citas atribuidas correctamente.
- Atencion al cliente y control de calidad: distinguir agente de cliente y analizar cada intervencion por separado en grabaciones de llamadas.
- Analisis de entrevistas de investigacion: etiquetar turnos de habla en estudios cualitativos sin subir material sensible a la nube.
- Generacion de subtitulos con atribucion: combinar con un ASR para producir subtitulos que indiquen el hablante en contenido audiovisual.
- Documentacion clinica o legal confidencial: diarizar grabaciones sensibles en local, evitando la exposicion de datos a servicios externos.
- Investigacion en procesamiento de voz: usar el pipeline ONNX como componente reproducible para experimentos de segmentacion y clustering.

## Benchmarks y rendimiento

| Metrica | Resultado | Fuente |
|---|---|---|
| DER en VoxConverse Dev (CoreML) | ~7,1% | Benchmark publico de speakrs (tercero, no medido por 42ailab) |
| DER de referencia pyannote community-1 | ~7,2% | Referencia publica citada por el autor |
| Velocidad en Apple Silicon (CoreML) | ~380x tiempo real (5 min de audio en ~0,8 s) | Medicion propia del autor en M3 Max |
| Velocidad en CPU convencional | ~1,9x tiempo real (5 min de audio en ~2,6 min) | Medicion propia del autor |
| Memoria en CPU convencional | ~1,2 GB | Medicion propia del autor |
| Correctitud en conversacion china de 2 personas (5 min) | Separa correctamente 2 hablantes con puntos de cambio sensatos | Verificacion propia del autor |

## Requisitos de hardware

- VRAM estimada: no disponible; el pipeline esta pensado para ejecucion en CPU y aceleradores integrados, con consumo de memoria en CPU de aproximadamente 1,2 GB.
- GPU recomendadas: GPU NVIDIA con CUDA para aceleracion; Apple Silicon con CoreML para aceleracion en macOS.
- Cabe en GPU de consumo: si, el paquete esta disenado para funcionar incluso sin GPU dedicada; en CPU convencional opera a velocidad utilizable.
- Opciones de despliegue: runtime ONNX; empaquetado para la aplicacion de escritorio 42model; integrable en pipelines propios mediante ONNX Runtime con ejecucion CoreML, CUDA o CPU.
- Latencia y throughput: ~380x tiempo real en Apple Silicon (CoreML) y ~1,9x tiempo real en CPU convencional, segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/uso | Licencia | Disponibilidad |
|---|---|---|---|---|
| 42ailab Speaker Diarization Models | Pipeline ONNX (pyannote + WeSpeaker) | Diarizacion local, audio por ventanas | MIT + Apache 2.0 | Hugging Face, ModelScope, app 42model |
| pyannote/segmentation-3.0 | Modelo de segmentacion | Base de la segmentacion de este paquete | MIT | Hugging Face |
| pyannote community-1 | Pipeline de diarizacion | Referencia DER ~7,2% en VoxConverse Dev | Consultar model card | Hugging Face |
| WeSpeaker | Embeddings de hablante | Extraccion de voiceprints | Apache 2.0 | GitHub, Hugging Face |

## Limitaciones y advertencias

- No transcribe: requiere un modelo ASR externo (el autor cita Qwen3-ASR) para obtener el texto; solo aporta la etiqueta de hablante.
- Habla solapada: cuando dos personas hablan a la vez, la atribucion de hablante puede ser imprecisa, una dificultad comun en diarizacion.
- Velocidad en CPU: a ~1,9x tiempo real es usable pero claramente mas lenta que las rutas aceleradas; para grabaciones largas conviene una maquina con aceleracion.
- Idiomas declarados limitados a zh y en en los metadatos; el comportamiento en otros idiomas no esta documentado.
- Licencia combinada: el campo `license` figura como "other" con nombre "mit-and-apache-2.0"; conviene revisar los terminos de cada componente (pyannote MIT, WeSpeaker Apache 2.0) antes de uso comercial.
- El dato de DER (~7,1%) procede de un benchmark de terceros (speakrs) y no ha sido medido por el autor ni por pyannote oficial.
- Las mediciones de velocidad, memoria y correctitud son del autor en un Apple M3 Max y pueden no reproducirse en otro hardware.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el clustering puede asignar etiquetas erroneas en grabaciones con ruido o voces muy similares.

## Enlaces

- Hugging Face: https://huggingface.co/42ailab/Speaker-Diarization-Models
- ModelScope: https://modelscope.cn/models/42ailab/Speaker-Diarization-Models
- Sitio del autor: https://42ailab.com
- pyannote-audio (GitHub): https://github.com/pyannote/pyannote-audio
- WeSpeaker (GitHub): https://github.com/wenet-e2e/wespeaker
- avencera/speakrs (GitHub): https://github.com/avencera/speakrs
- Benchmarks de speakrs: https://github.com/avencera/speakrs/tree/master/benchmarks
- Qwen3-ASR (modelo ASR complementario): https://huggingface.co/Qwen/Qwen3-ASR-0.6B
