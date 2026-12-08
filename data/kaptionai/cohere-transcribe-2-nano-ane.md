# kaptionai/cohere-transcribe-2-nano-ane

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere / Cohere Labs bajo licencia Apache 2.0. Esta ficha concreta, publicada por kaptionai, es un espejo sin modificaciones de la conversion a Core ML que realizo FluidVoice, empaquetada con pesos de 8 bits en formato lookup-table y optimizada para ejecutarse en la Apple Neural Engine. El repositorio incluye el encoder dividido en cuatro partes, el modulo cross-K/V, un decoder de un solo paso con cache de clave/valor y cabeceras de temporizacion.

El modelo base esta disenado para transcripcion multilingue en 14 idiomas, incluyendo espanol, ingles, aleman, frances, japones, coreano y chino, entre otros. La conversion a Core ML busca habilitar inferencia local en dispositivos Apple sin depender de la nube, lo que resulta relevante para aplicaciones de dictado, subtitulado y asistentes de voz en tiempo real que requieren privacidad y baja latencia.

Es importante senalar que este repositorio tiene caracter de investigacion: segun la propia model card, en pruebas sobre un M4 Pro el encoder se ejecuta integramente en la Neural Engine, pero solo alrededor del 60% del paso del decoder lo hace, cayendo el resto a GPU/CPU. No se trata de un artefacto listo para produccion, sino de una copia byte a byte del trabajo de FluidVoice conservada por Kaption para su evaluacion en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (encoder en cuatro partes, cross-K/V, decoder de un paso con cache KV, cabeceras de temporizacion) |
| Parametros totales | no disponible (pesos cuantizados a 8 bits; el repositorio ocupa 0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con lookup-table (pesos Core ML) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc), pesos en weight.bin |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Cohere Transcribe 2.0 Nano, un sistema encoder-decoder para reconocimiento automatico del habla. La conversion a Core ML descompone el encoder en cuatro submodelos independientes (CohereEncoder1 a CohereEncoder4), incorpora un modulo separado para las claves y valores de atencion cruzada (CohereCrossKV) y un decoder de un solo paso con cache de clave/valor (CohereDecoderStep), ademas de cabeceras de temporizacion para el alineamiento temporal de la transcripcion. Los pesos se almacenan en formato de 8 bits con lookup-table, lo que reduce el tamano del repositorio a aproximadamente 0,5 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta version es la conversion a Core ML orientada a la Neural Engine de Apple, con un diseno de decoder de un solo paso y cache KV que busca minimizar el coste por token generado en inferencia local.

## Capacidades

- Transcripcion automatica del habla multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Generacion de transcripciones con marcas de temporizacion gracias a las cabeceras de temporizacion incluidas en la conversion.
- Inferencia local en dispositivos Apple mediante Core ML, con ejecucion del encoder en la Neural Engine.
- Procesamiento de audio con filtros mel precalculados (mel_filters.bin) y tokenizador incluido (tokenizer.json).
- Soporte de vocabulario CTC (ctc_vocab.json) para decodificacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado por voz en aplicaciones macOS e iOS: el modelo puede transcribir audio del microfono en local, aprovechando la Neural Engine para el encoder y manteniendo la privacidad del usuario al no enviar audio a la nube.
- Subtitulado automatico de videos: las cabeceras de temporizacion permiten generar subtitulos sincronizados, adecuado para herramientas de edicion que necesitan marcas temporales por segmento.
- Actas y notas de reuniones: transcripcion de conversaciones multilingues en 14 idiomas, util para equipos distribuidos que alternan entre espanol, ingles y otras lenguas.
- Asistentes de voz en dispositivos Apple: integracion en apps de productividad que requieren reconocimiento de comandos y dictado sin conexion, con latencia baja al ejecutarse en el propio dispositivo.
- Evaluacion de tecnologias on-device: investigadores que comparan el rendimiento de la Neural Engine frente a GPU/CPU en tareas ASR, dado el caracter de investigacion del repositorio.
- Prototipado de pipelines de transcripcion en Core ML: desarrolladores que necesitan un artefacto de referencia para validar la integracion de modelos ASR en Xcode y en el runtime de Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta que, en ejecuciones sobre un M4 Pro, el encoder se ejecuta en la Neural Engine pero solo aproximadamente el 60% del paso del decoder lo hace, delegando el resto a GPU/CPU.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa aproximadamente 0,5 GB; los pesos del encoder suman alrededor de 370 MB y el decoder cerca de 94 MB.
- Hardware objetivo: dispositivos Apple con Neural Engine (chips de la serie M y A recientes); las pruebas documentadas se realizaron en un M4 Pro.
- No esta pensado para GPU NVIDIA ni para ejecucion en servidores x86 convencionales, ya que el formato es Core ML.
- Despliegue: runtime de Core ML en macOS/iOS; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica el reparto de ejecucion entre Neural Engine y GPU/CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML, este repo) | no disponible (0,5 GB cuantizado) | no disponible | 14 | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache 2.0 | safetensors (presumible) |
| FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit | no disponible | no disponible | 14 | Apache 2.0 | Core ML |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de investigacion: la model card indica explicitamente que no esta listo para produccion; solo aproximadamente el 60% del paso del decoder se ejecuta en la Neural Engine en un M4 Pro.
- Es un espejo sin modificaciones: los archivos son identicos byte a byte a los de FluidVoice; cualquier problema del conversion original se hereda.
- No esta respaldado por Cohere ni por Cohere Labs; el credito del modelo corresponde a sus autores.
- No se dispone de informacion sobre sesgos del modelo base, riesgo de alucinacion en transcripcion ni limitaciones especificas de contexto o duracion de audio.
- La licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion conviene validar su calidad antes de integrarlo en productos.
- El formato Core ML limita el despliegue a ecosistema Apple; no es portable a otras plataformas sin reconversion.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-ane
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Conversion original de FluidVoice: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit
