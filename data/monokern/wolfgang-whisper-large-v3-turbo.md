# monokern/wolfgang-whisper-large-v3-turbo

## Resumen

`monokern/wolfgang-whisper-large-v3-turbo` es un repositorio de distribucion que contiene los pesos de Whisper Large v3 Turbo de OpenAI convertidos a Core ML y comprimidos a 626 MB, empaquetados para ser consumidos por Wolfgang, una aplicacion de macOS de transcripcion de audio local desarrollada por monokern. No es un modelo entrenado desde cero ni un fine-tuning: el autor indica explicitamente que son copias sin modificar de artefactos ya publicados por terceros, fijadas a commits concretos para garantizar reproducibilidad.

El modelo subyacente, Whisper Large v3 Turbo, es un modelo de reconocimiento automatico del habla (ASR) de la familia Whisper de OpenAI, orientado a transcripcion multilingue con una arquitectura encoder-decoder transformer y una variante "turbo" que reduce el numero de capas del decoder para acelerar la inferencia manteniendo la calidad. La relevancia practica de este repositorio es acotada: sirve como dependencia versionada para una app de escritorio en Apple Silicon, no como punto de partida para entrenamiento o para despliegue en servidores Linux con GPUs NVIDIA.

El repo ocupa 0,6 GB, tiene licencia MIT y no registra descargas ni likes en el momento de la consulta. Para cualquier evaluacion tecnica del modelo conviene consultar la documentacion y los benchmarks del modelo original `openai/whisper-large-v3-turbo` y del conversor `argmaxinc/whisperkit-coreml`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Large v3 Turbo, variante con decoder reducido); pesos convertidos a Core ML |
| Parametros totales | no disponible en la informacion proporcionada (la model card no declara cifra; los pesos comprimidos ocupan 626 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s propia de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | pesos comprimidos a 626 MB para Core ML; el esquema de cuantizacion concreto no se detalla (no disponible) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base Whisper Large v3 Turbo es multilingue) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete `.mlmodelc`/`.mlpackage` propio de Apple), mas ficheros de tokenizer |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento: se limita a declarar que los ficheros son copias sin modificar de `argmaxinc/whisperkit-coreml` en el commit `0f63a7800b00dd0226abd051b906c246e1907482` y de los ficheros de tokenizer de `openai/whisper-large-v3` en el commit `06f233fe06e710322aca913c1bc4249a0d71fce1`. El modelo base es `openai/whisper-large-v3-turbo`, con licencia MIT, y la conversion a Core ML y la compresion las realiza Argmax (WhisperKit, MIT).

Arquitectonicamente se hereda la de Whisper Large v3 Turbo: un encoder que procesa espectrogramas log-Mel de audio y un decoder autorregresivo que emite tokens de texto, con la particularidad "turbo" de disponer de menos capas de decoder que Large v3 para reducir coste de decodificacion. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO, y no introduce innovaciones propias: su unico valor anadido es el pinning de versiones.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en local sobre Apple Silicon mediante Core ML.
- Transcripcion de audio dentro de la aplicacion Wolfgang para macOS, sin envio de audio a servidores externos.
- Ejecucion en el propio equipo del usuario (inferencia on-device), alineada con los tags `coreml`, `speech-recognition` y `apple-silicon`.
- Capacidades multilingues: no confirmadas en la model card; dependen del modelo base Whisper Large v3 Turbo.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- No se documenta la etiqueta de tarea (pipeline) en Hugging Face: el campo aparece como no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en macOS: Wolfgang descarga este paquete Core ML y transcribe el audio en el equipo del usuario, evitando subir grabaciones a servicios en la nube; el formato Core ML permite aprovechar la GPU y el Neural Engine de Apple Silicon.
- Subtitulado de video en flujos de edicion locales: la app puede generar transcripciones al vuelo a partir de ficheros de audio sin depender de conectividad, util en estudios con requisitos de privacidad.
- Dictado por voz en aplicaciones de escritorio: integracion del paquete Core ML en un pipeline de captura de microfono con transcripcion incremental, si la app lo soporta.
- Archivado y busqueda de grabaciones: transcripcion batch de carpetas de audio para indexar contenido en un sistema de busqueda local; el modelo se ejecuta por completo en el Mac del usuario.
- Reproducibilidad de builds de la app: este repositorio sirve como fuente fijada por commit para que las versiones de Wolfgang se construyan siempre con exactamente los mismos artefactos que se probaron.
- Distribucion de modelos en entornos sin acceso a Hugging Face: al estar los pesos empaquetados en un repo propio con licencia MIT, se puede espejar internamente para despliegues corporativos de macOS.
- Evaluacion comparativa de Core ML frente a otros runtimes: util para equipos que quieran medir latencia y consumo en Apple Silicon frente a implementaciones en PyTorch o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de `openai/whisper-large-v3-turbo` para descripcion y resultados del modelo original, pero no reproduce cifras de WER, MMLU ni de ninguna otra metrica. Tampoco se publican mediciones de latencia o throughput de la version Core ML comprimida.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: no disponible de forma explicita; los pesos comprimidos ocupan 626 MB, por lo que el consumo en memoria sera del orden de 1-2 GB contando buffers de inferencia y el runtime de Core ML (estimacion orientativa, no publicada).
- Hardware objetivo: chips Apple Silicon (tags `apple-silicon` y `coreml`); no esta pensado para GPUs NVIDIA ni para servidores Linux.
- Cabe en equipos consumer: si, en Mac con chip de la serie M; no aplica a tarjetas graficas convencionales (RTX 4090, A100, H100) por el formato Core ML.
- Opciones de despliegue: Core ML / WhisperKit de Argmax, o la aplicacion Wolfgang directamente. No se ofrece GGUF, safetensors ni compatibilidad con vLLM, TGI, llama.cpp u Ollama en este repositorio.
- Latencia y throughput: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monokern/wolfgang-whisper-large-v3-turbo | no disponible (pesos de 626 MB) | no disponible | Core ML | MIT | repo de 0,6 GB, 0 descargas, 0 likes |
| openai/whisper-large-v3-turbo | ~809 M (arquitectura turbo de OpenAI; no verificado en la informacion proporcionada) | ventana de 30 s de audio (no declarada en la ficha disponible) | safetensors / PyTorch | MIT | modelo base oficial de OpenAI |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | Core ML | MIT | fuente original de los artefactos Core ML |
| openai/whisper-large-v3 | no disponible | no disponible | safetensors / PyTorch | MIT (ficha de OpenAI) | modelo base de la version no turbo |

La comparativa se limita a los artefactos que cita la propia model card. No se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- Es un repositorio de redistribucion de copias sin modificar: no aporta mejoras ni fine-tuning respecto a `argmaxinc/whisperkit-coreml`.
- Licencia MIT declarada para el paquete, pero los ficheros de tokenizer provienen de `openai/whisper-large-v3` (Apache 2.0): hay que respetar ambas condiciones al redistribuir.
- Riesgo de alucinacion propio de los modelos Whisper en audio con ruido, silencios largos o voces superpuestas; no se documenta ningun mecanismo adicional de mitigacion en esta version.
- Idiomas soportados no declarados en la ficha, aunque el modelo base es multilingue; para uso en castellano conviene validar el WER en el dominio concreto.
- Dependencia estricta de Apple Silicon y Core ML: no es desplegable en Linux, Windows ni GPUs NVIDIA con este formato.
- No hay benchmarks, cifras de parametros ni mediciones de latencia publicadas, lo que limita la evaluacion objetiva.
- El repo no declara pipeline de Hugging Face ni cuenta con descargas ni likes, lo que sugiere que su uso queda circunscrito a la aplicacion Wolfgang.
- La cuantizacion concreta tras la compresion a 626 MB no se detalla, por lo que no puede estimarse la perdida de precision en la transcripcion frente a los pesos originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/monokern/wolfgang-whisper-large-v3-turbo
- Aplicacion Wolfgang: https://monokern.app/wolfgang-transcription
- Artefactos Core ML originales (Argmax): https://huggingface.co/argmaxinc/whisperkit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Tokenizer de origen: https://huggingface.co/openai/whisper-large-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
