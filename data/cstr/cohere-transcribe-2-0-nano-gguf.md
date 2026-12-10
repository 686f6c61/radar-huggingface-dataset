# cstr/cohere-transcribe-2.0-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo compacto de reconocimiento automático del habla (ASR) desarrollado por CohereLabs, con 456 millones de parámetros y una arquitectura de tipo conformer. Resuelve el problema de la transcripción multilingüe de audio en 14 idiomas, incluyendo detección automática de idioma, transcripciones literales o limpias y marcas de tiempo a nivel de palabra con resolución de 10 ms. Esta ficha corresponde concretamente a la cuantización GGUF publicada por el usuario cstr, pensada para el runtime C++/ggml CrispASR, que permite ejecución en CPU, Metal, CUDA y Vulkan.

La relevancia de esta versión GGUF radica en que ofrece un rendimiento prácticamente idéntico al checkpoint original en fp32 con una fracción del tamaño: el archivo Q8_0 ocupa 504 MB y reproduce exactamente el WER de la referencia (5,97% global, 4,67% en el subconjunto "core" de 2.160 clips) sobre un benchmark de 5.010 clips. El modelo base pertenece a la familia Cohere Transcribe 2, que también incluye una variante de 2B parámetros con mayor precisión (4,98% de WER en el mismo benchmark).

La publicación incluye siete variantes de cuantización (de F16 a Q4_K) y una variante opcional con decodificador en Q4_K optimizada para Metal. El modelo conserva los cabezales de marcas de tiempo (CTC y límites de palabra) a precisión completa en todos los archivos, lo que preserva la calidad de la alineación temporal incluso en las cuantizaciones más agresivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder-decoder con cabezales CTC y de límites de palabra) |
| Parámetros totales | 456.018.823 (0,45B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentación interna en ventanas de 35 s; audio más largo se divide en el punto más silencioso de los últimos 5 s de cada ventana |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K, Q5_0, Q4_K, y variante mixta Q8_0/Q4_K (encoder Q8_0, decoder Q4_K) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) más detección automática |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura conformer, un diseño que combina bloques de autoatención con convoluciones para capturar dependencias locales y globales en secuencias de audio. El checkpoint incorpora cabezales de marcas de tiempo duales: uno basado en CTC (resolución de 80 ms) y otro de límites de palabra (resolución de 10 ms), que en esta versión GGUF se mantienen a precisión completa en todos los archivos, tal como en el modelo original. El modelo procesa audio en ventanas de 35 segundos, dividiendo grabaciones más largas en el punto más silencioso de los últimos 5 segundos de cada ventana, con continuidad en las marcas de tiempo entre fragmentos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card del autor de la cuantización no incluye estos datos; se remite a la model card del checkpoint original de CohereLabs para más detalles. El modelo soporta dos modos de transcripción (literal y limpio, que elimina muletillas, falsos arranques y repeticiones) y búsqueda por haz (beam search), aunque las mediciones indican que la decodificación greedy es la opción por defecto recomendada (beam search con ancho 4 solo reduce el WER en 0,10 puntos a 2,1-2,5 veces el tiempo).

## Capacidades

- Transcripción de audio a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma.
- Transcripción literal (verbatim) o limpia (clean), esta última elimina muletillas, falsos arranques y repeticiones.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms mediante los cabezales propios del modelo.
- Salida en formatos SRT y JSON con marcas de tiempo.
- Manejo de audio de cualquier duración mediante fragmentación interna en ventanas de 35 s.
- Procesamiento de audio limpio, ruidoso, susurrado, con números y con puntuación (según el conjunto de evaluación "core").
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera archivos SRT con marcas de tiempo a nivel de palabra (10 ms), lo que permite alinear subtítulos con precisión en producciones audiovisuales multilingües.
- Transcripción de reuniones y entrevistas: con 14 idiomas y detección automática, puede procesar conversaciones multi-participante y producir actas con marcas temporales para revisión posterior.
- Generación de actas clínicas o legales: el modo de transcripción limpia elimina muletillas y repeticiones, adecuado para documentos donde se requiere texto legible sin ruido conversacional.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo por palabra permiten construir índices searchables sobre archivos de audio y vídeo, facilitando la recuperación de fragmentos concretos.
- Transcripción en dispositivos de borde: el archivo Q8_0 (504 MB) y el Q4_K (284 MB) caben en hardware modesto y se ejecutan en CPU mediante CrispASR, lo que permite desplegar ASR local sin dependencia de la nube.
- Procesamiento por lotes de archivos de audio largos: la fragmentación automática en ventanas de 35 s con continuidad temporal permite transcribir horas de audio sin intervención manual.
- Accesibilidad: generación de transcripciones y subtítulos para contenido audiovisual dirigido a personas con discapacidad auditiva, con soporte para 14 idiomas.

## Benchmarks y rendimiento

Resultados de WER (%) sobre un benchmark independiente de 5.010 clips (en, de, fr, es, it, nl, pt), decodificación greedy, transcripciones limpias, medidos en un Mac mini M5 Pro (48 GB, Metal) con `crispasr-server` frente a la implementación de referencia de Cohere en fp32:

| Archivo | Tamaño | WER global | WER core | Texto idéntico a referencia fp32 |
|---|---|---|---|---|
| Cohere referencia fp32 | — | 5,97 | 4,67 | — |
| F16 | 0,86 GiB | 5,97 | 4,66 | 4.979 / 5.010 |
| Q8_0 | 0,47 GiB | 5,97 | 4,67 | 4.938 / 5.010 |
| Q5_K | 0,32 GiB | 6,01 | 4,70 | 4.591 / 5.010 |
| Q5_0 | 0,32 GiB | 5,99 | 4,69 | 4.522 / 5.010 |

Paridad frente a la implementación de referencia de Cohere sobre el conjunto de paridad propio (28 clips FLEURS, 2 por idioma, en modos literal y limpio, más un clip con disfluencias):

| Archivo | Tamaño | Transcripciones exactas | CER | Marcas de palabra idénticas |
|---|---|---|---|---|
| F16 | 919 MB | 56/58 | 0,019% | 934/953 (951 dentro de 10 ms) |
| Q8_0 | 504 MB | 55/58 | 0,048% | 928/953 (948 dentro de 10 ms) |
| Q6_K | 398 MB | 48/58 | 0,135% | 883/953 (911) |
| Q5_K | 339 MB | 51/58 | 0,222% | 837/953 (871) |
| Q5_0 | 339 MB | 47/58 | 0,203% | 880/953 (923) |
| Q4_K | 284 MB | 31/58 | 0,715% | 767/953 (816) |
| Q8_0-dec-Q4_K | 463 MB | 45/58 | 0,309% | 847/953 (862) |

Datos adicionales de rendimiento:

- Beam search (`-bs 4`) reduce el WER solo 0,10 puntos a 2,1-2,5 veces el tiempo; greedy es el valor por defecto recomendado.
- El archivo Q8_0-dec-Q4_K es aproximadamente un 20% más rápido en decodificación en Metal que el Q8_0 (unos 420 ms frente a 530 ms para un clip de 24 s en un M1), a costa de precisión.
- Desactivar las marcas de tiempo (`set_word_timestamps(False)`) acelera la inferencia aproximadamente un 15%.
- El modelo 2B de la misma familia obtiene 4,98% de WER y Cohere Transcribe 03-2026 obtiene 6,58% (Q8_0) en el mismo benchmark de 5.010 clips.
- Advertencia del autor: no colocar un VAD delante del modelo; con Silero VAD el WER del 2B Q5_K empeora de 4,98% a 5,23% y la velocidad se reduce a la mitad en grabaciones largas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo especializado en ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 284 MB (Q4_K) hasta 919 MB (F16) para los pesos; el consumo real depende del runtime y del búfer de audio.
- GPU recomendadas: no se especifican modelos concretos; CrispASR soporta CPU, Metal (Apple Silicon), CUDA y Vulkan.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en cualquier GPU de consumo moderna (por ejemplo, RTX 4090, RTX 3060) e incluso en hardware integrado.
- Opciones de despliegue: CrispASR (CLI, servidor y bindings para Python, Go, Rust, Dart, Java, C#, Ruby), con backend `cohere_v2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en un Apple M1 con Metal, el archivo Q8_0 tarda unos 530 ms en un clip de 24 s y el Q8_0-dec-Q4_K unos 420 ms. En un Mac mini M5 Pro (48 GB, Metal) se ejecutó el benchmark completo de 5.010 clips.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (benchmark 5.010 clips) | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Q8_0) | 0,45B | 14 | 5,97% | Apache 2.0 | GGUF |
| Cohere Transcribe 2 (2B, Q5_K) | 2B | no disponible | 4,98% | Apache 2.0 | GGUF |
| Cohere Transcribe 03-2026 (Q8_0) | no disponible | no disponible | 6,58% | no disponible | GGUF |

La comparativa se limita a los modelos de la misma familia Cohere Transcribe 2 y a la versión 03-2026, únicos datos de comparación presentes en la información proporcionada. No se dispone de datos de otros modelos ASR comparables (Whisper, etc.) en la documentación consultada.

## Limitaciones y advertencias

- El WER global es del 5,97% en el benchmark de referencia; en idiomas como coreano y griego la variante Q8_0-dec-Q4_K empeora respecto al Q8_0, aunque mejora en francés y chino.
- La cuantización Q4_K reduce notablemente la fidelidad: solo 31/58 transcripciones exactas frente a 56/58 del F16, con un CER del 0,715%.
- No se recomienda anteponer un VAD (por ejemplo, Silero VAD): empeora el WER en todos los idiomas y reduce la velocidad a la mitad en grabaciones largas; el modelo ya gestiona el silencio con su fragmentación en ventanas de 35 s.
- El rendimiento en idiomas distintos de los evaluados en el benchmark (en, de, fr, es, it, nl, pt) no está cuantificado en la información disponible; los 14 idiomas soportados no tienen todos mediciones independientes de WER.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en audio de baja calidad más allá de las categorías del conjunto "core" (limpio, ruidoso, susurrado, números, puntuación).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda consultar la model card del checkpoint original de CohereLabs para condiciones adicionales.
- El modelo está especializado exclusivamente en ASR; no soporta generación de texto general, razonamiento, código ni tool calling.
- El tamaño del repositorio es de 3,2 GB, ya que incluye todas las variantes de cuantización; para producción conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- Modelo base (CohereLabs): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
