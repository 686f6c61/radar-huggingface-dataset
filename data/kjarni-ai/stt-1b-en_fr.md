# kjarni-ai/stt-1b-en_fr

## Resumen

`kjarni-ai/stt-1b-en_fr` es un modelo de reconocimiento automático del habla (ASR) en streaming para inglés y francés, publicado por kjarni-ai como reempaquetado sin modificaciones del modelo `kyutai/stt-1b-en_fr` de Kyutai. El objetivo es ofrecer transcripción local sin necesidad de runtime de Python, PyTorch ni CUDA, mediante la librería nativa Kjarni, disponible desde línea de comandos y desde Python, Rust, C#, C++ y Go.

El modelo tiene 989.204.480 parámetros (aproximadamente 1B) y un repositorio de 2,4 GB en formato safetensors. Su rasgo diferencial es la naturaleza streaming: emite cada palabra aproximadamente medio segundo después de ser pronunciada, junto con su marca temporal de inicio, lo que permite transcripción en vivo desde micrófono y generación directa de subtítulos SRT/VTT.

Es relevante ahora porque cubre un caso de uso concreto (transcripción bilingüe inglés-francés de baja latencia en local) con una licencia permisiva CC-BY-4.0 y soporte de aceleración por GPU mediante Vulkan, Metal o DirectX 12, lo que amplía el despliegue a GPU de AMD, Intel y Apple además de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de streaming de Kyutai; la model card no detalla la arquitectura interna) |
| Parametros totales | 989.204.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no lista cuantizaciones) |
| Idiomas soportados | en, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo único que se indica es que se trata de un modelo de reconocimiento del habla en streaming, con etiquetas que lo asocian a Kyutai y a un paper con identificador arXiv:2410.00037, y que deriva de `kyutai/stt-1b-en_fr` mediante fine-tuning.

El comportamiento técnico destacable, según la documentación, es la emisión incremental: cada palabra se escribe aproximadamente medio segundo después de pronunciarse, acompañada de su tiempo de inicio. El modelo detecta el idioma de forma automática entre inglés y francés sin que se le indique cuál, aunque no informa de qué idioma ha escuchado; se acepta el parámetro `language` con valores `en` o `fr`, y cualquier otro idioma o petición de traducción se rechaza. No se dispone de más detalle sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming para inglés y francés.
- Detección automática del idioma entre inglés y francés (sin reportar cuál se ha detectado).
- Marcas temporales por palabra: cada segmento comienza en el instante en que se pronunció su primera palabra.
- Generación de subtítulos en formato SRT y VTT.
- Transcripción en vivo desde micrófono mediante sesiones de streaming (`live` / `listen`).
- Entrada de audio en WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Ejecución en CPU o en GPU mediante Vulkan, Metal o DirectX 12 (NVIDIA, AMD, Intel y Apple).
- API multi-lenguaje: línea de comandos, Python, Rust, C#, C++ y Go.
- No soporta traducción ni idiomas distintos de inglés y francés.

## Casos de uso

- Subtitulado automático de vídeo en inglés y francés: el modelo emite cada palabra con su marca temporal y genera SRT o VTT directamente, lo que permite producir subtítulos sincronizados sin post-procesado adicional.
- Transcripción en vivo de reuniones y clases: mediante `kjarni listen` o la sesión `live` en Python, se transcribe el audio del micrófono con una latencia de aproximadamente medio segundo por palabra, adecuado para actas o notas en tiempo real.
- Atención al cliente con transcripción de llamadas: al ejecutarse en local sin CUDA ni Python, puede integrarse en entornos con requisitos de privacidad donde el audio no debe salir del sistema.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps por palabra permite construir índices buscables y saltar al instante exacto de una frase en grabaciones largas.
- Accesibilidad en aplicaciones de escritorio y móviles: la librería nativa con bindings en C#, C++, Rust y Go facilita incrustar subtítulos en vivo en aplicaciones sin añadir un runtime de Python.
- Pipelines de procesamiento por lotes en servidores sin GPU NVIDIA: el soporte de Vulkan, Metal y DirectX 12 permite aprovechar GPU de AMD, Intel o Apple, o bien ejecutar en CPU cuando no hay acelerador disponible.
- Transcripción de contenido multimedia mixto: al leer MP4, M4A, AAC, FLAC, Ogg y MP3 sin ffmpeg, se simplifica el procesado de archivos de audio y vídeo en entornos con dependencias limitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del modelo: aproximadamente 2,4 GB en safetensors, descargado en el primer uso.
- VRAM estimada: no disponible de forma explícita; por el tamaño de pesos (unos 989 millones de parámetros), la inferencia requiere del orden de 2 a 4 GB de memoria, aunque la model card no confirma cifras.
- GPU recomendadas: no se especifican modelos concretos; se indica compatibilidad con GPU NVIDIA, AMD, Intel y Apple mediante Vulkan, Metal o DirectX 12, sin CUDA.
- GPU de consumo: no se confirma compatibilidad con modelos concretos como RTX 4090; la documentación solo indica que el modo GPU es la opción segura para entrada en vivo desde Python.
- Opciones de despliegue: librería nativa Kjarni (CLI, Python, Rust, C#, C++, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente medio segundo por palabra en modo streaming; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/stt-1b-en_fr | 989.204.480 | no disponible | en, fr | cc-by-4.0 | Reempaquetado de Kyutai para Kjarni; streaming, sin Python/CUDA |
| kyutai/stt-1b-en_fr | no disponible en la informacion | no disponible | en, fr | no disponible en la informacion | Modelo base original de Kyutai |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo admite inglés y francés; cualquier otro idioma se rechaza, al igual que las peticiones de traducción.
- No informa del idioma detectado, aunque lo identifique automáticamente.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir con los términos de atribución.
- La model card no detalla la arquitectura ni los datos de entrenamiento, lo que limita la evaluación técnica independiente.
- El modo en vivo desde Python requiere GPU para mantener el ritmo del hablante, según la documentación.
- No se publican benchmarks ni cifras de latencia y throughput más allá de la referencia aproximada de medio segundo por palabra.
- El modelo se distribuye como reempaquetado sin cambios del original de Kyutai; las limitaciones del modelo base aplican igualmente.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/stt-1b-en_fr
- Modelo base: https://huggingface.co/kyutai/stt-1b-en_fr
- Kyutai: https://kyutai.org
- Kjarni: https://kjarni.ai
- Guía de Kyutai STT sin PyTorch ni CUDA: https://kjarni.ai/blog/kyutai-stt-without-pytorch/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Repositorio delayed-streams-modeling de Kyutai: https://github.com/kyutai-labs/delayed-streams-modeling
- Paper (arXiv:2410.00037): https://arxiv.org/abs/2410.00037
