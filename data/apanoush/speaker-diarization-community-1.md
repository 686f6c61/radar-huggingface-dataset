# apanoush/speaker-diarization-community-1

## Resumen

`speaker-diarization-community-1` es un pipeline de diarizacion de hablantes (segmentacion de quien habla y cuando) desarrollado por Hervé Bredin y el equipo de pyannoteAI / pyannote.audio. Esta ficha corresponde a un espejo publico (`apanoush/speaker-diarization-community-1`) que redistribuye sin modificaciones el repositorio original `pyannote/speaker-diarization-community-1` en la revision `3533c8cf8e369892e6b79ff1bf80f7b0286a54ee`, con el objetivo de permitir su descarga sin cuenta ni token de Hugging Face.

El pipeline resuelve el problema de la diarizacion: dado un audio con varias voces, detecta actividad de voz, cambios de hablante y solapamientos, y asigna cada segmento a un hablante concreto. Combina un modelo de segmentacion neuronal, embeddings de hablante de WeSpeaker, parametros PLDA entrenados por BUT Speech@FIT y clustering VBx.

Su relevancia radica en que elimina la friccion de acceso (gating) del repositorio canonico, manteniendo los pesos byte a byte identicos, lo que facilita su integracion en herramientas y pipelines de terceros bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline pyannote-audio: segmentacion neuronal (Powerset multi-class), embeddings de hablante WeSpeaker, PLDA y clustering VBx |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`), PLDA en `.npz` (`plda.npz`, `xvec_transform.npz`), configuracion en `config.yaml` |

## Arquitectura y entrenamiento

El pipeline sigue el esquema clasico de diarizacion de pyannote.audio: un modelo de segmentacion neuronal entrenado con perdida de entropia cruzada multiclase powerset (Plaquet y Bredin, INTERSPEECH 2023) que detecta actividad de voz, cambios de hablante y solapamientos; un extractor de embeddings de hablante de WeSpeaker (Wang et al., ICASSP 2023); transformacion x-vector y parametros PLDA entrenados por BUT Speech@FIT; y clustering bayesiano de secuencias de x-vectors (VBx, Landini et al., 2022) para asignar hablantes.

No se dispone de datos sobre el numero de tokens, horas de audio de entrenamiento, composicion del dataset ni si hubo ajuste por RLHF/DPO. El modelo card indica que los archivos de inferencia (`config.yaml`, `segmentation/pytorch_model.bin`, `embedding/pytorch_model.bin`, `plda/plda.npz`, `plda/xvec_transform.npz`) son identicos byte a byte a los del repositorio upstream en la revision indicada.

## Capacidades

- Deteccion de actividad de voz (voice activity detection).
- Deteccion de cambios de hablante (speaker change detection).
- Deteccion de habla solapada (overlapped speech detection).
- Diarizacion de hablantes: asignacion de segmentos a hablantes concretos.
- Extraccion de embeddings de hablante mediante WeSpeaker.
- Clustering de hablantes mediante VBx.
- Procesamiento de audio y voz (pipeline de audio).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el pipeline segmenta el audio por hablante y permite etiquetar cada transcripcion con quien habla, facilitando actas automaticas y busqueda por participante.
- Analisis de llamadas de atencion al cliente: separar las intervenciones del agente y del cliente para calcular tiempos de habla, silencios y solapamientos en grabaciones de call center.
- Generacion de subtitulos con identificacion de hablante: integrar la diarizacion en pipelines de subtitulado para anadir etiquetas de hablante en contenido con multiples voces.
- Investigacion en procesamiento de habla: usar el pipeline como linea base reproducible en experimentos de diarizacion, evaluacion de DER y comparacion de metodos de clustering.
- Indexacion y busqueda de archivos de audio: segmentar grabaciones largas (podcasts, clases, juicios) para indexar por hablante y permitir busqueda y recuperacion por voz.
- Analisis forense y de compliance: identificar cuantas voces intervienen en una grabacion y sus turnos de habla, como apoyo a revisiones de contenido.
- Integracion en herramientas de terceros sin token: al ser un espejo publico sin gating, permite descargar el pipeline en entornos CI/CD o contenedores sin credenciales de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pipeline de `pyannote-audio` (libreria PyTorch); no se documentan formatos GGUF ni soporte para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Acceso | Notas |
|---|---|---|---|---|
| `pyannote/speaker-diarization-community-1` (upstream) | Pipeline de diarizacion pyannote | CC-BY-4.0 | Con gating (requiere cuenta/token) | Fuente canonica; recomendado por el autor del espejo |
| `apanoush/speaker-diarization-community-1` (este) | Espejo del anterior | CC-BY-4.0 | Publico, sin token | Pesos identicos byte a byte a la revision upstream indicada |
| Otras soluciones de diarizacion (p. ej. basadas en WeSpeaker o VBx) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento (DER u otras metricas) para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: el autor del modelo card recomienda usar el repositorio upstream como fuente canonica.
- No se documentan sesgos conocidos, pero al ser un modelo de voz puede heredar sesgos de los datos de entrenamiento de pyannote y WeSpeaker (no detallados).
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede haber errores de asignacion de hablante en audio con ruido, solapamientos o voces similares; no se aportan metricas de error.
- No se especifican idiomas soportados ni limitaciones de contexto o duracion de audio.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es obligatorio citar el trabajo upstream (Plaquet y Bredin 2023, Wang et al. 2023, Landini et al. 2022).
- En produccion, conviene fijar la revision concreta (`3533c8cf8e369892e6b79ff1bf80f7b0286a54ee`) y verificar que los pesos coinciden con el upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no garantiza mantenimiento ni soporte.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/apanoush/speaker-diarization-community-1
- Repositorio upstream: https://huggingface.co/pyannote/speaker-diarization-community-1
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Paper de segmentacion (Plaquet y Bredin, INTERSPEECH 2023): Powerset multi-class cross entropy loss for neural speaker diarization
- Paper de WeSpeaker (Wang et al., ICASSP 2023): WeSpeaker: A research and production oriented speaker embedding learning toolkit
- Paper de VBx (Landini et al., 2022): Bayesian HMM clustering of x-vector sequences (VBx) in speaker diarization
