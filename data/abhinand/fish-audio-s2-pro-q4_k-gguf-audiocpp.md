# abhinand/Fish-Audio-S2-Pro-Q4_K-GGUF-audiocpp

## Resumen

Fish-Audio-S2-Pro-Q4_K-GGUF-audiocpp es una conversión cuantizada en formato GGUF del modelo de síntesis de voz fishaudio/s2-pro, preparada por el usuario abhinand para el motor de inferencia audio.cpp. Se trata de una cuantización mixta Q4_K generada directamente desde los pesos BF16 originales, pensada para reducir el consumo de memoria y facilitar el despliegue en GPU de consumo y estaciones de trabajo con backend CUDA o Vulkan.

El modelo conserva la pila completa de síntesis de voz de Fish Audio S2 Pro, incluyendo el backbone Slow-AR de 36 capas, el decodificador Fast-AR, los embeddings de codebook y el códec DAC. La cuantización afecta únicamente a las 36 capas del backbone Slow-AR, mientras que 543 tensores sensibles permanecen en BF16 sin tocar, lo que permite mantener la calidad de reconstrucción de audio a cambio de un tamaño en disco de 4,7 GiB y un uso de VRAM en streaming de aproximadamente 5,3 GiB.

Su relevancia actual radica en que permite ejecutar un sistema TTS de alta fidelidad (44,1 kHz con clonación de voz) en tiempo real sobre hardware ampliamente disponible, con un time-to-first-audio de 46 a 65 ms y un factor de tiempo real de 0,30 (3,3x más rápido que tiempo real) medido en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Slow-AR de 36 capas (transformador autorregresivo) + decodificador Fast-AR + codec DAC |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K mixta (36 capas Slow-AR en Q4_K; 543 tensores sensibles en BF16) |
| Idiomas soportados | No disponible |
| Licencia | fish-audio-research-license (uso no comercial sin licencia separada de Fish Audio) |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo base fishaudio/s2-pro es un sistema de texto a voz (TTS) con una arquitectura de dos etapas autorregresivas: un backbone Slow-AR de 36 capas que modela la secuencia semántica y un decodificador Fast-AR que genera los tokens acústicos, seguido de un códec DAC que reconstruye la forma de onda a 44,1 kHz. La cuantización Q4_K se aplica solo al backbone Slow-AR, dejando intactos en BF16 el decodificador Fast-AR (`model_weights/fast_*`), los embeddings (`embeddings*`, `codebook_embeddings*`), las capas de normalización (`norm*`) y los pesos del códec (`codec_weights*`), lo que preserva la calidad perceptual del audio generado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta conversión es la estrategia de cuantización mixta selectiva: cuantizar únicamente el backbone reduce drásticamente el tamaño (4,7 GiB en disco) sin degradar los componentes responsables de la fidelidad acústica.

## Capacidades

- Síntesis de voz (text-to-speech) a 44,1 kHz con calidad de streaming.
- Clonación de voz (voice cloning), según los benchmarks reportados por el autor en voz clonada a 44,1 kHz.
- Streaming de audio en tiempo real mediante PCM con Server-Sent Events (SSE).
- Inferencia de baja latencia: time-to-first-audio de 46 a 65 ms en caliente (RTX 5090, backend CUDA).
- Integración en pilas full-duplex de agentes de voz (proyecto parley-voice-agent del autor).
- Soporte de backend CUDA (NVIDIA) y Vulkan (AMD).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo puede integrarse en pipelines full-duplex (como parley-voice-agent) para conversaciones habladas con latencia de primer audio inferior a 65 ms, adecuado para asistentes interactivos.
- Clonación de voz para locución personalizada: genera locuciones a 44,1 kHz con una voz clonada, útil para doblaje, audiolibros o contenido de marca.
- Atención al cliente automatizada con voz sintética: el streaming PCM vía SSE permite reproducir respuestas de forma continua mientras el modelo sigue generando, reduciendo la latencia percibida en IVR y chatbots telefónicos.
- Generación de audio para videojuegos y experiencias interactivas: el RTF de 0,30 (3,3x tiempo real) permite sintetizar diálogos bajo demanda sin pregenerar todos los assets.
- Despliegue en estaciones de trabajo con GPU AMD: el backend Vulkan permite ejecutar el modelo en una Radeon AI PRO R9700 compartiendo los 32 GB de VRAM con otros modelos (Thinker EXL3 64K y ATD INT4), escenario útil en entornos de investigación con recursos limitados.
- Prototipado de investigación en TTS: al ser una cuantización Q4_K en GGUF para audio.cpp, facilita experimentar con el modelo base en hardware de consumo sin necesidad de infraestructura de datacenter.
- Accesibilidad y lectura de contenido: conversión de texto a voz de alta fidelidad para lectores de pantalla o narración de documentos en aplicaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta mediciones de rendimiento de streaming:

| Metrica | Valor | Hardware / backend |
|---|---|---|
| Time to first audio (en caliente) | 46 a 65 ms | NVIDIA RTX 5090, CUDA, voz clonada 44,1 kHz |
| Real-time factor (RTF) | 0,30 (3,3x tiempo real) | NVIDIA RTX 5090, CUDA, voz clonada 44,1 kHz |
| Uso de VRAM en streaming | ~5,3 GiB | — |
| Tamano en disco | 4,7 GiB | — |
| Ejecucion concurrente | Si, con Thinker EXL3 (64K) y ATD INT4 en 32 GB VRAM | AMD Radeon AI PRO R9700, Vulkan |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GiB en streaming (dato del autor).
- Tamano en disco: 4,7 GiB para el checkpoint GGUF.
- GPU recomendadas: NVIDIA RTX 5090 (probado con backend CUDA) y AMD Radeon AI PRO R9700 (probado con backend Vulkan).
- Cabe en GPU de consumo: sí, con un requisito de VRAM de ~5,3 GiB, por lo que es viable en tarjetas consumer con 8 GB o más, aunque el autor solo reporta pruebas en RTX 5090 y R9700.
- Opciones de despliegue: audio.cpp (servidor con `server.json`, backends `cuda` o `vulkan`); descarga mediante la CLI `hf`.
- Latencia y throughput: 46 a 65 ms de time-to-first-audio y RTF de 0,30 en RTX 5090 con CUDA; no se reportan cifras para otros hardwares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish-Audio-S2-Pro-Q4_K-GGUF-audiocpp | No disponible | No disponible | RTF 0,30; TTFA 46-65 ms (RTX 5090) | fish-audio-research-license (no comercial) | Hugging Face (GGUF, audio.cpp) |
| fishaudio/s2-pro (BF16 original) | No disponible | No disponible | No disponible | fish-audio-research-license | Hugging Face |
| Fish Audio Realtime1-Mini (colección del mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face (colección) |

No se dispone de datos suficientes para comparar con alternativas TTS de otros autores (por ejemplo, modelos tipo XTTS o Kokoro) en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- Licencia restrictiva: la Fish Audio Research License permite uso no comercial de investigación; cualquier uso comercial requiere una licencia separada de Fish Audio.
- Riesgo de uso indebido en clonación de voz: el modelo soporta clonación de voz, lo que exige controles de consentimiento y cumplimiento normativo en producción.
- Idiomas soportados no documentados: la model card no especifica qué idiomas cubre el modelo, por lo que no se puede asumir multilingüismo.
- Longitud de contexto no disponible: se desconoce el límite de texto de entrada por generación.
- Calidad de la cuantización: aunque los tensores sensibles se mantienen en BF16, el backbone Slow-AR está en Q4_K, lo que puede introducir degradaciones menores frente al modelo BF16 original; el autor no publica comparativas objetivas de calidad (MOS u otras).
- Hardware validado limitado: solo se reportan pruebas en RTX 5090 (CUDA) y Radeon AI PRO R9700 (Vulkan); el comportamiento en otras GPU no está verificado.
- Dependencia de audio.cpp: el checkpoint está empaquetado para el motor audio.cpp, por lo que no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI.
- Fecha de creación del repositorio (2026-12-15): verificar la vigencia y el mantenimiento del proyecto antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Fish-Audio-S2-Pro-Q4_K-GGUF-audiocpp
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Motor audio.cpp: https://github.com/0xShug0/audio.cpp
- Pila full-duplex de voz del autor: https://github.com/abhinand5/parley-voice-agent
- Colección Fish Audio Realtime1-Mini 32GB Full-Duplex: https://huggingface.co/collections/abhinand/fish-audio-realtime1-mini-32gb-full-duplex-6b21175e6ed2a6141d6a768a
- Licencia (LICENSE.md del repo): https://huggingface.co/abhinand/Fish-Audio-S2-Pro-Q4_K-GGUF-audiocpp/blob/main/LICENSE.md
