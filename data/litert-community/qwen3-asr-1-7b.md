# litert-community/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Alibaba (familia Qwen) que combina un codificador de audio de 24 capas con un modelo de lenguaje Qwen3 de 28 capas y aproximadamente 2.040 millones de parámetros totales. Esta ficha corresponde a la conversión realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) de Google, pensada para inferencia en dispositivo y entornos edge sin depender de la nube.

El modelo recibe audio PCM a 16 kHz y devuelve texto con una estructura fija: etiqueta de idioma (`language <nombre>`) seguida de la etiqueta `asr_text` y la transcripción. Declara identificación de idioma y transcripción para 30 idiomas, además de 22 dialectos chinos, y soporta forzado de idioma mediante un mensaje de texto dentro de la misma petición.

La relevancia de esta versión radica en su empaquetado para LiteRT-LM: un único archivo ejecutable con el front-end log-mel, el codificador de audio, el modelo de lenguaje cuantizado en int8, la caché KV de 1024 tokens y el tokenizador, con gráficos de prefill/decode reescritos para GPU en la variante de 30 s. Licencia Apache 2.0 y soporte multilingüe amplio lo hacen adecuado para transcripción local en móviles y dispositivos embebidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida audio-texto: codificador de audio de 24 capas (log-mel STFT) + modelo de lenguaje Qwen3 de 28 capas |
| Parámetros totales | 2,04 B |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | Caché KV de 1024 tokens en el archivo LiteRT-LM; ventana de audio de 30 s (390 tokens de audio) o 15 s (195 tokens de audio) según archivo |
| Tipos de cuantización | LM int8 dinámico + tabla de embeddings int8; codificador de audio con pesos fp16 y cómputo fp32 |
| Idiomas soportados | 30 idiomas: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro; más 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

Tamaño del repositorio: 13,5 GB. Tamaño de los archivos individuales: 2,70 GB (variante de 15 s) y 2,69 GB (variante de 30 s).

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas propio de ASR moderno: un front-end log-mel (STFT, banco de filtros Slaney y normalización) alimenta un codificador de audio de 24 capas con proyector, que convierte la ventana de audio en un número fijo de tokens (390 para la ventana de 30 s, 195 para la de 15 s). Esos tokens de audio se insertan en la secuencia del modelo de lenguaje Qwen3 de 28 capas, que genera la respuesta en formato `language <nombre>` seguido de `asr_text` y la transcripción.

La conversión de litert-community mantiene los pesos sin cambios y reorganiza los componentes en secciones del archivo: `tf_lite_audio_encoder_hw` (637 MB), `tf_lite_prefill_decode` (LM cuantizado int8 con caché KV de 1024 tokens, 1,74 GB en la variante de 30 s y 1,75 GB en la de 15 s), `tf_lite_embedder` (tabla de embeddings int8, 313 MB), `HF_Tokenizer_Zlib` (2,1 MB) y `LlmMetadataProto` (0,9 kB). El 17 de noviembre de 2026 la variante de 30 s se sustituyó por una versión con los gráficos de prefill y decode reescritos para GPU, sin modificar ningún peso. No se dispone de información detallada sobre el corpus de entrenamiento, número de tokens de audio/vídeo texto empleados, ni sobre fases de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en 30 idiomas, incluyendo chino mandarín, cantonés (yue), inglés, español, árabe, japonés, coreano y europeos principales.
- Identificación automática de idioma en la propia salida (`language <nombre>`), con la limitación observada de devolver `language None` en algunos clips en inglés.
- Forzado de idioma mediante un mensaje de texto `language <nombre>` + etiqueta `asr_text` dentro de la misma petición, lo que evita la etapa de identificación.
- Reconocimiento de 22 dialectos chinos según la model card.
- Entrada de audio PCM a 16 kHz con ventanas de 30 s o 15 s según la variante del archivo.
- Ejecución completamente local en dispositivo (on-device / edge) mediante LiteRT-LM, sin llamadas a servicios externos.
- Una petición contiene un único clip de audio; el tiempo de codificación y prefill es constante para clips de cualquier duración dentro de la ventana.
- Respuesta de texto plano, sin capacidad documentada de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en móviles Android: el archivo `.litertlm` se integra con la Kotlin Conversation API (`litertlm-android`) y transcribe clips de hasta 15 s o 30 s en el propio dispositivo, sin enviar audio a la nube, lo que resulta adecuado para aplicaciones de notas de voz y dictado con requisitos de privacidad.
- Subtitulado de grabaciones breves en múltiples idiomas: con identificación automática de idioma y 30 idiomas cubiertos, sirve para transcribir entrevistas, mensajes de voz o clips de redes sociales sin configurar manualmente el idioma.
- Sistemas de atención al cliente en el borde: transcripción de mensajes de voz en centros de contacto o asistentes de voz locales, donde la ventana de 15 s mantiene latencia baja (ver sección de rendimiento) y el coste por petición es nulo.
- Aplicaciones de accesibilidad: dictado por voz en aplicaciones móviles para usuarios con movilidad reducida, ejecutándose en CPU en modo avión, sin necesidad de GPU ni conexión.
- Investigación en ASR multilingüe: evaluación comparativa de un modelo de 2 B parámetros con encoder de 24 capas y LM de 28 capas frente a soluciones más grandes, sobre corpus como FLEURS, para estudiar el compromiso calidad/tamaño en entornos de recursos limitados.
- Integración en dispositivos IoT o wearables con LiteRT-LM: transcripción de comandos o notas breves en hardware con memoria limitada, aprovechando la cuantización int8 del LM y el empaquetado en un único archivo.
- Procesamiento por lotes en el borde en modo offline: aplicaciones de campo (sanidad, inspección, periodismo) que graban y transcriben en local y sincronizan después el texto, evitando transmitir datos sensibles.

## Benchmarks y rendimiento

La información disponible incluye mediciones de velocidad en Galaxy S26 (SM-S942Q) y medidas de error (CER) sobre un conjunto propio descrito como clips de FLEURS, pero no se publican resultados comparativos con MMLU, HumanEval u otros benchmarks estándar. Los datos concretos son:

| Medición | Valor |
|---|---|
| Tokens de decodificación/s en GPU de Galaxy S26 (archivo de 30 s nuevo, 2026-11-17, LiteRT-LM 0.19.0, tras prefill de 512 tokens, primera de tres iteraciones) | 28,5–28,8 tokens/s |
| Tokens de decodificación/s en GPU de Galaxy S26 (archivo de 30 s anterior, misma configuración) | 25,4–26,4 tokens/s |
| CER en mandarín sobre el conjunto de evaluación (plantilla de chat del checkpoint) | 6,65 % |
| CER en japonés sobre el conjunto de evaluación (plantilla de chat del checkpoint) | 6,06 % |
| Identificación correcta de idioma en mandarín y japonés sobre el conjunto | 100 % |
| Clips en inglés etiquetados como `language None` | 1 clip en ejecución CPU, 2 en ejecución GPU |

Advertencias sobre los datos: las iteraciones posteriores de algunas ejecuciones en teléfono se vieron ralentizadas por el límite térmico de la GPU; el archivo nuevo de 30 s solo se probó con LiteRT-LM 0.19.0–0.19.2; los clips de más de 30 s no se evaluaron con ninguno de los dos archivos; en ejecuciones con la plantilla de chat del checkpoint, 8 de 50 clips en mandarín se etiquetaron como `English` aun con transcripción en chino.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de 30 s ocupa 2,69 GB y el de 15 s 2,70 GB; la sección `tf_lite_prefill_decode` consume 1,74–1,75 GB y el codificador de audio 637 MB. Los embeddings int8 suman 313 MB.
- Ejecución en móvil: validado en Galaxy S26 (SM-S942Q) con CPU de 4 hilos (LiteRT-LM 0.17.1) y con GPU (archivo de 30 s reescrito, LiteRT-LM 0.19.0–0.19.2).
- GPU de escritorio: no hay datos publicados de requisitos de VRAM ni de rendimiento en GPU de escritorio (A100, H100, RTX 4090). Como referencia de tamaño, el archivo cabe en GPUs con al menos 3 GB de memoria libre.
- Consumo de memoria en CPU: no se publica cifra exacta del pico de memoria; el empaquetado en un único archivo implica cargar las secciones indicadas.
- Opciones de despliegue: runtime LiteRT-LM (biblioteca `litert-lm-api`, `litertlm-android` con Kotlin Conversation API) y exportación de referencia desde litert-torch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 28,5–28,8 tokens/s en GPU de Galaxy S26 con el archivo de 30 s nuevo; no hay cifras de latencia extremo a extremo publicadas, salvo que la GUI de la demo muestra los tiempos de cada transcripción (no cuantificados en el texto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (LiteRT-LM, litert-community) | 2,04 B | KV 1024 tokens; audio 15 s o 30 s | 30 + 22 dialectos chinos | Apache 2.0 | `.litertlm` | Hugging Face, 1.986 descargas |
| Qwen/Qwen3-ASR-1.7B-hf | 2,04 B | No disponible | 30 + 22 dialectos chinos | No disponible | Transformers (safetensors) | Hugging Face |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: no se dispone en la información proporcionada de datos de benchmarks ni de especificaciones que permitan comparar el rendimiento con Whisper u otros sistemas ASR; la única comparación publicada es la del archivo de 30 s reescrito para GPU (28,5–28,8 tokens/s) frente al archivo anterior (25,4–26,4 tokens/s).

## Limitaciones y advertencias

- Riesgo de error en la identificación de idioma: se observaron clips en inglés etiquetados como `language None` y, con la plantilla de chat del checkpoint, 8 de 50 clips en mandarín etiquetados como `English` pese a transcripción en chino.
- Duración máxima: el archivo de 30 s codifica ventanas de 30 s y el de 15 s encadena dos ventanas para clips de entre 15,1 y 29,3 s. Los clips de más de 30 s no se probaron con ninguno de los dos archivos.
- Restricción de una sola petición por clip: el runtime rellena con ceros el resto de la ventana, por lo que la codificación y el prefill tienen coste constante independiente de la duración real del audio; clips muy cortos no reducen dicho coste.
- Contexto limitado: la caché KV del archivo es de 1024 tokens, lo que restringe transcripciones largas en una misma petición.
- Compatibilidad de runtime: el archivo de 30 s reescrito para GPU solo se probó con LiteRT-LM 0.19.0–0.19.2; versiones anteriores no se validaron con él.
- Limitaciones térmicas en móvil: las iteraciones posteriores de algunas ejecuciones en Galaxy S26 se ralentizaron por el límite térmico de la GPU.
- Otras limitaciones no documentadas: no se informa de sesgos por idioma o acento, ni de métricas WER/CER fuera de los conjuntos evaluados (mandarín, inglés y japonés), ni de comportamiento en idiomas distintos de esos tres.
- Licencia Apache 2.0 para el modelo base y la conversión, según la model card de litert-community; conviene verificar las condiciones del modelo base `Qwen/Qwen3-ASR-1.7B-hf` antes de uso comercial.
- La model card indica que el runtime ignora los mensajes de sistema de la plantilla de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
