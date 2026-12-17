# DongLao/DongLao-TTS-v1-f32-gguf

## Resumen

DongLao-TTS-v1 es un sistema de síntesis de voz (text-to-speech) zero-shot desarrollado por DongLaoAI que clona la voz de cualquier hablante a partir de una muestra de audio de unos 5 segundos, sin necesidad de reentrenamiento. Soporta vietnamita, inglés y mezcla de ambos idiomas dentro de una misma frase (code-switching), y está entrenado sobre dos datasets propios: DongLaoAudio-Vi-5000h (5000 horas en vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas bilingües vi-en).

La ficha corresponde a la variante cuantizada en formato GGUF con precisión f32, pensada para ejecutarse en CPU mediante un runtime en C++ sin dependencias de Python en tiempo de inferencia. El modelo student tiene 28,6 millones de parámetros (39.750.594 parámetros totales según metadatos del Hub para el checkpoint completo) y genera audio a 24 kHz con latencia inferior a 50 ms al primer chunk en modo streaming. La relevancia actual radica en su combinación de clonación zero-shot, code-switching vi-en y despliegue ligero en CPU (87-178 MiB de RAM en GGUF), lo que lo hace apto para entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural con encoder de voz separado y modelo student/teacher (detalles internos no disponibles) |
| Parametros totales | 39.750.594 (metadatos del Hub); student: 28,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la muestra de voz de referencia se limita a 5 segundos) |
| Tipos de cuantizacion | f32 (esta variante); GGUF y ONNX disponibles en el ecosistema |
| Idiomas soportados | Vietnamita (vi), ingles (en) y code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | GGUF (runtime C++), ONNX y PyTorch (variantes separadas) |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano del repo | 0,2 GB |
| Libreria | donglaotts |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un sistema TTS neural con dos variantes: un modelo student ligero (28,6 M de parametros) usado por defecto y un modelo teacher de mayor calidad. El sistema separa el encoder de voz (VoiceEncoder, distribuido como tres archivos ONNX de unos 312 MiB) del modelo generador, de modo que la clonacion de voz se realiza codificando una muestra de audio de hasta 5 segundos en una matriz numpy de forma [num_frames, 64].

El entrenamiento se realizo sobre dos datasets propios: DongLaoAudio-Vi-5000h (5000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas bilingües vietnamita-ingles). La model card cita varios articulos de referencia (arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932 y 2506.04152), pero no se especifica en la informacion proporcionada cual corresponde a cada componente ni si hubo etapas de RLHF o DPO. Tampoco se detalla la composicion exacta de los datasets ni el numero total de tokens de audio procesados.

## Capacidades

- Sintesis de voz zero-shot con clonacion a partir de una muestra de audio de 3-10 segundos (se usan hasta 5 segundos, cortados en el ultimo silencio).
- Soporte de vietnamita, ingles y frases mixtas vi-en dentro de una misma locucion.
- Streaming con latencia inferior a 50 ms al primer chunk de audio.
- Generacion de audio a 24 kHz.
- Voces predefinidas (presets) sin necesidad de grabacion propia.
- Ejecucion en CPU mediante runtime C++ (GGUF) sin Python en inferencia, y tambien en GPU o via ONNX sin PyTorch.
- API REST y interfaz web incluidas en el repositorio de codigo fuente.
- No se mencionan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la muestra de referencia para clonacion.

## Casos de uso

- Atencion al cliente automatizada en vietnamita e ingles: el modelo puede gestionar respuestas de voz con la voz de un agente concreto clonada a partir de una muestra de 5 segundos, manteniendo coherencia de timbre en conversaciones multi-turno generadas por un LLM externo.
- Audiolibros y narracion de contenidos: sintesis de texto largo en vietnamita o ingles con una voz consistente, usando el modelo teacher para maximizar calidad o el student para reducir coste computacional.
- Contenido bilingüe vi-en con code-switching: anuncios, tutoriales o material formativo donde aparecen terminos en ingles dentro de frases en vietnamita, un escenario frecuente en el sudeste asiatico.
- Sistemas embebidos y dispositivos sin GPU: el runtime GGUF en C++ con 87-178 MiB de RAM permite integrar TTS en Raspberry Pi, routers o equipos industriales con CPU de 4 hilos.
- Accesibilidad y lectura de pantalla: conversion de notificaciones, mensajes o documentos a voz en tiempo real con latencia inferior a 50 ms, adecuada para interfaces conversacionales.
- Generacion de locuciones para videojuegos o prototipado rapido: creacion de voces de personajes mediante muestras cortas sin reentrenamiento, con presets incluidos para pruebas inmediatas.
- Pipelines de datos sinteticos de audio: generacion masiva de muestras de voz en vietnamita e ingles para aumentar datasets de ASR o de reconocimiento de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de velocidad y consumo, resumidas a continuacion:

| Metrica | Valor |
|---|---|
| Latencia al primer chunk (streaming) | < 50 ms |
| Velocidad respecto a tiempo real | 15-25x en CPU de 4 hilos |
| RAM en GGUF | 87-178 MiB |
| RAM en ONNX | ~430 MiB |
| Tamano del modelo GGUF f32 | 152 MiB |
| Parametros del student | 28,6 M |

No se proporcionan valores de MOS, WER, similitud de hablante ni comparaciones numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU consume 87-178 MiB de RAM en GGUF y unos 430 MiB en ONNX.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en GPU o CPU, pero no hay lista de GPUs probadas.
- Cabe en cualquier consumer GPU y tambien en CPU de 4 hilos; no necesita acelerador dedicado.
- Opciones de despliegue: runtime C++ propio (libdtts_c.so) con GGUF, paquete `donglaotts` con backend ONNX (sin PyTorch), API REST y interfaz web del repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: < 50 ms al primer chunk en streaming y 15-25x tiempo real en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / muestra | Idiomas | Licencia | Despliegue CPU |
|---|---|---|---|---|---|
| DongLao-TTS-v1 (student, GGUF f32) | 28,6 M (student) / 39,75 M total | Muestra de voz de hasta 5 s | vi, en, code-switching | MIT | Si, runtime C++ |
| XTTS-v2 (Coqui) | No disponible | Muestra de voz de ~6 s | Multilingue | Coqui Public Model License | Si, via llama.cpp/ONNX no oficial |
| F5-TTS | No disponible | Muestra de voz | Multilingue | MIT (segun repositorio) | Parcial |
| Kokoro | ~82 M | Voces predefinidas, sin clonacion zero-shot | Multilingue | Apache 2.0 | Si |

Los datos de los modelos comparables no provienen de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards. La principal diferencia de DongLao-TTS-v1 frente a alternativas es el soporte nativo de code-switching vietnamita-ingles y un runtime C++ sin Python para inferencia en CPU.

## Limitaciones y advertencias

- Solo soporta vietnamita e ingles; no hay evidencia de otros idiomas.
- La muestra de voz se limita a 5 segundos, lo que puede degradar la similitud en voces con registros muy variables.
- El ruido o la reverberacion en la muestra de referencia se transfiere a la voz generada.
- El encoder de voz no esta incluido en el GGUF y requiere descargar tres archivos ONNX adicionales (unos 312 MiB).
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad perceptual (MOS).
- El uso de clonacion de voz exige consentimiento explicito del hablante; la model card lo advierte, pero no hay mecanismo tecnico de verificacion.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad sobre derechos de imagen y voz.
- El ecosistema es reciente (repo creado en diciembre de 2026 segun metadatos) y con muy pocas descargas (75) y ningun like, lo que implica poca validacion comunitaria.
- No se especifican requisitos de version de cmake, compilador C++17 ni sistemas operativos soportados por el runtime nativo.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-f32-gguf
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Variante ONNX: https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Repositorio de codigo: https://github.com/DongLaoAI/donglao-tts
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset bilingüe: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Articulos citados: arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
