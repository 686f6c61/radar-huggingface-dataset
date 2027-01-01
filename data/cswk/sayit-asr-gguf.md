# cswk/sayit-asr-gguf

## Resumen
SayIt ASR GGUF es un repositorio de siete pesos ASR (reconocimiento automático de habla) en formato GGUF preparados para transcribe.cpp, la librería de inferencia C/C++ basada en ggml que utiliza la aplicación de dictado por voz SayIt para Windows. El autor, cswk, publica reuploads byte-idénticos de las conversiones originales de handy-computer, sin recuantización ni reentrenamiento, para no depender de que un repositorio de terceros siga disponible. No es un modelo único, sino un catálogo empaquetado que cubre desde 253 MB hasta 1,52 GB y desde inglés monolingüe hasta más de 30 idiomas.

Los modelos de origen son Parakeet y Nemotron (NVIDIA), SenseVoice y Fun-ASR-Nano (Alibaba FunAudioLLM) y Qwen3-ASR 0.6B/1.7B (Alibaba Qwen). Todos los pesos giran en torno a los 0,6B parámetros, con la excepción de Qwen3-ASR 1.7B. El dato de parámetros de pesos completos que reporta el Hub (829.791.840) corresponde al índice del repositorio y no a un único modelo.

Su relevancia actual es práctica: permite dictado por voz completamente local en hardware de consumo con requisitos de RAM inferiores a 3 GB, usado por SayIt para transcribir y limpiar texto en el cursor mediante un atajo de teclado. La licencia es mixta: cada archivo hereda la licencia de su modelo base y no es una licencia unificada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ASR de tipo encoder-decoder/conformer y autoregresiva segun archivo; etiquetas `general.architecture` propias de transcribe.cpp: `sensevoice`, `funasr_nano`, `parakeet`, `qwen3_asr` |
| Parametros totales | ~0,6B por modelo (Parakeet 0.6B, Nemotron 0.6B, SenseVoiceSmall, Fun-ASR-Nano 2512, Qwen3-ASR 0.6B); 1,7B en Qwen3-ASR 1.7B. Hub reporta 829.791.840 de pesos completos en el repo |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (uno o dos por modelo) |
| Idiomas soportados | zh, en, ja, ko, yue en SenseVoiceSmall; inglés en Parakeet; zh, en, ja en Fun-ASR-Nano; 32 locales en Nemotron (incluye es, fr, de, it, pt, nl, ru, ar, hi, tr, vi, uk); 30+ en Qwen3-ASR |
| Licencia | Mixta (`mixed-upstream-licenses`); hereda la licencia de cada modelo base |
| Formato de pesos | GGUF específico de transcribe.cpp (no cargable en llama.cpp ni whisper.cpp) |

## Arquitectura y entrenamiento
El repositorio agrupa conversiones a GGUF de modelos base distintos. Parakeet (NVIDIA) y Nemotron 3.5 ASR streaming (NVIDIA) son modelos ASR de ~0,6B orientados a streaming; SenseVoiceSmall y Fun-ASR-Nano 2512 provienen de Alibaba FunAudioLLM; Qwen3-ASR 0.6B y 1.7B provienen de Alibaba Qwen y son autoregresivos, con coste extra de KV cache y buffers de cálculo (700 MB a 1 GB por encima de los pesos). Las etiquetas de arquitectura GGUF (`sensevoice`, `funasr_nano`, `parakeet`, `qwen3_asr`) son propias de transcribe.cpp y determinan la compatibilidad.

No hay entrenamiento propio en este repositorio: los archivos son reuploads byte-idénticos de handy-computer sin recuantización, reentrenamiento ni modificación. Por tanto, no hay detalles nuevos de dataset, número de tokens, RLHF/DPO ni innovaciones técnicas introducidas aquí; toda la información de entrenamiento pertenece a las model cards originales de NVIDIA, FunAudioLLM y Qwen.

## Capacidades
- Transcripción de voz a texto (ASR) local, en modo dictado o fichero.
- Dictado con limpieza de texto por IA para inserción en el cursor (caso principal de SayIt).
- Multilingüe variable según archivo: inglés solo (Parakeet), cinco idiomas (SenseVoiceSmall), tres (Fun-ASR-Nano) y 30-32 (Qwen3-ASR y Nemotron).
- Reconocimiento en streaming en Nemotron 3.5 ASR streaming.
- Ejecución en CPU/GPU de consumo vía transcribe.cpp (ggml).
- Sin soporte de tool calling, visión, audio generativo ni razonamiento multi-paso: son modelos ASR, no LLM conversacionales.

## Casos de uso
- Dictado local en Windows: SayIt usa estos pesos para convertir voz en texto limpio insertado en el cursor mediante un atajo, sin enviar audio a la nube y con menos de 3 GB de RAM residente.
- Transcripción en inglés con máxima precisión y velocidad: Parakeet Q4_K_M rinde mejor que el resto en inglés (WER 1,62 % en LibriSpeech test-clean upstream) y responde cadena vacía en audio en chino, por lo que se elige como opción por defecto para usuarios anglófonos.
- Dictado multilingüe amplio: Nemotron cubre 32 locales (español, francés, alemán, italiano, portugués, etc.), útil para equipos con usuarios de varios idiomas aunque su precisión sea inferior.
- Subtitulado o notas en chino/japonés/coreano: SenseVoiceSmall o Fun-ASR-Nano ofrecen transcripción en esos idiomas con huella mínima (253-891 MB), adecuados para integrarse en aplicaciones de escritorio.
- Integración en pipelines de audio offline: los GGUF de transcribe.cpp permiten incrustar ASR en herramientas C/C++ sin Python, útil en transcripción por lotes en máquinas sin GPU.
- Evaluación comparativa de modelos ASR en un mismo runtime: los siete pesos permiten probar distintos modelos con la misma API de transcribe.cpp, útil para elegir el equilibrio precisión/memoria en un producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita dos cifras upstream:

| Modelo | Metrica | Valor |
|---|---|---|
| Parakeet unified-en 0.6B (Q4_K_M) | WER LibriSpeech test-clean (upstream) | 1,62 % |
| Fun-ASR-Nano 2512 | WER (upstream) | 1,79 % |
| Qwen3-ASR 0.6B | WER (upstream) | 2,11 % |

## Requisitos de hardware
- RAM residente medida al cargar: Parakeet Q4_K_M ~0.9 GB; SenseVoiceSmall Q8_0 ~0.35 GB; Nemotron Q4_K_M ~1.05 GB; Fun-ASR-Nano Q8_0 ~1.4 GB; Qwen3-ASR 0.6B Q8_0 ~1.5 GB; Qwen3-ASR 1.7B Q4_K_M ~2.3 GB; Qwen3-ASR 1.7B Q5_K_M ~2.6 GB.
- Tamaño en disco: desde 253 MB (SenseVoiceSmall) hasta 1,52 GB (Qwen3-ASR 1.7B Q5_K_M).
- Todos los archivos caben en portátiles y equipos de consumo; no requieren GPU dedicada. Los modelos autoregresivos (Qwen3-ASR) suman 700 MB-1 GB sobre los pesos para KV cache y buffers.
- Despliegue: únicamente transcribe.cpp (librería ggml MIT); no son cargables por llama.cpp ni whisper.cpp.
- GPU recomendadas, latencia y throughput: no disponibles en la información proporcionada (la model card ordena los modelos de más rápido a más lento sin cifras).

## Comparativa con modelos similares
| Modelo (dentro del repo) | Parametros | Idiomas | Idioma principal | Tamano | RAM en uso | Licencia |
|---|---|---|---|---|---|---|
| Parakeet unified-en 0.6B Q4_K_M | ~0,6B | 1 | inglés | 477 MB | ~0.9 GB | heredada del base (NVIDIA) |
| SenseVoiceSmall Q8_0 | ~0,6B (small) | 5 | zh, en, ja, ko, yue | 253 MB | ~0.35 GB | heredada (FunAudioLLM) |
| Nemotron 3.5 ASR 0.6B Q4_K_M | ~0,6B | 32 locales | multilingüe | 496 MB | ~1.05 GB | heredada (NVIDIA) |
| Fun-ASR-Nano 2512 Q8_0 | nano | 3 | zh, en, ja | 891 MB | ~1.4 GB | heredada (FunAudioLLM) |
| Qwen3-ASR 0.6B Q8_0 | 0,6B | 30+ | multilingüe | 850 MB | ~1.5 GB | heredada (Qwen) |
| Qwen3-ASR 1.7B Q4_K_M/Q5_K_M | 1,7B | 30+ | multilingüe | 1,32/1,52 GB | ~2.3/2.6 GB | heredada (Qwen) |

Comparativa frente a ASR externos (Whisper, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias
- No son cargables por llama.cpp ni whisper.cpp; usar otra herramienta con GGUF del mismo nombre fallará aunque el checksum sea correcto.
- Parakeet devuelve cadena vacía en audio en chino; no sirve como opción por defecto generalista.
- Nemotron cubre 32 locales pero con menor precisión que las alternativas especializadas.
- Nemotron y Qwen3-ASR son modelos de ~0,6B y 1,7B con reconocimiento amplio pero sin garantías de precisión por idioma publicadas aquí.
- Licencias mixtas: cada archivo hereda la del modelo base; verificar la licencia de cada empresa (NVIDIA, FunAudioLLM, Qwen) antes de uso comercial.
- La model card advierte de que el autor del repo no entrenó ni recuantizó los modelos; cualquier problema de calidad proviene de los modelos originales.
- Sin datos publicados de latencia, throughput ni benchmarks comparativos internos en el repositorio.
- No aptos para tareas más allá de ASR (no tool calling, no visión, no razonamiento conversacional).

## Enlaces
- Hugging Face: https://huggingface.co/cswk/sayit-asr-gguf
- SayIt (app): https://github.com/crosswk/SayIt
- Handy: https://github.com/cjpais/Handy
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Organización handy-computer: https://huggingface.co/handy-computer
- Modelos base:
  - https://huggingface.co/nvidia/parakeet-unified-en-0.6b
  - https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
  - https://huggingface.co/FunAudioLLM/SenseVoiceSmall
  - https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
  - https://huggingface.co/Qwen/Qwen3-ASR-0.6B
  - https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversiones upstream: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf, https://huggingface.co/handy-computer/SenseVoiceSmall-gguf, https://huggingface.co/handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf, https://huggingface.co/handy-computer/Fun-ASR-Nano-2512-gguf, https://huggingface.co/handy-computer/Qwen3-ASR-0.6B-gguf, https://huggingface.co/handy-computer/Qwen3-ASR-1.7B-gguf
- Licencias: https://huggingface.co/cswk/sayit-asr-gguf#licenses
