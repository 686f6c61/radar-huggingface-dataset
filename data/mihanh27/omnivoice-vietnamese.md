# Mihanh27/omnivoice-vietnamese

## Resumen

OmniVoice Vietnamese es un modelo de síntesis de voz (text-to-speech) especializado en vietnamita, obtenido mediante fine-tuning del modelo base k2-fsa/OmniVoice sobre 1.000 horas de audio en vietnamita. Lo publica el usuario Mihanh27 en Hugging Face bajo licencia Apache 2.0, y su propósito es ofrecer clonación de voz zero-shot y diseño de voz en vietnamita con calidad de estudio, manteniendo la arquitectura multimodal del modelo original.

El modelo parte de un backbone Qwen3-0.6B (612.577.288 parámetros totales según los pesos en safetensors) configurado como modelo de difusión de lenguaje no autorregresivo con decodificación iterativa enmascarada. Esta arquitectura permite generar audio de forma paralela en lugar de token a token, lo que reduce la latencia y facilita la coherencia global de la señal de voz generada.

Es relevante ahora porque combina un tamaño contenido (0,6B parámetros) con una ventana de contexto amplia y soporte para un catálogo muy extenso de códigos de idioma (más de 600 códigos ISO 639-3 en los metadatos), lo que lo hace atractivo para despliegues multilingües con acento específico en vietnamita y para investigación en clonación de voz con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de lenguaje (no autorregresivo, decodificación iterativa enmascarada) sobre backbone Qwen3-0.6B |
| Parámetros totales | 612.577.288 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | vietnamita (entrenamiento principal); metadatos declaran más de 600 códigos ISO 639-3, incluidos vi, en, es, zh, ja, ko, fr, de, entre otros |
| Licencia | Apache 2.0 (modelo); dataset CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en OmniVoice, un modelo de difusión de lenguaje no autorregresivo que emplea decodificación iterativa enmascarada. En lugar de generar tokens secuencialmente como un transformer autorregresivo clásico, el modelo parte de una secuencia enmascarada y la refina iterativamente hasta producir la señal de audio final. El backbone es Qwen3-0.6B, lo que aporta un conocimiento lingüístico y semántico previo sobre el que se construye la cabeza de síntesis de voz. La salida se genera a 24.000 Hz.

El fine-tuning se realizó sobre el dataset dolly-vn/dolly-audio-1000h-vietnamese, compuesto por aproximadamente 1.000 horas de audio, 664.125 muestras y 152 hablantes de distintas regiones y acentos de Vietnam. Los dominios cubiertos incluyen noticias, entretenimiento, educación y conversación. El entrenamiento consistió en 8.000 pasos ejecutados en 6 horas sobre una NVIDIA H200 SXM de 141 GB de VRAM. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación adicionales.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita con salida a 24.000 Hz.
- Clonación de voz zero-shot: permite replicar la voz de un hablante a partir de una muestra de referencia sin reentrenamiento.
- Diseño de voz (voice design): generación de voces sintéticas con características configurables.
- Soporte multilingüe declarado en metadatos con más de 600 códigos de idioma, aunque el entrenamiento específico se centró en vietnamita.
- Generación no autorregresiva con decodificación iterativa, lo que puede reducir la latencia frente a modelos token a token.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, al tratarse de un modelo de TTS.

## Casos de uso

- Audiolibros y narración en vietnamita: el modelo puede generar narraciones largas con voces consistentes gracias a la clonación zero-shot y a la calidad del corpus de entrenamiento (noticias, educación, entretenimiento).
- Doblaje y localización de contenido: permite clonar la voz de un actor original y transferirla a guiones en vietnamita, manteniendo el timbre y el acento regional.
- Asistentes de voz para atención al cliente: integrable en pipelines de TTS para respuestas habladas en vietnamita con voces naturales y acentos diversos (152 hablantes de distintas regiones).
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura en vietnamita, con voces personalizables.
- Investigación en clonación de voz: el modelo sirve como base para estudiar transferencia de hablante zero-shot y evaluar sesgos acústicos en corpus multihablante.
- Generación de contenido para medios y podcasts: producción de locuciones sintéticas en vietnamita para vídeos, anuncios o boletines informativos.
- Pruebas de concepto multilingües: aunque el entrenamiento se centró en vietnamita, los metadatos declaran un catálogo amplio de idiomas que permite experimentar con otras lenguas, siempre validando la calidad real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 612,6 millones de parámetros, en precisión FP16 el peso ronda 1,2 GB y en FP32 unos 2,5 GB, por lo que la VRAM necesaria sería moderada, aunque no se confirma en la documentación.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H200 SXM (141 GB); para inferencia se puede usar cualquier GPU con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más, dado el tamaño del modelo, aunque no está confirmado oficialmente.
- Opciones de despliegue: la model card menciona el paquete `omnivoice` con PyTorch 2.8.0+cu128 y torchaudio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice Vietnamese (este modelo) | 612,6 M | no disponible | vietnamita + catálogo amplio declarado | Apache 2.0 | Hugging Face |
| k2-fsa/OmniVoice (base) | 0,6 B | no disponible | multilingüe | no disponible | Hugging Face |
| splendor1811/omnivoice-vietnamese | 0,6 B | no disponible | vietnamita | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento tiene licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial de los datos originales; aunque el modelo se publica como Apache 2.0, conviene revisar la compatibilidad legal para producción.
- El modelo está especializado en vietnamita; el resto de idiomas declarados en los metadatos no han sido validados con entrenamiento específico y su calidad puede ser limitada.
- Riesgo de alucinación acústica y artefactos en textos fuera de dominio o con caracteres no latinos.
- Sesgos potenciales derivados del corpus: 152 hablantes de regiones y acentos concretos, lo que puede infrarepresentar otras variantes dialectales.
- No se documentan mecanismos de moderación ni filtros de contenido en la model card.
- La información sobre cuantización, contexto y benchmarks es escasa, lo que dificulta evaluar su idoneidad en producción sin pruebas adicionales.
- El repositorio tiene muy pocas descargas (3) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihanh27/omnivoice-vietnamese
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Modelo relacionado: https://huggingface.co/splendor1811/omnivoice-vietnamese
- Dataset: https://huggingface.co/datasets/dolly-vn/dolly-audio-1000h-vietnamese
- Paper referenciado (arXiv): 2604.00688
