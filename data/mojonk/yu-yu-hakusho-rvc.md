# mojonk/yu-yu-hakusho-rvc

## Resumen

Yu Yu Hakusho voice models es una coleccion de 14 modelos de conversion de voz (voice conversion) entrenados con la arquitectura RVC v2 (Retrieval-based Voice Conversion) a una frecuencia de muestreo de 40 kHz. El autor, mojonk, los publica en Hugging Face como un repositorio de 4,2 GB que empaqueta, para cada personaje del anime *Yu Yu Hakusho*, un checkpoint `.pth` y su indice de caracteristicas `.index` asociado. No es un modelo de lenguaje ni un sistema de sintesis de texto a voz completo: es un conjunto de vocoders de conversion que transforman una locucion de entrada en la voz clonada de un personaje, y por tanto requiere un TTS o una fuente de audio previa para generar habla.

El problema que resuelve es el de la clonacion de voz few-shot orientada a personajes: con entre 2,7 y 47,5 minutos de audio por personaje, el autor obtiene modelos capaces de transferir timbre y estilo vocal a una locucion dada. La relevancia es practica para doblaje aficionado, modding, creacion de contenido y experimentacion con pipelines de audio, no para investigacion de frontera en IA generativa.

Los modelos se entrenaron en noviembre de 2026 en GPUs alquiladas en RunPod (RTX 4090 y RTX 3090) con 125-300 epocas por personaje. El repositorio no incluye pipeline declarado, no especifica idiomas soportados y usa una licencia "other" sin texto publico, lo que limita seriamente su uso comercial sin aclaracion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precision de entrenamiento) |
| Idiomas soportados | no disponible (la voz de salida es independiente del idioma de entrada, pero no se documenta) |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | `.pth` (checkpoint PyTorch) + `.index` (indice de caracteristicas FAISS) por personaje |

## Arquitectura y entrenamiento

RVC v2 es un sistema de conversion de voz que combina un extractor de caracteristicas de contenido (tipicamente HuBERT o ContentVec), un codificador de tono (pitch) y un decoder generativo basado en redes convolucionales y normalizacion por flujo, con un modulo de recuperacion (retrieval) que consulta un indice de caracteristicas para mejorar la fidelidad al timbre objetivo. El autor no documenta variantes de arquitectura ni hiperparametros mas alla de la frecuencia de 40 kHz, el numero de epocas y la GPU empleada.

El entrenamiento se realizo por personaje con datasets de distinto tamano: desde 87 clips y 2,7 minutos (Jin) hasta 1168 clips y 47,5 minutos (Kuwabara). Las epocas oscilan entre 125 (Kuwabara) y 300 (Jin), con 250 como valor modal. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; es entrenamiento supervisado de conversion de voz. El autor advierte que los datasets pequenos producen modelos mas asperos (Raizen, Keiko, Elder Toguro) y que Jin suena "mas goofy" que la voz real.

## Capacidades

- Conversion de voz many-to-one: transforma una locucion de entrada en la voz de un personaje concreto conservando el contenido linguistico y el ritmo.
- Control de tono mediante pitch tracking RMVPE, con ajuste de pitch (0 en la configuracion recomendada para dialogo).
- Control de intensidad de recuperacion mediante index rate (0,75 recomendado) y protect (0,33 recomendado).
- 14 voces distintas: Yusuke, Kurama, Hiei, Jin, Toguro, Elder Toguro, Sensui, Raizen, Narrador, Kuwabara, Genkai, Botan, Koenma y Keiko.
- Integracion con RVC WebUI y cualquier herramienta compatible con RVC v2.
- Uso demostrado sobre habla generada por Chatterbox TTS; el canto no esta probado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Doblaje aficionado de fan projects: se genera la linea con un TTS (por ejemplo, Chatterbox) y se convierte a la voz del personaje con pitch 0 e index rate 0,75, lo que permite producir dialogos consistentes sin actor de voz.
- Modding de videojuegos: sustitucion de locuciones de personajes en mods de juegos con voces sinteticas, cargando el `.pth` y el `.index` del personaje en RVC WebUI y procesando los clips por lotes.
- Creacion de contenido para redes: videos de parodia o resumenes de episodios narrados con la voz del Narrador (693 clips, 39,9 minutos), el modelo con mas datos y por tanto el mas estable.
- Prototipado de audiolibros y podcast ficcionados: conversion de una locucion base a una de las 14 voces para evaluar rapido como suena un personaje antes de contratar doblaje real.
- Experimentacion academica con voice conversion: comparacion de la calidad de RVC v2 en funcion del tamano del dataset (de 2,7 a 47,5 minutos) usando los 14 checkpoints como conjunto de estudio.
- Localizacion de contenido de fansub: conversion de voces de doblaje existentes a las voces originales del anime para versiones alternativas, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; RVC v2 en inferencia suele operar en el rango de 4-8 GB de VRAM, pero el autor no publica mediciones.
- GPU de entrenamiento documentadas: RTX 4090 (12 de los 14 modelos) y RTX 3090 (Jin), ademas de una GPU no especificada de RunPod (Elder Toguro).
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas, aunque sin cifras oficiales del autor.
- Opciones de despliegue: RVC WebUI y cualquier herramienta compatible con RVC v2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Datasets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yu Yu Hakusho RVC (este) | RVC v2 | 40 kHz | 14 voces, 2,7-47,5 min | other | Hugging Face |
| RVC v2 base (RVC-Project) | RVC v2 | 40/48 kHz | generico | MIT (codigo) | GitHub |
| Chatterbox TTS | TTS zero-shot | no disponible | no aplica | no disponible | referencia usada por el autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin texto publicado: no hay base clara para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Riesgo legal por derechos de imagen y voz: las voces derivan de una obra con copyright (Yu Yu Hakusho) y de actores de doblaje; su uso publico puede infringir derechos.
- Calidad desigual: Raizen, Keiko y Elder Toguro tienen datasets pequenos y el autor advierte que son mas asperos; Jin suena menos fiel.
- Canto no probado: solo se ha validado sobre habla.
- Sesgos y alucinacion: no aplica el concepto de alucinacion de texto, pero la conversion puede introducir artefactos, ruido y perdida de prosodia en entradas fuera de dominio.
- Sin documentacion de idiomas: no se especifica que idiomas se han probado; el rendimiento en idiomas distintos del japones o el ingles es desconocido.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni retroalimentacion publica.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/yu-yu-hakusho-rvc
- RVC WebUI (herramienta de carga): no disponible en la informacion proporcionada
- Repositorio RVC-Project: no disponible en la informacion proporcionada
- Paper de RVC: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
