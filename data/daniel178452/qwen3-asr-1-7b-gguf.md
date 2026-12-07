# Daniel178452/Qwen3-ASR-1.7B-gguf

## Resumen

Qwen3-ASR 1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba. A diferencia de aproximaciones clásicas como el encoder-decoder de Whisper o el transductor de Parakeet, este modelo combina un encoder de audio con un LLM Qwen3 como decodificador, lo que le permite transcribir 30 idiomas y 22 dialectos chinos con detección automática de idioma. El repositorio aquí descrito es una conversión a formato GGUF realizada por handy-computer para el motor transcribe.cpp, redistribuida por Daniel178452 como copia fiel para el proyecto surr, una aplicación de dictado por voz para KDE Plasma.

El modelo resuelve el problema de la transcripción local de voz sin conexión a internet, con especial énfasis en portugués de Brasil conversacional (donde obtiene un WER del 19,50% en el conjunto CORAA y del 13,64% en la evaluación general de surr). Su tamaño de 1.700 millones de parámetros nominales (2.038.078.608 parámetros reales según safetensors) lo sitúa en un rango manejable para GPU de consumo, aunque la model card lo describe como "pesado": 2,19 GB en cuantización Q8_0.

Esta ficha documenta la versión GGUF Q8_0, que es la única publicada en el repositorio y que se distribuye bajo licencia Apache 2.0. Es relevante ahora porque demuestra un patrón arquitectónico emergente (encoder de audio + LLM) aplicado a ASR, y porque permite inferencia local en hardware modesto mediante transcribe.cpp con soporte Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + LLM Qwen3 como decodificador (no disponible el detalle exacto de capas) |
| Parametros totales | 2.038.078.608 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk (30 idiomas) mas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3-ASR-1.7B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida en la que un encoder de audio procesa la señal y alimenta un LLM basado en Qwen3 que genera la transcripción. La model card lo describe explícitamente como "un modelo de audio con un LLM dentro", diferenciándolo del esquema encoder-decoder de Whisper y del transductor de Parakeet. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es el uso del LLM como decodificador, lo que presumiblemente aporta capacidades de modelado de lenguaje que mejoran la transcripción de habla espontánea (de ahí su buen resultado en CORAA, un corpus conversacional). La conversión a GGUF para transcribe.cpp la realizó handy-computer; la copia redistribuida por Daniel178452 es idéntica (mismo SHA-256: `9a0d81792dfea2d5f278b8a63deb3ea6e02139ce42c2301f32ea19c4f77526b7`) y no introduce cambios. No se detalla en la información disponible el esquema de atención, la longitud de contexto ni innovaciones como decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en 30 idiomas, incluyendo chino mandarín, inglés, cantonés, árabe, alemán, francés, español, portugués, indonesio, italiano, coreano, ruso, tailandés, vietnamita, japonés, turco, hindi, malayo, neerlandés, sueco, danés, finés, polaco, checo, filipino, persa, griego, rumano, húngaro y macedonio.
- Reconocimiento de 22 dialectos chinos además del mandarín estándar.
- Detección automática de idioma en la señal de audio.
- Buen rendimiento en habla espontánea y conversacional (corpus CORAA), no solo en lectura de textos.
- Procesamiento local sin conexión a internet.
- Integración con el motor transcribe.cpp y con la aplicación surr para dictado.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Dictado por voz en el escritorio: integrado en surr, el usuario mantiene pulsada la tecla Pausa, habla y el texto se pega en la posición del cursor, con el audio sin salir del ordenador. Adecuado por su funcionamiento offline y su soporte de portugués conversacional.
- Transcripción de reuniones y archivos de audio/vídeo: mediante `surr --transcribe meeting.mp3 --provider local --model qwen3-asr-1.7b-q8_0 --language pt --output meeting.srt` se generan subtítulos SRT localmente. Útil para equipos que no pueden enviar audio a servicios en la nube.
- Subtitulado de contenido multilingüe: la detección automática de idioma y los 30 idiomas soportados permiten procesar material en varios idiomas sin configurar el idioma manualmente.
- Atención al cliente con transcripción de llamadas: el modelo puede convertir grabaciones de llamadas en texto para análisis de calidad, siempre que se ejecute en infraestructura propia y se cumplan las obligaciones legales de tratamiento de datos.
- Investigación lingüística y corpus de habla: su rendimiento en habla espontánea (CORAA, WER 19,50%) lo hace útil para transcribir entrevistas y grabaciones de campo en portugués de Brasil y otros idiomas.
- Accesibilidad: conversión de voz a texto para personas con movilidad reducida en un entorno de escritorio Linux (Kubuntu/KDE Plasma) sin depender de servicios externos.
- Procesamiento por lotes en estaciones de trabajo con GPU: al ejecutarse con transcribe.cpp y soporte Vulkan, puede procesar colas de archivos WAV de 16 kHz mono en una máquina con gráfica dedicada.

## Benchmarks y rendimiento

La model card proporciona resultados de WER (menor es mejor) medidos por surr el 30 de noviembre de 2026 en una RTX 3060 sobre conjuntos de habla en portugués de Brasil. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

| Conjunto | Metrica | Resultado |
|---|---|---|
| CORAA (portugues brasileno conversacional) | WER | 19,50% |
| Evaluacion general de surr en pt-BR | WER | 13,64% |
| FLEURS (919 frases leidas, pt-BR) | WER | no disponible (la model card se trunca) |
| MuPe (pt-BR) | WER | no disponible (la model card se trunca) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 2,19 GB (2,03 GiB); se recomienda al menos 3-4 GB de VRAM para margen de trabajo en GPU, o ejecución en CPU con suficiente RAM.
- GPU recomendadas: RTX 3060 (usada en las mediciones de surr), así como GPUs con soporte Vulkan. Para mayor throughput, A100 o H100, aunque el modelo es pequeño y no las aprovecha plenamente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3060, RTX 4060, etc.). La model card lo califica de "pesado" dentro del catálogo de surr y lo posiciona como opción de respaldo para quienes tienen gráfica.
- Opciones de despliegue: transcribe.cpp (con `-DTRANSCRIBE_VULKAN=ON` para GPU), la aplicación surr (versión 0.6 o superior), y los pesos originales con el paquete `qwen-asr` y vLLM.
- Latencia y throughput: no disponible. Las mediciones se hicieron en una RTX 3060 pero no se reportan tiempos por audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR 1.7B (este, GGUF) | 2.038.078.608 | no disponible | Encoder de audio + LLM Qwen3 | Apache 2.0 | GGUF en HF, transcribe.cpp, surr |
| Whisper (variantes) | no disponible en la informacion | no disponible | Encoder-decoder | no disponible en la informacion | no disponible en la informacion |
| Parakeet | no disponible en la informacion | no disponible | Transductor | no disponible en la informacion | no disponible en la informacion |

La model card menciona Whisper y Parakeet como alternativas arquitectónicas, pero no proporciona sus parámetros, contexto, rendimiento ni licencia, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio contiene únicamente la cuantización Q8_0; no hay versiones Q4, Q5 ni otras, lo que limita el ajuste fino de VRAM.
- La model card se trunca en la sección de rendimiento: faltan los resultados de FLEURS y MuPe, por lo que la evaluación en habla leída no está completa en la información disponible.
- Es un modelo ASR: no se documentan capacidades de razonamiento general, tool calling ni agentes, pese a contener un LLM Qwen3 internamente.
- Riesgo de alucinación inherente a los sistemas ASR basados en LLM: puede generar texto plausible que no corresponde al audio, especialmente con ruido o acentos no representados en el entrenamiento.
- Los resultados de WER proceden de una única evaluación en portugués de Brasil sobre una RTX 3060; el rendimiento en otros idiomas y dialectos no está cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el redistribuidor no es el autor original: la responsabilidad sobre el modelo recae en Qwen. Se recomienda conservar los avisos de NOTICE y ORIGIN.md.
- La copia existe para garantizar la disponibilidad de la descarga si el origen desaparece; no debe interpretarse como una versión mejorada o modificada.
- Para producción, verificar el SHA-256 antes de usar el archivo y validar el WER en el dominio concreto de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/Qwen3-ASR-1.7B-gguf
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversión GGUF original: https://huggingface.co/handy-computer/Qwen3-ASR-1.7B-gguf/tree/92282af1610a2db19d66f2bef1e260f5deca782d
- Proyecto surr: https://github.com/DanielFreitasDev/surr
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Paper referenciado (arXiv 2601.21337): https://arxiv.org/abs/2601.21337
- README en portugués de Brasil: https://huggingface.co/Daniel178452/Qwen3-ASR-1.7B-gguf/blob/main/README.pt-BR.md
- Licencia: https://huggingface.co/Daniel178452/Qwen3-ASR-1.7B-gguf/blob/main/LICENSE
