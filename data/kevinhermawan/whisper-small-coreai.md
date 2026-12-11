# kevinhermawan/whisper-small-CoreAI

## Resumen

Whisper small CoreAI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper small de OpenAI al formato Core AI de Apple, orientada a la inferencia en dispositivo (on-device). Lo publica Kevin Hermawan en Hugging Face y su proposito es permitir la transcripcion de audio en dispositivos Apple sin depender de servicios en la nube, empaquetando el encoder y el decoder como artefactos `.aimodel` en float16 junto con un modelo de extraccion de caracteristicas log-mel.

El modelo hereda de Whisper small su arquitectura transformer encoder-decoder de aproximadamente 244 millones de parametros y su entrenamiento masivo y debilmente supervisado sobre audio y texto multilingue. Whisper small es conocido por su robustez ante ruido y acentos, y por cubrir cerca de un centenar de idiomas, incluido el castellano, lo que lo convierte en una base solida para transcripcion multilingue.

La relevancia de esta ficha es doble: por un lado, documenta una variante de despliegue concreto (Core AI, no PyTorch ni GGUF) que puede interesar a desarrolladores de aplicaciones en macOS e iOS; por otro, advierte de que se trata de una conversion de un modelo de 2022, sin datos de benchmarks propios y con un ecosistema de herramientas muy especifico. No es un modelo nuevo ni un fine-tuning, sino una reempaquetacion cuantizada a float16 para un runtime de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | ~244 millones (heredados de openai/whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, segun la model card) |
| Tipos de cuantizacion | float16 en encoder y decoder; el modelo de features calcula en float32 |
| Idiomas soportados | 99 idiomas, entre ellos castellano (es), catalan (ca), gallego (gl), euskera (eu), ingles (en), frances (fr), aleman (de), portugues (pt), arabe (ar), chino (zh), etc. |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: un transformer encoder-decoder con atencion multi-cabeza estandar, preprocesamiento de audio a espectrogramas log-mel de 80 canales sobre ventanas de 30 segundos a 16 kHz, y decodificacion autoregresiva con tokens de tarea e idioma. La conversion a Core AI separa el pipeline en tres artefactos: un modelo de features que transforma 30 s de audio mono a 16 kHz en caracteristicas log-mel en float16 (computando internamente en float32), un encoder que produce las claves y valores de atencion cruzada de cada capa del decoder, y un decoder que recibe tokens y devuelve logits junto con las puntuaciones de atencion de las cabezas de alineamiento. El repositorio incluye ademas `tokens.json` (bytes de cada token en base64) y `manifest.json` con constantes de decodificacion, tokens especiales, idiomas y cabezas de alineamiento.

El entrenamiento es el original de OpenAI descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022): 680 000 horas de audio debilmente supervisado, sin fine-tuning especifico por tarea ni RLHF. Esta conversion no reentrena ni ajusta el modelo; unicamente cambia el formato y la precision de los pesos. La model card indica que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens generados en modo greedy coinciden con los de `generate` en Transformers, lo que sugiere una conversion fiel.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 99 idiomas, con soporte explicito de castellano, catalan, gallego y euskera.
- Transcripcion de audio de hasta 30 segundos por ventana, con la logica de segmentacion a cargo del integrador.
- Deteccion y transcripcion multilingue, con tokens de idioma gestionados por el `manifest.json`.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper).
- Alineamiento temporal mediante las cabezas de atencion cruzada expuestas por el decoder.
- Inferencia on-device en el runtime Core AI de Apple, sin llamadas a red.
- No incluye tool calling, function calling, capacidades de agente ni modo thinking; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones en local: una app de macOS puede cargar los tres artefactos `.aimodel` y transcribir audio de hasta 30 s por segmento sin enviar datos a la nube, lo que resulta adecuado por privacidad y por el tamano reducido del repo (0,5 GB).
- Subtitulado de video en catalan, gallego o euskera: el soporte multilingue de Whisper small permite generar subtitulos en lenguas cooficiales del Estado sin depender de servicios externos.
- Dictado por voz en aplicaciones iOS: el formato Core AI esta pensado para el runtime de Apple, de modo que puede integrarse en apps nativas con latencia baja y sin coste por token.
- Analisis de llamadas de atencion al cliente: la transcripcion local permite procesar grabaciones sensibles sin salir del dispositivo, cumpliendo requisitos de proteccion de datos.
- Busqueda y indexacion de audio: transcribir podcasts o archivos de audio para despues indexar el texto y habilitar busqueda semantica.
- Accesibilidad: conversion de voz a texto en tiempo real para personas con discapacidad auditiva, aprovechando la inferencia en dispositivo.
- Prototipado rapido de pipelines ASR: como sustituto de Whisper small en PyTorch para validar integraciones en el ecosistema Apple antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion cualitativa: en `jfk.flac`, los tokens greedy de la conversion coinciden con los de `generate` en Transformers. No hay cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/espacio estimado: el repo ocupa 0,5 GB, coherente con un modelo de ~244 M de parametros en float16; en memoria unificada de Apple el consumo sera del orden de varios cientos de MB, aunque no se especifica cifra exacta.
- GPU recomendadas: el runtime Core AI esta disenado para silicio de Apple (series M1, M2, M3, M4 y chips A recientes); no se documenta soporte para GPU NVIDIA.
- Cabe en hardware de consumo: si, en equipos Apple con memoria unificada; no aplica a GPU de escritorio convencionales por el formato propietario.
- Opciones de despliegue: Core AI de Apple; para otros entornos habria que recurrir al modelo original `openai/whisper-small` en Transformers, llama.cpp (con conversion a GGUF) u otros runtimes ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-small-CoreAI | ~244 M | 30 s por ventana | 99 | MIT | Core AI (`.aimodel`) |
| openai/whisper-small | ~244 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |
| openai/whisper-base | ~74 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |
| openai/whisper-medium | ~769 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |

La comparacion con whisper-base y whisper-medium es orientativa por tamano y tarea; no se dispone de cifras de WER para esta conversion concreta. Frente al modelo original, la unica diferencia practica es el formato y la precision (float16) y el runtime objetivo (Core AI frente a PyTorch).

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: hereda todos los sesgos y errores de Whisper small, incluidos los sesgos de genero, acento y dialecto documentados en el modelo original.
- Riesgo de alucinacion en audio con silencio, ruido o musica: Whisper puede generar texto plausible que no corresponde al audio.
- Ventana de 30 segundos por segmento: la gestion de audio largo requiere segmentacion externa y puede introducir errores en las fronteras.
- El formato Core AI esta atado al ecosistema de Apple; fuera de el no es directamente utilizable y hay que recurrir al modelo base.
- Repositorio con muy poca traccion (9 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria ni garantias de mantenimiento.
- La licencia MIT permite uso comercial, pero el aviso de copyright corresponde a OpenAI y el autor declara no estar afiliado a Apple ni a OpenAI.
- No se documentan cifras de WER ni de latencia, por lo que cualquier decision de produccion deberia acompanarse de una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-small-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
