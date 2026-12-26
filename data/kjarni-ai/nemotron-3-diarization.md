# kjarni-ai/Nemotron-3-Diarization

## Resumen
Nemotron-3-Diarization es un modelo de diarizacion de hablantes (identificar "quien habla y cuando") publicado por NVIDIA y redistribuido sin cambios por kjarni-ai en Hugging Face para su uso dentro del runtime nativo Kjarni. El modelo etiqueta con un identificador de hablante cada segmento y cada palabra de transcripciones generadas por Whisper, Qwen3-ASR o Parakeet, y esta pensado para funcionar en local sin depender de NeMo, PyTorch ni CUDA.

Se trata de un modelo pequeno, de 99.226.504 parametros (unos 400 MB en el repositorio), basado en una arquitectura Streaming Sortformer para diarizacion en streaming, con soporte de hasta ocho hablantes simultaneos y deteccion de actividad de voz (pipeline declarado: voice-activity-detection). Su relevancia actual reside en que permite anotar transcripciones multihablante en entornos offline y en multiples lenguajes de programacion (Python, Rust, C#, C++, Go) mediante una unica libreria nativa, lo que simplifica la integracion en pipelines de transcripcion sin pila de ML pesada.

La ficha se elabora con la informacion disponible en la model card y los metadatos del Hub; los datos tecnicos que no aparecen alli se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (diarizacion de hablantes) |
| Parametros totales | 99.226.504 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre audio; los ejemplos de la model card usan ingles) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Nemotron-3-Diarization |
| Libreria | kjarni |
| Tamano del repositorio | 0.4 GB |
| Pipeline declarado | voice-activity-detection |
| Maximo de hablantes | 8 |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Streaming Sortformer, disenada para diarizacion de hablantes en flujo continuo: predice la actividad de cada hablante a lo largo del tiempo y permite asignar identificadores consistentes a lo largo de una conversacion (en el ejemplo de la model card, un hablante recupera su numero cuando vuelve a intervenir). Se apoya en deteccion de actividad de voz y, cuando el numero de hablantes es inferior al detectado, distingue voces mediante un modelo ECAPA-TDNN (kjarni-ai/ecapa-voxceleb). El modelo es una redistribucion sin cambios del checkpoint original de NVIDIA.

No hay informacion disponible sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card referencia el articulo arXiv:2611.12246 como documentacion asociada.

## Capacidades
- Diarizacion de hablantes: asigna un identificador a cada segmento y a cada palabra de la transcripcion, hasta un maximo de ocho hablantes.
- Segmentacion por cambio de turno: si un turno cambia a mitad de segmento, lo divide en el punto de cambio.
- Deteccion de actividad de voz (VAD) como pipeline declarado.
- Integracion con transcripciones de Whisper, Qwen3-ASR y Parakeet dentro de Kjarni.
- Parametro `num_speakers` para forzar un numero exacto de hablantes; si se detectan mas, conserva las voces de mayor duracion y reasigna las palabras de las demas al hablante mas cercano.
- Salida en formatos SRT y WebVTT con el hablante indicado en cada cue.
- Ejecucion local y offline sin NeMo, PyTorch ni CUDA.
- API nativa en Python, Rust, C#, C++ (C++23) y Go mediante la libreria Kjarni.

## Casos de uso
- Transcripcion de reuniones y actas: combinar el modelo con Whisper o Qwen3-ASR en Kjarni para generar actas con intervenciones atribuidas por hablante y exportarlas a SRT o WebVTT, sin infraestructura de GPU.
- Subtitulado de entrevistas y podcasts: etiquetar cada cue con su hablante y dividir turnos que cambian a mitad de segmento, lo que mejora la legibilidad de los subtitulos.
- Analisis de llamadas de atencion al cliente: separar la voz del agente y la del cliente en grabaciones para calcular tiempos de habla, turnos y silencios por rol.
- Investigacion cualitativa con entrevistas: procesar grabaciones en local (sin subir audio a la nube) y obtener transcripciones diarizadas para analisis posterior.
- Aplicaciones de escritorio o embebidas: al distribuirse como libreria nativa sin CUDA ni PyTorch y con unos 400 MB, encaja en herramientas locales de toma de notas o grabacion en equipos sin GPU.
- Archivado y busqueda de audio: diarizar grandes volumenes de grabaciones offline para indexar por hablante y permitir busquedas del tipo "quien dijo que" en el archivo.
- Verificacion de hablantes en entornos con numero conocido de participantes: con `num_speakers` fijado (por ejemplo, 2) en grabaciones con dos interlocutores, se obtiene una asignacion estable y se descartan voces esporadicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0.4 GB y la model card indica que el modelo "ronda los 400 MB", lo que sugiere un consumo bajo en memoria, aunque no se especifica el pico en inferencia.
- GPU recomendadas: no disponible; la model card destaca que no requiere CUDA, por lo que la ejecucion en CPU es una opcion valida.
- GPU de consumo: compatible con cualquier equipo sin GPU dedicada al no depender de CUDA; no se indican modelos concretos.
- Opciones de despliegue: runtime nativo Kjarni (librerias para Python, Rust, C#, C++, Go y CLI `kjarni transcribe --speakers`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Nemotron-3-Diarization | 99.226.504 | no disponible / hasta 8 hablantes | openmdw-1.1 | Hugging Face, runtime Kjarni |
| nvidia/Nemotron-3-Diarization | 99.226.504 (checkpoint original) | hasta 8 hablantes | openmdw-1.1 | Hugging Face |
| pyannote/segmentation o pipeline de diarizacion | no disponible en esta ficha | no disponible | no disponible | Hugging Face (requiere PyTorch) |
| Modelos Sortformer de NVIDIA | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

Nota: el modelo redistribuido por kjarni-ai es el mismo checkpoint que nvidia/Nemotron-3-Diarization sin cambios; la diferencia es el packaging y el runtime (Kjarni frente a NeMo/PyTorch). Para otras alternativas no se dispone de datos verificados en la informacion proporcionada.

## Limitaciones y advertencias
- Maximo de ocho hablantes simultaneos; en reuniones con mas participantes la asignacion puede degradarse o fusionar voces.
- Si se fija `num_speakers` y se detectan mas voces de las indicadas, las intervenciones de las voces menos duraderas se reasignan al hablante mas cercano, lo que puede introducir errores de atribucion.
- La calidad de la diarizacion depende del modelo de transcripcion subyacente (Whisper, Qwen3-ASR o Parakeet) y de la calidad del audio; no se han publicado metricas de DER en la informacion disponible.
- No hay datos publicados sobre sesgos por genero, edad, acento o idioma; la model card solo muestra ejemplos en ingles.
- Riesgo de confusion entre hablantes con timbres similares; se mitiga parcialmente con ECAPA-TDNN cuando el numero de hablantes es inferior al detectado.
- Licencia openmdw-1.1 (etiquetada como "other" en el Hub): conviene revisar el archivo LICENSE antes de un uso comercial.
- La redistribucion depende del runtime Kjarni; fuera de ese ecosistema es necesario acudir al checkpoint original de NVIDIA.
- No se especifican requisitos de memoria en inferencia ni limites de duracion de audio por llamada.

## Enlaces
- Hugging Face: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Checkpoint original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Guia del autor: https://kjarni.ai/blog/nemotron-diarization-without-nemo/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Modelo ECAPA-TDNN usado para distinguir voces: https://huggingface.co/kjarni-ai/ecapa-voxceleb
- SDK Go: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo: https://github.com/kjarni-ai/kjarni/raw/main/crates/kjarni/tests/fixtures/two_speakers.flac
- Articulo de referencia: https://arxiv.org/abs/2611.12246
