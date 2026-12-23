# abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-KSA-Arabic-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-KSA-Arabic-GGUF es una conversion a formato GGUF de un modelo de sintesis de voz (text-to-speech) en arabe saudita (dialecto khaleeji/KSA). El modelo original es un fine-tune de `Qwen/Qwen3-TTS-12Hz-1.7B-Base` realizado por Vadim Belsky, y esta version ha sido empaquetada por abdelfattah-khaled para su uso con el motor de inferencia audio.cpp (el motor de voz utilizado por Cogly).

El modelo resuelve la generacion de voz en arabe saudita a partir de texto, con un checkpoint de 1.7B parametros y una arquitectura de codec a 12 Hz. Al estar en formato GGUF, permite ejecucion en CPU y en hardware de consumo sin necesidad de GPU dedicada, lo que facilita su despliegue en entornos locales y aplicaciones de produccion con requisitos de privacidad.

Es relevante porque el arabe saudita es un dialecto con poca cobertura en los sistemas TTS comerciales, y esta conversion ofrece una alternativa abierta (licencia Apache-2.0) con un unico archivo de 2.8 GB que incluye pesos, tokenizador y configuracion embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec TTS de Qwen3-TTS (12 Hz), basado en transformer con speech tokenizer |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Arabe (dialecto saudita/KSA) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, un sistema de sintesis de voz con un codec de audio a 12 Hz y un speech tokenizer. La version KSA es un fine-tune realizado por Vadim Belsky sobre el checkpoint base de Qwen, orientado al dialecto arabe saudita (khaleeji). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a GGUF se realizo con la herramienta `audiocpp_gguf` (tipo `q8_0`), y el archivo resultante combina ambos espacios de nombres de tensores (`model_weights` y `speech_tokenizer_weights`) junto con la configuracion, los archivos del tokenizador y la especificacion del modelo de audio.cpp. El checkpoint registra el idioma `arabic` con codec language id 2072 y el speaker `ksa_speaker` con id 3000.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe saudita a partir de texto.
- Soporte de seleccion de hablante mediante el identificador `ksa_speaker`.
- Ejecucion en CPU mediante el backend de audio.cpp.
- Formato de archivo unico con pesos, tokenizador y configuracion embebidos.
- No dispone de soporte de tool calling, agentes, vision ni audio de entrada.
- Capacidad multilingue limitada al arabe (dialecto saudita).

## Casos de uso

- Atencion al cliente en arabe saudita: el modelo puede generar respuestas habladas en dialecto local para call centers y asistentes virtuales, mejorando la naturalidad frente a voces en arabe estandar.
- Audiolibros y contenido educativo: conversion de textos en arabe saudita a voz para materiales formativos, con ejecucion local que evita enviar datos a servicios en la nube.
- Accesibilidad: generacion de voz para personas con discapacidad visual o del habla en entornos de habla arabe saudita.
- Integracion en aplicaciones moviles o de escritorio: el formato GGUF y la ejecucion en CPU permiten desplegar el modelo en dispositivos sin GPU dedicada.
- Prototipado de asistentes de voz: gracias a la licencia Apache-2.0 y a la disponibilidad del checkpoint, los desarrolladores pueden integrar el modelo en pipelines de investigacion y pruebas.
- Generacion de locuciones para medios y publicidad: produccion de narraciones en dialecto saudita para videos y anuncios, con control sobre el hablante `ksa_speaker`.
- Sistemas de navegacion o avisos por voz: sintesis de mensajes cortos en arabe saudita para aplicaciones de automocion o domotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo Q8_0 ocupa 2.8 GB, por lo que la inferencia en CPU es viable con RAM suficiente.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante audio.cpp.
- Cabe en GPU de consumo: no disponible como dato confirmado, aunque el tamano del archivo (2.8 GB) sugiere que podria caber en GPUs con 4 GB o mas de VRAM si el backend lo soporta.
- Opciones de despliegue: audio.cpp (`audiocpp_cli --task tts --family qwen3_tts --backend cpu`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-KSA-Arabic-GGUF | 1.7B | no disponible | no disponible | Apache-2.0 | GGUF (audio.cpp) |
| vadimbelsky/qwen3-TTS-KSA | 1.7B | no disponible | no disponible | Apache-2.0 | safetensors (upstream) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B | no disponible | no disponible | no disponible | safetensors |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en TTS el riesgo se manifiesta como pronunciacion incorrecta o artefactos de audio.
- Limitaciones de contexto o idioma: el modelo solo soporta arabe (dialecto saudita); no hay datos sobre la longitud maxima de texto de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda citar el modelo original de Vadim Belsky.
- Caveats para produccion: solo se ha publicado una cuantizacion (Q8_0); no hay informacion sobre latencia, throughput ni calidad subjetiva del audio generado. El modelo depende del motor audio.cpp, lo que limita su portabilidad a otros frameworks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-KSA-Arabic-GGUF
- Modelo base (upstream): https://huggingface.co/vadimbelsky/qwen3-TTS-KSA
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
