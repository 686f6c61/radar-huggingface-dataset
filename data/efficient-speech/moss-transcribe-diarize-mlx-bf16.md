# efficient-speech/MOSS-Transcribe-Diarize-MLX-BF16

## Resumen

MOSS-Transcribe-Diarize-MLX-BF16 es una conversion a formato MLX en precision bfloat16 de los pesos originales de OpenMOSS-Team/MOSS-Transcribe-Diarize, un modelo de reconocimiento automatico del habla que transcribe audio con marcas de tiempo y etiquetas de hablante (diarizacion) en una sola pasada. La conversion la firma efficient-speech y esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX, no en GPUs NVIDIA ni en CPU generica.

El modelo resuelve un problema concreto: obtener transcripciones con segmentacion temporal y atribucion de interlocutor sin encadenar dos sistemas independientes (un ASR y un motor de diarizacion). Con 908.513.280 parametros (alrededor de 0,9 mil millones) y un repositorio de 1,8 GB en bfloat16, es un modelo de tamano medio que prioriza el despliegue local sobre el rendimiento de un servidor de gran escala.

Su relevancia actual radica en que acompana a Murmur, un sistema de inferencia para reconocimiento de voz de formato largo, y a un runtime MLX independiente para transcripcion local. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors facilitan su integracion en productos, aunque la informacion publicada sobre idiomas, contexto de audio y benchmarks es practicamente inexistente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla con diarizacion; requiere custom_code) |
| Parametros totales | 908.513.280 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |
| Modelo base | OpenMOSS-Team/MOSS-Transcribe-Diarize |
| Libreria | mlx |
| Tamano del repositorio | 1,8 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Se sabe que es un modelo de transcripcion con diarizacion que produce, en una sola salida, texto, marcas de tiempo y etiquetas de hablante. El repositorio declara la etiqueta custom_code, lo que implica que la carga requiere codigo especifico del autor y no basta con un AutoModel estandar de Transformers. Los pesos se distribuyen en safetensors en bfloat16, convertidos desde los pesos originales de OpenMOSS-Team.

No hay informacion publicada sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica innovacion documentada es de despliegue: la conversion a MLX bfloat16 para ejecucion nativa en Apple Silicon, acompanada del runtime mlx-MOSS-Transcribe-Diarize y del sistema Murmur para audio de formato largo.

## Capacidades

- Transcripcion de voz a texto con marcas de tiempo por segmento.
- Diarizacion de hablantes: atribuye cada segmento a un interlocutor identificado.
- Procesamiento de audio de formato largo a traves del sistema Murmur, segun la model card.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Interfaz de linea de comandos con modo estricto (`--strict`) en el runtime mtd-mlx.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision o audio mas alla de ASR: no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo genera texto con marcas de tiempo y etiquetas de hablante, lo que permite construir actas con turnos atribuidos sin postprocesar una salida ASR plana.
- Subtitulado con identificacion de interlocutor: las marcas temporales permiten alinear subtitulos y anadir prefijos de hablante en contenido con varias personas, util para video corporativo o educativo.
- Analisis de entrevistas cualitativas: en investigacion social o de mercado, la diarizacion facilita separar entrevistador y entrevistado y citar fragmentos con su marca temporal.
- Atencion al cliente y calidad: transcripcion de llamadas grabadas en local para auditar guiones, detectar incidencias y medir tiempos de intervencion por agente, sin enviar audio a la nube.
- Documentacion clinica o legal en local: al ejecutarse en Apple Silicon con MLX, permite procesar audio sensible en el propio dispositivo, lo que reduce la exposicion de datos a terceros.
- Prototipado rapido en macOS: desarrolladores que trabajan en portatiles Apple pueden validar pipelines de ASR con diarizacion usando el runtime mtd-mlx antes de mover la carga a un servidor.
- Pipeline de accesibilidad: generacion de transcripciones etiquetadas por hablante para contenido audiovisual destinado a personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, DER (diarization error rate), latencia ni throughput, ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para memoria unificada de Apple Silicon. Con 908 millones de parametros en bfloat16, los pesos ocupan aproximadamente 1,8 GB, mas el estado del runtime y los buffers de audio.
- GPU recomendadas: no disponible. El formato MLX esta orientado a chips Apple M1, M2, M3 y M4; no se documenta soporte para A100, H100 ni RTX 4090 en este repositorio.
- Cabe en consumer GPU: no esta disenado para GPUs de consumo NVIDIA. En Apple Silicon, 1,8 GB de pesos encajan en cualquier Mac con memoria unificada de 8 GB o superior, aunque el margen real depende del runtime.
- Opciones de despliegue: runtime MLX independiente `mlx-MOSS-Transcribe-Diarize` con el comando `mtd-mlx`; sistema Murmur para audio de formato largo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Diarizacion integrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-MLX-BF16 | 908,5 M | no disponible | Si | Apache 2.0 | MLX (Apple Silicon) |
| Whisper large-v3 (referencia de la categoria) | 1.550 M | 30 s por ventana | No (requiere pipeline aparte) | MIT | PyTorch, whisper.cpp, faster-whisper |
| Whisper small (referencia de tamano) | 244 M | 30 s por ventana | No | MIT | PyTorch, whisper.cpp, faster-whisper |

La comparacion con Whisper se ofrece como referencia de categoria porque la model card no propone alternativas. La diferencia principal es que MOSS-Transcribe-Diarize integra la diarizacion en la salida, mientras que Whisper exige un motor externo de diarizacion. Los datos de rendimiento comparado no estan disponibles.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos demograficos, acentos o variedades dialectales; el rendimiento en espanol de Espana no esta documentado.
- Riesgo de alucinacion en audio con ruido, silencios largos o solapamiento de hablantes: no se han publicado tasas de error que permitan acotarlo.
- La cobertura de idiomas es "no disponible"; no se debe asumir multilingue sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo custom pueden imponer condiciones adicionales que conviene revisar en el repositorio upstream.
- Dependencia de MLX y de Apple Silicon: no es portable a servidores NVIDIA sin reconvertir los pesos.
- Requiere custom_code; la carga con herramientas estandar de Transformers puede fallar.
- El repositorio tiene 45 descargas y 0 likes, lo que indica poca validacion comunitaria y ausencia de pruebas independientes.
- La diarizacion asigna etiquetas anonimas de hablante; no identifica personas por nombre sin un paso adicional de reconocimiento de locutor.
- No se documentan limites de duracion de audio por inferencia; para formato largo se remite a Murmur, cuyo comportamiento no esta detallado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efficient-speech/MOSS-Transcribe-Diarize-MLX-BF16
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize/tree/10304d926740cf5a5cee05a268086e3265197910
- Runtime MLX independiente: https://github.com/vanch007/mlx-MOSS-Transcribe-Diarize/tree/d2546316f76e93947e8d99a17fb88652f8ad6ab2
- Sistema Murmur: https://github.com/uw-syfi/Murmur
