# AmaLS367/Qwen3-TTS-12Hz-1.7B-Base-AmaFloat

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-AmaFloat es una reedición del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base del equipo Qwen, publicado por el usuario AmaLS367. No es un ajuste fino ni una cuantización: los pesos originales en BF16 (y el tokenizador de voz en F32) se han recomprimido sin pérdida con el formato propietario AmaFloat (`.amaf`), de modo que al descomprimir se recuperan los ficheros originales byte a byte.

El modelo base resuelve síntesis de voz (text-to-speech) con clonación de voz a partir de una grabación de referencia de entre 3 y 15 segundos, en 10 idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano). Su relevancia inmediata es de infraestructura: reduce el peso en disco de 4,54 GB a 3,11 GB (68,5 %) y la VRAM de pesos de 2910 MiB a 1996 MiB (−31 %) manteniendo una salida de audio idéntica byte a byte, lo que permite ejecutarlo en GPUs de 16 GB como la Tesla T4.

El proyecto AmaFloat es un motor en Rust con soporte CUDA y una API compatible con el endpoint `/v1/audio/speech` de OpenAI. La versión 0.3.0 publicada aún no incluye la parte de voz, por lo que es necesario compilar desde el código fuente con la feature `cuda`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz Qwen3-TTS con tokenizador de voz a 12 Hz (arquitectura interna no detallada en la información disponible) |
| Parametros totales | 1,7 B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (original) y formato sin pérdida AmaFloat `.amaf`; no se documentan cuantizaciones con pérdida (INT8, INT4, GGUF) |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (AmaFloat, compresión sin pérdida); los originales son `model.safetensors` en BF16 y `speech_tokenizer/model` en F32 |

## Arquitectura y entrenamiento

Se trata de una conversión de formato del modelo Qwen3-TTS-12Hz-1.7B-Base, no de un entrenamiento nuevo. La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento, el número de tokens, la composición del dataset o si hubo RLHF o DPO. El nombre indica un tokenizador de voz con una tasa de 12 Hz y un total de 1,7 mil millones de parámetros.

La innovación técnica aportada por esta publicación es el formato AmaFloat: una compresión sin pérdida de los pesos que reduce `model` (BF16) de 3,857 GB a 2,594 GB (67,3 % del tamaño original) y `speech_tokenizer/model` (F32) de 0,682 GB a 0,516 GB (75,6 %). El motor `amafloat-engine` (Rust, con backend CUDA) carga directamente los `.amaf` con la bandera `--hz` y ofrece un modo servidor `amafloat-serve`. La descompresión a los ficheros originales se hace con `amafloat decompress model.amaf model.safetensors`.

## Capacidades

- Síntesis de voz (text-to-speech) en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz a partir de una grabación de referencia en WAV de 3 a 15 segundos, con opción de pasar también la transcripción exacta (`--ref-text`) para mejorar el parecido.
- Modo sin transcripción (`--ref-text` omitido): captura solo el carácter de la voz, con menor similitud.
- Generación en streaming, con una latencia hasta el primer audio de 655 ms en BF16 y 722 ms con `--hz` sobre Tesla T4.
- Servidor HTTP con API compatible con `POST /v1/audio/speech` de OpenAI, aceptando audio de referencia en base64.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada más allá de la referencia de voz ni modos de pensamiento.

## Casos de uso

- Doblaje y localización de contenido: el modelo puede generar la misma voz clonada en los 10 idiomas soportados, lo que permite doblar un vídeo o un curso manteniendo la identidad vocal del hablante original.
- Audiolibros y narración bajo demanda: con una grabación de 3 a 15 segundos del narrador se puede sintetizar un texto largo en streaming, con una latencia al primer audio de unos 700 ms en T4, adecuada para reproducción progresiva.
- Asistentes de voz y agentes conversacionales: el endpoint `/v1/audio/speech` compatible con OpenAI permite sustituir el proveedor de TTS en un pipeline existente sin cambiar el cliente, siempre que el despliegue sea sobre GPU NVIDIA.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o correos a audio con una voz personalizada, útil para usuarios con discapacidad visual o para consumo en movilidad.
- Prototipado de personajes y videojuegos: generación de voces de personaje a partir de una muestra corta, sin necesidad de un estudio de grabación, para diálogos de prueba y maquetas.
- Atención al cliente con voz de marca: clonación de la voz corporativa autorizada para mensajes IVR y notificaciones, con el ahorro de VRAM del formato `.amaf` que permite co-ubicar el TTS con otros servicios en una GPU de 16 GB.
- Evaluación de modelos TTS en investigación: al ser una compresión sin pérdida, sirve como referencia para comparar el impacto de técnicas de compresión con pérdida frente a una línea base exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, similitud de hablante) en la información disponible. Los únicos datos numéricos son de eficiencia, medidos en una Tesla T4 con una petición a la vez:

| Metrica | BF16 | `--hz` | Diferencia |
|---|---:|---:|---:|
| Pesos en VRAM (MiB) | 2910 | 1996 | −31 % |
| Velocidad (× tiempo real) | 1,78 | 1,68 | −5,6 % |
| Primer audio en streaming (ms) | 655 | 722 | +67 ms |

| Fichero | Original (GB) | `.amaf` (GB) | Ratio |
|---|---:|---:|---:|
| `model` (BF16) | 3,857 | 2,594 | 67,3 % |
| `speech_tokenizer/model` (F32) | 0,682 | 0,516 | 75,6 % |
| Total | 4,54 | 3,11 | 68,5 % |

El autor indica que `--hz` y BF16 producen el mismo audio byte a byte en 3 grabaciones comparadas.

## Requisitos de hardware

- VRAM estimada para pesos: 1996 MiB con `--hz` y 2910 MiB en BF16; hay que sumar el overhead del runtime CUDA y los búferes de audio.
- GPU recomendadas: el autor ha validado en Tesla T4 (16 GB). Por tamaño de pesos, cualquier GPU NVIDIA con 8 GB o más debería poder cargar el modelo en modo `--hz`, aunque no se han publicado pruebas en otras tarjetas.
- GPU de consumo: cabe en tarjetas NVIDIA de gama media y alta con al menos 8 GB de VRAM; no hay soporte documentado para CPU, AMD ni Apple Silicon.
- Despliegue: motor propio `amafloat-tts` (CLI) y `amafloat-serve` (servidor con API OpenAI), compilados desde fuente con `cargo build --release -p amafloat-engine --features cuda`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y los ficheros `.amaf` no cargan en `transformers` ni en `qwen-tts` sin descomprimir antes.
- Rendimiento: 1,78× tiempo real en BF16 y 1,68× con `--hz` en T4, con una petición simultánea; no hay datos de throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-AmaFloat | 1,7 B | No disponible | 10 | Apache-2.0 | `.amaf`, motor AmaFloat (CUDA) |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | No disponible | 10 | Apache-2.0 | safetensors, `transformers` / `qwen-tts` |
| Qwen3-TTS 0.6B CustomVoice | 0,6 B | No disponible | No disponible | No disponible | Usado por el autor para generar la grabación de referencia |

Frente al modelo base, la única diferencia es el formato de almacenamiento: misma arquitectura, mismos parámetros y misma salida de audio, con un 68,5 % menos de disco y un 31 % menos de VRAM, a cambio de requerir el motor AmaFloat y una GPU NVIDIA. No se dispone de datos de benchmarks de calidad para comparar con otras familias TTS.

## Limitaciones y advertencias

- Solo CUDA: no hay backend para CPU, ROCm ni Metal.
- Los ficheros `.amaf` no cargan en `transformers` ni en `qwen-tts`; hay que descomprimirlos primero con `amafloat decompress`.
- La versión 0.3.0 publicada de AmaFloat no incluye la funcionalidad de voz; es obligatorio compilar desde el código fuente con la feature `cuda`.
- Si la transcripción de referencia (`--ref-text`) no coincide exactamente con lo dicho en la grabación, el modelo puede seguir hablando sin terminar, igual que el modelo original.
- Sin `--ref-text` el parecido de la voz clonada es menor.
- No hay voces predefinidas: siempre se necesita una grabación de referencia.
- Riesgo de uso indebido en clonación de voz: el autor advierte explícitamente de clonar solo voces para las que se tenga permiso.
- Licencia Apache-2.0, igual que el modelo original; no se añaden restricciones adicionales por el cambio de formato.
- No se documentan sesgos, tasas de alucinación ni límites de longitud de texto de entrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el motor AmaFloat es un proyecto de un único autor sin historial de mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-Base-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Documentación de la parte de voz: https://github.com/AmaLS367/AmaFloat/blob/master/docs/speech.md
- Audio de referencia: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-Base-AmaFloat/resolve/main/assets/ref.wav
- Muestra en inglés: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-Base-AmaFloat/resolve/main/assets/en.wav
- Muestra en ruso: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-1.7B-Base-AmaFloat/resolve/main/assets/ru.wav
