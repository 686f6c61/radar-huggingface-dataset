# kevinhermawan/whisper-tiny.en-fp16-CoreAI

## Resumen

Whisper tiny.en para Core AI es una conversion del modelo de reconocimiento automatico del habla Whisper tiny.en de OpenAI al formato Core AI de Apple, orientada a inferencia en dispositivo (on-device). El autor de la conversion es Kevin Hermawan, y el modelo original data de 2022 (paper "Robust Speech Recognition via Large-Scale Weak Supervision"). El repositorio contiene unicamente los artefactos de pesos y metadatos necesarios para ejecutar el pipeline en el runtime Core AI, sin codigo de entrenamiento ni datasets.

Se trata de la variante "tiny" de Whisper, la mas pequena de la familia, especializada en ingles ("en"), con pesos en float16 para el encoder y el decoder y calculo en float32 en el extractor de caracteristicas. El modelo resuelve transcripcion de audio de hasta 30 segundos por ventana a texto en ingles, y su relevancia actual radica en que permite reconocimiento del habla local, sin conexion y con baja huella de memoria, en el ecosistema Apple mediante Core AI.

El repositorio ocupa aproximadamente 0,1 GB y esta publicado bajo licencia MIT (Copyright OpenAI, 2022). No incluye resultados de benchmarks propios ni datos de rendimiento medidos por el autor de la conversion; la unica validacion mencionada es que los tokens greedy sobre el audio de prueba `jfk.flac` coinciden con los de `generate` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato Core AI |
| Parametros totales | no disponible (variante tiny de Whisper; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada por ventana (16 kHz mono) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de caracteristicas |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper tiny.en: un transformer encoder-decoder entrenado con supervision debil a gran escala sobre pares audio-texto, segun el paper de Radford et al. (2022). El pipeline se ha dividido en tres artefactos Core AI: un modelo de caracteristicas que recibe 30 segundos de muestras mono a 16 kHz y emite caracteristicas log-mel en float16 (calculo interno en float32); un encoder que transforma esas caracteristicas en las claves y valores de cross-attention de cada capa del decoder; y un decoder que recibe tokens y devuelve logits junto con las puntuaciones de cross-attention de las cabezas de alineamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en este repositorio; esos datos pertenecen al modelo original de OpenAI y no se reproducen aqui. La innovacion tecnica de esta ficha es la conversion de formato: los pesos se han pasado a float16 para Core AI y se ha verificado la equivalencia de decodificacion greedy frente a Transformers sobre `jfk.flac`. El repositorio incluye `manifest.json` con la version de formato y las constantes de decodificacion (tokens especiales, idiomas y cabezas de alineamiento), y `tokens.json` con los bytes de cada token codificados en base64 e indexados por ID.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre ventanas de hasta 30 segundos de audio mono a 16 kHz.
- Extraccion de caracteristicas log-mel integrada en el pipeline Core AI.
- Decodificacion greedy verificada como equivalente a la de Transformers en el audio de prueba del autor.
- Salida de logits y de puntuaciones de cross-attention de las cabezas de alineamiento, lo que permite marcas temporales a nivel de token.
- Ejecucion on-device en el runtime Core AI de Apple.
- Soporte de tool calling / function calling: no disponible (no es una capacidad de este modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles; es un modelo exclusivamente de transcripcion de audio a texto.

## Casos de uso

- Transcripcion local de notas de voz en aplicaciones iOS o macOS: el modelo procesa ventanas de 30 segundos en el dispositivo, sin enviar audio a servidores, lo que encaja con requisitos de privacidad y con escenarios sin conectividad.
- Subtitulado en tiempo casi real de contenido en ingles: la salida de puntuaciones de cross-attention de las cabezas de alineamiento permite derivar marcas temporales por token para generar subtitulos sincronizados.
- Dictado por voz en editores de texto: al ser la variante tiny, la latencia y el consumo de memoria son reducidos, adecuados para dictado interactivo en hardware Apple.
- Comandos de voz en aplicaciones de accesibilidad: transcripcion de frases cortas en ingles con ejecucion completamente local, sin dependencia de red.
- Preprocesado de audio en pipelines de analisis: conversion de grabaciones de hasta 30 segundos a texto para indexacion o busqueda dentro de una app, usando los artefactos `features.aimodel` y `encoder.aimodel` de forma separada.
- Prototipado y evaluacion de Core AI: el repositorio sirve como referencia de conversion de un modelo Whisper a Core AI (tres submodelos mas manifiesto y tabla de tokens) para equipos que quieran portar otras variantes de Whisper.
- Transcripcion por lotes en el dispositivo de clips cortos en ingles: al ocupar el repositorio unos 0,1 GB, es viable empaquetarlo dentro de una aplicacion y procesar colas de audio sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la equivalencia de los tokens greedy con `generate` de Transformers sobre el audio `jfk.flac`; no hay cifras de WER, latencia ni throughput en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa unos 0,1 GB y los pesos se distribuyen en float16 (encoder y decoder) y float32 (caracteristicas), por lo que la huella es muy reducida.
- GPU recomendadas: no aplica en el sentido tradicional; el destino es el runtime Core AI de Apple sobre hardware Apple (SoC de iPhone, iPad o Mac). No se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible; el formato Core AI no esta pensado para GPUs NVIDIA/AMD de escritorio.
- Opciones de despliegue: runtime Core AI de Apple con los artefactos `features.aimodel`, `encoder.aimodel` y `decoder.aimodel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| kevinhermawan/whisper-tiny.en-fp16-CoreAI | no disponible (variante tiny) | 30 s por ventana | en | MIT | Core AI; 0 descargas, 0 likes |
| openai/whisper-tiny.en | no disponible (variante tiny) | 30 s por ventana | en | MIT | Safetensors/Transformers en Hugging Face |
| openai/whisper-tiny | no disponible (variante tiny) | 30 s por ventana | multilingue | MIT | Safetensors/Transformers en Hugging Face |

La comparativa se limita al modelo base y a la variante multilingue de la misma talla, ya que no se dispone de datos de rendimiento publicados para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Solo admite ingles; no transcribe otros idiomas.
- Ventana de audio limitada a 30 segundos por inferencia; audios mas largos requieren segmentacion y concatenacion.
- Al ser la variante tiny de Whisper, la precision de transcripcion es inferior a la de las variantes medium o large del mismo autor original; no se dispone de cifras de WER para cuantificarlo.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla no inglesa, comportamiento conocido en la familia Whisper.
- No se han publicado evaluaciones de sesgo ni de robustez para esta conversion concreta.
- El formato Core AI limita el despliegue al ecosistema Apple; no es directamente utilizable en vLLM, llama.cpp u otros runtimes habituales.
- La licencia MIT permite uso comercial, pero el aviso de copyright de OpenAI debe conservarse; el autor declara no estar afiliado a Apple ni a OpenAI.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.
- No incluye codigo de inferencia ni instrucciones de integracion mas alla de la descripcion de los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-tiny.en-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
