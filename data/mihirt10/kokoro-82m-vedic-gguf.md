# Mihirt10/Kokoro-82M-Vedic-GGUF

## Resumen

Kokoro-82M-Vedic-GGUF es una conversión a GGUF de pesos cuantizados del modelo de síntesis de voz hexgrad/Kokoro-82M, publicada por el usuario Mihirt10. No es un modelo de lenguaje: es un modelo de text-to-speech (TTS) de 82 millones de parámetros, no autorregresivo, que convierte texto en audio sin el riesgo de alucinación de palabras típico de los LLM generativos. El paquete incluye dos ficheros: un encoder de texto ALBERT PL-BERT comprimido con esquemas de cuantización propietarios (`VQ3_H`) y un vocoder iSTFTNet en F16 que preserva la fase armónica.

La relevancia de esta conversión radica en que permite ejecutar TTS local en C/C++ sin Python, sin `espeak-ng` y sin acumular la frase completa antes de emitir audio: el autor declara tiempos de primer audio de entre 89 y 104 ms mediante vocoding por solapamiento y suma con ventana de 200 ms. También añade control de emoción, SSML de Google Cloud, clonación por clip de referencia y un modo full-duplex con LLM, todo ello bajo licencia Apache 2.0 heredada del modelo base.

El punto crítico es la portabilidad: los kernels de cuantización `VQ3_H` solo existen en el fork `vedic-llama.cpp`, por lo que el modelo no carga en `llama.cpp` estándar. Esto limita su adopción fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS no autorregresivo: encoder de texto ALBERT PL-BERT + predictor de prosodia StyleTTS2 + vocoder iSTFTNet |
| Parametros totales | 5.815.552 (metadatos Hub del repo GGUF); modelo base declarado de 82M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `VQ3_H` (3.625 bits/peso) + `Q4_K` en el encoder; `F16` en el vocoder (`mmproj`) |
| Idiomas soportados | en, hi, es, fr, it, pt, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Kokoro-82M-Vedic-TTS-Edge.gguf`, `mmproj-Kokoro-82M-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base, Kokoro-82M, es un sistema TTS no autorregresivo de 82 millones de parámetros. En esta conversión se mantiene la arquitectura en dos piezas: un encoder de texto ALBERT PL-BERT que produce representaciones fonéticas, y un segundo fichero `mmproj` que agrupa el predictor de prosodia StyleTTS2, una variedad de estilos de 54 voces con forma `[510, 256]` y el vocoder iSTFTNet. El autor indica que los pesos neuronales del encoder ocupan 22,18 MiB en FP32 y se comprimen 7,1x hasta 2,89–3,11 MiB usando `VQ3_H` y `Q4_K`, dentro de un fichero de 39,77 MiB que incluye 36,66 MiB de léxico de pronunciación offline.

La innovación técnica declarada no está en el entrenamiento (no se aportan datos de dataset, número de tokens ni proceso de RLHF/DPO) sino en la ejecución en C: kernels `VQ3_H` para CPU, Metal, CUDA, ROCm y Vulkan; recurrencia armónica por adición de ángulos que reduce 9x las llamadas trigonométricas de SineGen; mariposa de factores primos Good-Thomas para STFT/iSTFT que reduce 13,75x las multiplicaciones; y kernels fusionados de Snake con `col2im_1d` en 256 hilos. El modo full-duplex empareja estos pesos TTS con LLM cuantizados en `VQ2_H`/`VQ3_H` y una caché KV de 4,25 bits.

## Capacidades

- Síntesis de voz a partir de texto en 8 idiomas (inglés, hindi, español, francés, italiano, portugués, japonés y chino).
- Voz no autorregresiva, lo que evita omisiones de palabras y de dígitos durante la generación.
- Control emocional mediante etiquetas como `[excited]`, `[calm]`, `[empathetic]`, `[firm]` y `[whisper]`, además de estilos compatibles con `<google:style>`.
- SSML de Google Cloud para marcar prosodia y estilo.
- Efectos vocales emparejados con el hablante: `[breath]`, `[sigh]` y `[chuckle]`.
- Clonación de voz por clip de referencia (`--tts-speaker-file`): mezcla sobre la variedad de 54 voces con bloqueo de tono.
- Modo full-duplex con LLM: emite microcláusulas mientras el LLM sigue decodificando, con soft-ducking de -12 dB ante toses cortas y corte a 140 ms ante voz del usuario con rollback de caché KV a nivel de sílaba.
- Vocoding en streaming por solapamiento y suma de 200 ms con crossfade coseno de 5 ms.
- Mastering a -16 LUFS y modo Studio Air a 48 kHz.
- Pipeline declarado: text-to-speech. No es un modelo de tool calling, agentes ni razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar respuestas de voz cortas con tiempos de primer audio inferiores a 105 ms, lo que permite iniciar la reproducción antes de procesar la frase completa y encadenarlo con un LLM de fondo mediante el modo full-duplex.
- Lectores de pantalla y accesibilidad en escritorio: al ser un binario C/C++ sin Python ni `espeak-ng` en tiempo de ejecución, encaja en aplicaciones nativas, kioscos y terminales donde no se quiere distribuir un runtime de Python.
- Asistentes de voz en juegos: el control de emoción por etiquetas y los efectos de respiración permiten variar la entrega de los diálogos sin entrenar un modelo por personaje.
- Generación de audiolibros y narración: la ventana de voces de 54 estilos y la clonación por clip de referencia permiten mantener una voz consistente en capítulos largos con ajuste de tono bloqueado.
- Doblaje y localización rápida: los 8 idiomas declarados permiten generar pistas de voz para prototipos y vídeos antes de contratar una locución definitiva.
- Interfaces de voz en producción con duplicidad completa: el modo `/v1/realtime` permite interrupciones con rollback exacto de caché KV y latencia declarada de corte de 140 ms, útil en entornos con auriculares (el propio autor advierte que en v1.0.0 la cancelación de eco por altavoz está pendiente).
- Sintetizadores embebidos en Raspberry Pi o dispositivos con GPU integrada: los kernels `VQ3_H` cubren CPU, Metal, CUDA, ROCm y Vulkan, de modo que el mismo fichero puede desplegarse en plataformas heterogéneas.

## Benchmarks y rendimiento

Los únicos números publicados en la información disponible son mediciones del autor en un Apple M4 Pro con 24 GiB de RAM unificada (Metal + CPU ARM64). No incluyen MMLU, HumanEval ni GSM8K, que no aplican a un modelo TTS.

| Metrica | Kokoro original (PyTorch / `kokoro-onnx` ~150 MB) | `llama.cpp` estándar (F32 / Q8_0) | Kokoro-82M-Vedic-GGUF |
|---|---|---|---|
| Tamaño de pesos del encoder | 22,18 MiB en FP32 | no disponible | 2,89–3,11 MiB (7,1x de compresión); fichero de 39,77 MiB |
| Paridad de duración | referencia | Q8_0 desvía 75 ms | exacta: 160.200 muestras (6,675 s) |
| Calidad espectral | referencia | no disponible | 8,78 dB de SNR log-STFT; coseno de envolvente acústica de 0,9964 |
| Primer audio | 1.376 ms (frase completa) | no disponible | 88,95–103,86 ms (109,34 ms en modo medio) |
| Velocidad de síntesis | no disponible | no disponible | 9,05x–10,76x tiempo real en M4 Pro |
| Reducción de coste DSP | no disponible | no disponible | SineGen 9x menos llamadas; STFT/iSTFT 13,75x menos multiplicaciones |

## Requisitos de hardware

- VRAM para inferencia: el fichero TTS comprimido ocupa 39,77 MiB y el vocoder F16 ocupa 198,80 MiB; el repo completo pesa 0,3 GB. Conviene cargar ambos ficheros simultáneamente, por lo que el requisito de memoria es inferior a 0,5 GB para el modelo, a lo que se suman las cachés de cómputo.
- GPU recomendadas: el autor aporta mediciones en Apple M4 Pro con 24 GB de memoria unificada; los kernels `VQ3_H` declaran soporte para NVIDIA CUDA, AMD ROCm, Apple Metal y Vulkan, aunque no se publican cifras de latencia por GPU concretas.
- GPU de consumo: el tamaño de los pesos hace que el modelo quepa en cualquier GPU de consumo reciente; no hay datos de rendimiento publicados para RTX 4090 o similares.
- Opciones de despliegue: el modelo requiere `vedic-llama.cpp` (rama `vedic/main`) y su servidor `vedic-kokoro-server`. No es cargable en `llama.cpp` estándar, vLLM, Ollama ni TGI. Los wrappers Python `kokoro` y `kokoro-onnx` son alternativas para el modelo base, no para estos ficheros.
- Latencia y throughput: 89–104 ms de primer audio y 9,05x–10,76x tiempo real en Apple M4 Pro; en modo full-duplex, corte ante interrupción del usuario a 140 ms y soft-ducking de -12 dB para toses de 40–120 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-Vedic-GGUF (esta ficha) | 5,82M en el repo GGUF; base de 82M | TTS en streaming, full-duplex | Apache 2.0 | HF + fork `vedic-llama.cpp` | Carga solo en el fork; cuantización `VQ3_H` propia |
| hexgrad/Kokoro-82M | 82M | TTS no autorregresivo | Apache 2.0 | HF (PyTorch y ONNX) | Runtime Python; el autor cifra el paquete ONNX en ~150 MB |
| kotoba-tech/kokoro-onnx (wrapper ONNX) | 82M | TTS no autorregresivo | Apache 2.0 | PyPI + HF | Sin control emocional ni modo full-duplex documentados |
| Piper (rhasspy/piper) | no disponible | TTS en streaming sobre VITS | MIT | Repo propio + binarios C++ | Alternativa nativa C sin Python; comparación de calidad no disponible |

## Limitaciones y advertencias

- Dependencia estricta de un fork: los ficheros `VQ3_H` no cargan en `llama.cpp` upstream, lo que ata el despliegue al mantenimiento de `vedic-llama.cpp`.
- El modo full-duplex v1.0.0 exige auriculares: el propio autor advierte de que la cancelación de eco por altavoz abierto está planificada para v2.0.
- Solo se han publicado mediciones en Apple M4 Pro; no hay cifras verificadas para CUDA, ROCm, Vulkan ni CPU.
- El número de descargas (2162) y de "likes" (1) es bajo, y el repositorio se publicó en diciembre de 2026, por lo que la validación por la comunidad es escasa.
- Los datos de entrenamiento del modelo base (dataset, tokens, proceso de ajuste) no están documentados en esta ficha; la calidad idiomática más allá del inglés no está verificada por benchmarks públicos independientes.
- El tamaño total de 39,77 MiB incluye 36,66 MiB de léxico de pronunciación offline: el peso real de la red es de unos 3 MiB, lo que conviene tener en cuenta si se valora reducir el paquete.
- Riesgo de alucinación bajo por ser un modelo no autorregresivo, pero la pronunciación fuera del léxico offline y en idiomas no cubiertos puede degradarse.
- Licencia Apache 2.0: uso comercial permitido, con atribución y conservación de avisos; los créditos del modelo base recaen en hexgrad y el runtime en `ggml-org/llama.cpp` (MIT).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mihirt10/Kokoro-82M-Vedic-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repo Vedic-Kokoro: https://github.com/mihirtailoraipm-ux/vedic-kokoro
- Runtime Vedic-llama.cpp: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Resumen técnico y benchmarks: https://gold-magician-df3.notion.site/Vedic-Kokoro-v1-0-0-Sub-110ms-Emotional-TTS-and-Full-Duplex-Local-Voice-443bd9a4a0d6811eae84df3048360ab2
- Perfil del autor: https://huggingface.co/Mihirt10
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
