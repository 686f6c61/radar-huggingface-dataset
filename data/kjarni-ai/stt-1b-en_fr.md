# kjarni-ai/stt-1b-en_fr

## Resumen

kjarni-ai/stt-1b-en_fr es una redistribucion sin modificaciones del modelo Kyutai stt-1b-en_fr, un sistema de reconocimiento automatico del habla (ASR) en streaming para ingles y frances desarrollado originalmente por Kyutai. El repositorio lo publica kjarni-ai para que el modelo se ejecute localmente a traves de Kjarni, una libreria nativa que no requiere Python, PyTorch ni CUDA en tiempo de ejecucion. El modelo pesa aproximadamente 2,4 GB y se descarga en el primer uso.

Tecnicamente es un modelo de unos 989 millones de parametros (989.204.480 segun los pesos en safetensors) basado en la arquitectura de delayed streams modeling de Kyutai, disenada especificamente para transcripcion en tiempo real: emite cada palabra aproximadamente medio segundo despues de ser pronunciada, junto con su marca temporal de inicio. Esta orientacion al streaming lo diferencia de los ASR clasicos por lotes y lo hace adecuado para subtitulado en vivo, transcripcion de microfono y pipelines de audio de baja latencia.

La relevancia actual del repositorio no esta en el modelo en si (que es identico al original de Kyutai), sino en la via de despliegue: Kjarni ofrece bindings nativos en Python, Rust, C#, C++, Go y linea de comandos, con soporte de GPU mediante Vulkan, Metal o DirectX 12, lo que permite ejecutarlo en GPUs de NVIDIA, AMD, Intel y Apple sin CUDA. La licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Delayed streams modeling (Kyutai), modelo de speech a texto en streaming |
| Parametros totales | 989.204.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,4 GB |
| Modelo base | kyutai/stt-1b-en_fr |
| Libreria de despliegue | kjarni |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea la tecnica de delayed streams modeling desarrollada por Kyutai, orientada a la transcripcion en streaming. En lugar de procesar el audio completo por lotes, el modelo consume el flujo de audio de forma continua y genera cada palabra con una latencia de aproximadamente medio segundo respecto al momento en que se pronuncia, anadiendo la marca temporal de inicio de cada palabra. Esta caracteristica permite construir subtitulos SRT/VTT con segmentos alineados al inicio real de la primera palabra de cada segmento.

No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio es una copia byte a byte del modelo original de Kyutai (la model card indica explicitamente que "every file here is byte for byte the same"), por lo que cualquier detalle de entrenamiento debe consultarse en la model card y el paper originales de Kyutai (arXiv:2410.00037). El modelo detecta automaticamente si el audio esta en ingles o frances, aunque no informa de cual ha detectado.

## Capacidades

- Transcripcion de voz a texto en ingles y frances desde un unico modelo, sin necesidad de indicar el idioma de antemano.
- Transcripcion en streaming con latencia de aproximadamente 0,5 segundos por palabra.
- Marcas temporales por palabra y generacion de subtitulos en formato SRT y VTT.
- Transcripcion en vivo desde microfono (comando `kjarni listen` y API `live` en los distintos lenguajes).
- Lectura de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Acepta el parametro de idioma (`en` o `fr`) y rechaza cualquier otro idioma, asi como la traduccion.
- Ejecucion en GPU mediante Vulkan, Metal o DirectX 12 (NVIDIA, AMD, Intel y Apple), sin CUDA.
- Bindings nativos en Python, Rust, C#, C++ (C++23) y Go, ademas de CLI y servidor WebSocket (`/v1/audio/live` en `kjarni serve`).
- No soporta tool calling, agentes ni vision; es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado en vivo de reuniones y videoconferencias: el modelo emite cada palabra con su marca temporal, lo que permite generar subtitulos SRT/VTT alineados con el audio en tiempo real en entornos en ingles o frances.
- Transcripcion de microfono en aplicaciones de escritorio: mediante `transcriber.live(rate)` en Python o `kjarni listen` en CLI, se puede integrar dictado o toma de notas en vivo sin depender de servicios en la nube.
- Generacion de subtitulos para contenido audiovisual: el comando `kjarni transcribe --format srt` produce archivos de subtitulos directamente desde MP4, M4A o MP3, sin ffmpeg ni pasos intermedios.
- Transcripcion offline en entornos sin conectividad o con requisitos de privacidad: al ejecutarse localmente con la libreria Kjarni, el audio no sale del dispositivo, lo que encaja en sectores regulados (sanidad, legal, administracion publica).
- Pipelines de accesibilidad en aplicaciones web o moviles: el servidor WebSocket `/v1/audio/live` de `kjarni serve` permite enviar audio en streaming desde un cliente y recibir transcripcion en tiempo real.
- Procesamiento por lotes de archivos de audio en servidores sin GPU NVIDIA: gracias al soporte de Vulkan, Metal y DirectX 12, se puede desplegar en hardware AMD, Intel o Apple sin CUDA.
- Integracion en aplicaciones nativas en Rust, C++, C# o Go: los bindings permiten incorporar ASR en streaming directamente en el codigo de la aplicacion, sin runtime de Python ni PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,4 GB en safetensors, por lo que la inferencia en precision original requiere del orden de 2-3 GB de memoria, aunque el dato exacto no se confirma en la documentacion.
- GPU recomendadas: no se especifican modelos concretos. La documentacion indica que se puede usar cualquier GPU compatible con Vulkan, Metal o DirectX 12, incluyendo NVIDIA, AMD, Intel y Apple.
- Cabe en GPU de consumo: si, segun el tamano del modelo (aproximadamente 1B de parametros y 2,4 GB de pesos), aunque no se confirma una lista concreta de GPUs de consumo validadas.
- Opciones de despliegue: libreria Kjarni (Python, Rust, C#, C++, Go), CLI (`kjarni transcribe`, `kjarni listen`) y servidor con WebSocket (`kjarni serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de aproximadamente 0,5 segundos por palabra en streaming; no se proporcionan cifras de throughput ni de RTF (real-time factor).
- Para transcripcion en vivo desde Python, la documentacion recomienda GPU para mantener el ritmo del hablante.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Despliegue |
|---|---|---|---|---|---|
| kjarni-ai/stt-1b-en_fr | 989 M | en, fr | Si (~0,5 s/palabra) | CC-BY-4.0 | Kjarni (nativo, sin CUDA) |
| kyutai/stt-1b-en_fr (original) | 989 M | en, fr | Si | CC-BY-4.0 | Python/PyTorch (referencia) |
| Whisper large-v3 | no disponible en esta ficha | multilingue | No nativo (por lotes) | MIT (modelo original) | whisper.cpp, faster-whisper, etc. |

La comparacion con Whisper se ofrece solo como referencia de categoria; no se dispone de datos de benchmarks en la informacion proporcionada para contrastar rendimiento entre ambos. El modelo original de Kyutai y esta redistribucion son identicos en pesos; la diferencia esta en la via de ejecucion.

## Limitaciones y advertencias

- Solo soporta ingles y frances; cualquier otro idioma se rechaza, al igual que la traduccion.
- El modelo no informa del idioma detectado, solo transcribe.
- Es un modelo exclusivamente ASR: no genera texto libre, no hace razonamiento, no soporta tool calling ni vision.
- Riesgo de alucinacion en audio con ruido, acentos marcados o solapamiento de voces; no se documentan tasas de error en la informacion disponible.
- No se han publicado datos de sesgos en la documentacion proporcionada.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar a Kyutai y respetar los terminos de la licencia.
- El repositorio es una copia sin cambios del modelo original; cualquier limitacion del modelo de Kyutai aplica igualmente aqui.
- En transcripcion en vivo desde Python se recomienda GPU para evitar retrasos respecto al hablante.
- No se especifican requisitos minimos de hardware ni cuantizaciones soportadas, lo que dificulta planificar despliegues en entornos con recursos muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/stt-1b-en_fr
- Modelo base original: https://huggingface.co/kyutai/stt-1b-en_fr
- Kyutai: https://kyutai.org
- Kjarni: https://kjarni.ai
- Paper de referencia (arXiv:2410.00037): https://arxiv.org/abs/2410.00037
- Repositorio delayed-streams-modeling: https://github.com/kyutai-labs/delayed-streams-modeling
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de transcripcion en vivo en Python: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-live-transcription
- Audio de ejemplo en frances: https://raw.githubusercontent.com/kyutai-labs/delayed-streams-modeling/main/audio/sample_fr_hibiki_crepes.mp3
- Audio de ejemplo en ingles: https://raw.githubusercontent.com/kyutai-labs/delayed-streams-modeling/main/audio/bria.mp3
