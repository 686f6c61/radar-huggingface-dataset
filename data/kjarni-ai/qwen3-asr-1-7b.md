# kjarni-ai/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba. Combina un codificador de audio con un modelo de lenguaje Qwen3 que se encarga de generar la transcripcion, sumando aproximadamente 2.038 millones de parametros. El repositorio `kjarni-ai/Qwen3-ASR-1.7B` es un rehosting sin modificaciones del modelo original de Qwen, publicado para que funcione localmente con la libreria Kjarni sin necesidad de Python, PyTorch, vLLM ni CUDA.

El modelo transcribe voz a texto en 30 idiomas (entre ellos arabe, cantonés, chino, ingles, espanol, frances, aleman, japones, coreano, hindi y ruso) y ademas identifica el idioma detectado en el audio. Segun la model card de este rehosting, tambien cubre 22 dialectos chinos. Es relevante para quienes necesitan transcripcion offline, ligera y multiplataforma, ya que la integracion con Kjarni permite ejecutarlo desde linea de comandos, Python, Rust, C#, C++, Go y con aceleracion GPU via Vulkan, Metal o DirectX 12 sin CUDA.

El modelo se distribuye bajo licencia Apache 2.0 y los pesos ocupan aproximadamente 4,1 GB en formato safetensors. Es la variante mas grande y precisa de las dos que componen la familia Qwen3-ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (transcripcion) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi; mas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos componentes: un codificador de audio que procesa la senal de voz y un modelo de lenguaje Qwen3 que genera el texto de la transcripcion. Esta estructura es habitual en los sistemas ASR modernos basados en modelos de lenguaje, donde el decodificador linguistico aporta capacidad de modelado del texto y robustez ante ruido o acentos. La model card de este rehosting no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; remite a la model card original de Qwen y al repositorio Qwen3-ASR para esa informacion.

La innovacion practica de este repositorio no esta en el modelo en si (que es byte a byte identico al original de Qwen en la revision `bcd2b5b7f32b480ab5790554cfa8347f246a14f3`), sino en el runtime: la libreria Kjarni permite ejecutar el modelo de forma nativa en multiples lenguajes y plataformas sin dependencias de Python ni CUDA, con soporte de GPU a traves de Vulkan, Metal y DirectX 12. El procesamiento de audio largo se realiza en fragmentos de hasta un minuto, cortados en los puntos de menor energia sonora; con marcas de tiempo activadas, los fragmentos se limitan a 15 segundos y cada uno constituye un segmento.

## Capacidades

- Transcripcion de voz a texto en 30 idiomas, con deteccion automatica del idioma hablado.
- Identificacion explicita del codigo de idioma detectado junto a la transcripcion.
- Soporte de 22 dialectos chinos adicionales.
- Fijacion manual del idioma de entrada mediante parametro (`language="zh"` o `--language zh`).
- Lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Segmentacion automatica de grabaciones largas en fragmentos de hasta un minuto.
- Generacion de marcas de tiempo por segmento (fragmentos de hasta 15 segundos).
- Exportacion de transcripciones en formato SRT.
- Ejecucion en CPU o GPU (Vulkan, Metal, DirectX 12) sin CUDA.
- API nativa en linea de comandos, Python, Rust, C#, C++ y Go.
- No traduce: solo transcribe.

## Casos de uso

- Transcripcion offline de reuniones: el modelo procesa grabaciones largas dividiendolas en fragmentos de hasta un minuto y permite exportar el resultado a SRT, util para actas y resumenes posteriores sin enviar audio a servicios en la nube.
- Subtitulado de video: la generacion de marcas de tiempo por segmento (hasta 15 segundos) y la salida SRT permiten crear subtitulos directamente desde la linea de comandos con `kjarni transcribe --format srt`.
- Atencion al cliente con audio: integrado via la API de Python o C#, transcribe llamadas o mensajes de voz en 30 idiomas y devuelve el idioma detectado, lo que facilita el enrutamiento multilingue.
- Investigacion en linguistica y ASR: al ser un rehosting identico del modelo original con licencia Apache 2.0, sirve como base reproducible para experimentos y comparativas sin depender de frameworks Python.
- Aplicaciones de escritorio nativas: las APIs en Rust, C++ y C# permiten incrustar transcripcion en aplicaciones de escritorio o herramientas internas sin empaquetar un runtime de Python.
- Despliegue en hardware heterogeneo: el soporte de Vulkan, Metal y DirectX 12 hace posible ejecutar el modelo en equipos con GPU AMD, Intel o Apple, o en servidores sin CUDA, algo habitual en entornos corporativos con hardware mixto.
- Procesamiento por lotes de archivos multimedia: la lectura nativa de MP3, M4A, MP4 y AAC sin ffmpeg simplifica pipelines de transcripcion masiva en entornos donde no se pueden instalar dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de rendimiento es la latencia indicada en la model card: en una NVIDIA RTX A2000, un clip de 15 segundos tarda aproximadamente dos segundos en transcribirse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan aproximadamente 4,1 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria en el dispositivo de ejecucion.
- GPU recomendadas: la model card cita una NVIDIA RTX A2000 como referencia (unos 2 segundos para un clip de 15 segundos). Al usar Vulkan, Metal o DirectX 12, tambien son validas GPU AMD, Intel y Apple.
- Cabe en GPU de consumo: si, siempre que dispongan de al menos unos 4-5 GB de memoria libre; no se especifican modelos concretos mas alla de la RTX A2000.
- Opciones de despliegue: libreria Kjarni (linea de comandos, Python, Rust, C#, C++, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 2 segundos por clip de 15 segundos en RTX A2000; no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo transcribe pero no traduce; no debe usarse como sistema de traduccion automatica.
- No genera marcas de tiempo precisas a nivel de palabra: con marcas activadas, la granularidad es de segmentos de hasta 15 segundos.
- La segmentacion de audio largo se realiza por cortes en los puntos de menor energia, lo que puede producir cortes no alineados con pausas semanticas en audio con ruido de fondo.
- No se dispone de datos sobre sesgos, tasas de alucinacion o rendimiento por idioma en la informacion proporcionada.
- El rendimiento en los 30 idiomas y 22 dialectos no esta cuantificado; la calidad puede variar entre idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el rehosting no esta afiliado ni respaldado por Alibaba ni por el equipo Qwen; para garantias y soporte debe consultarse la fuente original.
- El repositorio es un rehosting sin modificaciones; cualquier correccion o actualizacion del modelo debe provenir de Qwen.
- El uso de GPU depende de los drivers Vulkan, Metal o DirectX 12 del sistema; no se soporta CUDA de forma nativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-1.7B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Version en formato transformers: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Repositorio Qwen3-ASR en GitHub: https://github.com/QwenLM/Qwen3-ASR
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- SDK de Kjarni para Go: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo de Qwen: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
