# kjarni-ai/stt-2.6b-en

## Resumen

`kjarni-ai/stt-2.6b-en` es un modelo de reconocimiento automático del habla (ASR) en inglés, publicado por kjarni-ai como réplica sin cambios del `kyutai/stt-2.6b-en` de Kyutai, empaquetada para ejecutarse localmente mediante la librería nativa Kjarni (Rust, C++, C#, Go, Python y CLI) sin runtime de Python, PyTorch ni CUDA. Su rasgo diferencial es el streaming nativo: emite cada palabra aproximadamente 2,5 segundos después de ser pronunciada, junto con su marca de tiempo de inicio, lo que permite transcripción en directo desde micrófono y generación de subtítulos SRT/VTT alineados a nivel de palabra.

El modelo tiene 2.617.118.720 parámetros (2,6 B) y un repositorio de 5,6 GB en formato safetensors. Está especializado exclusivamente en inglés (`language: en`), rechaza cualquier otro idioma y no realiza traducción. La distinción frente a la variante de 1B del propio Kyutai es el tamaño (mayor precisión potencial) y la capacidad multilingüe ausente: el 1B cubre inglés y francés y responde antes.

Su relevancia práctica radica en el despliegue: al distribuirse mediante una librería Rust con backend GPU vía Vulkan, Metal o DirectX 12, funciona en GPUs de AMD, Intel y Apple además de NVIDIA sin CUDA, y ofrece transcripción por lotes, en directo (`kjarni listen`) y un endpoint WebSocket (`/v1/audio/live`) en `kjarni serve`. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento del habla con decodificación por flujos retrasados (delayed streams modeling); arquitectura de red concreta no disponible |
| Parametros totales | 2.617.118.720 (2,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | inglés (`en`); cualquier otro idioma se rechaza |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repositorio de 5,6 GB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia de decodificación por flujos retrasados (delayed streams modeling) de Kyutai, referenciada con el identificador arXiv 2410.00037. Esta formulación trata la transcripción como un flujo de salida que puede emitirse de forma incremental con una latencia fija aproximada de 2,5 segundos entre la emisión de cada palabra y su pronunciación, con marcas de tiempo por palabra. El modelo devuelve el texto y el instante de inicio de cada palabra, lo que permite construir subtítulos con segmentos alineados al comienzo de la primera palabra.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales en la información proporcionada. Se sabe que esta publicación es una réplica sin modificaciones del `kyutai/stt-2.6b-en` original y que requiere Kjarni 0.9.7 o superior; no consta reentrenamiento ni ajuste fino en esta versión.

## Capacidades

- Transcripción de voz a texto en inglés con salida de texto plano y marcas de tiempo por palabra.
- Streaming con latencia aproximada de 2,5 s por palabra: transcripción en directo desde micrófono (`kjarni listen`, `transcriber.live(rate)`).
- Generación de subtítulos SRT y VTT con segmentos alineados al inicio de la primera palabra (`--format srt`, `to_srt()`, `to_vtt()`).
- Entrada de audio en WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin dependencia de ffmpeg.
- Entrada en directo por bloques a cualquier frecuencia de muestreo, devolviendo cada palabra con su tiempo de inicio.
- Aceleración en GPU mediante Vulkan, Metal o DirectX 12, compatible con GPUs AMD, Intel, Apple y NVIDIA sin CUDA.
- Endpoint WebSocket `/v1/audio/live` en `kjarni serve`.
- Enlaces nativos desde Python, Rust, C# (C++23) y Go, más CLI.
- No soporta otros idiomas ni traducción: `language="en"` se acepta y cualquier otro valor se rechaza.
- No consta soporte de tool calling, function calling, agentes, visión, audio generativo, ni modo de razonamiento.

## Casos de uso

- Transcripción de audio por lotes en servidor: `kjarni transcribe -m kyutai-stt-2.6b-en archivo.mp3` procesa archivos MP3, FLAC, M4A o MP4 sin ffmpeg, con 5,6 GB de pesos que caben en una única GPU de gama profesional; útil para volcados de reuniones, podcasts o grabaciones de soporte.
- Subtitulado de vídeo: la salida `--format srt` o `vtt` genera subtítulos cuyos segmentos arrancan en el inicio de la primera palabra, lo que reduce el trabajo manual de sincronización cuando la sincronización por palabra es el requisito dominante.
- Atención al cliente por voz con transcripción en directo: el modo `kjarni listen` o `transcriber.live(rate)` transcribe un flujo de micrófono con ~2,5 s de retraso y entrega marcas de tiempo, suficiente para paneles de agente que muestran la conversación y para su posterior anomalía.
- Dictado y toma de notas en inglés: la API `Transcriber.live(rate)` acepta bloques en cualquier rate y devuelve palabras individuales con su tiempo de inicio; adecuado para aplicaciones de escritorio en Windows o Linux con GPU integrada (Vulkan/DirectX 12).
- Transcripción de llamadas y grabaciones en pipelines de automatización: la librería se enlaza desde Rust, C++, C#, Go o Python, de modo que el procesado se integra en el propio servicio sin levantar un runtime de Python ni una pila CUDA.
- Transcripción offline en dispositivos sin internet: el modelo se descarga una vez y opera localmente; el soporte de GPU vía Vulkan/Metal/DirectX 12 permite desplegar en equipos con GPU AMD o Intel donde CUDA no está disponible.
- Servicio centralizado de transcripción: `kjarni serve` expone `/v1/audio/live` como WebSocket, de modo que varios clientes pueden enviar audio en streaming y recibir palabras con marca de tiempo desde una única instancia.
- Análisis de audio en procesos embebidos: al exponerse como `kjarni_ffi` con cabecera C++23, el modelo puede incorporarse a aplicaciones nativas que necesitan transcripción sin dependencias de ecosistema Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única cifra de rendimiento documentada es operativa: un clip de 45 segundos (`bria.mp3`) se transcribió en 32 s en una RTX A2000 (incluida la carga) y en 113 s en CPU, según la model card.

## Requisitos de hardware

- Peso del modelo: 5,6 GB en safetensors; el repositorio se descarga completo en el primer uso.
- Inferencia por GPU: la model card indica que la entrada en directo necesita GPU para mantener el ritmo del hablante; no se especifica VRAM mínima.
- Aceleración GPU sin CUDA: Vulkan, Metal o DirectX 12, por lo que funcionan AMD, Intel y Apple además de NVIDIA.
- Cabe en GPUs de consumo, aunque la model card no detalla modelos concretos; el dato disponible es la RTX A2000 (6 GB de VRAM nominal) que procesó 45 s de audio en 32 s.
- Despliegue: CLI `kjarni transcribe` y `kjarni listen`, librerías Python (`pip install kjarni`), Rust (`cargo add kjarni`), C# (`dotnet add package Kjarni`), Go (`github.com/kjarni-ai/kjarni-go`), C++ (`kjarni_ffi`) y servidor `kjarni serve` con WebSocket `/v1/audio/live`.
- Latencia: ~2,5 s por palabra en streaming en condiciones normales; 113 s en CPU para 45 s de audio.
- Throughput: no disponible; la model card solo aporta los tiempos del ejemplo de 45 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kjarni-ai/stt-2.6b-en | 2,6 B | en | no disponible | ~2,5 s por palabra | CC BY 4.0 | Librería Kjarni, safetensors |
| kjarni-ai/stt-1b-en_fr | ~1 B (deducido del nombre) | en, fr | no disponible | "responde antes" que el 2.6B (texto de la model card) | no disponible | Librería Kjarni |
| kyutai/stt-2.6b-en | 2,6 B | en | no disponible | ~2,5 s por palabra | CC BY 4.0 (según esta model card, procede del original) | Hugging Face, código Kyutai |

Las tres entradas comparten origen Kyutai; la diferencia entre la publicación de kjarni-ai y el modelo original es el empaquetado (librería nativa Kjarni frente a pesos y código Python de Kyutai). No se dispone de resultados de benchmarks que permitan comparar la precisión entre las variantes.

## Limitaciones y advertencias

- Solo inglés: cualquier solicitud con otro idioma, incluida la detección automática, se rechaza; no hay traducción.
- Región indicada en los metadatos: `us`; el idioma y el sesgo de dominio de los datos de entrenamiento originales no se detallan en la información proporcionada.
- Riesgo de alucinación o errores de transcripción: no hay benchmarks publicados que cuantifiquen la tasa de error por palabra; la model card no reporta WER.
- La entrada en directo exige GPU para seguir el ritmo del hablante; en CPU el ejemplo de 45 s tardó 113 s, muy por encima en tiempo real.
- El primer uso descarga 5,6 GB; en entornos con ancho de banda restringido o sin red esto bloquea la puesta en marcha.
- Requiere Kjarni 0.9.7 o superior; no se distribuye como pipeline estándar de Hugging Face (`transformers`) para `automatic-speech-recognition`.
- Licencia CC BY 4.0: el uso comercial es viable, pero exige atribución adecuada al autor y al modelo base.
- El número de descargas y de "likes" es 0 en los metadatos, y la ficha se creó el 24 de diciembre de 2026: no hay evidencia pública aún de adopción ni de validación comunitaria.
- No consta que el modelo soporte detección de hablantes (diarización), separación de fuentes ni puntuación o normalización avanzada; la salida es texto transcrito con marcas de tiempo.
- Los modelos de ASR del habla inglés presentan sesgos de acento y dominio según los datos de entrenamiento, que no se han documentado aquí.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/kjarni-ai/stt-2.6b-en
- Modelo base en Hugging Face: https://huggingface.co/kyutai/stt-2.6b-en
- Variante 1B de kjarni-ai (en/fr): https://huggingface.co/kjarni-ai/stt-1b-en_fr
- Guía del blog de Kjarni: https://kjarni.ai/blog/kyutai-stt-without-pytorch/
- Web de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases con cabeceras y librerías: https://github.com/kjarni-ai/kjarni/releases/latest
- Repositorio de ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Repositorio de Kyutai (delayed streams modeling): https://github.com/kyutai-labs/delayed-streams-modeling
- Audio de ejemplo (bria.mp3): https://raw.githubusercontent.com/kyutai-labs/delayed-streams-modeling/main/audio/bria.mp3
- Web de Kyutai: https://kyutai.org
- Referencia de trabajo citado en los tags: arXiv 2410.00037
