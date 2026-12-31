# AtomicChat/TinyASR-Persian-GGUF

## Resumen
TinyASR-Persian-GGUF es una versión cuantizada en formato GGUF de un modelo de reconocimiento automático del habla (ASR) en persa (farsi), derivada del modelo base TelegramMessenger/TinyASR y ajustada por AtomicChat. El modelo resuelve la transcripción de audio a texto en persa en entornos locales y sin conexión, con un tamaño muy reducido (63,66 millones de parámetros) y pesos de apenas 43-73 MB según la cuantización, lo que lo hace apto para dispositivos con recursos limitados.

La relevancia ahora es su empaquetado en GGUF para su uso con el motor audio.cpp, que permite ejecutar la inferencia completamente en CPU. La model card reporta una mejora ligera del WER respecto al modelo original en dos conjuntos de evaluación (Common Voice 22 y FLEURS) y ofrece dos cuantizaciones, Q8_0 y Q4_0, con Silero VAD incluido. No se dispone de información sobre la arquitectura interna detallada en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona un parche Zapformer para audio.cpp, sin detalles de arquitectura) |
| Parametros totales | 63.656.866 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_0 |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base TelegramMessenger/TinyASR. La model card menciona que se aplicó un parche denominado Zapformer para audio.cpp y que la inferencia usa un decodificador con cuatro haces (beams) en CPU, pero no se describen capas, mecanismos de atención ni tipo de transformer. El modelo procede de un ajuste fino (finetune) del checkpoint FP32 del modelo base de Telegram, conservando los IDs de tokens originales y empleando cómputo en BF16 con pesos maestros en FP32.

El entrenamiento se realizó sobre un conjunto principal de 11.536 clips de entrenamiento de Common Voice 22 (12,33 horas), con pesos de muestreo por clip del 75% para Common Voice 22 y del 25% para FLEURS. El checkpoint final comparado se fijó tras 300 actualizaciones. La evaluación se hizo con 300 clips de test de Common Voice 22 (seleccionados por orden SHA-256 de nombres de archivo) y 100 clips de test de FLEURS con referencias crudas distintas en el orden de la fuente; se comprobó el SHA-256 del PCM float32 a 16 kHz decodificado en cada variante y se empleó el decodificador de CPU con cuatro haces y un hilo por proceso. La puntuación WER/CER se calcula tras normalización NFC, plegado de mayúsculas y sustitución de puntuación y símbolos por espacios.

## Capacidades
- Reconocimiento automático del habla en persa (transcripción de audio a texto).
- Funcionamiento completamente local y offline mediante audio.cpp en CPU.
- Inclusión de Silero VAD en cada descarga para detección de actividad vocal.
- Ejecución con cuantización de pesos (Q8_0 y Q4_0) optimizada para dispositivos modestos.
- Decodificación por haces (num_beams=4 configurado en el ejemplo de la model card).
- No se reportan capacidades de tool calling, agentes, visión, audio bidireccional ni razonamiento multi-paso.
- Multilingüe: únicamente persa (fa).

## Casos de uso
- Transcripción offline de notas de voz en persa: el modelo, con 43-73 MB y ejecución en CPU, puede integrarse en aplicaciones de escritorio o móviles para convertir grabaciones de reuniones o mensajes de voz sin conexión a internet ni servicios en la nube.
- Subtitulado de vídeo en persa en un pipeline local: dado su tamaño reducido y la inclusión de Silero VAD, permite segmentar y transcribir pistas de audio en tiempo casi real en máquinas sin GPU dedicada.
- Sistemas de atención al cliente por voz en centros de contacto: al ejecutarse en CPU con un hilo, diversos procesos pueden paralelizarse para transcribir llamadas en servidores modestos; la latencia estimada no está disponible, pero el costo de cómputo es bajo.
- Archivado y búsqueda de contenido hablado: transcripción masiva de archivos de audio persas para indexarlos y hacerlos consultables, aprovechando que el modelo puede ejecutarse en varios procesos en paralelo con un hilo cada uno.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: transcripción de conversaciones en persa directamente en el dispositivo, sin enviar datos a terceros, reduciendo costes y manteniendo la privacidad.
- Investigación y docencia en ASR de bajo recurso: el modelo y las cuantizaciones reportadas sirven como línea base reproducible para experimentar con audio.cpp y ajustes en idiomas de bajos recursos, dado que la model card documenta el procedimiento de evaluación.

## Benchmarks y rendimiento
La model card incluye una tabla de WER y CER sobre dos conjuntos de evaluación (Common Voice 22 con 300 clips; FLEURS con 100 clips):

| Modelo | CV22 WER | CV22 CER | FLEURS WER | FLEURS CER |
|---|---:|---:|---:|---:|
| Telegram FP32 | 16,59% | 2,47% | 8,49% | 3,32% |
| Telegram INT4 | 17,31% | 2,56% | 8,38% | 3,57% |
| Fine-tuned FP32 | 16,35% | 2,57% | 8,34% | 2,89% |
| Original Q8_0 | 16,54% | 2,46% | 8,38% | 3,26% |
| Fine-tuned Q8_0 | 16,39% | 2,56% | 8,30% | 2,94% |
| Original Q4_0 | 17,21% | 2,49% | 8,69% | 3,46% |
| Fine-tuned Q4_0 | 16,15% | 2,56% | 8,34% | 3,08% |

Según la model card, las dos descargas reducen el WER en ambas muestras respecto al original con la misma precisión, aunque las diferencias son pequeñas. El CER mejoró en FLEURS pero aumentó ligeramente en Common Voice. Telegram INT4 corresponde a tensores de runtime publicados y reempaquetados para este decodificador.

## Requisitos de hardware
- VRAM estimada: no aplica; inferencia en CPU por diseño con audio.cpp. El tamaño del archivo es de 43,40 MB (Q4_0) y 73,02 MB (Q8_0), más memoria de trabajo para audio y el decodificador (no cuantificada en la información disponible).
- GPU recomendadas: no se reportan; el ejemplo de la model card ejecuta con `--backend cpu --threads 1`.
- Cabe en CPU sin GPU: sí. No se dispone de datos de requisitos para GPU.
- Opciones de despliegue: audio.cpp (revisión b0d6e74d6584f420277f7e675af9cf4d7fede331) con el parche Zapformer de TinyASR-GGUF; se compila con CMake usando `-DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=tinyasr`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AtomicChat/TinyASR-Persian-GGUF | 63,66 M | no disponible | Apache 2.0 | GGUF (Q4_0, Q8_0) | Ajustado para persa, ejecutable en CPU |
| TelegramMessenger/TinyASR | no disponible | no disponible | Apache 2.0 (según el modelo base) | checkpoints FP32/INT4 | Modelo base; evaluación en la tabla de la model card |
| Original Q8_0 / Q4_0 | 63,66 M | no disponible | Apache 2.0 | GGUF | Variantes sin ajuste fino, incluidas en la tabla de benchmarks |

No se conocen otros modelos comparables de ASR en persa en la información disponible.

## Limitaciones y advertencias
- Modelo de un solo idioma (persa); no admite otros idiomas.
- Las puntuaciones se midieron en habla leída y, según la propia model card, pueden no transferirse a conversación natural.
- El solapamiento con datos de preentrenamiento es desconocido, por lo que los resultados de benchmarks pueden estar sesgados.
- Riesgo de alucinación y errores de transcripción en dominios no representados por Common Voice 22 y FLEURS.
- Las mejoras de WER respecto al modelo original son pequeñas; el CER empeoró ligeramente en Common Voice.
- La inferencia requiere compilar audio.cpp con un parche concreto y una revisión específica; no se ofrece integración estándar con runners habituales como llama.cpp u Ollama.
- El nombre de la familia en audio.cpp es `tinyasr`; el parche se distribuye en el repositorio de TinyASR-GGUF de vs4vijay, lo que añade dependencias externas al flujo de compilación.
- No se dispone de requisitos de memoria, latencia ni throughput documentados más allá del ejemplo en CPU con un hilo.
- Licencia Apache 2.0: permite uso comercial, sujeta a los términos del modelo base TelegramMessenger/TinyASR, cuya licencia no aparece explícitamente detallada en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AtomicChat/TinyASR-Persian-GGUF
- Descarga Q8_0: https://huggingface.co/AtomicChat/TinyASR-Persian-GGUF/resolve/main/TinyASR-Persian-Q8_0.gguf
- Descarga Q4_0: https://huggingface.co/AtomicChat/TinyASR-Persian-GGUF/resolve/main/TinyASR-Persian-Q4_0.gguf
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/fa
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Parche Zapformer (TinyASR-GGUF de vs4vijay): https://huggingface.co/vs4vijay/TinyASR-GGUF/tree/fa1eb814490f6183ea41e210bdd72fefa31a3165/source
- Aplicación Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
