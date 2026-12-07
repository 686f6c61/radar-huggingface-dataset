# Daniel178452/parakeet-ultra-gguf

## Resumen

Parakeet Ultra en GGUF es una conversión del modelo de reconocimiento automático del habla (ASR) Parakeet Ultra de Moondream, que a su vez es un post-entrenamiento de NVIDIA Parakeet TDT 0.6B v3. El modelo original lo desarrolló Moondream y la conversión a formato GGUF la realizó handy-computer para ejecutarse en transcribe.cpp. Esta ficha concreta (Daniel178452/parakeet-ultra-gguf) es una copia fiel del repositorio de handy-computer, con el mismo SHA-256, creada para que el proyecto surr pueda seguir descargando el modelo si el origen cambia o desaparece.

Se trata de un modelo de transcripción de voz a texto, no de un modelo generativo de lenguaje: convierte audio en texto en 25 idiomas europeos, incluido el español. Su arquitectura es FastConformer con decodificación TDT (Token-and-Duration Transducer), con 627 millones de parámetros totales, y se distribuye en una única cuantización Q8_0 de 740 MB (706 MiB). Su relevancia práctica está en que ofrece transcripción local sin GPU y sin conexión, con un rendimiento en CPU notablemente superior al de Whisper en la misma tarea.

El modelo destaca por su velocidad: 0,66 s para transcribir 10 s de audio solo con CPU (15 veces más rápido que Whisper Turbo según el autor) y 0,13 s en una RTX 3060. En portugués de Brasil reporta un WER del 12,95 % en tres conjuntos, ligeramente mejor que Whisper Large v3 (13,00 %). Incluye una pequeña cabeza de detección de voz que segmenta grabaciones largas en cortes de hasta 30 s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627.265.543 (aprox. 0,63 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 30 s (segmentación por detección de voz) |
| Tipos de cuantización | Q8_0 (única disponible en este repo) |
| Idiomas soportados | 25 idiomas europeos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY 4.0 |
| Formato de pesos | GGUF (para transcribe.cpp); el modelo base usa safetensors |
| Tamaño del repo | 0,7 GB |
| Fichero principal | parakeet-ultra-Q8_0.gguf (740 MB / 706 MiB) |
| SHA-256 | 007a59761e9258779f189df396b50d12b83bb5b79e66df4b955c230d2f2a0a59 |
| Entrada de audio | WAV mono a 16 kHz |
| Librería | transcribe.cpp |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un modelo ASR basado en FastConformer (una variante eficiente de Conformer con atención por bloques) acoplado a un decodificador TDT. El decodificador TDT predice conjuntamente el token y su duración, lo que permite emitir varios tokens por fotograma de audio y reduce el coste computacional frente a los transductores clásicos. Moondream realizó un post-entrenamiento sobre esta base para obtener Parakeet Ultra, aunque la información disponible no detalla el volumen de datos, la composición del corpus ni si se emplearon técnicas de ajuste adicionales como RLHF o DPO.

Una innovación destacable es la inclusión de una pequeña cabeza de detección de voz que corta las grabaciones largas en las pausas, generando segmentos de hasta 30 s que el modelo procesa de forma independiente. La conversión a GGUF la llevó a cabo handy-computer para transcribe.cpp, con soporte opcional de Vulkan para aceleración por GPU. Esta ficha de Daniel178452 es una copia byte a byte del repositorio original (revisión 39eeb55), verificable mediante el SHA-256 incluido en SHA256SUMS.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en 25 idiomas europeos, incluidos español, portugués, inglés, alemán, francés, italiano y ruso.
- Reconocimiento multilingüe con etiquetas de idioma específicas (pt-BR entre las variantes destacadas).
- Segmentación automática de audio largo mediante detección de voz, con cortes en pausas y segmentos de hasta 30 s.
- Ejecución local sin conexión a internet, con la garantía de que el audio no sale del equipo.
- Funcionamiento en CPU sin GPU, con aceleración opcional mediante Vulkan.
- Generación de subtítulos en formato SRT desde la CLI de surr.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Dictado por voz en el escritorio: con surr, el usuario mantiene pulsada la tecla Pausa, habla y el texto se pega en la posición del cursor. Adecuado por su baja latencia en CPU (0,66 s por cada 10 s de audio) y porque el audio no abandona el equipo.
- Transcripción de reuniones y clases: la CLI de surr acepta ficheros de audio o vídeo y genera subtítulos SRT (`surr --transcribe meeting.mp3 --provider local --model parakeet-ultra-q8_0 --language pt --output meeting.srt`). La cabeza de detección de voz segmenta grabaciones largas en cortes de hasta 30 s.
- Generación de subtítulos para vídeo: el formato SRT de salida y el soporte de 25 idiomas permiten subtitular contenido en español, portugués, inglés, alemán, francés, italiano y otras lenguas europeas sin servicios en la nube.
- Transcripción en entornos sin GPU: el modelo está pensado para equipos sin tarjeta gráfica; el autor reporta 15 veces más velocidad que Whisper Turbo en CPU, lo que lo hace viable en portátiles modestos.
- Procesamiento por lotes de archivos de audio: la CLI de transcribe.cpp (`transcribe-cli -m parakeet-ultra-Q8_0.gguf input.wav`) permite integrar la transcripción en scripts y pipelines que conviertan previamente el audio a WAV mono a 16 kHz con ffmpeg.
- Aplicaciones de privacidad y cumplimiento: al ejecutarse completamente en local, encaja en escenarios donde el audio no puede enviarse a servicios externos (sanidad, legal, administración pública).
- Subtitulado en portugués de Brasil: el modelo reporta el WER más bajo del catálogo de surr en pt-BR (12,95 %), por delante de Whisper Large v3, lo que lo hace idóneo para contenido en esa variante.

## Benchmarks y rendimiento

Datos publicados en la model card (WER: menor es mejor):

| Prueba | Resultado |
|---|---|
| pt-BR, media de tres conjuntos (surr, 2026-11) | 12,95 % WER |
| Comparación con Whisper Large v3 (pt-BR) | 13,00 % WER |
| Comparación con Whisper Turbo (pt-BR) | 13,51 % WER |
| FLEURS en portugués, Parakeet Ultra | 3,96 % WER |
| FLEURS en portugués, Parakeet v3 original | 4,65 % WER |

Rendimiento de velocidad reportado por el autor:

| Escenario | Tiempo para 10 s de audio |
|---|---|
| Solo CPU | 0,66 s (15 veces más rápido que Whisper Turbo) |
| RTX 3060 | 0,13 s |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Q8_0 ocupa 740 MB en disco; en ejecución cabe holgadamente en GPUs con 2 GB o más. En CPU no requiere VRAM.
- GPU recomendadas: RTX 3060 (0,13 s por 10 s de audio según el autor); cualquier GPU compatible con Vulkan para la compilación con `-DTRANSCRIBE_VULKAN=ON`.
- Cabe en cualquier GPU de consumo actual y también funciona sin GPU alguna, que es su caso de uso principal.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), surr (aplicación de escritorio con integración en Kubuntu mediante paquete `.deb`). No está pensado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: 0,66 s por 10 s de audio en CPU y 0,13 s en RTX 3060. El modelo procesa segmentos de hasta 30 s.
- Requiere audio de entrada en WAV mono a 16 kHz; la conversión desde MP3 u otros formatos se hace con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER pt-BR | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Ultra (este) | 0,63 B | 25 europeos | 12,95 % | CC-BY 4.0 | GGUF (transcribe.cpp) |
| Whisper Large v3 | no disponible en la información | multilingüe amplio | 13,00 % | no disponible en la información | no disponible en la información |
| Whisper Turbo | no disponible en la información | multilingüe amplio | 13,51 % | no disponible en la información | no disponible en la información |
| Parakeet TDT 0.6B v3 (original) | 0,6 B | no disponible en la información | 4,65 % en FLEURS pt (frente a 3,96 % de Ultra) | no disponible en la información | no disponible en la información |

Los datos de Whisper proceden de las mediciones de surr citadas en la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no programa y no admite tool calling ni agentes.
- Solo cubre 25 idiomas europeos; no soporta lenguas asiáticas, africanas ni americanas fuera de las listadas.
- Los segmentos de audio se limitan a 30 s; grabaciones más largas dependen de la segmentación por detección de voz, que puede fallar en audio con ruido o sin pausas claras.
- Riesgo de errores de transcripción en audio con acento marcado, ruido de fondo, solapamiento de hablantes o vocabulario especializado; el WER del 12,95 % en pt-BR implica aproximadamente una palabra errónea de cada ocho.
- Licencia CC-BY 4.0: permite uso comercial con atribución obligatoria a los autores originales (Moondream, NVIDIA y handy-computer por la conversión).
- Esta ficha es una copia no oficial; conviene verificar el SHA-256 con `sha256sum -c SHA256SUMS` tras la descarga.
- Solo se distribuye la cuantización Q8_0; no hay variantes menores que reduzcan aún más el consumo.
- El formato GGUF es específico de transcribe.cpp; NeMo y Photon requieren otros formatos.
- No se han documentado en la información disponible sesgos específicos del modelo más allá de los inherentes a los datos de entrenamiento de NVIDIA y Moondream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/parakeet-ultra-gguf
- Modelo original de Moondream: https://huggingface.co/moondream/parakeet-ultra
- Repositorio original GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-ultra-gguf
- Proyecto surr: https://github.com/DanielFreitasDev/surr
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Model card en portugués de Brasil: https://huggingface.co/Daniel178452/parakeet-ultra-gguf/blob/main/README.pt-BR.md
- Licencia CC-BY 4.0: https://huggingface.co/Daniel178452/parakeet-ultra-gguf/blob/main/LICENSE
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper Conformer (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper TDT (arXiv:2509.14128): https://arxiv.org/abs/2509.14128
