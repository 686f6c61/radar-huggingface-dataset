# Edge0/Audio8-TTS-Realistic-Air

## Resumen

Audio8-TTS-Realistic-Air es un modelo de síntesis de voz (text-to-speech) de la familia Audio8, desarrollado por Edge0. Se trata de una iteración sobre Audio8-TTS-Preview-0.6b que mantiene la arquitectura compacta de 0,6B de parámetros (601.159.424 en el modelo principal, sin contar el códec de audio) y mejora la naturalidad y expresividad del habla. Su rasgo diferencial es la cobertura multilingüe ampliada a 23 idiomas, 12 de ellos nuevos respecto a la versión Preview, y la clonación de voz zero-shot a partir de una grabación de referencia con su transcripción.

El modelo emplea una arquitectura DualAR inspirada en Fish Audio S2 Pro: un transformer autorregresivo lento predice un token semántico por trama de audio y un transformer autorregresivo rápido predice los codebooks del códec condicionado por el estado oculto del primero. Incluye un códec neuronal de 44,1 kHz con 10 codebooks de 4.096 entradas cada uno y una ventana de contexto de hasta 2.048 posiciones empaquetadas de texto y audio.

Es relevante porque combina un tamaño reducido (desplegable en GPU de consumo) con clonación de voz zero-shot, 23 idiomas y dos vías de despliegue nativo: integración con llama.cpp/GGUF para inferencia local y un adaptador SGLang Omni para servir con API compatible con OpenAI. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DualAR (transformer autorregresivo lento + transformer autorregresivo rápido) con códec neuronal integrado |
| Parámetros totales | 601.159.424 (modelo principal, excluyendo el códec) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto y audio |
| Tipos de cuantización | GGUF (bundle F32 compartido para llama.cpp); BF16 en el paquete de Transformers |
| Idiomas soportados | 23: zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de arquitectura: el transformer lento tiene 24 capas, anchura 896, 14 cabezas de atención y 2 cabezas KV; el transformer rápido tiene 4 capas, anchura 896, 14 cabezas de atención y 2 cabezas KV. El códec opera a 44,1 kHz con 2.048 muestras por trama del modelo, lo que equivale a aproximadamente 21,5 tramas por segundo.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura DualAR (doble autorregresivo) inspirada en Fish Audio S2 Pro. El componente lento es un transformer de 24 capas que predice un token semántico por cada trama de audio. El componente rápido, de 4 capas, predice los codebooks del códec de esa trama condicionado por el estado oculto del componente lento y por los codebooks previos. La representación acústica se compone de 10 codebooks con 4.096 entradas cada uno, y el códec neuronal de 44,1 kHz incluido en el repositorio se encarga tanto de codificar el audio de referencia como de decodificar la forma de onda generada, por lo que no hace falta un checkpoint de códec adicional.

El modelo es una continuación de Audio8-TTS-Preview-0.6b. La model card indica mejoras en prosodia natural y expresividad, así como la ampliación de 11 a 23 idiomas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones adicionales como decodificación especulativa o atención lineal. El paquete de Transformers se probó con PyTorch 2.8.0 y Transformers 4.57.3 en una NVIDIA H20 con BF16, cubriendo carga del modelo, generación en inglés y chino con y sin audio de referencia, y generación en árabe, cantonés, portugués y ruso.

## Capacidades

- Generación de voz a partir de texto en 23 idiomas, con calidad variable según el idioma.
- Clonación de voz zero-shot a partir de una grabación de referencia limpia y su transcripción exacta.
- Generación de voz sin referencia (modo TTS estándar).
- Salida de audio a 44,1 kHz mediante el códec neuronal integrado.
- Inferencia local nativa mediante llama.cpp con bundle GGUF F32, incluyendo clonación de voz y streaming.
- Servido en GPU con adaptador SGLang Omni: paged attention, batching dinámico y API de voz compatible con OpenAI.
- Interfaz de inferencia en Transformers con código personalizado (`trust_remote_code=True`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de la referencia de voz ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en 23 idiomas con voz consistente por agente mediante clonación zero-shot, y servirse con el adaptador SGLang Omni para batching dinámico en producción.
- Audiolibros y narración de contenidos: la clonación de voz zero-shot permite mantener una voz de narrador uniforme a lo largo de capítulos largos, con contexto de hasta 2.048 posiciones de texto y audio empaquetados.
- Doblaje y localización de vídeo: la cobertura de 23 idiomas, incluidos cantonés, árabe, hindi y vietnamita, permite generar pistas de voz localizadas a partir de guiones traducidos.
- Asistentes de voz embebidos y en el borde: el tamaño de 0,6B y el bundle GGUF para llama.cpp permiten ejecutar TTS local con streaming sin depender de servicios en la nube.
- Accesibilidad y lectura de pantalla: generación de voz natural a 44,1 kHz para aplicaciones de lectura de texto en dispositivos con GPU de consumo.
- Prototipado de personajes y voces sintéticas: la clonación zero-shot a partir de una grabación de referencia con transcripción exacta facilita crear voces de personaje en demos y prototipos.
- Generación de avisos y locuciones dinámicas: integración vía API compatible con OpenAI para producir mensajes de voz personalizados en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación por idioma y que la cobertura de benchmarks incluye algunos idiomas adicionales distintos de la lista de idiomas soportados, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo principal tiene 601.159.424 parámetros; en BF16 ocuparía del orden de 1,2 GB solo en pesos, más el códec y las activaciones, pero no se proporciona una cifra oficial.
- GPU recomendadas: la prueba de humo del paquete de Transformers se realizó en una NVIDIA H20 con BF16. No se listan otras GPU recomendadas.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información disponible; el bundle GGUF para llama.cpp sugiere despliegue local, pero no se especifican requisitos de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, llama.cpp con bundle GGUF F32 (CLI, clonación de voz y streaming), SGLang Omni con paged attention, batching dinámico y API compatible con OpenAI, y un Playground en Hugging Face Spaces sobre ZeroGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-Air | 601.159.424 (sin códec) | 2.048 posiciones | 23 | Apache 2.0 | Hugging Face, llama.cpp, SGLang Omni |
| Audio8-TTS-Preview-0.6b | 0,6B (modelo base) | No disponible | 11 | Apache 2.0 (según repositorio base) | Hugging Face |
| Fish Audio S2 Pro | No disponible | No disponible | No disponible | No disponible | Referencia de arquitectura citada en la model card |

La comparativa con Fish Audio S2 Pro se limita a la inspiración arquitectónica declarada; no se dispone de datos de parámetros, contexto, idiomas ni licencia en la información proporcionada. Frente a Audio8-TTS-Preview-0.6b, la versión Realistic-Air mantiene el tamaño de 0,6B y amplía los idiomas de 11 a 23, además de añadir despliegue nativo con llama.cpp y SGLang Omni.

## Limitaciones y advertencias

- La calidad de la voz varía según el idioma; la model card advierte explícitamente de que la calidad por idioma no es uniforme.
- La clonación de voz zero-shot exige una grabación de referencia limpia y una transcripción que coincida exactamente con el contenido hablado; discrepancias degradan el resultado.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- El modelo requiere código personalizado de Transformers (`trust_remote_code=True`), lo que implica revisar los archivos del repositorio antes de cargarlo.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre el uso de voces clonadas ni sobre datos de referencia.
- El Playground en Hugging Face Spaces depende de ZeroGPU, con disponibilidad sujeta a cola y cuota diaria de GPU.
- No se especifican requisitos de VRAM ni rendimiento en producción, por lo que el dimensionamiento debe validarse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b
- Sitio web de Edge0: https://edge0.ai/
- Repositorio GitHub: https://github.com/Edge0-AI/Audio8_TTS
- Demo: https://edge0-ai.github.io/Audio8_TTS/realistic-0.6b/
- Paper arXiv: https://arxiv.org/abs/2610.14776
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/Edge0/Audio8-TTS-Realistic-Air
- Guía de llama.cpp: https://github.com/Edge0-AI/Audio8_TTS/blob/0f8c4fade0cb14e38fbf737d0488553f16a0d658/guides/llama-cpp.md
- Guía de llama.cpp en chino: https://github.com/Edge0-AI/Audio8_TTS/blob/0f8c4fade0cb14e38fbf737d0488553f16a0d658/guides/llama-cpp_zh.md
- Bundle GGUF: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air/tree/main/llama-cpp
- Repositorio de referencia arquitectónica (Fish Audio): https://github.com/fishaudio/fish-speech
