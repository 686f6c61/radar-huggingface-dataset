# kjarni-ai/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache 2.0. El repositorio kjarni-ai/Qwen3-ASR-0.6B es un rehosting sin modificaciones del modelo original (los pesos son identicos byte a byte a la revision `7f1569a48a89f3e3f4dc3a5c9d28bddd903bc76c` de Qwen/Qwen3-ASR-0.6B-hf), empaquetado para ejecutarse con la libreria nativa Kjarni sin necesidad de Python, PyTorch, vLLM ni CUDA.

El modelo combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripcion, sumando aproximadamente 782 millones de parametros (0,8B). Transcribe 30 idiomas, incluidos arabe, cantonés, chino, ingles, espanol, frances, aleman, japones, coreano y vietnamita, ademas de 22 dialectos chinos, y es capaz de identificar el idioma detectado en el audio. No traduce: solo transcribe.

Su relevancia practica reside en la ejecucion totalmente local y offline a traves de Kjarni, que expone el modelo mediante bindings en Python, Rust, C#, C++, Go y linea de comandos, con soporte de aceleracion por GPU a traves de Vulkan, Metal o DirectX 12 (sin CUDA). El tamano del repositorio es de 1,6 GB y el modelo se descarga en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (generacion de transcripcion) |
| Parametros totales | 782.426.112 (aprox. 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi (30 idiomas) + 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos componentes: un codificador de audio que procesa la senal acustica y un modelo de lenguaje Qwen3 que genera el texto de la transcripcion de forma autorregresiva. Esta estructura permite que el modelo no solo transcriba, sino que tambien identifique y nombre el idioma detectado en la entrada de audio.

La model card del rehosting no incluye detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esa informacion se remite a la model card original de Qwen y al repositorio QwenLM/Qwen3-ASR. El modelo esta disenado para procesar audio en fragmentos de hasta un minuto, cortados en los puntos de menor energia sonora; cuando se activan marcas de tiempo, los fragmentos se limitan a 15 segundos y cada uno constituye un segmento.

## Capacidades

- Transcripcion de voz a texto en 30 idiomas y 22 dialectos chinos.
- Deteccion automatica del idioma del audio, con la posibilidad de fijarlo manualmente mediante el parametro `language`.
- Generacion de subtitulos en formato SRT desde la linea de comandos.
- Lectura de formatos WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Procesamiento de grabaciones largas mediante segmentacion en fragmentos de hasta un minuto.
- Ejecucion totalmente offline y local, sin dependencias de Python, PyTorch, vLLM ni CUDA.
- Aceleracion por GPU mediante Vulkan, Metal o DirectX 12 (compatible con GPU AMD, Intel, Apple y NVIDIA).
- API disponible en Python, Rust, C#, C++ (C++23) y Go, ademas de interfaz de linea de comandos.
- No realiza traduccion: unicamente transcribe en el idioma original del audio.

## Casos de uso

- Subtitulado automatico de video: el modelo puede transcribir pistas de audio y generar ficheros SRT directamente con `kjarni transcribe --format srt`, adecuado para creadores de contenido que necesitan subtitulos en varios idiomas sin servicios en la nube.
- Transcripcion de reuniones y entrevistas: gracias a la segmentacion de grabaciones largas en fragmentos de hasta un minuto, permite procesar sesiones extensas de forma local, manteniendo la confidencialidad del contenido al no enviar audio a servidores externos.
- Aplicaciones de escritorio multiplataforma: al ofrecer bindings en C#, C++ y Go, el modelo se integra en herramientas nativas de Windows, Linux y macOS sin requerir un runtime de Python.
- Procesamiento por lotes en servidores sin GPU NVIDIA: el soporte de Vulkan y DirectX 12 permite aprovechar GPU AMD o Intel, ampliando las opciones de infraestructura frente a soluciones dependientes de CUDA.
- Sistemas de dictado y accesibilidad: la deteccion automatica de idioma y la transcripcion en 30 lenguas lo hacen util para herramientas de voz a texto destinadas a usuarios multilingues.
- Analisis de contenido audiovisual en archivos MP4/M4A: la lectura directa de estos formatos sin ffmpeg simplifica pipelines de extraccion de transcripciones a partir de videos ya codificados.
- Digitalizacion de archivos de audio historicos o de campo: la ejecucion offline permite procesar material sensible en entornos aislados, como laboratorios o instituciones con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del rehosting remite a la model card original de Qwen y al repositorio QwenLM/Qwen3-ASR para datos de evaluacion.

Como referencia de rendimiento operativo, la model card indica que en una NVIDIA RTX A2000 un clip de 15 segundos se transcribe en aproximadamente un segundo, frente a unos cuatro segundos en una CPU Intel Core i7-13700.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo pesa aproximadamente 1,6 GB en formato safetensors, por lo que la huella en memoria es reducida y cabe en GPU de consumo con holgura.
- GPU recomendadas: la model card cita una NVIDIA RTX A2000 como referencia; al usar Vulkan, Metal o DirectX 12, son compatibles GPU NVIDIA, AMD, Intel y Apple (sin CUDA).
- Cabe en GPU de consumo: si, dado el tamano del modelo (0,8B parametros) y el soporte de aceleracion grafica sin CUDA.
- Opciones de despliegue: libreria Kjarni (Python, Rust, C#, C++, Go) y CLI `kjarni transcribe`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 1 segundo por clip de 15 segundos en RTX A2000 y unos 4 segundos en Intel Core i7-13700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (este) | 0,8B | no disponible | 30 + 22 dialectos | Apache 2.0 | Codificador de audio + LM Qwen3, ejecucion via Kjarni |
| Qwen3-ASR (modelo mayor de la familia) | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card como el otro modelo de la familia Qwen3-ASR |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El modelo transcribe pero no traduce; no debe emplearse para traduccion automatica de audio.
- No genera marcas de tiempo por palabra; con marcas de tiempo activadas, los segmentos se limitan a 15 segundos.
- Las grabaciones largas se procesan en fragmentos de hasta un minuto, lo que puede introducir cortes en los limites de segmento.
- No se han publicado datos de benchmarks en la informacion disponible, por lo que el rendimiento comparativo no puede verificarse.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos de lenguaje que generan texto; no se documentan tasas de error en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el rehosting no esta afiliado ni respaldado por Alibaba ni por el equipo Qwen; para condiciones y garantias debe consultarse la licencia original.
- El modelo depende de la libreria Kjarni para su ejecucion segun este repositorio; no se documentan otros formatos de despliegue.
- No se especifican limitaciones de longitud de contexto ni de idioma mas alla de los 30 idiomas y 22 dialectos listados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-0.6B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Version en formato transformers: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio GitHub de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Web de Kjarni: https://kjarni.ai
- Repositorio GitHub de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Binding Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
