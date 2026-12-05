# AustinJiangH/voixful-granite-speech-5.0-2b

## Resumen

voixful-granite-speech-5.0-2b es una conversion al formato Apple Core AI del modelo ibm-granite/granite-speech-5.0-2b, un modelo de lenguaje aumentado con capacidad de habla de 2.000 millones de parametros desarrollado originalmente por IBM. La conversion la firma el usuario AustinJiangH y esta pensada para ejecucion local en dispositivos Apple Silicon, integrada en el motor Voixful (v0.3.0 o superior) y en PrivoVoice. El objetivo es ofrecer transcripcion de voz con puntuacion y mayusculas en el propio dispositivo, sin enviar audio a servidores externos.

El modelo combina un codificador Conformer, un modulo Q-Former y un LLM Granite 4.0 de 1.000 millones de parametros. Soporta ingles, frances, aleman, espanol, portugues y japones, con deteccion automatica de idioma. La propuesta de valor es la inferencia completamente local en hardware de consumo Apple, con cuantizacion agresiva (encoder palettizado a 4 bits, LLM palettizado a 6 bits) que reduce el peso a 2,1 GB.

Este modelo es relevante para desarrolladores que necesitan ASR privado y offline en macOS, sin dependencia de APIs en la nube. La licencia Apache-2.0 permite uso comercial, y el hecho de derivar de Granite Speech de IBM aporta una base tecnica consolidada. La fecha de creacion del repositorio es el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + Q-Former + LLM Granite 4.0 (1B) |
| Parametros totales | 2.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder palettizado 4 bits, LLM palettizado 6 bits, capa de salida del LLM en fp16 |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI (.aimodel), 2,1 GB |
| Modelo base | ibm-granite/granite-speech-5.0-2b |
| Tamano del repositorio | 2,2 GB |
| Libreria | voixful |
| Requisito de sistema | macOS 27 en Apple Silicon |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de Granite Speech de IBM: un codificador Conformer que procesa la senal de audio, un Q-Former que proyecta las representaciones acusticas al espacio del LLM y un LLM Granite 4.0 de 1.000 millones de parametros que genera la transcripcion con puntuacion y mayusculas. Esta estructura permite que el modelo produzca texto formateado de forma natural, no solo palabras sueltas.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La conversion a Core AI aplica una cuantizacion especifica: el encoder se palettiza a 4 bits y el LLM a 6 bits, manteniendo la capa de salida del LLM en fp16. Segun el autor, la cuantizacion a 4 bits del LLM conservaba las palabras pero degradaba la puntuacion, de ahi la eleccion de 6 bits para esa parte. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de voz a texto con puntuacion y mayusculas automaticas.
- Deteccion automatica de idioma entre ingles, frances, aleman, espanol, portugues y japones.
- Ejecucion completamente local en dispositivos Apple Silicon, sin conexion a red.
- Orientado a privacidad: el audio no sale del dispositivo (motor PrivoVoice).
- Integracion en el motor Voixful mediante el comando `voixful transcribe`.
- Capacidad de generacion de texto heredada del LLM Granite 4.0 subyacente (no documentada como funcion principal en esta conversion).
- No incluye traduccion de voz: la model card indica explicitamente que la traduccion de habla no esta conectada en el motor Voixful.

## Casos de uso

- Transcripcion de reuniones en local: el modelo convierte audio de reuniones en actas con puntuacion y mayusculas, manteniendo la confidencialidad al ejecutarse en el propio Mac sin enviar datos a la nube.
- Dictado por voz en aplicaciones de escritorio: integrable en editores de texto o herramientas de productividad en macOS mediante el comando de Voixful, aprovechando la salida formateada.
- Subtitulado de contenido multimedia: generacion de transcripciones para videos o podcasts en seis idiomas, con deteccion automatica de idioma para contenido multilingue.
- Atencion al cliente con requisitos de privacidad: transcripcion de llamadas en el dispositivo para sectores regulados (salud, legal, finanzas) donde el audio no puede salir del entorno local.
- Investigacion en ASR multilingue: base para experimentos con modelos de voz cuantizados en hardware Apple, comparando el impacto de la palettizacion a 4 y 6 bits.
- Accesibilidad: conversion de voz a texto en tiempo real para usuarios con discapacidad auditiva o motriz, sin dependencia de servicios externos.
- Procesamiento por lotes de archivos de audio: transcripcion de archivos WAV mediante la CLI de Voixful en pipelines locales de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada en Apple Silicon) estimada: aproximadamente 2,1 GB para los pesos en el formato palettizado, mas el overhead del runtime Core AI.
- Hardware objetivo: Apple Silicon (chips de la familia M) con macOS 27 o superior.
- No esta pensado para GPUs discretas (A100, H100, RTX 4090); el formato .aimodel es especifico de Apple Core AI.
- Cabe en equipos de consumo Apple con memoria unificada de 8 GB o superior, dado el reducido tamano de los pesos.
- Despliegue mediante el motor Voixful 0.3.0+ y la CLI `voixful transcribe`; no se contemplan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| voixful-granite-speech-5.0-2b | ~2B (1B LLM + encoder) | no disponible | 6 | Apache-2.0 | Apple Core AI, on-device |
| ibm-granite/granite-speech-5.0-2b | ~2B | no disponible | no disponible en la informacion | Apache-2.0 | safetensors / transformers |
| Whisper large-v3 (referencia) | no disponible en la informacion | no disponible | no disponible | licencia MIT (segun conocimiento general, no verificado aqui) | multiples formatos |

La comparativa con Whisper u otros modelos ASR no puede completarse con datos verificados en la informacion proporcionada; se indica como referencia cualitativa unicamente. El modelo base de IBM es la alternativa directa mas cercana, con la diferencia de que esta conversion anade cuantizacion y empaquetado para Apple Core AI.

## Limitaciones y advertencias

- Solo transcripcion: la traduccion de voz no esta implementada en el motor Voixful.
- Requiere macOS 27 en Apple Silicon y Voixful 0.3.0 o superior; no es portable a otras plataformas.
- La cuantizacion palettizada puede degradar la puntuacion y el formato en comparacion con el modelo base en fp16; el autor documenta que 4 bits en el LLM afectaba a la puntuacion.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo derivado de Granite Speech, hereda los sesgos del modelo base, no cuantificados aqui.
- La cobertura linguistica se limita a seis idiomas; no se garantiza calidad fuera de ellos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a IBM y al autor de la conversion.
- No hay datos publicados de latencia, throughput ni benchmarks que permitan evaluar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-granite-speech-5.0-2b
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Motor Voixful: https://github.com/AustinJiangH/voixful
- PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
