# dena-ai/Irodori-TTS-v4.1-Small-PDD-4step

## Resumen

Irodori-TTS-v4.1-Small-PDD-4step es un modelo de síntesis de voz (text-to-speech) en japonés publicado por dena-ai, que consiste en una destilación del modelo base Aratako/Irodori-TTS-v4.1-Small mediante Parallel Decoding Distillation (PDD). El objetivo es reducir el coste de inferencia: mientras el modelo original necesita 40 pasos de muestreo, esta variante genera audio en solo 4 pasos, manteniendo una calidad muy cercana a la del original y con menos errores de lectura.

El modelo conserva sin cambios los codificadores, el predictor de duración y el códec del modelo base; únicamente se destila el bloque DiT (Diffusion Transformer). Por ello acepta las mismas entradas: texto, audio de referencia y captions. Con 766 millones de parámetros y un repo de 3,1 GB en formato safetensors, está pensado para despliegues de TTS en producción donde la latencia importa, y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado con Parallel Decoding Distillation (PDD); codificadores, predictor de duración y códec heredados del modelo base |
| Parámetros totales | 766.175.361 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Aratako/Irodori-TTS-v4.1-Small, un sistema TTS basado en un Diffusion Transformer que opera sobre latentes de audio y condiciona la generación con texto, audio de referencia (para clonación de voz) y captions. La variante PDD-4step aplica Parallel Decoding Distillation (paper arXiv:2607.26004): solo se destila el DiT, añadiendo en la capa de salida una cabeza de velocidad por cada paso de muestreo (4 cabezas en total) y entrenando con una rejilla temporal coseno desde ruido (t=1) hasta dato (t=0).

La guía (guidance) queda destilada en los pesos, de modo que cada paso de muestreo es un único forward condicional, sin necesidad de doble evaluación. El resultado es una reducción de 40 pasos a 4 (o 2 en la variante PDD-2step) con una pérdida mínima de calidad. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset de destilación.

## Capacidades

- Síntesis de voz en japonés a partir de texto.
- Clonación de voz mediante audio de referencia (speaker similarity medida con embeddings ECAPA).
- Condicionamiento adicional mediante captions.
- Generación en 4 pasos de muestreo (frente a 40 del original), con guía integrada en los pesos.
- Soporte de caché KV de contexto para las condiciones (texto, hablante, caption).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de TTS.
- No dispone de capacidades de visión, audio de entrada general ni modo thinking.

## Casos de uso

- Narración de contenidos en japonés: el modelo genera voz natural a partir de texto con solo 4 pasos, lo que permite producir audiolibros o artículos narrados por lotes con un coste de cómputo bajo.
- Atención al cliente con voz sintética: integrado en un pipeline de diálogo, puede sintetizar respuestas en japonés con la voz de un hablante de referencia, manteniendo consistencia de timbre entre turnos.
- Clonación de voz para accesibilidad: a partir de un audio de referencia se puede generar la voz de un usuario para leer textos en pantalla, útil en interfaces para personas con discapacidad visual.
- Generación de voces para vídeo y publicidad: la baja latencia (4 pasos) permite previsualizar locuciones en tiempo casi real dentro de herramientas de edición.
- Evaluación de pronunciación de kanji: el modelo sirve para generar lecturas de referencia en benchmarks de lectura (como el Joyo Kanji Yomi Benchmark) con un CER de 1,10 %, mejor que el modelo original.
- Prototipado de asistentes de voz embebidos: al requerir menos pasos de difusión, es adecuado para entornos con presupuesto de cómputo limitado donde el modelo de 40 pasos sería inviable.
- Doblaje y localización de contenido en japonés: permite generar pistas de voz con un hablante de referencia concreto para vídeos o cursos.

## Benchmarks y rendimiento

Evaluación sobre las 13.536 frases del Joyo Kanji Yomi Benchmark (Parakeet Edition), 5 lecturas por frase con audio de referencia. CER en porcentaje (menor es mejor); el resto de métricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 1,21 | 6,30 | 0,654 | 3,598 | 3,248 |
| MeanFlow | 4 | 1,43 | 7,04 | 0,650 | 3,480 | 3,233 |
| PDD 4-step (este modelo) | 4 | 1,10 | 5,94 | 0,646 | 3,565 | 3,245 |
| PDD 2-step | 2 | 1,16 | 6,14 | 0,644 | 3,454 | 3,236 |

El modelo de 4 pasos comete menos errores de lectura que el original (CER 1,10 frente a 1,21) con una similitud de hablante y UTMOS ligeramente inferiores. La variante de 2 pasos lee con precisión similar al original pero con UTMOS más bajo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 766 millones de parámetros en safetensors, el peso en fp32 ronda los 3 GB, y en fp16/bf16 aproximadamente 1,5 GB, más el overhead del códec y los codificadores.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, el modelo cabe en GPUs de consumo como RTX 3090 o RTX 4090 en precisión reducida, y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Opciones de despliegue: el runtime oficial es el paquete irodori-tts (repositorio Aratako/Irodori-TTS, revisión 89f9d8fbd4d51ea019867ee1197725ede1df13c5), con reemplazo obligatorio de la capa de salida y del sampler PDD. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la reducción de 40 a 4 pasos de muestreo implica una aceleración teórica de aproximadamente 10x en la fase de difusión.

## Comparativa con modelos similares

| Modelo | Pasos | Parámetros | CER (sentence) | Speaker similarity | UTMOS | Licencia |
|---|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small (original) | 40 | No disponible | 1,21 | 0,654 | 3,598 | No disponible |
| Irodori-TTS-v4.1-Small-MF (MeanFlow) | 4 | No disponible | 1,43 | 0,650 | 3,480 | No disponible |
| PDD 4-step (este modelo) | 4 | 766 M | 1,10 | 0,646 | 3,565 | MIT |
| PDD 2-step | 2 | No disponible | 1,16 | 0,644 | 3,454 | MIT |

Frente a MeanFlow, el PDD 4-step obtiene mejor CER (1,10 frente a 1,43) y mejor UTMOS (3,565 frente a 3,480) con el mismo número de pasos. Frente al original de 40 pasos, gana en precisión de lectura y pierde marginalmente en similitud de hablante y UTMOS.

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado ni validado para otros idiomas.
- Riesgo de alucinación en la lectura de kanji poco frecuentes o contextos ambiguos, aunque el CER medido es bajo en el benchmark citado.
- La similitud de hablante (0,646) es ligeramente inferior a la del modelo original (0,654), lo que puede notarse en clonación de voz exigente.
- El runtime upstream de Irodori-TTS no soporta la capa de salida con una cabeza por paso ni el sampler PDD; es obligatorio reemplazarlos antes de cargar el modelo, y las opciones de muestreo del original (número de pasos, escalas de guía) se ignoran.
- La revisión fijada del runtime depende de `sentencepiece<0.2`, sin wheel para Python 3.12 o superior; la model card recomienda instalar con uv y sobrescribir el pin.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los componentes heredados del modelo base (codificadores, códec) y del runtime.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento fuera del dominio del benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step
- README en japonés: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step/blob/main/README_JA.md
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Variante PDD 2-step: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-2step
- Variante MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Paper PDD: https://arxiv.org/abs/2607.26004
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Joyo Kanji Yomi Benchmark: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- ECAPA speaker embeddings: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS22 strong): https://github.com/tarepan/SpeechMOS
