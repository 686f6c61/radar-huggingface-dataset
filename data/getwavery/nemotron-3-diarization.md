# getwavery/nemotron-3-diarization

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificación de "quién habla y cuándo") desarrollado por NVIDIA y redistribuido por el usuario getwavery en formato GGUF cuantizado para su uso con transcribe.cpp. El modelo determina la actividad de voz y segmenta el audio asignando cada tramo a uno de hasta ocho hablantes distintos, resolviendo el problema de separación de interlocutores en grabaciones multipartícipes.

Esta ficha corresponde a una conversión cuantizada a 8 bits (Q8_0) del modelo original nvidia/Nemotron-3-Diarization, realizada por el proyecto handy-computer (transcribe.cpp). Los pesos no fueron reentrenados; la cuantización puede alterar la asignación de hablantes respecto al modelo original. El repositorio ocupa 0,1 GB y los metadatos del Hub indican 99.259.800 parámetros totales.

Su relevancia radica en la disponibilidad de un modelo de diarización de NVIDIA en formato GGUF, lo que permite ejecutarlo con runtimes ligeros basados en C++ sin depender de infraestructura GPU pesada, un caso de uso frecuente en transcripción de reuniones, entrevistas y llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo indica el formato GGUF y la tarea de diarización; no se detalla la arquitectura interna del modelo base) |
| Parametros totales | 99.259.800 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | no disponible (el modelo procesa audio; no se especifican idiomas hablados) |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base nvidia/Nemotron-3-Diarization (no se especifica si es un transformer, un modelo de embeddings de hablante, una arquitectura híbrida o basada en SSM). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Lo que sí se documenta es que el archivo GGUF fue convertido y cuantizado a Q8_0 por el proyecto transcribe.cpp (handy-computer) a partir del modelo original de NVIDIA, sin reentrenamiento. La cuantización a 8 bits reduce el tamaño del repositorio a unos 0,1 GB, pero el propio autor advierte de que puede producir asignaciones de hablantes distintas a las del modelo original.

## Capacidades

- Diarización de hablantes: identifica quién habla y cuándo, con un máximo de ocho hablantes simultáneos o presentes en la grabación.
- Detección de actividad de voz (voice-activity-detection), tarea declarada en el pipeline_tag del repositorio.
- Segmentación temporal del audio en tramos atribuidos a distintos interlocutores.
- Integración con transcribe.cpp, runtime en C++ orientado a transcripción que consume pesos en formato GGUF.
- Ejecución con cuantización de 8 bits para reducir requisitos de memoria.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni modo thinking.

## Casos de uso

- Transcripción de reuniones: el modelo permite etiquetar cada segmento de una reunión con el hablante correspondiente (hasta ocho personas), lo que facilita generar actas con intervenciones atribuidas cuando se combina con un sistema de reconocimiento de voz.
- Entrevistas y podcasts multiparticipantes: al segmentar el audio por hablante, se pueden separar automáticamente las intervenciones del entrevistador y del entrevistado para producir transcripciones legibles.
- Análisis de llamadas de atención al cliente: la diarización permite separar las voces del agente y del cliente en grabaciones de call center, habilitando métricas como tiempos de habla por rol.
- Investigación cualitativa: en estudios con grupos focales o entrevistas grabadas, el modelo ayuda a atribuir cada fragmento transcrito a un participante, reduciendo el trabajo manual de etiquetado.
- Sistemas de subtitulado con identificadores de hablante: en producción audiovisual, permite añadir etiquetas de interlocutor a los subtítulos de contenido con varios participantes.
- Pipelines de transcripción en local: al estar en GGUF y pensado para transcribe.cpp, encaja en flujos de transcripción que deben ejecutarse sin conexión o con hardware modesto, manteniendo la separación de hablantes en el mismo entorno.
- Preprocesado para resúmenes automáticos: separar los turnos por hablante antes de alimentar un modelo de lenguaje con la transcripción mejora la coherencia de resúmenes de reuniones y su atribución de acuerdos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 99,26 millones de parámetros en cuantización Q8_0 (8 bits), el peso ronda los 0,1 GB; la memoria total en inferencia (con buffers de audio y activaciones) será del orden de unos pocos cientos de megas, aunque no se han publicado cifras oficiales.
- GPU recomendadas: no disponible; la ficha del repositorio no especifica GPU objetivo.
- Cabe en GPU de consumo: sí, por tamaño (menos de 0,1 GB de pesos), cualquier GPU de consumo reciente como una RTX 3060 o superior debería alojarlo holgadamente; también es viable su ejecución en CPU.
- Opciones de despliegue: transcribe.cpp (runtime para el que está preparado); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| getwavery/nemotron-3-diarization (este) | 99.259.800 | no disponible | OpenMDW 1.1 | GGUF (Q8_0) | Conversión cuantizada del modelo de NVIDIA para transcribe.cpp; hasta 8 hablantes |
| nvidia/Nemotron-3-Diarization | no disponible en esta busqueda | no disponible | OpenMDW 1.1 | no disponible | Modelo base original sin cuantizar del que deriva esta ficha |
| handy-computer/Nemotron-3-Diarization-gguf | no disponible | no disponible | OpenMDW 1.1 | GGUF | Fuente directa de la conversión Q8_0 |

No se dispone de datos de benchmarks ni de otros modelos comparables de diarización en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q8_0 puede alterar la asignación de hablantes respecto al modelo original; el autor lo advierte explícitamente.
- Límite de ocho hablantes: el modelo está diseñado para un máximo de ocho personas; grabaciones con más interlocutores probablemente degradarán la correcta separación.
- Riesgo de confusión de hablantes en condiciones de solapamiento vocal, ruido o cambios de canal, típico en sistemas de diarización, aunque no se han cuantificado tasas de error en la información disponible.
- No se documentan idiomas soportados ni datos de entrenamiento, por lo que no se puede garantizar el rendimiento en idiomas o acentos concretos.
- Licencia: OpenMDW 1.1; el uso comercial está sujeto a los términos de dicha licencia, que deben revisarse en https://openmdw.ai/license/1-1/ antes de usar el modelo en producción.
- El modelo solo realiza diarización y detección de actividad de voz; no transcribe ni genera texto por sí mismo, por lo que necesita combinarse con un modelo ASR para aplicaciones de transcripción.
- El repositorio tiene pocas descargas (186) y ninguna valoración, lo que limita la validación comunitaria de la calidad de la conversión.
- El usuario getwavery no es el autor original: los pesos proceden de handy-computer y el modelo base de NVIDIA; conviene verificar el archivo NOTICE para trazabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/nemotron-3-diarization
- Modelo base original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Fuente de la conversión GGUF: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf (revisión dfb4385f5adcd8a108821404b787dbf3835b4590)
- Proyecto transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
