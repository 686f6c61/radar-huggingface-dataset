# 1038lab/TinyASR

## Resumen

TinyASR es un sistema de reconocimiento automático del habla (ASR) desarrollado originalmente por Telegram Messenger y distribuido en este repositorio como espejo de los archivos de runtime que consume la extensión ComfyUI-TinyASR. El repositorio `1038lab/TinyASR` no contiene un modelo entrenado con pesos en formato estándar, sino 41 archivos comprimidos `.gz` (1298,0 MiB en total) que empaquetan los modelos por idioma o familia de idiomas, un detector de actividad de voz (Silero VAD en ONNX), un identificador de idioma (`tinylid.bin`) y un archivo de parámetros (`tinypar.tpar`).

El sistema cubre alrededor de 50 idiomas mediante paquetes lingüísticos independientes de entre 28 y 38 MB comprimidos cada uno, lo que permite descargar y cargar solo los idiomas necesarios en lugar de un único modelo multilingüe de gran tamaño. La inclusión de Silero VAD y de un detector de idioma ligeros facilita pipelines de segmentación y transcripción en entornos con recursos limitados.

Es relevante ahora porque ofrece una alternativa Apache-2.0 con huella de memoria muy reducida para transcripción en local, integrada de forma nativa en flujos de trabajo de ComfyUI, y con cobertura lingüística amplia (incluido español dentro del paquete `en-es-it-pt`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos runtime propietarios del formato `.tzf`; se distribuye además un VAD basado en Silero ONNX y un detector de idioma `tinylid`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (archivos comprimidos `.tzf.gz`; el VAD se distribuye en ONNX) |
| Idiomas soportados | Cobertura aproximada de 50 idiomas repartidos en 39 paquetes `.tzf`: `am`, `ar`, `be`, `bg-sr-hr-bs-sl-mk`, `bn`, `el`, `en-es-it-pt`, `en-fa`, `en-km`, `en-ru-uk`, `fa`, `fr-de`, `gu-bn-pa-si-or-as`, `he`, `hi-mr-ur`, `hu-fi-et`, `id-ms`, `ja`, `ka-hy`, `kk-ky`, `ko`, `ku`, `lt-lv`, `mn`, `my`, `nl-sv-no-da-is-af`, `pl-cs-sk`, `ro-sq`, `ta-te-kn-ml`, `tg`, `th-lo`, `tk`, `tr-az`, `tt-ba`, `uz`, `vi`, `yue`, `zh` |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tzf.gz` (archivos runtime propietarios comprimidos con gzip), `.bin.gz` (`tinylid`), `.tpar.gz` (`tinypar`), `.onnx.gz` (`silero_vad`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos `.tzf`, ni el número de parámetros, ni los datos de entrenamiento (tokens, composición del corpus, uso de RLHF o DPO). Lo que sí detalla la model card es la estructura del paquete de runtime: 39 paquetes de reconocimiento de voz (`.tzf`) que agrupan uno o varios idiomas, un detector de idioma (`tinylid.bin`, 3,70 MB comprimido), un archivo de parámetros (`tinypar.tpar`, 0,68 MB) y un detector de actividad de voz basado en Silero (`silero_vad.onnx`, 1,85 MB).

El diseño de paquetes por idioma o familia lingüística (`en-es-it-pt`, `fr-de`, `nl-sv-no-da-is-af`, `pl-cs-sk`, `hu-fi-et`, `ro-sq`, `tr-az`, `lt-lv`, `ka-hy`, `kk-ky`, `tt-ba`, etc.) reduce el peso en disco y en memoria al cargar únicamente los idiomas requeridos. No consta innovación técnica declarada más allá de la integración con ComfyUI, que descomprime los archivos en `ComfyUI/models/tinyasr/` al primer uso y los cachea.

## Capacidades

- Reconocimiento automático del habla en aproximadamente 50 idiomas, con paquetes dedicados o multilingües por familia.
- Detección de actividad de voz (VAD) mediante Silero ONNX, incluida en el repositorio.
- Identificación automática del idioma mediante `tinylid.bin`.
- Empaquetado preparado para uso dentro de ComfyUI mediante la extensión ComfyUI-TinyASR.
- No se documentan capacidades de traducción, diarización de hablantes, marcas temporales por palabra, ni tool calling o agentes, al tratarse de un sistema ASR puro.
- No se documenta soporte de streaming ni de puntuación/truecasing específico.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede procesar audio en local con recursos reducidos (paquetes de ~30-37 MB por idioma), lo que permite transcribir grabaciones sin enviar datos a servicios externos.
- Flujos de trabajo de generación de vídeo o audio en ComfyUI: al estar disponible como nodo ComfyUI-TinyASR, se puede encadenar la transcripción a pipelines de generación, doblaje o subtitulado.
- Segmentación previa con Silero VAD: el VAD incluido permite trocear audio largo en fragmentos con actividad de voz antes de pasar cada fragmento al reconocedor, reduciendo coste de cómputo y evitando procesar silencios.
- Subtitulado multilingüe: la combinación de `tinylid` (detección de idioma) y paquetes multiidioma como `en-es-it-pt` o `fr-de` facilita generar subtítulos para contenidos con varios idiomas.
- Transcripción en dispositivos con memoria limitada: al cargar solo el paquete lingüístico necesario (p. ej. `en-es-it-pt.tzf.gz`, 30,71 MB), el residente en memoria es inferior a modelos ASR de tamaño grande.
- Aplicaciones de accesibilidad: dictado por voz en escritorio o integración en herramientas de entrada, donde el coste de despliegue y la licencia Apache-2.0 son determinantes.
- Procesamiento de llamadas y notas de atención al cliente en español: el paquete `en-es-it-pt` cubre español junto con inglés, italiano y portugués, útil para audios con mezcla de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; cada paquete lingüístico ocupa entre 28,7 y 37,9 MB comprimidos, y el VAD 1,85 MB, por lo que el requisito real depende del descomprimido y del runtime interno, que no se detalla.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de los archivos sugiere que es viable en equipos de consumo, pero no hay datos oficiales de memoria en inferencia.
- Opciones de despliegue: la vía documentada es la extensión ComfyUI-TinyASR (los nodos descomprimen los archivos en `ComfyUI/models/tinyasr/`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR (este repositorio) | No disponible | No disponible | ~50 (paquetes por idioma) | Apache-2.0 | Hugging Face y ComfyUI-TinyASR |
| Whisper (OpenAI) | 39M – 1550M (por variante) | Ventana de 30 s | ~99 | MIT | Hugging Face y múltiples runtimes |
| wav2vec 2.0 (Meta) | 95M – 317M | Variable | Principalmente inglés y multilingüe en variantes XLSR | MIT / CC-BY-NC en algunos checkpoints | Hugging Face |
| No disponible para más alternativas |  |  |  |  |  |

La comparativa debe tomarse con cautela: no hay métricas de error (WER) ni parámetros publicados para TinyASR en esta información.

## Limitaciones y advertencias

- No se publican parámetros, arquitectura ni datos de entrenamiento, lo que dificulta evaluar calidad y reproducibilidad.
- No hay benchmarks ni valores de WER publicados, por lo que no es posible comparar su precisión frente a Whisper u otros sistemas ASR con datos objetivos.
- Este repositorio es un espejo de archivos de runtime; no contiene código de inferencia. El código está en ComfyUI-TinyASR y en el repositorio original `TelegramMessenger/TinyASR`.
- La licencia Apache-2.0 permite uso comercial, pero es recomendable revisar la licencia de los archivos originales en el repositorio upstream para confirmar condiciones de redistribución y atribuciones.
- El formato `.tzf` es propietario del runtime y no es directamente intercambiable con ecosistemas como transformers, ONNX o GGUF, lo que limita la portabilidad.
- Los idiomas se cargan por paquetes: usar un idioma no incluido en un paquete descargado puede requerir añadir otro archivo de ~35 MB.
- No se documenta soporte de streaming, diarización ni manejo de audio muy largo; el VAD ayuda a segmentar, pero no sustituye a una gestión explícita de duración.
- Riesgo de alucinación y errores típico de ASR en audio ruidoso, acentos o solapamiento de hablantes no cuantificado en la información disponible.

## Enlaces

- Hugging Face del repositorio espejo: https://huggingface.co/1038lab/TinyASR
- Repositorio upstream: https://huggingface.co/TelegramMessenger/TinyASR
- Extensión ComfyUI: https://github.com/1038lab/ComfyUI-TinyASR
