# gostar77/ming-3.0-tts-0.5b-bf16-radiance

## Resumen

Ming-3.0-tts-0.5B BF16 Radiance es un contenedor preconvertido en formato `.rad` del modelo de sintesis de voz inclusionAI/Ming-3.0-tts-0.5B, empaquetado por el usuario gostar77 para el motor de inferencia Radiance sobre GPUs AMD con arquitectura RDNA4 y ROCm (`gfx1201`). No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion del modelo base de inclusionAI adaptada para ejecutarse de forma nativa en hardware AMD, un ecosistema tradicionalmente menos cubierto por las herramientas de despliegue de TTS.

El contenedor incluye la pila completa de sintesis: el Talker basado en Qwen2.5-0.5B de 24 capas, una Flow Head y un Aggregator basados en DiT de 8 bloques, un decodificador AudioVAE de 24 capas con cabecera Vocos ISTFT a 44,1 kHz mono, y el codificador AudioVAE junto con el codificador de hablante nativo CAM++ para clonacion de voz zero-shot. Todo ello en BF16 y con un peso total de 2,78 GiB.

Su relevancia es doble: por un lado ofrece un modelo TTS de 0,5B parametros con soporte para siete idiomas (chino, ingles, aleman, espanol, frances, coreano y japones), clonacion de voz zero-shot y diseno de voz mediante instrucciones; por otro, demuestra un caso practico de despliegue eficiente en GPUs de consumo y profesionales AMD, con un consumo de VRAM de aproximadamente 3,3 GB y velocidades de hasta 26,9 veces tiempo real con cuatro carriles concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker (Qwen2.5-0.5B, 24 capas) + Flow Head (DiT 8 bloques) + Aggregator (DiT 8 bloques) + AudioVAE (decoder 24 capas, Vocos ISTFT, 44,1 kHz mono) + encoder CAM++ |
| Parametros totales | 0,5B (Talker); total de la pila no disponible con precision |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato en este contenedor) |
| Idiomas soportados | zh, en, de, es, fr, ko, ja |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor Radiance); pesos originales del modelo base no disponibles en esta ficha |

## Arquitectura y entrenamiento

La arquitectura combina un Talker autoregresivo basado en Qwen2.5-0.5B de 24 capas que genera representaciones de audio, una Flow Head y un Aggregator ambos implementados como DiT de 8 bloques que transforman esas representaciones en latentes de audio, y un decodificador AudioVAE de 24 capas con cabecera Vocos ISTFT que produce la forma de onda final a 44,1 kHz mono. El vocoder opera en modo streaming por chunks con lookahead, lo que permite sintesis incremental de baja latencia. Para la clonacion de voz se incluye el codificador AudioVAE y el codificador de hablante CAM++ (`campplus.onnx`), que habilitan clonacion zero-shot a partir de audio de referencia y su transcripcion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta distribucion concreta es la conversion a BF16 con una relacion senal-ruido del vocoder de 41,2 dB frente a la decodificacion FP32 de referencia (frente a 37,5 dB del BF16 original), lo que indica una perdida de calidad practicamente despreciable, con chunks de vocoder 1, 4 y 7 identicos byte a byte.

## Capacidades

- Sintesis de voz (TTS) basica a partir de texto en siete idiomas.
- Diseno de voz mediante el parametro `instructions`, que permite describir el estilo, tono y caracteristicas de la voz.
- Voces IP integradas seleccionables mediante el parametro `voice` (por ejemplo, `emma`).
- Seleccion explicita de idioma mediante el parametro `language`.
- Clonacion de voz zero-shot a partir de audio de referencia en base64 o bytes WAV, junto con su transcripcion en `ref_text`.
- Etiquetas de emocion, estilo, dialecto y elementos paralinguisticos.
- Streaming compatible con el endpoint OpenAI `/v1/audio/speech`, incluyendo `response_format` y chunks de audio por SSE.
- Vocoder en streaming por chunks con lookahead para baja latencia.
- Soporte de hasta cuatro carriles concurrentes en el motor Radiance.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede generar respuestas habladas en espanol, ingles, aleman, frances y otros idiomas con una latencia de unos 52 ms hasta el primer audio, lo que permite integrarlo en sistemas de respuesta por voz en tiempo real.
- Audiolibros y narracion: la funcion de diseno de voz mediante `instructions` permite definir un narrador con tono y ritmo consistentes, y el vocoder a 44,1 kHz ofrece calidad suficiente para contenido largo.
- Doblaje y localizacion: con siete idiomas soportados y clonacion zero-shot, se puede preservar la identidad vocal de un hablante al doblar contenido entre idiomas.
- Asistentes de voz embebidos: con solo 3,3 GB de VRAM y velocidades de hasta 26,9 veces tiempo real en cuatro carriles, es viable en GPUs AMD RDNA4 de consumo o profesionales para asistentes locales.
- Generacion de voces para videojuegos y contenido interactivo: las voces IP integradas y las etiquetas de emocion y estilo permiten producir variaciones de personaje sin entrenamiento adicional.
- Accesibilidad: conversion de texto a voz de alta calidad para lectores de pantalla y sistemas de asistencia, con soporte multilingue y clonacion de la voz del propio usuario.
- Prototipado de productos de voz: el endpoint compatible con OpenAI `/v1/audio/speech` permite sustituir servicios en la nube por inferencia local manteniendo la misma interfaz.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| VRAM cargada / pico (`max_seqs=4`) | 3.273 / 3.286 MB |
| TTS simple, 1 carril (RTF / velocidad / TTFA) | 0,117 (~8,5x tiempo real, ~52 ms) |
| TTS simple, 4 carriles (RTF / velocidad) | 0,140 (26,9x tiempo real) |
| Clonacion zero-shot, 1 carril (RTF / TTFA) | 0,122 (79 ms) |
| Clonacion zero-shot, 4 carriles (RTF / velocidad) | 0,153 (25,0x tiempo real) |
| SNR del vocoder frente a decodificacion FP32 upstream | 41,2 dB (BF16 upstream: 37,5 dB) |

Mediciones realizadas en una AMD Radeon AI PRO R9700 (`gfx1201`). No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,3 GB en BF16 con cuatro carriles concurrentes.
- GPU recomendadas: AMD Radeon AI PRO R9700 (medida de referencia) y, en general, GPUs AMD con arquitectura RDNA4 (`gfx1201`) y ROCm.
- Cabe en GPUs de consumo AMD RDNA4 con al menos 8 GB de VRAM; la compatibilidad con GPUs NVIDIA no esta documentada en esta ficha.
- Despliegue mediante el motor Radiance con el comando `radiance serve ming3-tts-bf16.rad --port 8080 --tp 1 --max-num-seqs 4`.
- Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible para este contenedor.
- Latencia: TTFA de aproximadamente 52 ms en TTS simple y 79 ms en clonacion zero-shot; throughput de hasta 26,9 veces tiempo real con cuatro carriles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion zero-shot | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Ming-3.0-tts-0.5B BF16 Radiance | 0,5B (Talker) | 7 | Si | MIT | `.rad` / Radiance (AMD RDNA4) |
| inclusionAI/Ming-3.0-tts-0.5B (base) | 0,5B (Talker) | 7 | Si | MIT | Pesos originales / no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos TTS comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Este contenedor esta orientado especificamente a GPUs AMD RDNA4 con ROCm (`gfx1201`); no se documenta su funcionamiento en otras arquitecturas.
- Solo se distribuye en BF16; no hay versiones cuantizadas a menor precision en esta ficha.
- No se dispone de datos sobre sesgos del modelo base ni sobre el rendimiento en idiomas distintos de los siete declarados.
- Riesgo de alucinacion y artefactos en la sintesis: no hay informacion publicada sobre tasas de error de pronunciacion o inteligibilidad.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; aunque la licencia es MIT, es responsabilidad del usuario cumplir la normativa aplicable sobre consentimiento y derechos de voz.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ming-3.0-tts-0.5B y de las voces IP integradas.
- El modelo tiene 0,5B parametros en el Talker, por lo que su capacidad de modelado linguistico es limitada en comparacion con sistemas TTS de mayor tamano.
- No se documentan limites de longitud de contexto ni de duracion maxima de audio de referencia.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/gostar77/ming-3.0-tts-0.5b-bf16-radiance
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
