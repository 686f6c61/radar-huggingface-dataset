# lomasub/lomasub-open

## Resumen

Lomasub-open es un modelo de reconocimiento automático del habla (ASR) especializado en tailandés, desarrollado por el usuario lomasub. Se trata de un fine-tuning por destilación de conocimiento sobre openai/whisper-small, con 166 millones de parámetros, orientado a despliegues ligeros en CPU. El modelo resuelve el problema de transcripción de audio en tailandés con una precisión que, según el autor, supera a modelos hasta nueve veces más grandes en los conjuntos de evaluación TVSpeech y GigaSpeech2.

La propuesta diferencial es la combinación de un tamaño reducido (332 MB en bfloat16, 103 MB en cuantización de 4 bits) con una precisión competitiva. El autor reporta un CER del 3,60% en TVSpeech, frente al 4,21% de Typhoon Whisper Large-v3 (1.543M parámetros), y un CER del 6,00% en GigaSpeech2 frente al 6,29% del mismo modelo. En FLEURS alcanza el 2,51%, a 0,13 puntos del mejor modelo abierto de la comparativa.

El modelo incorpora un tokenizador específico para tailandés con 4.000 palabras frecuentes añadidas al vocabulario de Whisper, lo que reduce los tokens decodificados en aproximadamente un 65%. Se distribuye como checkpoint estándar de Whisper, cargable sin modificaciones en transformers y vLLM, además de una versión GGML cuantizada para whisper.cpp. Está publicado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parámetros totales | 166.132.992 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos (con chunking para audio más largo) |
| Tipos de cuantización | bfloat16 (safetensors), 4 bits q4_0 (GGML para whisper.cpp) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (332 MB), GGML q4_0 (103 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/whisper-small, un transformer encoder-decoder con 166M de parámetros. El entrenamiento se realizó mediante destilación de conocimiento, tomando como profesor un servicio comercial propio del autor (identificado como "Lomasub (teacher)" en la comparativa de benchmarks). El dataset de entrenamiento y evaluación es lomasub/thai_asr_corrected, que contiene referencias corregidas y verificadas por audio para TVSpeech, GigaSpeech2 y FLEURS en tailandés.

La innovación técnica destacable es la modificación del tokenizador de Whisper: se añadieron 4.000 palabras frecuentes del tailandés al vocabulario, lo que reduce en aproximadamente un 65% el número de tokens decodificados. Esto tiene un impacto directo en la velocidad de inferencia y en la eficiencia del decodificado, especialmente relevante en CPU. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en tailandés, con entrada de audio a 16 kHz y clips de hasta 30 segundos (con chunking para audio más largo).
- Transcripción de audio con puntuación y formato de texto natural.
- Tokenizador optimizado para tailandés con 4.000 palabras frecuentes añadidas al vocabulario base de Whisper.
- Ejecución en CPU sin GPU, con un rendimiento de 8,3 veces tiempo real en cuatro núcleos con transformers en float32.
- Ejecución en whisper.cpp con el archivo GGML de 4 bits, alcanzando 10,0 veces tiempo real en cuatro núcleos.
- Compatibilidad con el pipeline de transformers 5 (probado con 5.17) y con vLLM sin modificaciones.
- Soporte de despliegue sin Python mediante whisper.cpp.
- No se documentan capacidades de tool calling, agentes, visión, audio multitarea ni razonamiento multi-paso; el modelo está especializado exclusivamente en ASR.

## Casos de uso

- Transcripción de contenido audiovisual en tailandés: el modelo puede transcribir programas de televisión y vídeos de hasta 30 segundos por ventana, con chunking para materiales más largos, gracias a su CER del 3,60% en TVSpeech, un dominio de habla espontánea y ruidosa.
- Subtitulado automático de vídeo bajo demanda: con 8,3 veces tiempo real en cuatro núcleos de CPU, un servidor sin GPU puede generar subtítulos en tailandés para horas de contenido en minutos, sin necesidad de aceleradores hardware.
- Atención al cliente por voz en tailandés: el modelo puede transcribir llamadas o mensajes de voz para su posterior procesamiento por un sistema de gestión de tickets, con un CER del 6,00% en GigaSpeech2, que incluye audio de diversos dominios.
- Despliegue en dispositivos edge y entornos sin GPU: el archivo GGML de 103 MB en cuantización q4_0 permite ejecutar el modelo en hardware de bajos recursos mediante whisper.cpp, sin dependencias de Python ni de CUDA.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia ligera para experimentos de destilación y para comparar técnicas de tokenización específicas de idioma, dado que el autor publica el dataset corregido y los resultados de doce modelos abiertos.
- Transcripción de reuniones y notas de voz en tailandés: con clips de hasta 30 segundos y chunking automático, el modelo puede integrarse en aplicaciones de productividad para convertir grabaciones en texto, ejecutándose en el propio portátil del usuario.
- Pipeline de datos para entrenamiento de modelos de lenguaje en tailandés: la transcripción masiva de audio con bajo coste computacional permite generar corpus de texto en tailandés a partir de fuentes audiovisuales.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER en %, menor es mejor, puntuación de doble referencia sobre las etiquetas corregidas de lomasub/thai_asr_corrected):

| Modelo | Parámetros | TVSpeech | GigaSpeech2 | FLEURS |
|---|---:|---:|---:|---:|
| **Lomasub-open (ours)** | **166M** | **3,60** | **6,00** | 2,51 |
| Typhoon Whisper Large-v3 | 1.543M | 4,21 | 6,29 | **2,38** |
| Typhoon Whisper Turbo | 809M | 4,65 | 7,32 | 2,95 |
| Pathumma Whisper Large-v3 | 1.543M | 5,55 | 8,36 | 2,83 |
| Qwen3-ASR-1.7B | 2.349M | 6,34 | 8,19 | 3,04 |
| Typhoon ASR Real-time | 115M | 6,50 | 9,67 | 4,57 |
| Thonburian Whisper Medium | 764M | 8,35 | 10,74 | 3,14 |
| iApp OpenThai2.0-ASR-Streaming | 640M | 8,49 | 11,05 | 4,37 |
| Qwen3-ASR-0.6B | 938M | 8,82 | 11,67 | 5,08 |
| Whisper large-v3 | 1.543M | 10,48 | 12,89 | 4,69 |
| Whisper large-v3-turbo | 809M | 15,40 | 20,02 | 9,79 |
| Whisper small | 242M | 30,43 | 32,71 | 20,74 |

Servicios comerciales de referencia (sin tamaño publicado):

| Servicio | TVSpeech | GigaSpeech2 | FLEURS |
|---|---:|---:|---:|
| Lomasub (teacher) | **2,65** | 3,52 | 1,20 |
| MAI Transcribe 2 | 2,97 | **2,67** | **1,04** |
| ElevenLabs Scribe v2 | 3,10 | 3,34 | 1,22 |
| Paxa STT-Lite | 2,96 | 2,94 | 1,25 |
| Gemini 3.5 Live | 4,65 | 7,90 | 1,38 |
| OpenAI gpt-transcribe | 6,01 | 8,17 | 2,09 |

Tamaños de los conjuntos de evaluación: TVSpeech 570 clips, GigaSpeech2 500 segmentos de test en tailandés, FLEURS 495 clips de test en tailandés. El autor indica que los resultados no están verificados de forma independiente (verified: false en el model-index).

Rendimiento en CPU (cuatro núcleos): 8,3 veces tiempo real con transformers en float32; 10,0 veces con el archivo GGML de 4 bits en whisper.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo en bfloat16 ocupa 332 MB de memoria y el archivo GGML de 4 bits ocupa 103 MB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con al menos 1 GB de memoria puede alojarlo, pero no se documentan requisitos ni rendimiento en GPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada; el autor destaca su ejecución en CPU común.
- Opciones de despliegue: transformers (pipeline de ASR, requiere transformers 5, probado con 5.17), vLLM (carga sin modificaciones), whisper.cpp (archivo GGML q4_0, sin parches).
- Latencia y throughput: 8,3 veces tiempo real en cuatro núcleos de CPU con transformers en float32; 10,0 veces tiempo real con el archivo de 4 bits en whisper.cpp. No se documentan latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER TVSpeech | CER GigaSpeech2 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Lomasub-open | 166M | 30 s por ventana | 3,60 | 6,00 | Apache 2.0 | Hugging Face, GGML |
| Typhoon Whisper Large-v3 | 1.543M | 30 s por ventana | 4,21 | 6,29 | no disponible en la información | Hugging Face |
| Typhoon ASR Real-time | 115M | no disponible | 6,50 | 9,67 | no disponible en la información | Hugging Face |
| Qwen3-ASR-0.6B | 938M | no disponible | 8,82 | 11,67 | no disponible en la información | Hugging Face |
| Whisper small (base) | 242M | 30 s por ventana | 30,43 | 32,71 | MIT (modelo original de OpenAI) | Hugging Face |

Lomasub-open ofrece el mejor CER en TVSpeech y GigaSpeech2 de entre los doce modelos abiertos comparados por el autor, con un tamaño muy inferior al de sus competidores más cercanos. En FLEURS, Typhoon Whisper Large-v3 lo supera ligeramente (2,38% frente a 2,51%). Frente a Whisper small original, el fine-tuning reduce el CER de 30,43% a 3,60% en TVSpeech.

## Limitaciones y advertencias

- Especializado exclusivamente en tailandés; no soporta otros idiomas.
- Ventana de audio de 30 segundos; el audio más largo requiere chunking explícito (chunk_length_s=30 en el pipeline o -mc 0 en whisper.cpp).
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- El modelo se entrenó mediante destilación de un servicio comercial propiedad del autor, lo que puede introducir sesgos heredados del profesor.
- No se documentan análisis de sesgos demográficos, acentos regionales ni robustez ante ruido fuera de los conjuntos evaluados.
- Riesgo de alucinación en audio con ruido extremo, silencios largos o habla no tailandesa; no se cuantifica en la información disponible.
- Requiere transformers 5 (probado con 5.17); versiones anteriores pueden no cargar el tokenizador modificado.
- En whisper.cpp es obligatorio pasar -l th; no se garantiza el comportamiento correcto sin especificar el idioma.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; no se documentan restricciones adicionales.
- No se dispone de información sobre latencia en GPU ni sobre rendimiento con vLLM en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lomasub/lomasub-open
- Dataset de evaluación: https://huggingface.co/datasets/lomasub/thai_asr_corrected
- Archivo GGML q4_0: https://huggingface.co/lomasub/lomasub-open/resolve/main/ggml-lomasub-open-q4_0.bin
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Modelo base: https://huggingface.co/openai/whisper-small
