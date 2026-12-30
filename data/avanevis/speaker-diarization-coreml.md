# avanevis/speaker-diarization-coreml

## Resumen

`avanevis/speaker-diarization-coreml` es una copia sin modificaciones de los ficheros Core ML que la aplicacion AvaNevis para iPhone y iPad utiliza para distinguir hablantes en una grabacion de audio. No es un modelo nuevo: es un empaquetado en formato Core ML del pipeline `pyannote/speaker-diarization-community-1`, convertido previamente por Fluid Inference y redistribuido aqui para garantizar que la configuracion de la app siga funcionando si el repositorio original cambia de ubicacion o desaparece.

El pipeline resuelve la tarea de diarizacion de hablantes (segmentacion temporal, deteccion de actividad de voz y asignacion de etiquetas de hablante) combinando cuatro componentes: un frontend de extraccion de caracteristicas FBank, un modelo de segmentacion de pyannote, un extractor de embeddings de hablante de WeSpeaker y unos parametros PLDA de BUT Speech@FIT para el agrupamiento. Todo el conjunto ocupa unos 21 MB de pesos, lo que lo hace apto para ejecucion local en dispositivos Apple sin conexion.

Su relevancia practica radica en que ofrece una via de despliegue en el ecosistema Core ML de un pipeline de referencia en diarizacion, con licencia CC BY 4.0 y pesos verificables mediante SHA-256. La ficha refleja que la informacion publicada se limita al empaquetado y a las atribuciones: no hay documentacion sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion en cuatro modulos Core ML: FBank (frontend de caracteristicas), Segmentation (segmentacion neural de hablante, Powerset multi-class cross entropy), Embedding (embeddings de hablante WeSpeaker) y PldaRho (parametros PLDA para agrupamiento) |
| Parametros totales | No disponible en numero de parametros; el conjunto de pesos ocupa aproximadamente 21 MB (13,4 MB Embedding, 5,96 MB Segmentation, 1,78 MB FBank, 0,20 MB PldaRho) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card indica que Fluid Inference "cambio la precision de algunos pesos" respecto a los originales, sin detallar los tipos concretos |
| Idiomas soportados | No disponibles |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc` con `weight.bin`, `model.mil`, `metadata.json` y `coremldata.bin`); incluye `plda-parameters.json` |

## Arquitectura y entrenamiento

El modelo no se entrena aqui ni se documenta su entrenamiento: es un pipeline compuesto por modulos preentrenados. La segmentacion procede de pyannote (`speaker-diarization-community-1`), basada en el trabajo de Plaquet y Bredin sobre perdida de entropia cruzada multiclase Powerset para diarizacion neural (INTERSPEECH 2023). Los embeddings de hablante provienen de WeSpeaker (Wang et al., ICASSP 2023), un toolkit orientado a investigacion y produccion. El agrupamiento utiliza clustering VBx con parametros PLDA de Brno University of Technology (BUT Speech@FIT), segun el trabajo de Landini et al. (2022) sobre Bayesian HMM clustering de secuencias x-vector.

La aportacion tecnica de esta copia es puramente de despliegue: Fluid Inference realizo la conversion a Core ML, fijo las formas de entrada, ajusto la precision de algunos pesos y separo el frontend de audio (FBank) del modelo de embeddings. AvaNevis no introduce cambios: los 21 ficheros son identicos byte a byte a la revision `7eab74f3463c736418d0eb10296261ae581146c9` del repositorio de Fluid Inference, que se corresponde con el commit `7eab74f3463c736418d0eb10296261ae581146c9`. No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Diarizacion de hablantes: identifica quien habla y cuando en una grabacion, mediante segmentacion temporal y agrupamiento de embeddings.
- Deteccion de actividad de voz (VAD): el pipeline esta etiquetado con `voice-activity-detection` y el modulo de segmentacion marca regiones con actividad de habla.
- Extraccion de embeddings de hablante (x-vector mediante WeSpeaker) y agrupamiento con PLDA/VBx.
- Procesamiento de caracteristicas acusticas FBank como frontend integrado.
- Ejecucion local en dispositivos Apple mediante Core ML, sin necesidad de conexion a red.
- No se documentan capacidades de reconocimiento de voz (transcripcion), traduccion, generacion de texto ni tool calling: el modelo solo etiqueta hablantes, no transcribe ni interpreta contenido.

## Casos de uso

- Transcripcion de reuniones en dispositivos Apple: el pipeline asigna etiquetas de hablante a cada segmento de audio, que despues se combinan con un motor de reconocimiento de voz (por ejemplo, Speech de Apple) para obtener actas atribuidas a cada participante. Su tamano de 21 MB encaja en la ejecucion en el dispositivo.
- Aplicaciones de notas para iPhone y iPad: separar intervenciones en grabaciones de entrevistas, clases o llamadas sin enviar audio a la nube; es precisamente el escenario para el que AvaNevis empaqueta estos ficheros.
- Analisis offline de grabaciones periodisticas: contar y marcar cadenas de habla por interlocutor en ficheros de audio ya almacenados, empleando el pipeline en macOS con Core ML.
- Indice y busqueda de archivos de audio: generar metadatos de "quien habla y cuando" que alimenten un indice local de episodios de podcast o grabaciones de archivo.
- Investigacion en linguistica de corpus: preetiquetar turnos de habla antes de una revision manual, reduciendo el trabajo de anotacion; la verificacion por SHA-256 documentada permite reproducir exactamente los ficheros usados en un estudio.
- Sistemas de asistencia para personas con discapacidad auditiva: resaltar visualmente el turno de palabra activo en una conversacion captada por microfono, con latencia de dispositivo local.
- Control de calidad en call centers: comprobar la proporcion de habla de agente frente a cliente y detectar silencios o solapamientos en grabaciones, cuando se dispone de hardware Apple para procesarlas localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de DER (Diarization Error Rate), tasa de error de deteccion de voz ni resultados de comparacion; solo proporciona tablas de tamanos y hashes SHA-256 para verificar la integridad de los ficheros.

## Requisitos de hardware

- El pipeline esta empaquetado como Core ML (`.mlmodelc`), por lo que su ejecucion esta limitada a plataformas Apple compatibles con Core ML (iOS, iPadOS, macOS).
- Tamano total del conjunto de pesos: aproximadamente 21 MB, lo que permite inferencia completamente en dispositivo sin GPU dedicada, en la CPU o la Neural Engine del chip Apple.
- No requiere GPU NVIDIA ni CUDA; no hay rutas de despliegue documentadas para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje ni estar en formatos compatibles.
- No se dispone de datos de latencia, throughput ni VRAM (RAM unificada) estimada.
- La conversión a Core ML fijo las formas de entrada; el repositorio no documenta los tamanos exactos de las ventanas de audio procesadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `avanevis/speaker-diarization-coreml` | Pipeline Core ML (copia) | Aprox. 21 MB de pesos | CC BY 4.0 | Hugging Face, Core ML | Copia identica de Fluid Inference |
| `pyannote/speaker-diarization-community-1` | Pipeline original en PyTorch/Hugging Face | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base del que deriva esta copia |
| `FluidInference/speaker-diarization-coreml` | Pipeline Core ML (original) | Aprox. 21 MB (los 21 ficheros copiados) | CC BY 4.0 (segun la copia) | Hugging Face, Core ML | Fuente directa de los ficheros |
| WeSpeaker | Toolkit de embeddings de hablante | No disponible | No disponible en esta ficha | GitHub | Componente de embeddings del pipeline |
| pyannote/segmentation-3.0 (referencia general) | Modelo de segmentacion | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | No se cita explicitamente en esta model card; la comparacion se limita a encuadre de categoria |

## Limitaciones y advertencias

- La model card indica explicitamente que AvaNevis no es autora del modelo y que los autores originales no respaldan la aplicacion; para nuevas versiones, preguntas u otros usos hay que acudir al repositorio original.
- Es una copia parcial: contiene los 21 ficheros que usa AvaNevis, no el repositorio completo de Fluid Inference.
- No hay informacion sobre sesgos, comportamiento por idioma ni calidad en acentos o condiciones acusticas ruidosas.
- Riesgo de confusion de hablantes en caso de voces similares, numero de hablantes elevado o segmentos muy cortos: la model card no documenta umbrales ni limites operativos.
- La licencia CC BY 4.0 obliga a atribucion a pyannote, WeSpeaker, BUT Speech@FIT y Fluid Inference; `LICENSE` y `NOTICE.md` se conservan sin cambios y `NOTICE.md` describe ficheros antiguos que no estan en esta copia.
- Dependencia de plataformas Apple: el uso en Linux o en servidores CUDA requiere convertir de nuevo los pesos originales.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-30, por lo que no hay validacion comunitaria publica; la verificacion recomendada es comprobar los SHA-256 de la table de la model card tras la descarga.
- No confundir con un modelo de transcripcion: la salida son segmentos etiquetados por hablante, no texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/speaker-diarization-coreml
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Repositorio original en Core ML: https://huggingface.co/FluidInference/speaker-diarization-coreml (revision `7eab74f3463c736418d0eb10296261ae581146c9`)
- WeSpeaker en GitHub: https://github.com/wenet-e2e/wespeaker
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio de AvaNevis: https://avanevis.com
