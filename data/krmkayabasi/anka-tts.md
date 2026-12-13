# krmkayabasi/Anka-TTS

## Resumen

Anka TTS v0.1 es un modelo de síntesis de voz (text-to-speech) en turco con capacidad de clonación de voz zero-shot, desarrollado por krmkayabasi y publicado en Hugging Face bajo licencia CC-BY-4.0. El modelo emplea la arquitectura F5-TTS, basada en un Diffusion Transformer (DiT) con flow matching, y cuenta con aproximadamente 336 millones de parámetros. Su propósito es generar habla natural en turco a partir de texto, pudiendo imitar una voz de referencia a partir de tan solo 7-9 segundos de audio con su transcripción.

La relevancia del modelo radica en su rendimiento en inteligibilidad para turco: en un benchmark de terceros sobre 495 frases, obtiene un 1,42 % de WER (Word Error Rate) medido con ASR, situándose en octava posición entre 16 sistemas, por delante de alternativas abiertas como XTTS-v2 o Chatterbox MTL y con un tamaño mucho menor que varios de sus competidores. El modelo se distribuye con dos voces integradas (masculina y femenina) y una API de Python publicada en PyPI.

El modelo está orientado exclusivamente al idioma turco, con salida de audio a 24 kHz mono, y se ejecuta sobre CUDA, MPS y CPU. Su licencia permisiva y su reducido tamaño lo hacen atractivo para integraciones en producción donde se requiera síntesis de voz en turco sin depender de APIs propietarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS (Diffusion Transformer + flow matching) |
| Parámetros totales | 336M (337.620.100 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Frecuencia de salida | 24 kHz, mono |
| Fine-tuning | 260.000 pasos |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

Anka TTS se basa en F5-TTS, una arquitectura de síntesis de voz que combina un Diffusion Transformer (DiT) con flow matching para generar mel-espectrogramas a partir de texto y una referencia de audio. A diferencia de los modelos autoregresivos clásicos de TTS, este enfoque difusivo permite generar la secuencia completa de audio de forma no secuencial, lo que facilita la clonación zero-shot condicionada por un audio de referencia corto y su transcripción.

El modelo fue afinado durante 260.000 pasos sobre datos de habla en turco. La model card indica que el corpus de entrenamiento contiene 79.375 líneas y 1,75 millones de 5-gramas distintos, y que no existe solapamiento con el conjunto de test de evaluación (0 de 495 frases comparten 5-gramas ni 8-gramas). No se especifica en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en turco a partir de texto con salida a 24 kHz mono.
- Clonación de voz zero-shot a partir de una grabación de referencia de 7-9 segundos y su transcripción.
- Dos voces integradas listas para usar sin referencia: `male` (por defecto) y `female`.
- Registro persistente de voces personalizadas para reutilización en sesiones posteriores.
- Inferencia determinista con semilla fija (`seed`) para reproducibilidad.
- Ejecución en CUDA, MPS (Apple Silicon) y CPU con la misma interfaz de Python.
- No soporta tool calling, function calling, agentes, visión, audio de entrada (más allá de la referencia de clonación) ni razonamiento multi-paso; es un modelo especializado exclusivamente en TTS.

## Casos de uso

- **Locución automatizada de contenidos en turco**: generación de narraciones para vídeos, pódcast o audiolibros usando las voces integradas, sin necesidad de grabación humana ni de referencia de audio.
- **Atención al cliente con voz de marca**: clonación de la voz de un locutor corporativo a partir de una muestra corta para mantener una identidad sonora consistente en respuestas automáticas o sistemas IVR en turco.
- **Accesibilidad y lectura de textos**: conversión de documentos, artículos o interfaces a audio para usuarios con discapacidad visual, aprovechando la salida a 24 kHz y la baja tasa de error de inteligibilidad.
- **Prototipado rápido de asistentes conversacionales**: integración vía la API de Python (`anka-tts`) en pipelines de voz para probar flujos de diálogo en turco antes de invertir en soluciones propietarias.
- **Doblaje y localización de contenido**: generación de pistas de voz en turco para vídeos educativos o corporativos, con la posibilidad de clonar la voz del ponente original si se dispone de una muestra.
- **Sistemas embebidos y edge computing**: despliegue en CPU o Apple Silicon gracias a su tamaño de 336M parámetros y su ejecución ligera, adecuado para dispositivos sin GPU dedicada.
- **Generación de datasets de audio sintético**: producción de muestras de habla en turco etiquetadas para entrenamiento o evaluación de otros sistemas ASR.

## Benchmarks y rendimiento

Los datos provienen de un benchmark de terceros realizado por PatientDesk AI entre el 7 de octubre y el 29 de noviembre de 2026 sobre las 495 frases del conjunto Freya Eval TR, con faster-whisper large-v3 (tr, beam 5), banda de 8 kHz, tres ejecuciones por sistema y medición de velocidad en una NVIDIA L4.

| Sistema | Parámetros | Pesos | Licencia | Audio de referencia | WER % | CER % | RTF |
|---|---|---|---|---|---|---|---|
| Alania-2.5 | 2,3B | API de pago | propietaria | sí | 0,94 | 0,17 | – |
| EMA Lightning | 8,6M | abiertos | Apache-2.0 | no | 1,04 ± 0,17 | 0,22 ± 0,07 | 0,017 |
| Antalia-2 Mini | 7,6M | abiertos | Apache-2.0 | no | 1,09 ± 0,12 | 0,22 ± 0,01 | 0,029 |
| Alania-2 | 488M | API de pago | propietaria | sí | 1,15 ± 0,22 | 0,22 ± 0,04 | – |
| Trendyol-TTS | 2,38B | abiertos | MIT | sí | 1,16 ± 0,16 | 0,23 ± 0,01 | 1,0 |
| Gemini 3.8 Flash | ? | API de pago | propietaria | sí | 1,23 ± 0,10 | 0,29 ± 0,07 | – |
| Gemini 3.8 Flash-Lite | ? | API de pago | propietaria | no | 1,34 ± 0,19 | 0,27 ± 0,05 | – |
| **Anka TTS** | **336M** | **abiertos** | **CC-BY-4.0** | **sí** | **1,42 ± 0,06** | **0,30 ± 0,03** | **0,32** |
| Chatterbox MTL | 500M | abiertos | MIT | sí | 1,91 ± 0,35 | 0,43 ± 0,10 | 3,3 |
| Piper (tr, dfki) | 16M | abiertos | no indicada | no | 3,41 ± 0,21 | 0,73 ± 0,05 | 0,038 |
| XTTS-v2 | 470M | abiertos | CPML | sí | 3,67 ± 0,37 | 1,50 ± 0,16 | 0,45 |
| Alania-1 | 3,3B | API de pago | propietaria | no | 5,99 ± 0,47 | 1,81 ± 0,17 | 2,49 |
| Antalia-1 | 305M | abiertos | OpenRAIL-M | no | 6,28 ± 0,27 | 2,49 ± 0,08 | 0,48 |
| MMS-TTS (tr) | 36M | abiertos | CC-BY-NC-4.0 | no | 6,38 ± 0,19 | 1,48 ± 0,05 | 0,014 |
| Coqui GlowTTS (tr) | 28M | abiertos | MIT | no | 10,93 | 2,96 | 0,015 |
| FreyaTTS-small | 183M | abiertos | Apache-2.0 | no | 12,02 | 4,95 | 0,29 |

Advertencia de la model card: el WER mide inteligibilidad según ASR, no naturalidad ni fidelidad de la voz clonada. El clip de referencia empleado (`male`, 7,2 s) está calibrado para la generación de Anka, lo que puede favorecer su resultado.

## Requisitos de hardware

- **VRAM estimada**: el modelo tiene 336M parámetros y el repositorio ocupa 1,4 GB; en fp32 ocuparía aproximadamente 1,3 GB de pesos, y en fp16 alrededor de 0,7 GB. La VRAM total en inferencia dependerá del backend y del búfer de audio, pero se estima que cabe holgadamente en GPUs de 8 GB o menos.
- **GPU recomendadas**: NVIDIA L4 (usada en el benchmark con RTF 0,32), A100, H100 para mayor throughput; RTX 4090, RTX 3090 y GPUs consumer de gama media para uso individual.
- **Consumer GPU**: sí, cabe en la mayoría de GPUs consumer modernas; también funciona en Apple Silicon vía MPS y en CPU.
- **Opciones de despliegue**: paquete oficial `anka-tts` (PyPI) con API `AnkaTTS.from_pretrained`; el backend subyacente es F5-TTS. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: RTF de 0,32 en una NVIDIA L4 (menor es más rápido), es decir, genera audio más rápido que tiempo real. No se publican cifras de latencia para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | WER % (Freya Eval TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anka TTS | 336M | turco | sí | 1,42 | CC-BY-4.0 | pesos abiertos en HF |
| Chatterbox MTL | 500M | multilingüe | sí | 1,91 | MIT | pesos abiertos |
| XTTS-v2 | 470M | multilingüe | sí | 3,67 | CPML | pesos abiertos |
| Trendyol-TTS | 2,38B | turco | sí | 1,16 | MIT | pesos abiertos |
| Alania-2 | 488M | turco | sí | 1,15 | propietaria | solo API de pago |

Anka TTS ofrece un equilibrio favorable entre tamaño reducido, licencia permisiva y rendimiento en turco, superando a Chatterbox MTL y XTTS-v2 en inteligibilidad con menos parámetros que Trendyol-TTS. Frente a Alania-2, este último obtiene mejor WER pero no libera pesos.

## Limitaciones y advertencias

- **Idioma único**: solo soporta turco; no se ha entrenado ni evaluado para otros idiomas.
- **Métrica limitada**: el 1,42 % de WER mide inteligibilidad con ASR, no naturalidad, prosodia ni similitud de la voz clonada; la model card lo advierte explícitamente.
- **Sesgo del benchmark**: el clip de referencia usado por los sistemas clonadores está calibrado para Anka, lo que puede inflar su resultado relativo.
- **Riesgo de alucinación acústica**: como todo modelo generativo de audio, puede producir artefactos, pronunciaciones erróneas o inestabilidad en textos largos o con símbolos poco frecuentes.
- **Clonación de voz**: la capacidad de clonar voces con 7-9 segundos de audio plantea riesgos de suplantación y uso indebido; es responsabilidad del usuario cumplir la normativa aplicable y obtener consentimiento.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero no incluye garantías; conviene revisar las obligaciones de atribución en productos derivados.
- **Dependencia del ecosistema F5-TTS**: el rendimiento y las opciones de despliegue están ligados a las herramientas de F5-TTS y al paquete `anka-tts`, cuya madurez y soporte a largo plazo no están documentados.
- **Sin datos de cuantización**: no se publican formatos GGUF ni cuantizaciones oficiales, lo que limita optimizaciones en entornos de bajos recursos más allá de CPU/MPS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krmkayabasi/Anka-TTS
- Sitio web oficial: https://anka.krmkayabasi.com
- Paquete PyPI: https://pypi.org/project/anka-tts/
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Dataset de evaluación Freya Eval TR: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Benchmark de PatientDesk AI: https://speech.patientdesk.ai/en/benchmarks
- Muestras de audio: https://huggingface.co/krmkayabasi/Anka-TTS/tree/main/samples
