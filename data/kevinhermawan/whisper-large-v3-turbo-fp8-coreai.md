# kevinhermawan/whisper-large-v3-turbo-fp8-CoreAI

## Resumen

Whisper large-v3-turbo en formato Core AI es una conversion del modelo de reconocimiento automatico del habla de OpenAI, empaquetada por Kevin Hermawan para su ejecucion on-device en el ecosistema de Apple. El modelo original es un transformer encoder-decoder entrenado por OpenAI con supervision debil a gran escala, disenado para transcripcion y traduccion de voz multilingue. Esta version mantiene la arquitectura y los pesos de large-v3-turbo, pero los reorganiza en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) y cuantiza los pesos a float8 (E4M3) para reducir el tamano del repo a unos 0,8 GB.

La relevancia de esta ficha es practica: permite ejecutar un modelo ASR de calidad cercana al estado del arte sin conexion a red, con licencia MIT y soporte para mas de 90 idiomas. La conversion preserva el comportamiento de `generate` de Transformers en la grabacion de prueba `jfk.flac`, lo que da una garantia razonable de fidelidad en la decodificacion greedy.

No se trata de un modelo nuevo ni de un fine-tune: es una reempaquetacion con cuantizacion para inferencia local. Cualquier limitacion del modelo base de OpenAI aplica igualmente aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (el modelo base large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s a 16 kHz mono por inferencia |
| Tipos de cuantizacion | float8 (E4M3) en pesos, float16 en escalas por canal/fila, float16 en encoder/decoder, float32 en el modelo de features |
| Idiomas soportados | mas de 90 (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT (Copyright 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion por multiples cabezas, donde el encoder procesa representaciones log-mel de 30 segundos de audio a 16 kHz y el decoder genera tokens de texto de forma autorregresiva. La variante turbo reduce el numero de capas del decoder respecto a large-v3, lo que acelera la decodificacion a costa de una ligera perdida de precision en algunos idiomas.

El entrenamiento original de OpenAI se baso en supervision debil sobre un corpus masivo y multilingue de audio y transcripciones, sin RLHF ni DPO posteriores documentados en la informacion disponible. La conversion a Core AI no reentrena: solo reorganiza pesos y los cuantiza. En concreto, el encoder y el decoder computan en float16 con pesos float8 E4M3 y una escala float16 por canal de salida o fila de embedding; los sesgos y layer norms permanecen en float16; el modelo de features computa en float32. El autor verifica que los tokens greedy coinciden con `generate` de Transformers sobre `jfk.flac`.

## Capacidades

- Transcripcion automatica del habla (ASR) en mas de 90 idiomas, con salida de texto plano.
- Traduccion de voz a texto en ingles desde los idiomas soportados (capacidad heredada del modelo base).
- Deteccion de idioma y decodificacion con tokens especiales definidos en `manifest.json`.
- Alineacion temporal mediante cabezas de atencion cruzada (alignment heads) expuestas por el decoder.
- Inferencia on-device sin conexion, pensada para el ecosistema Core AI de Apple.
- Procesamiento por ventanas de 30 s, con log-mel calculado internamente en float32.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso: es un modelo puramente ASR.
- No dispone de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa ventanas de 30 s y permite encadenar segmentos para actas completas sin enviar audio a la nube, gracias a su licencia MIT y su ejecucion on-device.
- Subtitulado de video en produccion: combinando las alignment heads con los tokens generados se obtienen marcas temporales para generar ficheros SRT en pipelines de postproduccion.
- Dictado en aplicaciones de escritorio y moviles Apple: al estar empaquetado en Core AI, se integra en apps nativas que requieren baja latencia y privacidad del audio.
- Atencion al cliente con grabaciones: transcripcion por lotes de llamadas multilingues para analitica y busqueda, con soporte de decenas de idiomas sin modelos separados.
- Accesibilidad: conversion de voz a texto en tiempo real para personas con discapacidad auditiva, ejecutandose en el dispositivo sin dependencia de red.
- Investigacion en ASR: banco de pruebas para estudiar el impacto de la cuantizacion float8 en la calidad de transcripcion frente al modelo original en float16.
- Traduccion de contenido hablado: generacion de transcripciones en ingles a partir de audio en otros idiomas para indexacion y busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta que los tokens greedy de la version convertida coinciden con `generate` de Transformers sobre la grabacion `jfk.flac`, lo que constituye una prueba de equivalencia funcional, no una evaluacion de WER.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 0,8 GB, por lo que la inferencia cabe holgadamente en memoria unificada de equipos Apple con 8 GB o mas.
- GPU recomendadas: el formato Core AI esta orientado a hardware Apple (chips de la serie M y A); no se documenta soporte para GPU NVIDIA en esta conversion.
- Cabe en consumer GPU: si, en el sentido de que cabe en equipos Apple consumer; para GPU NVIDIA habria que usar el modelo base en otro formato.
- Opciones de despliegue: runtime Core AI de Apple; para otros entornos, usar `openai/whisper-large-v3-turbo` con Transformers, faster-whisper, whisper.cpp o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v3-turbo-fp8-CoreAI | no disponible (base ~809 M) | 30 s de audio | >90 | MIT | Core AI float8 |
| openai/whisper-large-v3-turbo | ~809 M | 30 s de audio | >90 | MIT | safetensors |
| openai/whisper-large-v3 | ~1,55 B | 30 s de audio | >90 | MIT | safetensors |
| whisper.cpp (GGUF de large-v3-turbo) | ~809 M | 30 s de audio | >90 | MIT | GGUF |

La diferencia principal frente al modelo base es el formato y la cuantizacion: esta version gana en tamano y portabilidad en Apple, pero pierde la compatibilidad directa con el ecosistema Python/Transformers. Frente a whisper.cpp, ambas buscan inferencia local, pero esta conversion esta atada al runtime Core AI.

## Limitaciones y advertencias

- La cuantizacion float8 puede degradar el WER en idiomas de bajos recursos; no hay evaluacion publicada que lo cuantifique.
- Riesgo de alucinacion conocido en Whisper: en silencios o audio ruidoso puede generar texto inventado.
- Ventana fija de 30 s: audios mas largos requieren segmentacion manual y pueden introducir errores en las fronteras.
- Sesgos del modelo base de OpenAI: rendimiento desigual entre idiomas y posible sesgo en vocabulario y nombres propios.
- Dependencia del runtime Core AI de Apple: no es portable a otros entornos sin reconversion.
- Licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI; conviene revisar terminos de marca si se redistribuye.
- No apto para tareas distintas del ASR y la traduccion de voz: no hay tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-turbo-fp8-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper: https://arxiv.org/abs/2212.04356
