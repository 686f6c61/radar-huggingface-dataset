# abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-Emirati-Arabic-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Emirati-Arabic-GGUF es una conversion a formato GGUF del modelo de sintesis de voz vadimbelsky/qwen3.5-TTS-Emirati, un ajuste fino de Qwen/Qwen3-TTS-12Hz-1.7B-Base especializado en arabe emirati. El modelo original fue desarrollado por Vadim Belsky y esta version, publicada por abdelfattah-khaled, solo reempaqueta los pesos para el motor de inferencia audio.cpp (el motor de voz utilizado por Cogly).

El modelo resuelve la sintesis de voz (text-to-speech) en dialecto arabe emirati, una variante regional poco cubierta por los sistemas TTS comerciales habituales. Con 1.7B parametros y una frecuencia de codec de 12 Hz, ofrece un tamano manejable para despliegue en CPU o GPU de consumo. Su relevancia actual radica en que permite generar audio en un dialecto arabe especifico con un unico archivo GGUF de 2.8 GB, sin necesidad de infraestructura de GPU dedicada.

La ficha se centra en la version GGUF Q8_0; los pesos, la voz y el dialecto son responsabilidad del autor original del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en Qwen3-TTS-12Hz (codec a 12 Hz); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | Arabe (dialecto emirati) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (audio.cpp), archivo unico de 2,817,000,800 bytes |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3-TTS-12Hz-1.7B-Base realizado por Vadim Belsky para el dialecto arabe emirati. La arquitectura subyacente corresponde a la familia Qwen3-TTS con codec a 12 Hz, un diseno de sintesis de voz que tokeniza el audio a una frecuencia de 12 Hz. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el reempaquetado para audio.cpp: un unico archivo GGUF que contiene ambos espacios de nombres de tensores (`model_weights` y `speech_tokenizer_weights`), la configuracion embebida, los ficheros del tokenizer y la especificacion del modelo de audio.cpp. El checkpoint registra `arabic` como id de idioma del codec 2072 y el speaker `emirati_speaker` con id 3000. La conversion se realizo con la herramienta `audiocpp_gguf` usando `--type q8_0`.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe emirati y en ingles.
- Generacion de audio a partir de texto con seleccion de hablante mediante el identificador `emirati_speaker`.
- Soporte de dialecto regional especifico (emirati), no solo arabe estandar.
- Inferencia en CPU mediante el backend `cpu` de audio.cpp.
- Formato de archivo unico con configuracion, tokenizer y pesos embebidos, lo que simplifica el despliegue.
- No se documentan capacidades de clonacion de voz, control de emociones, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente en Emiratos Arabes Unidos: el modelo puede generar respuestas habladas en dialecto emirati para IVR y asistentes telefonicos, un registro que los TTS genericos en arabe estandar no reproducen de forma natural.
- Locucion de contenido para medios locales: generacion de narraciones en emirati para videos, podcasts o anuncios dirigidos al publico de la region.
- Accesibilidad y lectura de textos: conversion de documentos o noticias a audio en dialecto local para usuarios con discapacidad visual.
- Prototipado de asistentes de voz: al ejecutarse en CPU con un unico GGUF de 2.8 GB, permite iterar en entornos de desarrollo sin GPU dedicada.
- Integracion en aplicaciones de audio.cpp/Cogly: el formato nativo permite cargar el modelo directamente en el motor de voz sin conversion adicional.
- Generacion de datasets de audio sintetico: produccion de muestras en emirati para entrenamiento o evaluacion de sistemas de reconocimiento de voz.
- Demos y pruebas de concepto multilingues: combinacion de arabe emirati e ingles en un mismo sistema TTS para escenarios bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 2.8 GB; en CPU no requiere VRAM, y en GPU el consumo de memoria sera del orden del tamano del archivo mas las activaciones (no se proporcionan cifras exactas).
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo oficial usa `--backend cpu`.
- Cabe en GPU de consumo: si, por el tamano del archivo (2.8 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: audio.cpp (`audiocpp_cli --task tts --family qwen3_tts --backend cpu`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-Emirati-Arabic-GGUF | 1.7B | No disponible | Arabe (emirati), ingles | Apache-2.0 | GGUF (audio.cpp) |
| vadimbelsky/qwen3.5-TTS-Emirati (modelo base) | 1.7B | No disponible | Arabe (emirati), ingles | Apache-2.0 | Safetensors |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (modelo original) | 1.7B | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo base es el formato: GGUF para audio.cpp frente a safetensors. Frente al Qwen3-TTS original, el ajuste fino de Vadim Belsky anade el dialecto emirati.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un ajuste fino en un dialecto concreto, la cobertura de otras variantes del arabe puede ser limitada.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos de texto, pero la calidad de la sintesis depende del texto de entrada y del hablante seleccionado.
- Limitaciones de contexto o idioma: solo se declaran arabe (emirati) e ingles; no hay datos sobre longitud maxima de texto de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda citar el modelo original de Vadim Belsky.
- Caveats para produccion: solo existe una cuantizacion (Q8_0) y un unico hablante (`emirati_speaker`); el modelo depende del motor audio.cpp y no se documentan alternativas de despliegue. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-Emirati-Arabic-GGUF
- Modelo base: https://huggingface.co/vadimbelsky/qwen3.5-TTS-Emirati
- Modelo original Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
