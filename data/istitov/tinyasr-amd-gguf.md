# istitov/TinyASR-AMD-GGUF

## Resumen
TinyASR-AMD-GGUF es un paquete de reconocimiento automático de voz (ASR) en formato GGUF derivado de la familia de transcriptores multilingües de tipo transducer de Telegram (TelegramMessenger/TinyASR), publicado por el usuario istitov. Su valor diferencial no es el modelado lingüístico, sino la empaquetación de los pesos cuantizados junto con un runtime nativo para Linux x86-64 que ejecuta la misma inferencia sobre cuatro backends: NPU AMD XDNA 2, GPU AMD Radeon vía Vulkan y ROCm, y GPU NVIDIA vía CUDA.

El conjunto pesa 2,1 GB (los pesos base suman 65,69 millones de parámetros) e incluye, dentro de cada GGUF de reconocimiento, el encoder acústico, el predictor, el joiner, la tabla de tokens y el detector de voz Silero. Se distribuye como paquetes de idioma intercambiables (por ejemplo, el paquete inglés-ruso-ucraniano ocupa 40,8 MiB) y puede ampliarse con dos ayudantes opcionales GGUF: TinyLID para identificación automática de idioma y TinyPar para segmentado en párrafos.

Es relevante ahora porque resuelve el problema práctico de transcribir audio localmente en Linux sin depender de APIs en la nube y sin recompilar por backend, cubriendo 74 etiquetas de idioma con reconocimiento en streaming y transcripción continua. El runtime externo es imprescindible: las herramientas genéricas de generación de texto con soporte GGUF no implementan el pipeline ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer ASR multilingüe (encoder acústico, predictor y joiner), con detector de voz Silero integrado |
| Parametros totales | 65.691.586 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (paquetes de idioma, TinyLID y TinyPar); los pesos originales ya venían cuantizados |
| Idiomas soportados | 74 etiquetas: af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nl, no, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (safetensors no en este repositorio) |

## Arquitectura y entrenamiento
El modelo es una conversión independiente de TelegramMessenger/TinyASR, una familia de transcriptores de voz multilingües de arquitectura transducer. Cada archivo GGUF de reconocimiento encapsula no solo los pesos del encoder acústico, sino también el predictor, el joiner, la tabla de tokens y un modelo de detección de actividad de voz (Silero) para trocear el audio de entrada. El decodificado se realiza con búsqueda por haces (por defecto, cuatro haces) o de forma greedy con un haz.

Según la model card, los pesos originales ya estaban cuantizados y no se realizó ningún ajuste fino adicional en esta conversión: el trabajo de istitov se limita a la cuantización y empaquetado en GGUF y al desarrollo del runtime. No se proporcionan datos sobre volumen de entrenamiento, composición del dataset, idiomas de entrenamiento originales ni uso de RLHF o DPO. La innovación práctica está en la capa de ejecución: un único formato GGUF ejecutable en XDNA 2, Vulkan, ROCm y CUDA, con soporte de decodificación greedy, haz configurable y trabajo en paralelo sobre lotes de ficheros.

## Capacidades
- Transcripción de voz a texto local en 74 idiomas y variantes regionales, incluido neerlandés, que aparece como "no" en la lista de idiomas.
- Reconocimiento en streaming y transcripción continua mediante sesiones: emisión de eventos `commit`, `separator` y offset de muestras para segmentos y marcas de tiempo por palabra (dividir por 16.000 para obtener segundos).
- Decodificación con búsqueda por haces (cuatro haces por defecto) o decodificación greedy con `--beam 1`, para elegir entre calidad y velocidad.
- Identificación automática de idioma dentro de un paquete mediante el modelo opcional TinyLID.
- Formateo en párrafos mediante el modelo opcional TinyPar.
- Direccionamiento por dispositivo: `xdna` (NPU AMD), `vulkan` y `rocm` (Radeon) y `cuda` (NVIDIA), con el mismo archivo GGUF.
- Ejecución por lotes con varios WAV en un mismo comando y paralelismo con `--jobs` (recomendado 4 en Vulkan y 2 en ROCm en las versiones previas).
- Salida en texto plano o JSON con segmentos y tiempos, y modo `--live` de escritura incremental pendiente de consultar en la guía.
- No soporta generación de texto, tool calling ni agentes: es exclusivamente un modelo de reconocimiento de voz.

## Casos de uso
- Transcripción local de reuniones en Linux: el runtime procesa audio continuo con `--session` y marca cada turno de habla, lo que permite generar actas con marcas de tiempo por palabra sin enviar audio a servicios externos.
- Subtitulado accionado por marcas temporales: la salida JSON con offsets de muestras permite construir archivos SRT/VTT dividiendo los offsets entre 16.000, aprovechando el modo de reconocimiento continuo en Vulkan o XDNA.
- Notas de voz de mensajería almacenadas en local: con el paquete en-ru-uk de 40,8 MiB y selección automática de idioma (TinyLID), se pueden transcribir notas de Telegram en inglés, ruso y ucraniano sin infraestructura de servidor.
- Transcripción de audio médico o jurídico confidencial: al ejecutar en NPU XDNA 2 o en GPU Radeon con ROCm, los datos no abandonan la máquina, lo que encaja con requisitos de residencia de datos.
- Procesado por lotes de archivos independientes: `--fast --jobs 4` sobre Vulkan reutiliza el reconocedor cargado y reparte ficheros entre trabajadores, manteniendo el orden de salida, adecuado para digitalizar un archivo de grabaciones.
- Preprocesado de datos para entrenamiento de modelos: transcripción masiva de un corpus de audio para generar datos etiquetados que alimenten otros pipelines de capacidades lingüísticas.
- Integración en una película de automatización del escritorio Linux: transcribir comandos de voz de corta duración dispara acciones locales en la NPU, con latencia baja y sin conexión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que el build 0.4.1-rc1 se evaluó en 68 locales y que el 0.4.1-rc2 se sometió a una prueba comparativa en NPU de 40 clips con corrección de solapamiento y una planificación más rápida, pero no se incluyen cifras de WER, CER ni de latencia absoluta.

## Requisitos de hardware
- VRAM estimada: el modelo completo de pesos suma 65,69 millones de parámetros y los paquetes de idioma pesan 40,8 MiB en Q4_0 (en-ru-uk), por lo que la huella en memoria es baja (aproximadamente decenas de MiB por paquete); el repo completo ocupa 2,1 GB por incluir los runtimes y todos los paquetes.
- GPU recomendadas: AMD con XDNA 2 (NPU), AMD Radeon vía Vulkan o ROCm y NVIDIA vía CUDA; la versión 0.4.1-rc2 es la favorita para AMD con corrección de solapamiento, mientras que la 0.4.1-rc1 es la evaluada en 68 locales y para CUDA.
- GPU de consumo: sí, al ser un modelo de tamaño pequeño con pesos Q4_0, la inferencia cabe en GPU de gama media-alta y en la NPU de Ryzen AI; no hay cifras oficiales de VRAM mínima publicadas.
- Opciones de despliegue: runtime incluido `tinyasr-amd` para Linux x86-64 en las versiones 0.4.0, 0.4.1-rc1 y 0.4.1-rc2; extensión opcional para FastFlowLM 1.0.17 XRT (`tinyasr-flm-0.1.0`). `llama-cli` y otras herramientas genéricas GGUF no sirven para este pipeline.
- Latencia y throughput: no se publican de forma absoluta; las únicas referencias son la comparación de 40 clips en NPU del build rc2 y las recomendaciones de paralelismo (`--jobs 4` en Vulkan y `--jobs 2` en ROCm).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR-AMD-GGUF (esta ficha) | 65,69 M | No disponible | GPL-3.0 | GGUF, Linux x86-64, XDNA/Vulkan/ROCm/CUDA |
| TelegramMessenger/TinyASR (original) | No disponible | No disponible | No disponible | Pesos originales en Hugging Face; sin runtime AMD empaquetado |
| No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa detallada con alternativas como Whisper no está respaldada por datos de benchmarks ni de licencia en la información disponible.

## Limitaciones y advertencias
- La licencia GPL-3.0 impone obligaciones de copyleft: si se integra el runtime en un producto distribuido, puede obligar a liberar el código derivado; conviene revisar el cumplimiento antes de un lanzamiento comercial.
- Solo está disponible un runtime precompilado para Linux x86-64; no hay binarios para Windows, macOS ni ARM.
- La herramienta no es un LLM: no admite generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Las herramientas genéricas GGUF (`llama-cli`) no implementan el pipeline ASR y fallarán o darán resultados incorrectos con estos ficheros.
- El build 0.4.1-rc2 es una versión previa: la validación multilingüe completa, la medición comparativa en cuatro núcleos y las pruebas de extremo a extremo con FastFlowLM siguen pendientes.
- En inferencia rápida con `--fast` se pierden funciones como la selección de idioma, las sugerencias de frases y los modelos auxiliares; el modo continuo y los ayudantes requieren omitir esa bandera.
- No hay datos publicados sobre sesgos, alucinación del reconocedor (sustituciones y omisiones en entornos ruidosos) ni sobre el rendimiento por idioma.
- Se requiere ffmpeg para convertir audio al formato exigido (WAV mono a 16 kHz, PCM s16le).
- Dependencias de driver y librerías no concretadas: hay que consultar `docs/USAGE.md` del repositorio para los requisitos de cada backend.

## Enlaces
- Hugging Face: https://huggingface.co/istitov/TinyASR-AMD-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Documentación de uso del runtime: docs/USAGE.md (dentro del repositorio)
- Sumas de verificación: CHECKSUMS.sha256 (dentro del repositorio)
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Paquetes y modelos citados: runtime/tinyasr-amd-0.4.1-rc2-linux-x86_64.tar.gz, runtime/tinyasr-amd-0.4.1-rc1-linux-x86_64.tar.gz, runtime/tinyasr-amd-0.4.0-linux-x86_64.tar.gz, runtime/tinyasr-flm-0.1.0-linux-x86_64-xrt.tar.gz, models/tinyasr-en-ru-uk-q4_0.gguf, models/tinyasr-lid-q4_0.gguf, models/tinyasr-par-q4_0.gguf
