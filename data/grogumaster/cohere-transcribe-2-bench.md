# grogumaster/cohere-transcribe-2-bench

## Resumen

`grogumaster/cohere-transcribe-2-bench` es un repositorio espejo y banco de pruebas publicado por el usuario grogumaster que reúne cuatro variantes de los modelos de reconocimiento automático del habla (ASR) Cohere Transcribe 2 (2B) y Cohere Transcribe 2 Nano (450M), desarrollados originalmente por Cohere y Cohere Labs. Incluye los pesos originales en safetensors y cuantizaciones GGUF generadas con CrispASR por el usuario cstr, junto con un arnés de evaluación completo y resultados medidos en CPU, Vulkan y CUDA sobre un portátil.

El interés del repositorio no reside tanto en el modelo en sí como en la evidencia reproducible de despliegue local: benchmarks de velocidad (RTF), memoria (RSS, commit y VRAM) y tasa de error de palabra (WER) sobre un conjunto de 75,75 segundos con 186 palabras de referencia, que cubre inglés estadounidense e inglés indio. Dado que Cohere publica los pesos bajo Apache 2.0, estas variantes cuantizadas permiten ejecutar ASR multilingüe en hardware de consumo sin GPU dedicada.

Los modelos subyacentes son de arquitectura Conformer y cubren 14 idiomas, lo que los sitúa como alternativa abierta a servicios propietarios de transcripción para despliegues en el borde y en entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (modelo de reconocimiento automático del habla) |
| Parametros totales | 456.018.823 (variante 2B, según metadatos del Hub); la variante Nano se describe como 450M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K (2B) y Q8_0 (Nano); pesos originales en safetensors sin cuantizar |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Tamaños declarados en la model card: 2B original ~4.295 MB en safetensors, 2B Q5_K 1.447,1 MB, Nano original ~912 MB y Nano Q8_0 481,1 MB. El repositorio completo ocupa 7,2 GB.

## Arquitectura y entrenamiento

Los modelos base son Cohere Transcribe 2 (`CohereLabs/cohere-transcribe-2.0`) y Cohere Transcribe 2 Nano (`CohereLabs/cohere-transcribe-2.0-nano`), ambos de arquitectura Conformer, un diseño híbrido que combina bloques de atención multi-cabeza con convoluciones, habitual en ASR por su buena relación entre precisión y coste computacional. La model card del espejo no documenta el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron etapas de ajuste por refuerzo o preferencias; estos datos no están disponibles en la información proporcionada.

Las innovaciones relevantes del repositorio son de despliegue, no de arquitectura: cuantizaciones GGUF producidas por CrispASR mediante la herramienta de cstr, con soporte de ejecución en CPU, Vulkan y CUDA 13, y un arnés de evaluación (`benchmarks/bench.py`) que mide `PeakWorkingSetSize`, `PeakPagefileUsage`, el delta de VRAM vía `nvidia-smi`, el tiempo de inferencia por clip y el WER. El conjunto de prueba incluye audio de 16 kHz mono con clips de entre 10,02 y 25,68 segundos.

## Capacidades

- Transcripción de voz a texto (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Reconocimiento de inglés estadounidense e inglés indio, con evaluación específica sobre locutores de distintos estados de la India.
- Ejecución local en CPU sin GPU, con 4 hilos, y en GPU mediante Vulkan o CUDA.
- Modo de transcripción limpio (`--transcript-mode clean`) que normaliza la salida del decodificador.
- Flujo de trabajo reproducible de benchmarking con los scripts y resultados incluidos en el repositorio.
- No dispone de capacidades de generación de texto, razonamiento general, código, visión ni tool calling: es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en portátil: la variante Nano Q8_0 procesa 75,75 segundos de audio en 2,12 segundos sobre una MX450 por Vulkan (RTF 0,028), lo que permite transcripción casi en tiempo real sin conexión a la nube.
- Subtitulado y actas en 14 idiomas: la cobertura de árabe, chino, japonés, coreano y lenguas europeas permite un único modelo para pipelines multilingües de transcripción de vídeo o pódcast.
- Atención al cliente con requisitos de privacidad: el despliegue en CPU (995 MB de pico de RSS en Nano Q8_0) hace viable ejecutar la transcripción dentro de la infraestructura del cliente sin enviar audio a terceros.
- Evaluación de calidad de sistemas ASR: el repositorio incluye el arnés y los resultados en JSON para reproducir WER y comparar contra líneas base como `indic-transcribe-core` en cuantización Q8.
- Investigación sobre inglés indio: los clips de prueba de locutores de Tamil Nadu, Karnataka y Madhya Pradesh permiten medir el comportamiento en acentos poco representados en corpus ASR habituales.
- Integración en dispositivos de borde con GPU integrada: la variante 2B Q5_K se ejecuta en una Iris Xe con 2.986 MB de pico de RSS y un RTF de 0,123, adecuada para transcripción por lotes en iGPU sin memoria dedicada.
- Transcripción en entornos con CUDA: tanto Nano como 2B se ejecutan sobre una MX450 mediante CUDA 13, con deltas de VRAM de +917 MiB y +848 MiB respectivamente, lo que permite integrarlos en flujos existentes con PyTorch o CUDA.

## Benchmarks y rendimiento

Resultados medidos en el repositorio sobre un conjunto de 75,75 segundos y 186 palabras de referencia (modo `clean`, shaders Vulkan en caché):

| Modelo | Backend | Inferencia (75,75 s) | Velocidad | RTF | Carga | Peak RSS | Peak Commit | VRAM MX450 | WER |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nano Q8_0 | Vulkan0 (MX450) | 2,12 s | 35,73× RT | 0,028 | 0,83 s | 604 MB | 1.861 MB | +848 MiB (1.040 MiB) | 6,99% (13/186) |
| Nano Q8_0 | CUDA0 (MX450) | 2,21 s | 34,28× RT | 0,029 | 0,77 s | 816 MB | 2.337 MB | +917 MiB (1.107 MiB) | 6,99% (13/186) |
| Nano Q8_0 | Vulkan1 (Iris Xe) | 3,51 s | 21,58× RT | 0,046 | 0,70 s | 1.142 MB | 1.911 MB | 0 MiB (iGPU) | 6,99% (13/186) |
| Nano Q8_0 | CPU (4 hilos) | 4,96 s | 15,27× RT | 0,065 | 0,50 s | 995 MB | 1.429 MB | 0 MiB | 6,99% (13/186) |
| 2B Q5_K | Vulkan1 (Iris Xe) | 9,34 s | 8,11× RT | 0,123 | 1,57 s | 2.986 MB | 2.902 MB | 0 MiB (iGPU) | 6,45% (12/186) |
| 2B Q5_K | CUDA0 (MX450) | 10,32 s | 7,34× RT | 0,136 | 1,2 s | no disponible | no disponible | no disponible | no disponible |

Datos adicionales aportados por la model card: la variante 2B Q5_K agotó memoria (OOM) en Vulkan0 sobre la MX450, y la ejecución por CPU de la variante 2B aparece registrada como CPU verbatim en los resultados, sin cifras detalladas dentro de la información disponible. El hardware de prueba es un Lenovo 82FG con Core i5-1135G7 (4C/8T, AVX-512), 15,79 GB de RAM, Windows 10, una MX450 de 2.048 MiB sin Tensor Cores y una Iris Xe con 8.083 MiB compartidos. El runtime es CrispASR v0.8.61 y la línea base de comparación es `indic-transcribe-core-ov` en Q8 sobre OpenVINO CPU con 4 hilos.

No se han publicado resultados de benchmarks comparativos con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante Nano Q8_0 consume 481,1 MB de pesos y necesita aproximadamente 1.040 MiB de VRAM en Vulkan (delta de +848 MiB) o 1.107 MiB en CUDA (delta de +917 MiB). La variante 2B Q5_K pesa 1.447,1 MB y provocó OOM en Vulkan sobre una GPU de 2.048 MiB, por lo que requiere más de 2 GB de VRAM disponible para ese backend.
- GPU recomendadas: no hay recomendaciones oficiales en la información proporcionada; los datos disponibles corresponden a una NVIDIA GeForce MX450 (2.048 MiB, compute capability 7.5) y a una Intel Iris Xe integrada. El modelo cabe en GPUs de consumo de gama básica, sin necesidad de Tensor Cores.
- Cabe en GPU de consumo: sí, comprobado en MX450 e Iris Xe. El añadido de memoria del proceso durante la inferencia en la MX450 fue de +917 MiB (CUDA) o +848 MiB (Vulkan), muy por debajo de la capacidad dedicada de la GPU.
- Opciones de despliegue: CrispASR v0.8.61 en compilaciones CPU, Vulkan y CUDA 13. La cuantización GGUF es específica de CrispASR; la model card no documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: el RTF medido va de 0,028 (Nano Q8_0 en MX450 por Vulkan, 35,73× tiempo real) a 0,123 (2B Q5_K en Iris Xe, 8,11× tiempo real). El tiempo de carga de pesos oscila entre 0,50 s (Nano en CPU) y 1,57 s (2B en Iris Xe).
- Hallazgo relevante: en la MX450 la diferencia entre Vulkan y CUDA es despreciable (2,12 s frente a 2,21 s), y Vulkan es el backend más eficiente y robusto en esa GPU, mientras que la 2B necesita el backend de Iris Xe por falta de VRAM en la MX450.

## Comparativa con modelos similares

Datos disponibles en la información proporcionada:

| Modelo | Parametros | Contexto | WER (mismo conjunto) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Cohere Transcribe 2 Nano (Q8_0) | ~450M | no disponible | 6,99% (13/186) | Apache 2.0 | safetensors y GGUF |
| Cohere Transcribe 2 (Q5_K) | ~456M según Hub (variante 2B) | no disponible | 6,45% (12/186) | Apache 2.0 | safetensors y GGUF |
| `indic-transcribe-core` Q8 | no disponible | no disponible | línea base registrada en `results_indic_q8_baseline.json` (valor no disponible en la información) | no disponible | no disponible |

No hay datos adicionales que permitan comparar con Whisper u otros sistemas ASR abiertos en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es muy reducido (75,75 segundos y 186 palabras, en su mayoría inglés estadounidense e inglés indio); los WER de 6,45% y 6,99% no son extrapolables a producción general.
- La variante 2B Q5_K agota memoria en Vulkan sobre una GPU de 2.048 MiB; es necesario validar el backend antes de fijar el hardware.
- El WER se reporta como crudo, sin normalización lingüística; los errores en clips de inglés indio incluyen muletillas y repeticiones del tipo «ahh», «aah», «its a it is a» y «uh», que no implican necesariamente fallos de reconocimiento.
- El repositorio solo documenta compatibilidad con CrispASR, una herramienta comunitaria; no hay confirmación de compatibilidad con otros runtimes como llama.cpp, Ollama, vLLM o TGI.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero debe conservarse el aviso de licencia; la model card recoge la declaración de Cohere sobre la publicación de estos pesos.
- El repositorio es un espejo comunitario de terceros (grogumaster) con cuantizaciones de otro usuario (cstr), no una publicación oficial; conviene contrastar con los repositorios de CohereLabs antes de usarlo en producción.
- No hay información sobre sesgos lingüísticos, calidad en los 14 idiomas declarados ni precisión en audio con ruido o en hablantes con acentos no representados en el conjunto de prueba.
- No se han encontrado datos de contexto de audio máximo, latencia de streaming ni comportamiento ante audio de larga duración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grogumaster/cohere-transcribe-2-bench
- Modelo base 2B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cuantizaciones GGUF 2B: https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
- Cuantizaciones GGUF Nano: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Conjunto de evaluación de inglés indio: https://huggingface.co/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
