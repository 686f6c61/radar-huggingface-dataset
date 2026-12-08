# ghostwriter-app/moonshine-base-ko-gguf

## Resumen

moonshine-base-ko-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-base-ko, un fine-tune del modelo Moonshine base de Useful Sensors especializado en coreano. Lo publica el usuario ghostwriter-app (los binarios apuntan al repositorio handy-computer) para su uso con transcribe.cpp, una implementación en C++ pensada para inferencia local eficiente. Se trata de un encoder-decoder transformer de unos 61,5 millones de parámetros que consume audio PCM crudo a 16 kHz y emite únicamente la transcripción en coreano.

La relevancia de esta ficha reside en su perfil de despliegue: con solo 77 MB en cuantización Q8_0 y un CER del 8,12 % en FLEURS coreano, es un candidato realista para transcripción en dispositivos de borde, CPUs y portátiles sin GPU dedicada. La arquitectura evita por completo el preprocesado STFT y los bancos de filtros mel, procesando la onda directamente mediante un stem convolucional de tres capas Conv1d, lo que simplifica el pipeline y reduce dependencias.

El modelo es monolingüe (solo coreano), no traduce, no detecta idioma y no genera marcas de tiempo. Su licencia, Moonshine AI Community License, restringe el uso comercial a organizaciones con menos de un millón de dólares de ingresos anuales y requiere registro previo con Moonshine AI, un caveat crítico para cualquier adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine), stem Conv1d de 3 capas sobre PCM crudo, sin STFT ni mel |
| Parametros totales | 61.513.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (max_length de generación: 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Moonshine AI Community License (other) |
| Formato de pesos | GGUF (transcribe.cpp); original en safetensors vía Transformers |
| Entrada de audio | PCM crudo a 16 kHz, mono |
| Tareas | ASR (transcripción), sin traducción, sin detección de idioma, sin timestamps |
| Streaming | No |
| Tamano del repo | 0.5 GB |
| Libreria | transcribe.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine original: un encoder-decoder transformer de 62 millones de parámetros aproximadamente. La innovación central de Moonshine frente a Whisper es que el encoder consume directamente PCM crudo a 16 kHz a través de un stem de tres capas Conv1d, eliminando el cálculo de STFT y del banco de filtros mel. Esto reduce el coste computacional de preprocesado y hace que el modelo escale mejor con la duración del audio, ya que el coste de atención crece de forma más contenida que en arquitecturas con ventanas fijas tipo Whisper.

Este repositorio concreto es una conversión de pesos, no un entrenamiento nuevo: se portó desde el commit fff6035 de UsefulSensors/moonshine-base-ko (fijado el 2026-05-12) y se validó contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp. No se dispone de información sobre el dataset de fine-tune coreano, el número de tokens de entrenamiento ni si hubo RLHF o DPO; la model card original remite al paper de Moonshine (arXiv:2410.15608) para los detalles de entrenamiento. La decodificación se realiza con ajustes greedy (num_beams=1, max_length=192), coincidiendo con la generation_config upstream.

## Capacidades

- Transcripción de voz a texto en coreano a partir de audio PCM mono a 16 kHz.
- Procesamiento de audio crudo sin preprocesado STFT ni mel filterbank, gracias al stem Conv1d.
- Generación de transcripción únicamente (transcript-only), sin salida estructurada adicional.
- No soporta traducción a otros idiomas.
- No soporta detección automática de idioma.
- No genera marcas de tiempo (timestamps: none).
- No soporta streaming (streaming: false).
- No dispone de tool calling ni function calling.
- No está diseñado para razonamiento multi-step ni uso como agente.
- Capacidad monolingüe: solo coreano.

## Casos de uso

- Transcripción de reuniones y notas de voz en coreano: el modelo convierte grabaciones mono a 16 kHz en texto con un CER del 8,12 % en Q8_0, adecuado para actas internas donde no se exige transcripción perfecta.
- Subtitulado offline de contenido audiovisual coreano: se extrae el audio con ffmpeg a 16 kHz mono y se transcribe por segmentos; al no generar timestamps, el alineado temporal debe hacerse con una herramienta externa.
- Asistentes de voz embebidos en dispositivos de borde: con 77 MB en Q8_0 y ejecución en CPU (RTF 11,22 en Ryzen 4750U), cabe en hardware con recursos limitados sin GPU dedicada.
- Indexación y búsqueda de archivos de audio coreanos: transcripción por lotes de un archivo de grabaciones para construir un índice de texto searchable, aprovechando el bajo coste por minuto en CPU.
- Accesibilidad para hablantes de coreano: generación de transcripciones en vivo o diferidas de clases, charlas o eventos para personas con discapacidad auditiva, con la salvedad de que no hay streaming nativo.
- Preprocesado de datos para pipelines de NLP en coreano: convertir corpus de audio en texto para entrenar o evaluar otros modelos (clasificación, resumen, traducción posterior con otro modelo).
- Transcripción en portátiles con Metal o Vulkan: RTF 43,08 en M4 Max con Metal y 17,47 en Ryzen 4750U con Vulkan, lo que permite procesar audio más rápido que en tiempo real en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| CER FLEURS ko (382 utterances) | 8,00 % | 8,00 % | 8,12 % |
| Tamano del fichero | 248 MB | 132 MB | 77 MB |

| Entorno | Backend | RTF (real-time factor) |
|---|---|---:|
| Apple M4 Max | CPU | 49,89 |
| Apple M4 Max | Metal | 43,08 |
| AMD Ryzen 4750U | CPU | 11,22 |
| AMD Ryzen 4750U | Vulkan | 17,47 |

Referencia Transformers F32 (MoonshineForConditionalGeneration, fp32 en MPS) sobre el mismo manifiesto: 8,19 % CER. Los valores C++ F32/F16 coinciden con la referencia dentro del ruido del intervalo de confianza bootstrap; Q8_0 introduce una deriva adicional típicamente inferior a 0,1 puntos porcentuales respecto a F16. Los RTF indican cuántas veces más rápido que el tiempo real se procesa el audio (valores más altos son mejores).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en Q8_0 el modelo pesa 77 MB y en F32 248 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no son necesarias; el modelo está pensado para CPU. Se ha validado en Apple M4 Max (Metal) y AMD Ryzen 4750U (Vulkan).
- Cabe en cualquier GPU de consumo, incluida una RTX 4090 o incluso iGPU, aunque el modo CPU es el escenario principal.
- Opciones de despliegue: transcribe.cpp (compilación con CMake, binario transcribe-cli). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 11,22 (CPU Ryzen 4750U) a 49,89 (CPU M4 Max); con Metal 43,08 y con Vulkan 17,47. En todos los casos se procesa audio más rápido que en tiempo real.
- Entrada requerida: WAV mono a 16 kHz; para otras fuentes hay que convertir previamente con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/audio | Licencia | Formato |
|---|---|---|---|---|---|
| moonshine-base-ko-gguf | 61,5 M | Solo coreano | PCM 16 kHz, sin streaming | Moonshine Community (uso comercial restringido) | GGUF |
| Whisper base | ~74 M | Multilingüe | Ventanas de 30 s, timestamps | MIT | safetensors, GGUF, etc. |
| Whisper small | ~244 M | Multilingüe | Ventanas de 30 s, timestamps | MIT | safetensors, GGUF, etc. |
| Moonshine base (inglés) | 62 M | Solo inglés | PCM 16 kHz | MIT | safetensors |

La comparación con Whisper base y small es la más directa por tamaño y tarea, aunque no se dispone de CER comparable en FLEURS coreano para esos modelos en la información proporcionada. Moonshine base en inglés comparte arquitectura y tamaño pero está licenciado bajo MIT, a diferencia de este fine-tune coreano.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe coreano; no traduce ni detecta idioma.
- Sin marcas de tiempo: no apto para subtitulado que requiera alineación temporal sin herramientas externas.
- Sin streaming: no puede usarse para transcripción en vivo continua sin segmentar el audio.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico, habitual en modelos ASR de este tamaño; el CER del 8,12 % en FLEURS implica un margen de error no trivial.
- Sesgos potenciales heredados de los datos de entrenamiento de Moonshine y del fine-tune coreano; no se documentan en la información disponible.
- Licencia restrictiva: uso comercial limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares y sujeto a registro previo con Moonshine AI; no es apta para uso comercial sin revisar los términos.
- Requiere audio mono a 16 kHz; otras frecuencias o canales deben convertirse previamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- Dependencia de transcribe.cpp como única librería declarada; no se confirma compatibilidad con otros runners GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-base-ko-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
- Commit upstream fff6035: https://huggingface.co/UsefulSensors/moonshine-base-ko/commit/fff6035
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- transcribe.cpp commit 90bf720: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentación de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Paper Moonshine: https://arxiv.org/abs/2410.15608
- Paper Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Blog de Moonshine: https://petewarden.com/2024/10/21/introducing-moonshine-the-new-state-of-the-art-for-speech-to-text/
- Instalación de Moonshine: https://github.com/usefulsensors/moonshine/blob/main/README.md
- Licencia Moonshine: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Podcast de Moonshine: https://notebooklm.google.com/notebook/d787d6c2-7d7b-478c-b7d5-a0be4c74ae19/audio
