# infosave/GigaAM-v4-cmf

## Resumen

GigaAM-v4-cmf es una cuantización en formato CMF del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por ai-sage y empaquetado por infosave para el motor de inferencia cortiq, escrito en Rust sin dependencias de Python ni frameworks de ML. El modelo base es un encoder Zapformer de 238 millones de parámetros con dos cabezas de reconocimiento (RNN-T y CTC) que producen transcripciones con formato —mayúsculas, puntuación y dígitos— o texto plano en minúsculas.

La relevancia de esta versión radica en su portabilidad y eficiencia: los archivos CMF incluyen la red de actividad de voz, el front-end mel y ambas cabezas en un único fichero de 260 MB (RNN-T, 8 bits) o 246 MB (CTC, 8 bits), con soporte para CUDA, Vulkan, DX12, Metal y CPU. En una NVIDIA L4, el modelo procesa 30 minutos de audio en 2,73 segundos (660× tiempo real) con RNN-T, manteniendo una tasa de error de palabras prácticamente idéntica a la implementación de referencia en PyTorch float32.

El modelo está orientado a ruso e inglés, se distribuye bajo licencia MIT y su tamaño reducido lo hace adecuado para despliegues en hardware modesto, incluyendo Apple Silicon y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zapformer con cabezas RNN-T y CTC |
| Parametros totales | 238 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 30 s (cortados por la red de actividad de voz) |
| Tipos de cuantizacion | 8 bits (q8_2f); no se publica versión de 4 bits |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | CMF (ficheros únicos para cortiq) |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 emplea un encoder Zapformer de 238 M de parámetros sobre el que se montan dos cabezas de reconocimiento: una RNN-T (transductor recurrente neuronal) y una CTC (Connectionist Temporal Classification). La cabeza de salida produce dos variantes de transcripción: texto formateado con mayúsculas, puntuación y dígitos, y palabras en minúsculas sin formato. Los ficheros CMF incluyen además la red de actividad de voz (VAD) que segmenta grabaciones largas en tramos de hasta 30 segundos, el banco de filtros mel del front-end y ambas cabezas de reconocimiento.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens de audio utilizados ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. La cuantización a 8 bits se realizó sin reentrenamiento, y según la model card mantiene la precisión de la implementación de referencia: 4,93 % de WER en Golos Farfield frente a 4,96 % del modelo en float32, y 14,15 % frente a 14,19 % en Golos Crowd. No se publica una versión de 4 bits porque, según el autor, el redondeo a 4 bits sin reentrenamiento degrada la precisión (4,90 % frente a 4,27 % en Russian LibriSpeech con RNN-T).

## Capacidades

- Reconocimiento automático del habla en ruso e inglés con transcripción formateada (mayúsculas, puntuación, dígitos) o texto plano en minúsculas.
- Dos modos de decodificación: RNN-T (más preciso, opción por defecto) y CTC (decodificación en una sola pasada, más rápido).
- Segmentación automática de audio de cualquier duración mediante la red de actividad de voz integrada, con tramos de hasta 30 segundos.
- Procesamiento de audio en cualquier frecuencia de muestreo y número de canales (se convierte a mono a 16 kHz).
- Lectura directa de WAV; formatos como mp3, flac, ogg y m4a mediante ffmpeg.
- Ejecución en CUDA, Vulkan, DX12, Metal y CPU sin Python ni frameworks de ML.
- No incluye modo streaming (ventanas de look-ahead de 160/320/640 ms) ni la revisión `ssl` sin cabeza de reconocimiento.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo segmenta automáticamente grabaciones de varias horas mediante su VAD integrado y procesa 2 horas de audio en 12,3 segundos en una NVIDIA L4 con RNN-T, lo que permite transcripciones casi en tiempo real de actas largas.
- Subtitulado y postproducción audiovisual: la cabeza formateada genera texto con puntuación y mayúsculas directamente utilizable en subtítulos, evitando un paso posterior de normalización.
- Atención al cliente en ruso: la precisión de 4,93 % de WER en Golos Farfield y 14,15 % en Golos Crowd lo hace adecuado para transcribir llamadas telefónicas y conversaciones con ruido de fondo.
- Dictado y notas de voz en aplicaciones de escritorio: su tamaño de 260 MB y el soporte de Metal y CPU permiten integrarlo en apps para macOS y Windows sin GPU dedicada; en un MacBook Air M4 transcribe un clip de 30 segundos en 154 ms por Metal y 269 ms por CPU.
- Procesamiento por lotes en servidores sin Python: el motor cortiq en Rust se integra en pipelines de datos donde no se desea un entorno Python, con despliegue mediante un único binario y fichero CMF.
- Búsqueda y análisis de contenido en archivos de audio: la velocidad de 660× tiempo real en CUDA permite indexar grandes volúmenes de grabaciones en ruso e inglés para búsqueda posterior por texto.
- Transcripción en dispositivos con GPU AMD o Intel: el backend Vulkan/DX12 amplía el despliegue a hardware donde CUDA no está disponible, con 388× tiempo real en una L4 sobre Vulkan.

## Benchmarks y rendimiento

Tasas de error de palabras (WER) del transcript formateado, comparadas con la implementación de referencia en PyTorch float32:

| Modelo / fichero | Precisión | WER Golos Farfield | WER Golos Crowd | WER Russian LibriSpeech |
|---|---|---:|---:|---:|
| GigaAM-v4-rnnt-q8_2f.cmf (RNN-T, 8 bits) | 8 bits | 4,93 | 14,15 | 4,29 |
| GigaAM-v4-ctc-q8_2f.cmf (CTC, 8 bits) | 8 bits | 5,29 | 14,80 | 4,65 |
| Referencia PyTorch, RNN-T | float32 | 4,96 | 14,19 | 4,27 |
| Referencia PyTorch, CTC | float32 | 5,27 | 14,81 | 4,72 |

Rendimiento medido en NVIDIA L4 (24 GB) con backend CUDA:

| Grabación | Tiempo RNN-T q8_2f (s) | Tiempo CTC q8_2f (s) | × tiempo real (RNN-T) | × tiempo real (CTC) | Memoria pico GPU (GB) |
|---:|---:|---:|---:|---:|---:|
| 10 s | 0,037 | 0,011 | 270 | 909 | 1,3 |
| 30 s | 0,095 | 0,025 | 316 | 1200 | 1,4 |
| 1 min | 0,114 | 0,056 | 526 | 1071 | 1,4 |
| 5 min | 0,487 | 0,301 | 616 | 997 | 1,5 |
| 30 min | 2,73 | 1,87 | 660 | 963 | 1,6 |
| 2 h | 12,3 | 8,72 | 588 | 825 | 1,6 |

Rendimiento en NVIDIA L4 con backend Vulkan:

| Grabación | Tiempo RNN-T q8_2f (s) | Tiempo CTC q8_2f (s) | × tiempo real (RNN-T) | × tiempo real (CTC) | Memoria pico GPU (GB) |
|---:|---:|---:|---:|---:|---:|
| 10 s | 0,052 | 0,026 | 192 | 385 | 1,2 |
| 30 s | 0,117 | 0,049 | 256 | 612 | 1,2 |
| 1 min | 0,178 | 0,108 | 337 | — | — |

En MacBook Air M4 (24 GB): un clip de 30 s tarda 154 ms por Metal y 269 ms por CPU; 30 minutos de audio tardan 10,6 s por Metal y 16,7 s por CPU. Frente al código PyTorch del autor en la misma L4, los mismos 30 minutos tardan 7,71 s en float32 y 4,78 s con el encoder en media precisión, frente a 2,73 s de cortiq.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,2–1,6 GB de memoria pico en GPU (medido en NVIDIA L4 con CUDA y Vulkan); en CPU, el fichero de 260 MB cabe en RAM sin problema.
- GPU recomendadas: NVIDIA L4 (medido); cualquier GPU NVIDIA con CUDA o Vulkan; GPUs AMD e Intel mediante Vulkan/DX12; Apple Silicon mediante Metal.
- Cabe en GPU de consumo: sí, con un uso de memoria de 1,2–1,6 GB es compatible con cualquier GPU de consumo moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: cortiq (CLI `cortiq transcribe`, versión 0.9.23 o posterior), con backend CUDA (`--features cuda`, variable `CMF_GPU=cuda`), Vulkan, DX12, Metal o CPU. Binarios precompilados para Linux, macOS y Windows en la página de releases del repositorio cmf. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30 s de audio en 95 ms (RNN-T) o 25 ms (CTC) en L4 con CUDA; 660× tiempo real en RNN-T y 963× en CTC para 30 minutos de audio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card solo compara contra la implementación de referencia en PyTorch del propio GigaAM-v4 (float32 y media precisión), cuyos resultados se recogen en la sección de benchmarks. No se han publicado comparativas con otros sistemas ASR como Whisper o modelos equivalentes para ruso.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no se ha evaluado su rendimiento en otros idiomas.
- No incluye modo streaming: los ficheros publicados ejecutan el modo de contexto completo, por lo que no son adecuados para transcripción en tiempo real con latencia mínima.
- No se publica versión de 4 bits; la cuantización a 8 bits es la mínima disponible y el autor advierte que 4 bits sin reentrenamiento degrada la precisión.
- No incluye la revisión `ssl` (encoder sin cabeza de reconocimiento), por lo que no sirve para tareas de representación de audio sin transcripción.
- La decodificación greedy se ejecuta en el host, no en la GPU, lo que puede limitar el throughput en configuraciones con CPU lenta.
- Los números de WER se midieron con la normalización de texto del paquete de referencia (minúsculas, ё → е, puntuación eliminada); los números escritos como dígitos cuentan como error frente a referencias que los deletrean, lo que afecta a todas las filas por igual.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar los términos del modelo base ai-sage/GigaAM-v4.
- Riesgo de alucinación en audio con ruido extremo o voces superpuestas: no se han publicado métricas específicas para esas condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/GigaAM-v4-cmf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio CMF: https://github.com/infosave2007/cmf
- Página de releases (binarios precompilados): https://github.com/infosave2007/cmf/releases
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
