# bboborjan/cohere-transcribe-2.0-bnb-nf4

## Resumen

`bboborjan/cohere-transcribe-2.0-bnb-nf4` es una cuantización en 4 bits (NF4) mediante bitsandbytes del modelo de reconocimiento automático del habla **CohereLabs/cohere-transcribe-2.0**, desarrollado originalmente por Cohere Labs. El repositorio no introduce cambios de arquitectura ni de tokenizadores: únicamente reempaqueta los pesos de las capas lineales en precisión de 4 bits para reducir el consumo de memoria, manteniendo intactas las capacidades de transcripción, detección de idioma, modos verbatim/clean y marcas de tiempo a nivel de palabra de 10 ms.

Su relevancia práctica es inmediata: el checkpoint bf16 original supera la VRAM disponible en GPUs de consumo pequeñas, mientras que esta versión ocupa aproximadamente 1,6 GB en disco y unos 1,5 GB en memoria, por lo que puede ejecutarse en tarjetas de 4 GB. El autor reporta pruebas en una GTX 1050 Ti (4 GB) con un pico de unos 3,4 GB de VRAM usando fragmentos de audio de 60 s, y un WER de 10,5 % idéntico al del modelo bf16 en una grabación conversacional privada en inglés de 3 minutos.

Se distribuye bajo licencia Apache 2.0, igual que el modelo base, y se carga con `transformers` estándar (`from_pretrained`) sin código personalizado, lo que facilita su integración en pipelines existentes de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `cohere_asr_v2`; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el procesador fragmenta el audio en ventanas de hasta 35 s en puntos silenciosos) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), con capas no lineales en bf16; `bnb_4bit_compute_dtype=torch.float32`, `bnb_4bit_use_double_quant=False` |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint estándar de `transformers`) |

## Arquitectura y entrenamiento

El modelo es una cuantización derivada del checkpoint `CohereLabs/cohere-transcribe-2.0`, identificado en los metadatos con la arquitectura `cohere_asr_v2` y la tarea `automatic-speech-recognition`. La información disponible no detalla la arquitectura interna (tipo de encoder/decoder, número de capas, dimensión de los estados ocultos) ni los datos de entrenamiento del modelo base (volumen de tokens, composición del corpus, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas específicas más allá de las funcionalidades observables: detección de idioma, modos de transcripción verbatim y clean, y alineamiento para marcas de tiempo a nivel de palabra con resolución de 10 ms.

La modificación introducida por este repositorio se limita a la cuantización NF4 de los pesos de las capas lineales mediante bitsandbytes 0.51.0, con `transformers` 5.27.1 y `torch` 2.8 (CUDA 12.8). Las capas no lineales (normalizaciones, embeddings y cabezas) permanecen en bf16, tal como deja bitsandbytes por defecto. La configuración de cuantización se almacena en `config.json`, por lo que no es necesario pasar un `BitsAndBytesConfig` explícito al cargar el modelo. El tokenizador de alineamiento para las marcas de tiempo se incluye en la subcarpeta `alignment_tokenizer/`.

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma en el audio de entrada.
- Modos de transcripción verbatim (fiel al habla literal) y clean (texto limpio).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms mediante `align_word_timestamps` y `return_alignment_logits=True`.
- Fragmentación automática de audio largo en ventanas de hasta 35 s en puntos de silencio mediante el procesador.
- Carga estándar con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` de `transformers`, sin código personalizado.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; se trata de un modelo específicamente orientado a ASR.

## Casos de uso

- **Transcripción en GPUs de consumo pequeño**: el checkpoint ocupa unos 1,5 GB en memoria y se ha probado con un pico de 3,4 GB de VRAM en una GTX 1050 Ti, lo que permite desplegar ASR local en equipos con 4 GB de VRAM sin depender de servicios en la nube.
- **Subtitulado y generación de transcripciones con marcas de tiempo**: las marcas de palabra a 10 ms permiten construir ficheros SRT/VTT alineados con precisión, útiles para vídeo, podcasts y accesibilidad.
- **Transcripción multilingüe de reuniones y llamadas**: con 14 idiomas soportados y detección automática de idioma, el modelo puede procesar grabaciones de equipos distribuidos; en tarjetas de 4 GB conviene alimentar el audio en fragmentos de 60 s o menos y desplazar las marcas de tiempo por el inicio de cada fragmento.
- **Procesamiento por lotes de audio archivado**: la fragmentación automática en ventanas de hasta 35 s en puntos silenciosos permite procesar grabaciones largas de forma desatendida en pipelines de transcripción masiva.
- **Integración en aplicaciones de notas de voz**: el modelo se carga con `from_pretrained` estándar y puede embeberse en servicios Python que reciben audio y devuelven texto con timestamps, sin necesidad de código de inferencia a medida.
- **Transcripción en entornos con requisitos de privacidad**: al ejecutarse en local sobre una GPU de consumo, el audio no sale del equipo, lo que resulta adecuado para datos sensibles como grabaciones clínicas o legales.
- **Punto de partida para cuantizaciones propias**: el autor documenta la `BitsAndBytesConfig` exacta para reproducir la cuantización sobre el modelo base, útil para equipos que quieran ajustar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (por ejemplo, WER sobre FLEURS o LibriSpeech) en la información disponible. El autor reporta únicamente dos mediciones cualitativas y un dato comparativo:

| Prueba | Resultado |
|---|---|
| Grabación conversacional en inglés de 3 minutos (audio privado, no publicado) | WER de 10,5 % para NF4 y para bf16 |
| Clip de dominio público de LibriVox (60 s, discurso de Gettysburg) | Transcripción correcta, 134 palabras con marcas de tiempo, pico de unos 1,9 GB de VRAM en una GPU mayor |
| GTX 1050 Ti (4 GB), fragmentos de 60 s | Pico de aproximadamente 3,4 GB de VRAM |

## Requisitos de hardware

- **VRAM estimada**: unos 1,5 GB en memoria para los pesos; pico de aproximadamente 3,4 GB de VRAM en una GTX 1050 Ti (4 GB) con fragmentos de audio de 60 s, y unos 1,9 GB de pico en una GPU mayor con un clip de 60 s.
- **GPU recomendadas**: cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM; el autor ha probado específicamente una GTX 1050 Ti. GPUs de gama alta (A100, H100, RTX 4090) pueden procesar entradas más largas por llamada.
- **Cabe en GPU de consumo**: sí, en tarjetas de 4 GB como la GTX 1050 Ti, siempre que el audio se alimente en fragmentos de 60 s o menos, una llamada por fragmento, desplazando las marcas de tiempo por el inicio de cada pieza.
- **Opciones de despliegue**: `transformers` (versión 5.27.0 o superior) con `bitsandbytes` y GPU CUDA; es necesario pasar `use_kernels=False` al cargar. No se documentan opciones para llama.cpp, Ollama, vLLM ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | VRAM mínima práctica | Idiomas | Licencia |
|---|---|---|---|---|---|
| `bboborjan/cohere-transcribe-2.0-bnb-nf4` | 4-bit NF4 (bitsandbytes) | ~1,6 GB | ~4 GB (pico 3,4 GB probado) | 14 | Apache 2.0 |
| `CohereLabs/cohere-transcribe-2.0` (bf16) | bf16 | no disponible | superior a GPUs de consumo pequeñas según el autor | 14 | Apache 2.0 |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Precisión**: el autor advierte de que la precisión puede diferir ligeramente respecto al modelo original; la única medición reportada (WER 10,5 % en una grabación privada) es idéntica a bf16, pero no hay una evaluación exhaustiva publicada.
- **Carga del tokenizador de alineamiento**: es imprescindible realizar la primera carga de `AutoProcessor.from_pretrained` en línea, aunque los ficheros ya estén en caché por una descarga previa. En modo offline con una caché de solo descarga, el procesador emite un aviso y usa silenciosamente el tokenizador principal, lo que produce marcas de tiempo incorrectas o el error "targets Tensor shouldn't contain blank index". Comprobación rápida: `len(processor.alignment_tokenizer)` debe ser 14716, no 16384.
- **Memoria con audio largo**: la VRAM crece con la cantidad de audio pasada en una sola llamada a `generate`; en tarjetas de 4 GB hay que limitar los fragmentos a 60 s o menos.
- **Dependencias**: requiere `transformers>=5.27.0`, `bitsandbytes` y una GPU CUDA; no funciona en CPU con esta configuración de cuantización.
- **Sesgos y alucinaciones**: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; deben consultarse en la model card del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado conviene revisar también las condiciones del modelo base.
- **Alcance**: es exclusivamente un modelo de ASR; no ofrece generación de texto general, tool calling ni capacidades multimodales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bboborjan/cohere-transcribe-2.0-bnb-nf4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Audio de ejemplo usado en la model card: https://huggingface.co/datasets/hf-internal-testing/dummy-audio-samples/resolve/main/fleurs_en_us_test_0346.wav
