# kjarni-ai/Qwen3-ASR-0.6B

## Resumen
Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) de código abierto desarrollado originalmente por Qwen (equipo de Alibaba) y redistribuido aquí por kjarni-ai dentro de su ecosistema Kjarni. Está especializado en transcripción de audio a texto en 30 idiomas, con detección automática del idioma hablado y soporte explícito para fijar el idioma por código.

Se trata de un modelo de aproximadamente 0,78 mil millones de parámetros (782.426.112 según los metadatos del Hub), empaquetado en unos 1,6 GB de pesos en formato safetensors. Su relevancia radica en que permite ejecutar transcripción local sin Python, PyTorch, vLLM ni CUDA: la librería Kjarni incluye bindings nativos para línea de comandos, Python, Rust, C#, C++ y Go, y aceleración por GPU mediante Vulkan, Metal o DirectX 12.

Está publicado bajo licencia Apache 2.0, es heredero directo de Qwen/Qwen3-ASR-0.6B sin modificaciones, y su caso de uso principal es la transcripción offline multilingüe en entornos donde no se quiere depender de un runtime de deep learning pesado.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-ASR-0.6B; arquitectura concreta no documentada en la información disponible) |
| Parámetros totales | 782.426.112 (~0,78 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el audio se procesa en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 30: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,6 GB |
| Librería / runtime | kjarni (bindings nativos para CLI, Python, Rust, C#, C++, Go) |
| Formatos de audio admitidos | WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-0.6B |

## Arquitectura y entrenamiento
El modelo es una redistribución sin cambios de Qwen/Qwen3-ASR-0.6B, por lo que la arquitectura, los datos de entrenamiento y el proceso de ajuste (incluido si hubo RLHF, DPO o ajuste supervisado) corresponden al modelo original de Qwen. La información disponible en esta ficha no detalla la arquitectura interna, la composición del corpus de entrenamiento ni el número de horas de audio utilizadas.

La innovación diferencial de esta publicación no está en el modelo en sí, sino en su integración con Kjarni: una librería nativa que ejecuta la inferencia sin runtime de Python ni PyTorch, con soporte de GPU vía Vulkan, Metal o DirectX 12 (AMD, Intel, Apple y NVIDIA sin CUDA). El procesamiento de audio largo se realiza por troceado en segmentos de hasta un minuto, cortados en los puntos de menor energía. Para marcas de tiempo por palabra y diarización recurre a Qwen3-ForcedAligner-0.6B, descargado bajo demanda, con cobertura de marcas por palabra en chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso y español (y desde Kjarni 0.9.6 para coreano y 0.9.7 para japonés).

## Capacidades
- Transcripción de voz a texto en 30 idiomas con detección automática del idioma hablado, devolviendo el código de idioma detectado junto con la transcripción.
- Posibilidad de fijar manualmente el idioma mediante `language="zh"` en Python o `--language zh` en línea de comandos.
- Procesamiento offline completo: no requiere servicios en la nube ni runtime de Python.
- Lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin dependencia de ffmpeg.
- Exportación de subtítulos en formato SRT desde la línea de comandos.
- Troceado automático de grabaciones largas en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio.
- Soporte de marcas de tiempo por palabra y separación de hablantes mediante el modelo auxiliar Qwen3-ForcedAligner (no incluido en este repositorio).
- Detección y marca del idioma de entrada en la salida de la API (`result.language`, `result.text`).
- Ejecución en CPU y en GPU mediante Vulkan, Metal o DirectX 12.
- No realiza traducción: transcribe en el idioma original.

## Casos de uso
- Subtitulado automático de vídeo y audio: el modelo puede generar archivos SRT directamente con `kjarni transcribe --format srt`, lo que lo hace adecuado para pipelines de publicación de contenido donde se quiere evitar el coste de transcripción en la nube.
- Transcripción offline de reuniones y entrevistas: al no requerir conexión ni runtime de Python, encaja en entornos corporativos con restricciones de red o requisitos de privacidad (sector sanitario, legal, administración pública).
- Procesamiento por lotes en servidores sin GPU NVIDIA: la aceleración vía Vulkan permite aprovechar GPUs de Intel y AMD, y en CPU un Intel Core i7-13700 procesa un clip de 15 segundos en unos 4 segundos, lo que permite auditar archivos de audio en modo batch.
- Integración en aplicaciones nativas de escritorio o móviles: los bindings para Rust, C++, C# y Go permiten incrustar el modelo en aplicaciones sin arrastrar dependencias de Python ni PyTorch.
- Indexación y búsqueda de archivos de audio en 30 idiomas: la detección automática del idioma hace viable procesar archivos sin metadatos de idioma previos, lo que simplifica pipelines de ingestión de contenido multilingüe.
- Aplicaciones de accesibilidad: transcripción local de audio en tiempo cercano a real en equipos de consumo, con salida de texto y marcas de tiempo para lectores o herramientas de accesibilidad.
- Análisis de llamadas y atención al cliente: combinado con Qwen3-ForcedAligner para marcas por palabra y separación de hablantes, permite generar transcripciones con tiempos para su posterior análisis.

## Benchmarks y rendimiento
Resultados de tasa de error de palabra (WER, %) en FLEURS (200 clips por idioma, con el idioma indicado al modelo y normalización de Whisper), ejecutados todos a través de Kjarni:

| Idioma | Parakeet TDT 0.6B v3 | Qwen3-ASR 0.6B | Whisper large-v3-turbo | Whisper small |
|---|---|---|---|---|
| Inglés | 6,4 | 5,8 | 6,3 | 9,9 |
| Francés | 6,9 | 9,7 | 7,2 | 15,8 |
| Alemán | 7,6 | 9,0 | 6,9 | 13,1 |
| Español | 5,2 | 6,4 | 4,7 | 7,4 |
| Danés | 20,1 | 39,3 | 15,1 | 38,7 |
| Sueco | 17,7 | 36,7 | 11,0 | 25,5 |
| Noruego | — | — | 10,6 | 26,9 |
| Finés | 15,5 | 50,7 | 10,8 | 29,8 |
| Islandés (45 clips) | — | — | 23,0 | 79,3 |
| Checo | 14,5 | 47,3 | 14,5 | 44,2 |

Las celdas vacías indican idiomas que el modelo no admite. Observación: Qwen3-ASR 0.6B supera a Whisper large-v3-turbo en inglés (5,8 frente a 6,3) y a Whisper small en todos los idiomas medidos, pero queda por detrás de Whisper large-v3-turbo y de Parakeet TDT 0.6B v3 en las lenguas escandinavas y finesas.

Ejemplo de salida en inglés (clip `asr_en.wav` de Qwen):

> "Hmm. Oh, yeah, yeah. He wasn't even that big when I started listening to him, but and his solo music didn't do overly well, but he did very well when he started writing for other people."

## Requisitos de hardware
- Peso del modelo en disco: aproximadamente 1,6 GB en safetensors; la descarga se produce en el primer uso.
- VRAM estimada para inferencia: no disponible en la documentación proporcionada; por tamaño de pesos, el modelo cabe sin problema en GPUs de 4 GB o superiores, aunque no se publican cifras exactas de consumo.
- GPUs compatibles: cualquier GPU con soporte de Vulkan, Metal o DirectX 12, lo que incluye NVIDIA, AMD, Intel y Apple Silicon. En una NVIDIA RTX A2000, un clip de 15 segundos se transcribe en aproximadamente 1 segundo.
- Rendimiento en CPU: en un Intel Core i7-13700, el mismo clip de 15 segundos tarda aproximadamente 4 segundos.
- Cabe en GPU de consumo: sí, en el rango de GPUs de 4 GB o más de NVIDIA, AMD, Intel o Apple; no se especifican cifras mínimas por fabricante.
- Opciones de despliegue: librería Kjarni con CLI, Python (`pip install kjarni`), Rust (`kjarni`), C# (`Kjarni` en NuGet), C++ (C++23 con `kjarni_ffi`) y Go (`github.com/kjarni-ai/kjarni-go`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1 s por cada 15 s de audio en RTX A2000; ~4 s por cada 15 s de audio en Core i7-13700. No se publica throughput agregado para lotes.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Contexto / longitud de audio | WER inglés (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR 0.6B (kjarni-ai) | ~0,78 B | 30 | Segmentos de hasta 1 min | 5,8 | Apache 2.0 | Hugging Face, Kjarni |
| Parakeet TDT 0.6B v3 | no disponible | no disponible (no admite noruego, islandés) | no disponible | 6,4 | no disponible | no disponible |
| Whisper large-v3-turbo | no disponible | no disponible | 30 s por ventana estándar | 6,3 | no disponible | no disponible |
| Whisper small | no disponible | no disponible | 30 s por ventana estándar | 9,9 | no disponible | no disponible |

Nota: la tabla refleja solo los datos de la comparación publicada por kjarni-ai; no se dispone de cifras de parámetros ni licencias de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias
- No traduce: transcribe en el idioma original; no ofrece traducción entre idiomas.
- Rendimiento desigual por idioma: en danés, sueco, finés y checo el WER se dispara (39,3 %, 36,7 %, 50,7 % y 47,3 % respectivamente), muy por encima de Whisper large-v3-turbo. No es recomendable para lenguas nórdicas si se busca máxima precisión.
- Cobertura de marcas de tiempo por palabra limitada: solo en chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso, español, coreano (desde Kjarni 0.9.6) y japonés (desde 0.9.7); en el resto de idiomas, únicamente marcas por segmento.
- Requiere un modelo auxiliar (Qwen3-ForcedAligner-0.6B) para marcas por palabra y separación de hablantes, descargado en el primer uso.
- Dependencia del ecosistema Kjarni: aunque los pesos son safetensors estándar, la documentación de uso se centra en Kjarni; el uso con otros runtimes no está documentado en esta ficha.
- Riesgo de alucinación en transcripción: no se han publicado pautas específicas sobre comportamiento ante silencios, ruido o audio musical, aunque la salida de ejemplo en inglés muestra interjecciones ("Hmm. Oh, yeah, yeah.") que pueden indicar dudas del modelo en audio conversacional.
- Sesgos: no se documentan análisis de sesgo demográfico, acento o dialecto.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación de la licencia.
- Documentación de cuantizaciones ausente: no se listan formatos cuantizados; el despliegue se apoya en el runtime nativo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-0.6B
- Modelo base Qwen/Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo auxiliar de alineación: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Guía de uso: https://kjarni.ai/blog/qwen3-asr-python-cpu/
- Documentación de Kjarni: https://kjarni.ai
- Instalación de Kjarni (CLI): https://kjarni.ai/install.sh
- Repositorio de la librería Kjarni: https://github.com/kjarni-ai/kjarni
- Versiones de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de transcripción: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Metodología de benchmarks WER: https://github.com/kjarni-ai/kjarni/blob/main/bench/SPEECH_WER.md
- Comparativa Whisper vs Parakeet vs Qwen3-ASR: https://kjarni.ai/blog/whisper-vs-parakeet/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Clip de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
- SDK de Go: https://github.com/kjarni-ai/kjarni-go
