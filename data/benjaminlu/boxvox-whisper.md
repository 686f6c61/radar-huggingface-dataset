# BenjaminLu/boxvox-whisper

## Resumen

boxvox-whisper es un repositorio de artefactos derivado de OpenAI Whisper large-v3 turbo, publicado por BenjaminLu como copia fijada (pinned) de los ficheros que la aplicacion Boxvox descarga en su primer arranque. No es un modelo entrenado desde cero: contiene la conversion a Core ML para WhisperKit realizada por Argmax (`openai_whisper-large-v3-v20240930_turbo/`) y los ficheros de tokenizer y configuracion de `openai/whisper-large-v3`.

Su relevancia es de reproducibilidad y despliegue: al fijar commit y contenido, la aplicacion evita depender de que los repositorios originales cambien o desaparezcan. El pipeline declarado es reconocimiento automatico del habla (ASR) y la libreria asociada es `whisperkit`, orientada a inferencia local en dispositivos Apple mediante Core ML.

El tamano del repositorio es de 1,6 GB y la licencia declarada es MIT, con la salvedad de que los ficheros de tokenizer provienen de `openai/whisper-large-v3`, publicado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo), convertido a Core ML para WhisperKit |
| Parametros totales | no disponible (el modelo base es Whisper large-v3 turbo; no se indica cifra en la informacion proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en formato Core ML; no se listan variantes de cuantizacion) |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | MIT (modelo y conversion Core ML); Apache 2.0 para los ficheros de tokenizer de openai/whisper-large-v3 |
| Formato de pesos | Core ML (WhisperKit); ficheros JSON de tokenizer y configuracion |
| Modelo base | openai/whisper-large-v3-turbo |
| Tamano del repositorio | 1,6 GB |
| Libreria / pipeline | whisperkit / automatic-speech-recognition |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio. El modelo subyacente es Whisper large-v3 turbo de OpenAI, una arquitectura transformer encoder-decoder para transcripcion de audio, y la conversion a Core ML ha sido realizada por Argmax a partir de `argmaxinc/whisperkit-coreml` en el commit `0f63a7800b00dd0226abd051b906c246e1907482`. Los ficheros de tokenizer (`tokenizer.json`, `tokenizer_config.json`, `config.json`) se copian de `openai/whisper-large-v3` en el commit `06f233fe06e710322aca913c1bc4249a0d71fce1`.

No se documentan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas adicionales. El autor indica explicitamente que ningun fichero ha sido modificado y que todo el credito corresponde a OpenAI por el modelo y a Argmax por la conversion Core ML.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio, segun el pipeline declarado `automatic-speech-recognition`.
- Transcripcion local en dispositivos Apple mediante Core ML y WhisperKit.
- Uso como dependencia fijada de la aplicacion Boxvox para descarga en el primer arranque.
- Soporte multilingue: no disponible en la informacion proporcionada (depende del modelo base Whisper large-v3 turbo, pero no se enumera).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica / no disponible.
- Capacidades especiales (vision, audio adicional, modo thinking): no disponibles.

## Casos de uso

- Transcripcion local en macOS/iOS: integracion del paquete Core ML en una app Apple para convertir voz a texto sin enviar audio a la nube, aprovechando la aceleracion de Core ML y WhisperKit.
- Subtitulado y actas de reuniones: generacion de transcripciones de audio grabado en el dispositivo, con la ventaja de privacidad al no requerir servicios externos.
- Dictado por voz en aplicaciones de escritorio: uso del modelo como motor ASR embebido en herramientas de productividad para introducir texto por voz.
- Reproducibilidad de despliegues: fijar el repositorio como fuente estable en pipelines de build de una app, evitando roturas si los repositorios originales cambian.
- Archivado y auditoria de dependencias: mantener una copia versionada de los artefactos Core ML y del tokenizer para cumplir requisitos de trazabilidad.
- Prototipado de pipelines ASR en local: evaluar Whisper large-v3 turbo en formato Core ML antes de integrarlo en produccion, sin depender de descargas externas.
- Distribucion empaquetada de modelos: servir el repositorio como espejo interno para equipos que no pueden acceder a Hugging Face directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 1,6 GB en disco.
- GPU recomendadas: no disponible. El formato Core ML esta orientado a Apple Silicon (Neural Engine/GPU) mediante WhisperKit.
- Compatibilidad con GPU consumer: no disponible; el despliegue previsto es en hardware Apple con Core ML, no en GPU NVIDIA.
- Opciones de despliegue: WhisperKit (Core ML) en plataformas Apple; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boxvox-whisper (este repo) | no disponible (base: Whisper large-v3 turbo) | no disponible | no disponible | MIT (Apache 2.0 en tokenizer) | Hugging Face, 70 descargas |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | no disponible | MIT | Hugging Face (origen de la conversion) |
| openai/whisper-large-v3 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (origen del tokenizer) |

## Limitaciones y advertencias

- Es un repositorio espejo: no aporta mejoras ni cambios respecto a los artefactos originales de OpenAI y Argmax.
- Las cifras de parametros, contexto, idiomas y cuantizacion no estan documentadas en la informacion disponible y deben consultarse en los repositorios de origen.
- La licencia MIT aplica a los ficheros copiados; los ficheros de tokenizer quedan bajo Apache 2.0, por lo que conviene revisar ambas condiciones en uso comercial.
- Al estar en formato Core ML, no es directamente utilizable en stacks de inferencia basados en PyTorch, GGUF o safetensors sin conversion adicional.
- Riesgo de alucinacion propio de los modelos ASR de Whisper en audio con ruido, silencios o idiomas poco representados; no se documenta en la informacion disponible.
- El repositorio tiene un uso muy bajo (70 descargas, 0 likes), por lo que no hay validacion comunitaria extensa.
- La aplicacion Boxvox depende de este repositorio fijado; si el autor lo elimina, se pierde la fuente de descarga prevista.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BenjaminLu/boxvox-whisper
- Proyecto Boxvox: https://github.com/BenjaminLu/boxvox
- Conversion Core ML de origen: https://huggingface.co/argmaxinc/whisperkit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Tokenizer de origen: https://huggingface.co/openai/whisper-large-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
