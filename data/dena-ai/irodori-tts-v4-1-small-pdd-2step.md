# dena-ai/Irodori-TTS-v4.1-Small-PDD-2step

## Resumen

Irodori-TTS-v4.1-Small-PDD-2step es una variante destilada del modelo de sintesis de voz Aratako/Irodori-TTS-v4.1-Small, publicada por dena-ai. Se trata de un sistema text-to-speech en japones que genera audio en solo 2 pasos de muestreo gracias a una destilacion en dos fases: primero se aplico Parallel Decoding Distillation (PDD) sobre el modelo original para obtener una version de 4 pasos, y despues se destilo esa version a 2 pasos siguiendo el esquema de pi2-Flow con una perdida adversarial adicional.

El modelo conserva intactos los codificadores, el predictor de duracion y el codec del modelo base; solo se ha destilado el bloque DiT (Diffusion Transformer). Esto permite que acepte las mismas entradas que el original: texto, audio de referencia y captions, lo que facilita la clonacion de voz y el control de estilo. Con 766 millones de parametros y un repositorio de 3,1 GB, es un modelo de tamano pequeno orientado a inferencia de baja latencia.

Su relevancia radica en que reduce el numero de pasos de muestreo de 40 (modelo original) a 2, manteniendo una precision de lectura de kanji practicamente identica y una similitud de hablante cercana a la version de 4 pasos, a costa de una ligera caida en las metricas de calidad perceptual (UTMOS y DNSMOS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, con codificadores de texto y hablante, predictor de duracion y codec de audio |
| Parametros totales | 766.093.377 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Aratako/Irodori-TTS-v4.1-Small, un sistema text-to-speech basado en un DiT que opera en el espacio latente de un codec de audio. La generacion se formula como un flujo de rectificacion (flow matching) con un predictor de duracion que determina la longitud del audio y codificadores separados para texto, hablante de referencia y captions. El modelo original requiere 40 pasos de muestreo.

La destilacion se realizo en dos etapas. Primero se aplico Parallel Decoding Distillation (PDD, arXiv:2607.26004) para obtener una version de 4 pasos. Despues, siguiendo el esquema pi2-Flow (arXiv:2612.15428), se entreno el modelo para seguir las trayectorias de generacion de la version de 4 pasos en 2 pasos, anadiendo una perdida adversarial. Solo se destilo el DiT: encoders, duration predictor y codec permanecen congelados respecto al modelo base. La capa de salida del DiT se modifica para tener una cabeza de velocidad por paso de muestreo, y el sampler PDD emplea una rejilla temporal coseno de ruido (t=1) a dato (t=0). El guidance esta destilado en los pesos, de modo que cada paso es un unico forward condicional.

## Capacidades

- Sintesis de voz en japones a partir de texto.
- Clonacion de voz mediante audio de referencia (speaker embedding via ECAPA).
- Control de estilo y expresividad mediante captions.
- Prediccion de duracion para alinear la longitud del audio con el texto.
- Generacion en 2 pasos de muestreo, con latencia reducida frente al modelo original de 40 pasos.
- Inferencia con cache KV de contexto para las condiciones (texto, hablante, caption).
- Soporte de lectura de kanji complejos con precision comparable al modelo base.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Audiolibros y lectura de textos japoneses: el modelo lee frases con kanji complejos con una tasa de error de caracteres (CER) de 1,16% en el benchmark Joyo Kanji Yomi, adecuado para narracion de contenido largo con voz consistente mediante audio de referencia.
- Asistentes de voz en japones para atencion al cliente: la generacion en 2 pasos reduce la latencia, lo que permite respuestas casi en tiempo real en conversaciones multi-turno.
- Doblaje y locucion sintetica: la clonacion de voz con audio de referencia permite generar locuciones con la voz de un hablante concreto y controlar el estilo mediante captions.
- Accesibilidad y lectura de pantalla: conversion de texto a voz para aplicaciones de lectura asistida en japones, con baja latencia gracias al muestreo en 2 pasos.
- Generacion de contenido para videojuegos y animacion: sintesis de dialogos de personajes con voces diferenciadas usando distintos audios de referencia.
- Prototipado de interfaces conversacionales: integracion en pipelines de TTS para demos y pruebas de concepto, dado que el modelo cabe en GPU de consumo y la licencia MIT permite uso comercial.
- Sistemas de anuncios y notificaciones: generacion rapida de avisos hablados en japones con control de duracion mediante el predictor de duracion.

## Benchmarks y rendimiento

Evaluacion sobre las 13.536 frases del Joyo Kanji Yomi Benchmark: Parakeet Edition, leyendo cada frase 5 veces con audio de referencia. CER en porcentaje (menor es mejor); el resto de metricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 1,21 | 6,30 | 0,654 | 3,598 | 3,248 |
| MeanFlow | 4 | 1,43 | 7,04 | 0,650 | 3,480 | 3,233 |
| PDD 4-step | 4 | 1,10 | 5,94 | 0,646 | 3,565 | 3,245 |
| PDD 2-step (este modelo) | 2 | 1,16 | 6,14 | 0,644 | 3,454 | 3,236 |

Metricas: Sentence CER y Target CER miden el error de caracteres de las lecturas transcritas con sbintuitions/kana-whisper; Speaker similarity es la similitud coseno de embeddings ECAPA entre cada clip y las grabaciones del hablante de referencia; UTMOS y DNSMOS son predicciones automaticas de calidad con UTMOS22 strong y DNSMOS P.835 OVRL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 766 millones de parametros en safetensors y pesos en precision completa, el modelo ocupa aproximadamente 3 GB, por lo que se estima un requisito de VRAM en torno a 4-6 GB en fp16/bf16 (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamano, cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4070; tambien en A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6 GB o mas de VRAM.
- Opciones de despliegue: runtime oficial Irodori-TTS (github.com/Aratako/Irodori-TTS, revision 89f9d8fbd4d51ea019867ee1197725ede1df13c5) con parches para la capa de salida PDD y el sampler; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles; la reduccion de 40 a 2 pasos implica una aceleracion teorica de hasta 20x en el bucle de muestreo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Pasos | Parametros | Sentence CER | Speaker similarity | UTMOS | Licencia |
|---|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small (original) | 40 | no disponible (mismo base, 766M) | 1,21 | 0,654 | 3,598 | no disponible en la info |
| Irodori-TTS-v4.1-Small-MF (MeanFlow) | 4 | no disponible (mismo base) | 1,43 | 0,650 | 3,480 | no disponible en la info |
| Irodori-TTS-v4.1-Small-PDD-4step | 4 | no disponible (mismo base) | 1,10 | 0,646 | 3,565 | no disponible en la info |
| PDD-2step (este modelo) | 2 | 766.093.377 | 1,16 | 0,644 | 3,454 | MIT |

Los tres modelos comparados son variantes del mismo modelo base. El PDD-2step ofrece el menor numero de pasos (2) con una precision de lectura cercana al original y al PDD-4step, aunque con UTMOS inferior a ambos.

## Limitaciones y advertencias

- Solo soporta japones; no hay soporte multilingue.
- La calidad perceptual (UTMOS 3,454) es inferior a la del modelo original (3,598) y a la del PDD-4step (3,565).
- La similitud de hablante (0,644) es ligeramente inferior a la del original (0,654).
- El runtime upstream de Irodori-TTS no soporta la capa de salida con una cabeza por paso ni el sampler PDD; es necesario reemplazarlos antes de cargar el modelo.
- La revision probada del runtime fija sentencepiece<0.2, que no tiene wheel para Python 3.12 o superior; se requiere instalar con uv y sobrescribir el pin.
- Las opciones de muestreo del modelo original (numero de pasos, escalas de guidance) se ignoran en esta variante.
- Riesgo de alucinacion en la lectura de kanji poco frecuentes, aunque el CER medido es bajo (1,16%).
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los modelos base y de los componentes (codec, encoders) en caso de redistribucion.
- No se han publicado datos de sesgos, latencia ni requisitos de hardware detallados.

## Enlaces

- Hugging Face: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-2step
- README en japones: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-2step/blob/main/README_JA.md
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Version PDD 4-step: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step
- Version MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Paper PDD: https://arxiv.org/abs/2607.26004
- Paper pi2-Flow: https://arxiv.org/abs/2612.15428
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Benchmark Joyo Kanji Yomi: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Transcripcion kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS): https://github.com/tarepan/SpeechMOS
