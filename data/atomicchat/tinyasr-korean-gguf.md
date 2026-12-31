# AtomicChat/TinyASR-Korean-GGUF

## Resumen

TinyASR Korean GGUF es una versión cuantizada en formato GGUF del modelo de reconocimiento automático de voz TinyASR de TelegramMessenger, ajustada específicamente para coreano y publicada por AtomicChat. El modelo resuelve la transcripción de audio en coreano de forma totalmente offline, pensada para ejecutarse en local mediante la librería audio.cpp sin depender de servicios en la nube. Su relevancia radica en que ofrece pesos de muy pequeño tamaño (entre 45 y 75 MB) con licencia Apache 2.0, lo que permite integrar ASR coreano en aplicaciones de escritorio, dispositivos con recursos limitados o pipelines sin conexión.

El modelo parte de los pesos FP32 originales de TinyASR para coreano y ha sido ajustado con datos de Zeroth-Korean y FLEURS. Los pesos completos según los metadatos del Hub son de 65.756.066 parámetros. La arquitectura emplea el codificador Zapformer del modelo base, con decodificación en cuatro haces (num_beams=4) y soporte de detección de actividad de voz (Silero VAD) incluida en cada descarga. El contexto y las capacidades están limitados al reconocimiento de voz en coreano, no a generación de texto general.

La información disponible sobre benchmarks se limita a tasas de error WER y CER evaluadas sobre 300 clips de Common Voice 22 y 100 clips de FLEURS, comparando variantes de cuantización Q8_0 y Q4_0 frente al modelo original de Telegram.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (codificador de TinyASR); no disponible más detalle arquitectónico |
| Parámetros totales | 65.756.066 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (75,27 MB) y Q4_0 (45,65 MB); pequeñas matrices y filas no alineadas retienen mayor precisión |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en TinyASR de TelegramMessenger, cuyo codificador es del tipo Zapformer según el parche de audio.cpp referenciado en la model card. El ajuste fino partió de los pesos FP32 originales para coreano, conservó los IDs de token originales y utilizó computación BF16 con pesos maestros FP32. El conjunto de entrenamiento principal incluyó 9.920 clips aceptados de Zeroth-Korean (22,85 horas), con pesos de muestreo por clip del 75% Zeroth-Korean y 25% FLEURS. Se evaluó el checkpoint final fijo tras 300 actualizaciones.

La cuantización fue realizada por AtomicChat exportando GGUF desde el checkpoint FP32 final. Para Q8_0 se usó cuantización de 8 bits en las matrices elegibles; en Q4_0 se mantuvieron ciertas matrices seleccionadas a 8 bits mientras el resto pasó a 4 bits, conservando mayor precisión en parámetros pequeños y filas no alineadas. Cada descarga incluye Silero VAD. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) en coreano a partir de audio mono de 16 kHz.
- Detección de actividad de voz (VAD) integrada mediante Silero VAD en cada fichero descargado.
- Decodificación con búsqueda por haces (num_beams=4 documentado en el ejemplo de inferencia).
- Ejecución offline y local mediante audio.cpp en backend CPU.
- No dispone de generación de texto general, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.
- Capacidad multilingüe limitada exclusivamente al idioma coreano.

## Casos de uso

- Transcripción de notas de voz en aplicaciones de mensajería local: al ejecutarse en CPU con pesos de 45-75 MB y una arquitectura ligera, el modelo puede convertir audios coreanos en texto sin conexión y sin enviar datos a servidores externos.
- Subtitulado de vídeos y grabaciones en coreano en herramientas de escritorio: la integración con audio.cpp y el soporte de VAD permiten segmentar y transcribir pistas de audio localmente, con un rendimiento de CSV22 WER en torno al 18-20% y CER del 5-7% según la cuantización.
- Asistentes de voz offline para dispositivos con recursos limitados: el tamaño reducido de los pesos permite desplegar reconocimiento coreano en equipos sin GPU dedicada, usando decodificación con cuatro haces en un único hilo de CPU.
- Pipelines de transcripción por lotes en entornos aislados (air-gapped): al ser GGUF con licencia Apache 2.0, se puede integrar en sistemas sin acceso a internet donde no se permite enviar audio a APIs externas.
- Herramientas de accesibilidad para hablantes de coreano: dictado local en aplicaciones de escritorio con retroalimentación inmediata, aprovechando la ejecución en CPU y la ausencia de dependencias de red.
- Preprocesado de audio para análisis posteriores: el modelo puede servir como fase inicial de ASR en sistemas que extraen transcripciones de grabaciones coreanas antes de aplicar análisis de texto o búsqueda documental.

## Benchmarks y rendimiento

La model card publica tasas WER y CER sobre 300 clips de Common Voice 22 y 100 clips de FLEURS. Los valores son edit rates corpus tras normalización NFC, case folding y sustitución de puntuación y símbolos.

| Modelo | CV22 WER | CV22 CER | FLEURS WER | FLEURS CER |
|---|---:|---:|---:|---:|
| Telegram FP32 | 18,41% | 5,95% | 18,29% | 6,50% |
| Telegram INT4 | 18,18% | 5,89% | 14,70% | 4,84% |
| Fine-tuned FP32 | 18,63% | 6,52% | 15,04% | 4,90% |
| Original Q8_0 | 18,68% | 6,04% | 17,68% | 6,37% |
| Fine-tuned Q8_0 | 18,50% | 6,55% | 15,31% | 4,99% |
| Original Q4_0 | 20,58% | 7,17% | 19,72% | 7,22% |
| Fine-tuned Q4_0 | 19,86% | 7,01% | 15,11% | 4,90% |

Menor es mejor. El ajuste fino FP32 redujo el WER en CV22 respecto a Telegram FP32 (18,63% frente a 18,41%, es decir, lo empeoró ligeramente) y mejoró FLEURS WER de 18,29% a 15,04%. En Q8_0, el modelo ajustado mantiene mejor WER en FLEURS (15,31% frente a 17,68%) pero aumenta CV22 CER de 6,04% a 6,55%. Telegram INT4 presenta los mejores WER en ambos conjuntos respecto a las descargas. El ajuste fino FP32 también incrementó el CER de Common Voice con respecto al original (5,95% a 6,52%).

## Requisitos de hardware

- VRAM estimada: al ejecutarse en audio.cpp con backend CPU, no requiere VRAM; los tamaños de fichero son de 75,27 MB (Q8_0) y 45,65 MB (Q4_0), por lo que cabe holgadamente en memoria RAM en cualquier equipo moderno.
- GPU recomendadas: no disponible información sobre aceleración GPU específica; el ejemplo documentado usa-take CPU con un único hilo por proceso.
- Compatibilidad con GPU de consumo: el modelo no necesita GPU; está optimizado para CPUs por su tamaño reducido.
- Opciones de despliegue: audio.cpp (revisión probada b0d6e74d6584f420277f7e675af9cf4d7fede331) con el parche Zapformer tinyasr-zapformer.patch; el ejemplo ejecuta `audiocpp_cli --task asr --family tinyasr --backend cpu --threads 1 --request-option num_beams=4 --language ko`. No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no se publican datos de latencia ni throughput; la evaluación se realizó en CPU con cuatro haces y un hilo por proceso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER/CER CV22 | WER/CER FLEURS | Licencia | Formato |
|---|---|---|---|---|---|---|
| TinyASR-Korean-GGUF (Q8_0 ajustado) | 65.756.066 | no disponible | 18,50% / 6,55% | 15,31% / 4,99% | Apache 2.0 | GGUF |
| TinyASR-Korean-GGUF (Q4_0 ajustado) | 65.756.066 | no disponible | 19,86% / 7,01% | 15,11% / 4,90% | Apache 2.0 | GGUF |
| TelegramMessenger/TinyASR FP32 | 65.756.066 | no disponible | 18,41% / 5,95% | 18,29% / 6,50% | Apache 2.0 (según metadatos) | Safetensors (presumible, no confirmado en la información) |
| TelegramMessenger/TinyASR INT4 | 65.756.066 | no disponible | 18,18% / 5,89% | 14,70% / 4,84% | Apache 2.0 (según metadatos) | no disponible |

## Limitaciones y advertencias

- El ajuste fino empeoró el CER en Common Voice respecto al modelo original de Telegram (de 5,95% a 6,52% en FP32), por lo que en determinados dominios el modelo base original puede ser preferible.
- Las descargas Q8_0 y Q4_0 presentan WER superior a la variante INT4 de Telegram en ambos conjuntos evaluados.
- El modelo solo soporta coreano; cualquier audio en otro idioma no está cubierto.
- El alcance está restringido a ASR: no hay capacidades de generación de texto ni razonamiento.
- El esquema Q4_0 mantiene matrices seleccionadas a 8 bits, pero el error sigue siendo mayor que Q8_0 (por ejemplo, CV22 CER 7,01% frente a 6,55%).
- La integración local requiere una revisión concreta de audio.cpp y un parche Zapformer; no hay disponibilidad documentada en pipelines alternativos como vLLM u Ollama.
- No se han publicado límites de contexto, sesgos ni datos de alucinación; el uso en producción debería validarse con transcripciones revisadas por humanos.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribución correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/TinyASR-Korean-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original FP32 coreano: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/ko
- Dataset Zeroth-Korean: https://huggingface.co/datasets/kresnik/zeroth_korean
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Parche Zapformer TinyASR: https://huggingface.co/vs4vijay/TinyASR-GGUF
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Web Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
