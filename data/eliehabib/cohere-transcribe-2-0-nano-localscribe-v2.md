# eliehabib/cohere-transcribe-2.0-nano-localscribe-v2

## Resumen

Local Scribe Nano (v2) es un paquete de reconocimiento automatico del habla (ASR) derivado del modelo CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario eliehabib para su uso en la aplicacion Local Scribe. Se distribuye como un bundle preempaquetado de 191 MB optimizado para ejecucion local en Apple Silicon mediante Metal, con los ficheros weights.bin, index.json y vocab.json.

El modelo no es un entrenamiento nuevo, sino un fine-tune o reempaquetado del modelo base de CohereLabs, orientado a inferencia on-device en macOS. Su relevancia radica en ofrecer transcripcion de voz privada y sin conexion en hardware de consumo Apple, evitando el envio de audio a servicios en la nube. La licencia Apache 2.0 permite uso comercial y redistribucion.

La informacion publicada es muy escasa: no se detallan arquitectura, numero de parametros, contexto ni idiomas soportados. Esta ficha refleja unicamente los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario Local Scribe v2 (weights.bin, index.json, vocab.json); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base CohereLabs/cohere-transcribe-2.0-nano ni sobre el proceso de fine-tune realizado por el autor. La model card unicamente indica que se trata de un bundle preempaquetado para Apple Silicon Metal derivado del modelo base de CohereLabs bajo licencia Apache 2.0.

El formato de distribucion es un bundle propio de Local Scribe v2 con tres ficheros: weights.bin (pesos), index.json (indice) y vocab.json (vocabulario). El tamano total del repositorio es de 0,2 GB (191 MB de bundle). No hay datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en modo on-device sobre Apple Silicon con Metal.
- Transcripcion local sin conexion a la nube, orientada a privacidad.
- Integracion con la aplicacion Local Scribe (localscribe.app).
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica, marcas de tiempo ni tool calling.
- No se documenta soporte multilingue ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en local: el bundle permite procesar audio de reuniones directamente en un Mac con Apple Silicon sin enviar datos a servidores externos, lo que resulta adecuado en entornos con requisitos de confidencialidad.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse via Metal en el chip, se integra en flujos de escritura en macOS con baja dependencia de red.
- Subtitulado de contenido grabado: transcripcion de ficheros de audio o video almacenados localmente para generar subtitulos sin coste de API.
- Notas clinicas o legales: sectores con datos sensibles donde el procesamiento local evita el cumplimiento de transferencias internacionales de datos.
- Accesibilidad: conversion de voz a texto para usuarios con movilidad reducida en aplicaciones nativas de macOS.
- Prototipado rapido de pipelines ASR: al ser un bundle de 191 MB, permite iterar en local antes de escalar a infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el bundle ocupa 191 MB en disco; la memoria en inferencia no esta documentada, pero por el tamano del bundle es previsible que quepa en cualquier Mac con Apple Silicon.
- GPU recomendadas: chips Apple Silicon con soporte Metal (serie M). No se documentan requisitos minimos concretos.
- No esta disenado para GPU NVIDIA ni para despliegue en CUDA.
- Opciones de despliegue: integracion con la aplicacion Local Scribe; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Local Scribe Nano (v2) | no disponible | no disponible | Apache 2.0 | Bundle Local Scribe para Apple Silicon |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Whisper (OpenAI) | 39M-1.5B segun variante | 30 s por ventana | MIT | Multiples formatos (safetensors, GGUF, etc.) |

La comparativa con Whisper es orientativa: no se dispone de datos de rendimiento del modelo de Local Scribe para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de arquitectura, parametros, idiomas ni rendimiento, lo que dificulta evaluar su calidad frente a alternativas.
- El formato de pesos es propietario del ecosistema Local Scribe; no es portable a otros runners sin conversion.
- Dependencia exclusiva de Apple Silicon y Metal: no es ejecutable en GPU NVIDIA, AMD ni CPU convencional con los formatos habituales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Riesgo de alucinacion en transcripcion no cuantificado; no se documentan tasas de error (WER) ni sesgos conocidos.
- Aunque la licencia Apache 2.0 permite uso comercial, las condiciones del modelo base de CohereLabs deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-v2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicacion Local Scribe: https://localscribe.app
