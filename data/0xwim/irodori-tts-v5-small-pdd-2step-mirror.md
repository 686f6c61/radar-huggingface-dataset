# 0xwim/Irodori-TTS-v5-Small-PDD-2step-mirror

## Resumen

Irodori-TTS-v5-Small-PDD-2step-mirror es un modelo de síntesis de voz (text-to-speech) en japones publicado por el usuario 0xwim, que distribuye una destilacion del modelo base Aratako/Irodori-TTS-v5-Small. El modelo original es un sistema TTS basado en un transformer DiT (Diffusion Transformer) que genera latentes de audio a partir de texto, audio de referencia y etiquetas/captions de voz y estilo. Esta variante concreta aplica una destilacion de 2 pasos mediante Parallel Decoding Distillation (PDD) y tecnicas de pi²-Flow para reducir el numero de pasos de muestreo de 40 a 2, manteniendo una calidad cercana al original.

La relevancia de esta version radica en la eficiencia: al reducir el numero de pasos de 40 a 2, el coste computacional de inferencia cae aproximadamente un factor de 20, lo que facilita el despliegue en entornos con recursos limitados o en aplicaciones de baja latencia. El modelo mantiene las capacidades del original: clonacion de voz a partir de audio de referencia, diseno de voz mediante captions descriptivas y lectura de texto con etiquetas. El modelo tiene 1.187.078.737 parametros y un tamano de repositorio de 4,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para generacion de latentes de audio, con encoders de texto/audio, predictor de duracion y codec de audio |
| Parametros totales | 1.187.078.737 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Irodori-TTS: un Diffusion Transformer (DiT) que opera sobre latentes de audio, condicionado por encoders de texto y audio, un predictor de duracion y un codec de audio. En esta variante solo se destila el DiT; los encoders, el predictor de duracion y el codec permanecen sin cambios respecto al modelo original, por lo que acepta las mismas entradas: texto con etiquetas, audio de referencia y captions de voz y estilo.

El entrenamiento parte de la version de 4 pasos destilada con Parallel Decoding Distillation (PDD) y se entrena para seguir las trayectorias de generacion de esa version en 2 pasos, siguiendo el enfoque de pi²-Flow con una perdida adversarial anadida. No se utilizaron datos de voz real como objetivo de entrenamiento: la version de 4 pasos se entreno con el procedimiento data-free del articulo de PDD (Algorithm 3) sobre 40.000 ejemplos de condicionamiento construidos a partir de textos en japones, audio de referencia y captions de voz y estilo. La capa de salida del DiT se modifica para tener una cabeza (head) por paso de muestreo, y el muestreo utiliza una rejilla temporal cosenoidal (de ruido t=1 a datos t=0) con una pasada condicional por paso, ya que la guia (guidance) esta destilada en los pesos.

## Capacidades

- Generacion de voz natural en japones a partir de texto.
- Clonacion de voz (voice cloning) a partir de audio de referencia.
- Diseno de voz (voice design) mediante captions descriptivas de voz y estilo.
- Lectura de texto con etiquetas de estilo.
- Generacion en 2 pasos de muestreo, lo que reduce notablemente la latencia frente al modelo original de 40 pasos.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS especializado).
- Capacidades multilingues: solo japones.

## Casos de uso

- Atencion al cliente automatizada en japones: el modelo puede sintetizar respuestas habladas con una voz consistente a partir de un audio de referencia, integrandose en sistemas de IVR o asistentes conversacionales gracias a su baja latencia (2 pasos de muestreo).
- Audiolibros y narracion de contenido: permite generar narraciones largas en japones con una voz clonada o disenada, manteniendo consistencia de timbre mediante el audio de referencia o la caption de voz.
- Doblaje y locucion para video: con clonacion de voz se pueden generar locuciones que imiten el timbre de un hablante de referencia, util para prototipado o produccion de contenido en japones.
- Accesibilidad y lectura de texto: conversion de articulos, documentos o mensajes a voz para usuarios con discapacidad visual, con control de estilo mediante etiquetas.
- Diseno de voces para personajes: mediante captions de voz y estilo se pueden crear voces sinteticas para videojuegos, animacion o avatares sin necesidad de grabaciones reales.
- Prototipado rapido de productos de voz: al requerir solo 2 pasos de muestreo, es adecuado para entornos de desarrollo y pruebas donde se necesita iterar rapidamente sobre textos y estilos.
- Generacion de datos sinteticos de audio en japones: util para aumentar datasets de voz en japones con voces controladas y reproducibles (con semilla fija).

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con el original, la version MeanFlow y la version PDD de 4 pasos sobre el benchmark Joyo Kanji Yomi Benchmark (Parakeet Edition), con 13.536 frases leidas 5 veces cada una usando audio de referencia. CER en porcentaje (menor es mejor); el resto de metricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 0,76 | 4,53 | 0,680 | 3,579 | 3,233 |
| MeanFlow | 4 | 0,89 | 4,97 | 0,670 | 3,517 | 3,234 |
| PDD 4-step | 4 | 0,73 | 4,57 | 0,668 | 3,642 | 3,220 |
| PDD 2-step (este modelo) | 2 | 0,79 | 4,70 | 0,660 | 3,526 | 3,207 |

Segun la model card, la version de 2 pasos comete ligeramente mas errores de lectura que el original y su similitud de hablante es algo inferior a la de la version de 4 pasos; su UTMOS es inferior a ambos. Las metricas CER se midieron con sbintuitions/kana-whisper, la similitud de hablante con embeddings ECAPA (speechbrain/spkrec-ecapa-voxceleb), y UTMOS/DNSMOS con UTMOS22 strong y DNSMOS P.835 OVRL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.187 millones de parametros en precision completa (fp32) serian unos 4,7 GB solo de pesos, y en fp16/bf16 aproximadamente 2,4 GB, mas el coste de los encoders y el codec.
- GPU recomendadas: no disponible en la documentacion; el codigo de ejemplo usa model_device="cuda" y codec_device="cuda". Por tamano, cabria en GPUs consumer como RTX 3090/4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8-24 GB de VRAM segun precision, aunque no se especifican requisitos minimos.
- Opciones de despliegue: el modelo se ejecuta con el paquete irodori-tts (revision concreta del repositorio Aratako/Irodori-TTS) mediante InferenceRuntime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles numericamente; la reduccion de 40 a 2 pasos de muestreo implica una disminucion aproximada de 20x en el coste del DiT, pero no se publican cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Pasos | Parametros | Sentence CER | Target CER | Speaker similarity | UTMOS | Licencia |
|---|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small (original) | 40 | 1.187.078.737 (base) | 0,76 | 4,53 | 0,680 | 3,579 | MIT |
| Irodori-TTS-v5-Small-MF (MeanFlow) | 4 | no disponible | 0,89 | 4,97 | 0,670 | 3,517 | no disponible |
| Irodori-TTS-v5-Small-PDD-4step | 4 | no disponible | 0,73 | 4,57 | 0,668 | 3,642 | no disponible |
| Irodori-TTS-v5-Small-PDD-2step (este modelo) | 2 | 1.187.078.737 | 0,79 | 4,70 | 0,660 | 3,526 | MIT |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- La version de 2 pasos presenta ligeramente mas errores de lectura (Sentence CER 0,79 frente a 0,76 del original) y menor similitud de hablante (0,660 frente a 0,680) y UTMOS (3,526 frente a 3,579).
- El procedimiento de entrenamiento es data-free (sin voz real como objetivo), lo que puede introducir sesgos o artefactos propios de datos sinteticos.
- La licencia MIT permite uso comercial, pero se debe verificar la licencia y condiciones de los modelos base y dependencias (Aratako/Irodori-TTS-v5-Small, codec, encoders) antes de produccion.
- El codigo de uso requiere reemplazar partes del runtime de irodori-tts (capa de salida con una cabeza por paso y sampler PDD), lo que anade complejidad de integracion y riesgo de incompatibilidades con versiones futuras del paquete.
- Las opciones de muestreo del modelo original (numero de pasos, escalas de guidance) se ignoran en esta variante.
- No se han publicado requisitos minimos de hardware ni cifras de latencia; el despliegue en produccion requiere validacion propia.
- Riesgo de alucinacion o errores de pronunciacion en kanjis poco frecuentes, como reflejan las metricas de Target CER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xwim/Irodori-TTS-v5-Small-PDD-2step-mirror
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Version PDD 4-step: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Version MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Repositorio de codigo Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Articulo PDD: https://arxiv.org/abs/2607.26004
- Articulo pi²-Flow: https://arxiv.org/abs/2612.15428
- Benchmark Joyo Kanji Yomi (Parakeet Edition): https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Modelo kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Modelo ECAPA para similitud de hablante: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS22): https://github.com/tarepan/SpeechMOS
