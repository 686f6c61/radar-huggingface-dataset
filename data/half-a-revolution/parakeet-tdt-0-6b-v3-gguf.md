# Half-a-Revolution/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por NVIDIA, disenado para transcripcion multilingue en 25 idiomas europeos. Este repositorio concreto es un espejo (mirror) del fichero GGUF cuantizado a Q4_K_M que handy-computer preparo para transcribe.cpp, una implementacion en C++ orientada a inferencia en dispositivo (on-device). El espejo lo publica Half-a-Revolution para que su aplicacion de notas lnxy pueda descargar el fichero exacto que usa su dictado local en Mac, iPhone y iPad, verificado por SHA-256.

El modelo emplea la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, una variante de transducer que predice conjuntamente tokens y duraciones, lo que permite transcripcion eficiente sin necesidad de un modelo de lenguaje externo. Con aproximadamente 627 millones de parametros, esta pensado para ejecutarse en hardware modesto, incluidos dispositivos moviles con aceleracion Metal.

La relevancia de este repositorio es practica: ofrece un artefacto reproducible (a un commit fijo), cuantizado y listo para transcribe.cpp, con licencia CC-BY-4.0 que permite uso comercial con atribucion. No anade cambios sobre el modelo base; es una copia byte a byte del GGUF de handy-computer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), familia Parakeet de NVIDIA |
| Parametros totales | 627.052.166 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (parakeet-tdt-0.6b-v3-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un transducer de token y duracion. La arquitectura TDT combina un encoder acustico con un predictor que emite simultaneamente el token siguiente y su duracion, lo que reduce el numero de pasos de decodificacion frente a transducers clasicos y elimina la dependencia de un modelo de lenguaje externo para el rescoring. El resultado es un modelo compacto de unos 627 millones de parametros adecuado para inferencia de baja latencia.

Este repositorio no reentrena ni ajusta los pesos. Segun la model card, la conversion a GGUF realizada por handy-computer renombra y reorganiza los tensores y los almacena a precision reducida (Q4_K_M); los pesos no se reentrenaron ni se afinaron. Los datos de entrenamiento, la composicion del dataset y los detalles de evaluacion no se recogen en este repositorio y remiten a la model card original de NVIDIA.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 25 idiomas europeos.
- Deteccion automatica del idioma de entrada sin configuracion explicita.
- Decodificacion TDT que predice tokens y duraciones de forma conjunta.
- Inferencia on-device mediante transcribe.cpp, con soporte de Metal en macOS e iOS.
- No incluye capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en aplicaciones de notas: es el uso real de este espejo; lnxy carga el GGUF con transcribe.cpp sobre Metal en Mac, iPhone e iPad para transcribir voz a texto localmente, sin enviar audio a la nube.
- Transcripcion de reuniones y entrevistas: el modelo convierte audio grabado en texto en cualquiera de los 25 idiomas soportados, con deteccion automatica de idioma, util para actas y resumenes posteriores.
- Subtitulado de video: genera transcripciones para subtitulos en produccion de contenido multilingue, ejecutandose en estaciones de trabajo sin GPU dedicada de gama alta.
- Procesamiento por lotes de archivos de audio: al ser un fichero GGUF de unos 485 MB, puede desplegarse en servidores modestos o incluso en portatiles para transcribir grandes volumenes de audio.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real para personas con dificultades de escritura, aprovechando la baja latencia de la decodificacion TDT.
- Herramientas de transcripcion offline y privacidad: al ejecutarse en dispositivo, es adecuado para entornos donde el audio no puede salir del equipo (sanidad, legal, periodismo).
- Integracion en pipelines de C++ nativo: transcribe.cpp permite incorporar el modelo en aplicaciones de escritorio o moviles sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este espejo remite a la model card original de NVIDIA para los datos de evaluacion.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 485.425.504 bytes (unos 463 MiB); la memoria necesaria en inferencia es del orden de ese tamano mas los buffers de trabajo, no especificados.
- GPU recomendadas: no se indican en la informacion disponible; el modelo esta pensado para ejecutarse en CPU y en GPU integradas, con aceleracion Metal en dispositivos Apple.
- Cabe en GPU de consumo y en dispositivos moviles: el propio autor lo ejecuta en iPhone e iPad mediante Metal.
- Opciones de despliegue: transcribe.cpp (libreria nativa en C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (este espejo) | 627 M | no disponible | 25 europeos | CC-BY-4.0 | GGUF Q4_K_M |
| NVIDIA Parakeet TDT 0.6B v3 (original) | 627 M | no disponible | 25 europeos | CC-BY-4.0 | pesos originales |
| handy-computer/parakeet-tdt-0.6b-v3-gguf | 627 M | no disponible | 25 europeos | CC-BY-4.0 | GGUF |

No se dispone en la informacion proporcionada de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede reducir ligeramente la precision respecto al modelo completo, segun advierte la propia model card.
- El modelo cubre 25 idiomas europeos; no se garantiza soporte de otros idiomas.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o solapamiento de hablantes; no se detallan en la informacion disponible.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona ni admite instrucciones.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a NVIDIA y a los autores de la conversion; no implica endorsement por parte de NVIDIA.
- Este repositorio es un espejo sin cambios; cualquier limitacion del modelo original aplica integramente.
- El autor verifica la integridad del fichero por SHA-256 antes de cargarlo; conviene replicar esa comprobacion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Half-a-Revolution/parakeet-tdt-0.6b-v3-gguf
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicacion lnxy: https://halfarevolution.com
