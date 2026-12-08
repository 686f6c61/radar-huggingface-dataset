# Glimpse-Dictation/Cohere-Transcribe-2.0-gguf

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs, con 2.147.302.279 parametros (aproximadamente 2B). El repositorio aqui descrito es una conversion a formato GGUF Q8_0 realizada por Glimpse-Dictation para su uso con el runtime transcribe.cpp, una implementacion orientada a inferencia eficiente en CPU y aceleradores graficos. El modelo base original esta publicado bajo licencia Apache 2.0 y esta disenado para transcripcion de voz en 14 idiomas con puntuacion, marcas de tiempo a nivel de palabra y un estilo de transcripcion limpio.

Este repositorio no contiene los pesos originales en safetensors, sino una cuantizacion Q8_0 derivada de la conversion BF16 publicada por handy-computer. El objetivo es permitir la ejecucion del modelo en hardware sin GPU dedicada potente, incluyendo CPU, Metal (Apple Silicon) y Vulkan, manteniendo una fidelidad alta respecto a las transcripciones de referencia de Cohere.

Su relevancia actual radica en que ofrece una alternativa de ASR multilingue de tamano contenido (2B) con licencia permisiva y empaquetado listo para runtimes ligeros, lo que facilita el despliegue en aplicaciones de dictado y transcripcion local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el repositorio solo indica que es un modelo de reconocimiento del habla de 2B parametros) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cohere-transcribe-2.0-Q8_0.gguf, 2,35 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se especifica si es un transformer encoder-decoder, un modelo tipo Whisper, Conformer u otra variante). Se sabe que el modelo base es CohereLabs/cohere-transcribe-2.0, con 2.147.302.279 parametros, y que esta orientado a ASR multilingue con salida que incluye puntuacion y marcas de tiempo por palabra. Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El artefacto de este repositorio es una cuantizacion Q8_0 generada con la herramienta transcribe-quantize de transcribe.cpp, partiendo de la conversion BF16 de handy-computer. La innovacion practica destacable es el soporte de un mecanismo de "dictionary boosting" implementado en el runtime, que permite sesgar la decodificacion hacia terminos concretos (nombres propios, jerga) para mejorar la ortografia de palabras poco frecuentes. El autor advierte que no existe encoder Core ML: en el Neural Engine la salida del encoder se degrada en sus ultimos bloques hasta romper las transcripciones, por lo que se recomienda CPU, Metal o Vulkan.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de transcripciones con puntuacion.
- Marcas de tiempo a nivel de palabra.
- Estilo de transcripcion "limpio" (sin artefactos ni anotaciones superfluas, segun la model card).
- Dictionary boosting: sesgo de decodificacion hacia terminos definidos por el usuario para mejorar la ortografia de nombres poco comunes.
- Ejecucion en CPU, Metal (Apple Silicon) y Vulkan.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, tool calling ni agentes.

## Casos de uso

- Dictado personal en local: el modelo puede transcribir voz a texto en tiempo real o por lotes sobre CPU o Apple Silicon (Metal), sin enviar audio a la nube, lo que resulta adecuado por privacidad y por el tamano contenido del fichero Q8_0 (2,35 GB).
- Subtitulado y actas de reuniones multilingues: con soporte para 14 idiomas y marcas de tiempo por palabra, se puede generar texto sincronizado para videos o transcripciones de reuniones en ingles, espanol, frances, aleman, etc.
- Atencion al cliente y centros de contacto: transcripcion de llamadas grabadas para analisis de calidad y busqueda posterior, aprovechando la puntuacion y el estilo limpio de salida que facilita el procesamiento downstream.
- Aplicaciones de accesibilidad: conversion de voz a texto para personas con discapacidad auditiva o para generacion de subtitulos en directo, ejecutable en equipos sin GPU dedicada gracias al soporte CPU y Vulkan.
- Investigacion en ASR y NLP: punto de partida cuantizado para experimentos de evaluacion de WER, comparacion de runtimes (transcribe.cpp frente a otros) y pruebas de dictionary boosting.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al correr en CPU con un unico fichero GGUF, se puede integrar en pipelines de transcripcion masiva (podcasts, archivado de audio) con requisitos de memoria moderados.
- Transcripcion con vocabulario especializado: en dominios como medicina, legal o nombres propios, el dictionary boosting permite fijar terminos y mejorar la fidelidad ortografica (segun el autor, cuatro nombres poco comunes se aciertan en el 80% de los casos con boosting frente al 0% sin el).

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo ASR). Los unicos datos de rendimiento disponibles son los siguientes:

| Metrica | Resultado |
|---|---|
| Coincidencia exacta con transcripciones de referencia de Cohere (Metal) | 27 de 28 muestras |
| WER en LibriSpeech test-clean (sin diccionario) | 1,77% |
| WER en LibriSpeech test-clean (con diccionario de 30 terminos) | 1,78% |
| Palabras alteradas por diccionario de 30 terminos | 2 de 9.954 palabras |
| Acierto de 4 nombres poco comunes con dictionary boosting | 80% (0% sin boosting) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparativas con otros modelos ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q8_0 ocupa 2,35 GB; se necesita al menos esa cantidad de memoria mas overhead del runtime (no cuantificado en la informacion disponible).
- GPU recomendadas: no se especifican modelos concretos; el autor indica soporte para Metal (Apple Silicon) y Vulkan (GPUs compatibles con Vulkan). No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en la medida en que el runtime soporte Metal o Vulkan en el hardware del usuario; el autor confirma ejecucion en CPU y en Metal.
- Opciones de despliegue: transcribe.cpp (runtime especifico para este modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de hardware: no usar el Neural Engine (Core ML) porque la salida del encoder se degrada en sus ultimos bloques y rompe las transcripciones.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos ASR alternativos (por ejemplo, Whisper u otros) que permitan una comparativa rigurosa. A continuacion se indica lo unico contrastable:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este repo, Q8_0) | 2.147.302.279 | no disponible | 14 | apache-2.0 | GGUF |
| Modelos ASR alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparativa detallada con alternativas.

## Limitaciones y advertencias

- La informacion sobre arquitectura interna, contexto y datos de entrenamiento no esta disponible en este repositorio; para detalles hay que consultar la model card del modelo base CohereLabs/cohere-transcribe-2.0.
- Solo se publica una cuantizacion Q8_0; no hay variantes de menor precision (Q4, etc.) en este repositorio.
- El encoder no funciona correctamente en el Neural Engine (Core ML): la salida se degrada y las transcripciones se rompen. Limitado a CPU, Metal y Vulkan.
- Riesgo de errores en palabras poco frecuentes o nombres propios; el dictionary boosting mitiga parcialmente el problema pero no lo elimina (80% de acierto en el caso documentado).
- No se documentan sesgos conocidos, pero al ser un modelo multilingue entrenado con datos no especificados, pueden aparecer sesgos idiomaticos o dialectales no evaluados.
- Riesgo de alucinacion en audio ruidoso o silencios largos: no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la conversion BF16 intermedia (handy-computer) antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-07) sin validacion comunitaria amplia.
- Verificar la integridad del fichero con el SHA-256 indicado (5541edf296d1c2eac72aa299d653ad750dc1161c8986e1a3df560c3f1507d9ca) antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Glimpse-Dictation/Cohere-Transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion BF16 intermedia: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Runtime transcribe.cpp: https://github.com/glimpse-hq/transcribe.cpp
