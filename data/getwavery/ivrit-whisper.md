# getwavery/ivrit-whisper

## Resumen

getwavery/ivrit-whisper es un repositorio de modelos de reconocimiento automático del habla (ASR) en formato GGUF, derivado de los modelos de Whisper de ivrit.ai especializados en hebreo: ivrit-ai/whisper-large-v3 y ivrit-ai/whisper-large-v3-turbo. La conversión y cuantización a 6 bits (Q6_K) la ha realizado el usuario getwavery para su uso con transcribe.cpp, una implementación en C/C++ orientada a la transcripción local.

La relevancia de esta ficha radica en que ofrece los modelos de ivrit.ai en un formato portable y cuantizado, lo que reduce el tamaño de los pesos (repositorio de 2,0 GB en total) y permite ejecutar la transcripción en entornos sin aceleradores de gama alta. Los modelos originales están publicados bajo licencia Apache 2.0 y están pensados para transcribir audio en hebreo, una combinación poco cubierta por los Whisper estándar.

Conviene señalar que el autor advierte explícitamente de que esta conversión no ha sido reentrenada: los pesos son únicamente una conversión y cuantización, por lo que la salida puede diferir de la de los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder de ASR), segun los modelos base whisper-large-v3 y whisper-large-v3-turbo |
| Parametros totales | 1.543.516.688 (metadatos del Hub; no disponible por fichero individual) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de Whisper; la model card no indica duracion) |
| Tipos de cuantizacion | Q6_K (6 bits), dos ficheros GGUF |
| Idiomas soportados | no disponible (los modelos base de ivrit.ai estan especializados en hebreo; el Hub no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Ficheros incluidos:

| Fichero | Modelo original | Precision |
|---|---|---|
| `ivrit-whisper-large-v3-turbo-Q6_K.gguf` | ivrit-ai/whisper-large-v3-turbo | Q6_K |
| `ivrit-whisper-large-v3-Q6_K.gguf` | ivrit-ai/whisper-large-v3 | Q6_K |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper, un modelo encoder-decoder basado en transformer para reconocimiento automático del habla, en la variante large-v3 y large-v3-turbo. El repositorio no ha realizado entrenamiento nuevo: se trata de una conversión de los pesos originales de ivrit.ai a GGUF y su cuantización a 6 bits (Q6_K) para transcribe.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card solo indica que los modelos fueron creados por ivrit.ai, publicados bajo Apache 2.0, y que la cuantizacion puede producir transcripciones distintas a las de los originales.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`), orientado al hebreo segun los modelos base de ivrit.ai.
- Transcripcion offline y local mediante transcribe.cpp, gracias al formato GGUF y a la libreria C/C++.
- Dos variantes disponibles: large-v3 y large-v3-turbo, esta ultima pensada para un mayor rendimiento a igualdad de calidad aproximada.
- Capacidad de ejecucion en entornos de recursos limitados por la cuantizacion Q6_K.
- No se documentan soporte de tool calling, modo thinking, vision, audio generativo ni uso como agentes.

## Casos de uso

- Transcripcion de reuniones en hebreo en local: el modelo puede ejecutarse mediante transcribe.cpp en un portatil, sin envio de audio a terceros, gracias a los pesos GGUF cuantizados.
- Subtitulado de contenido audiovisual en hebreo: procesado por lotes de ficheros de audio con la variante large-v3-turbo para equilibrar velocidad y precision.
- Busqueda sobre archivos de audio: transcripcion previa de una biblioteca de grabaciones y indexacion del texto resultante para consultas posteriores.
- Cumplimiento normativo y privacidad de datos: al funcionar de forma local y sin llamadas a APIs, resulta adecuado para grabar y transcribir llamadas o consultas con datos sensibles.
- Integracion en pipeline de desarrollo de aplicaciones de voz: el formato GGUF permite embeber el motor en binarios C/C++ y construir interfaces de reconocimiento de comandos o dictado.
- Prototipado y evaluacion rapida: comparar las variantes large-v3 y large-v3-turbo en un conjunto propio de audio en hebreo antes de fijar una arquitectura en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con Q6_K y los 1.543.516.688 parametros de los metadatos, la carga de pesos ronda los 1,2 GB para large-v3-turbo y puede acercarse a 2-3 GB para large-v3 si el recuento corresponde a solo uno de los dos ficheros. Es una estimacion, no un dato del autor.
- GPU recomendadas: no disponibles. Dado el reducido tamano de los pesos cuantizados, cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia; no se requieren A100 ni H100.
- GPU de consumo: cabe previsiblemente en GPUs domesticas como RTX 3060 12 GB, RTX 4070 o RTX 4090. La model card no publica requisitos concretos.
- Opciones de despliegue: transcribe.cpp (soporte principal de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, por lo que su compatibilidad no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/ivrit-whisper (GGUF Q6_K) | 1.543.516.688 (metadatos) | no disponible | no disponible (cuantizado) | Apache 2.0 | Hugging Face, transcribe.cpp |
| ivrit-ai/whisper-large-v3 | ~1.550 M (Whisper large-v3) | ventana de audio de Whisper (no detallada en la fuente) | referencia original | Apache 2.0 | Hugging Face |
| ivrit-ai/whisper-large-v3-turbo | ~809 M (Whisper large-v3-turbo) | ventana de audio de Whisper (no detallada) | variante mas rapida | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables de ASR especializados en hebreo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: el autor indica que la conversion no fue reentrenada y puede producir transcripciones distintas a las de los modelos originales.
- Solapamiento entre ficheros: la model card enumera dos modelos base y dos ficheros GGUF, y los metadatos del Hub solo informan de un total de 1.543.516.688 parametros, por lo que no se puede verificar la asignacion exacta de parametros a cada fichero.
- Idiomas: el Hub no publica lista de idiomas; la especializacion en hebreo se deduce de los modelos base de ivrit.ai.
- Sesgos: no hay informacion sobre sesgos conocidos en la model card; al ser un modelo de ASR entrenado con datos de voz, puede degradarse con acentos, ruido o terminologia especifica no representada.
- Alucinacion: los modelos Whisper son propensos a generar texto en segmentos silenciosos o ruidosos; este riesgo persiste tras la cuantizacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion a ivrit.ai y a getwavery.
- Produccion: no hay benchmarks ni mediciones de latencia publicadas, por lo que cualquier despliegue en produccion requiere evaluacion propia sobre datos reales.

## Enlaces

- Repositorio del modelo: https://huggingface.co/getwavery/ivrit-whisper
- Modelo base (large-v3-turbo): https://huggingface.co/ivrit-ai/whisper-large-v3-turbo/tree/f33172a8c3c6efbc040a7200e00835257cac0447
- Modelo base (large-v3): https://huggingface.co/ivrit-ai/whisper-large-v3/tree/766847c9795b3b5cc0d42f8476199c711d5cee21
- Implementacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
