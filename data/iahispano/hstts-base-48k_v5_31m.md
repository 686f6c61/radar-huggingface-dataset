# IAHispano/HSTTS-Base-48k_v5_31M

## Resumen

HSTTS-Base-48k V5 (identificador `HSTTS-Base-48k_v5_31M`) es un modelo de síntesis de voz (text-to-speech) de 30,64 millones de parámetros desarrollado por IAHispano. Forma parte del ecosistema HSVC (Harmonic-Spectral Voice Conversion) y está diseñado para operar de forma nativa en el espacio latente `SpIn v2` de 260 dimensiones a 48 kHz, emparejado con el decodificador HSVC-Base-48k V5 de 21,8 millones de parámetros.

El modelo resuelve la síntesis de voz multilingüe de alta fidelidad sin necesidad de un vocoder neuronal separado: predice el cuello de botella lingüístico de 256 dimensiones del codificador HSVC V5 (con separación de hablante) y 4 controles de prosodia a 50 Hz mediante Conditional Flow-Matching con transporte óptimo (OT-CFM). Este mismo checkpoint habilita tres modos de síntesis unificados: TTS multilingüe con 597 voces integradas, reutilización directa de checkpoints de conversión de voz y clonación one-shot a partir de una referencia de 3-10 segundos.

Es relevante por su tamaño reducido (116,95 MiB en FP32, 58,52 MiB en FP16), su licencia MIT permisiva, su cobertura de 9 idiomas (inglés, español, árabe, hindi, portugués, ruso, tamil, turco y vietnamita) y su velocidad de inferencia superior a 17× tiempo real sobre una RTX 3060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional Flow-Matching con transporte óptimo (OT-CFM) sobre espacio latente SpIn v2 |
| Parametros totales | 30,64 M (acoustic model); 21,8 M en el decoder HSVC-Base-48k V5 emparejado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; opera sobre clips en eSpeak-IPA) |
| Tipos de cuantizacion | FP32 y FP16 (checkpoints publicados) |
| Idiomas soportados | en, es, ar, hi, pt, ru, ta, tr, vi |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

HSTTS-Base-48k V5 es un modelo acústico OT-CFM (Optimal-Transport Conditional Flow-Matching) que predicen el cuello de botella del codificador HSVC V5: un bottleneck lingüístico de 256 dimensiones con separación de hablante, más 4 controles de prosodia, todo a 50 Hz en el espacio latente SpIn v2 de 260 dimensiones. La síntesis se completa con el decodificador HSVC-Base-48k V5 (21,8 M), que reconstruye audio a 48 kHz sin vocoder adicional.

El entrenamiento se realizó durante 120.000 pasos sobre 286.950 clips en formato eSpeak-IPA en 9 idiomas, procedentes de los datasets `IAHispano/hsvc-48k-flac-756h` y `IAHispano/hsvc-48k-flac-756h-transcripts`. Se publican dos checkpoints: uno en FP32 (120k pasos, 116,95 MiB) y otro en FP16 (58,52 MiB) para inferencia ligera. La clonación one-shot emplea el `HSVCReferenceEncoder` (5,06 MiB) para extraer el timbre de referencia. No se indica en la información disponible si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) multilingüe en 9 idiomas (`en`, `es`, `ar`, `hi`, `pt`, `ru`, `ta`, `tr`, `vi`).
- TTS con 597 voces integradas en 48 kHz.
- Conversión de voz (voice conversion, HSVC) reutilizando checkpoints de usuario fine-tuneados.
- Clonación one-shot zero-shot a partir de una referencia de 3-10 segundos mediante `HSVCReferenceEncoder`.
- Control de prosodia (4 controles integrados en el espacio latente).
- Inferencia controlable por número de pasos ODE (por ejemplo, 16 pasos en los benchmarks).
- Integración con el paquete PyPI `hsvc[tts]` (>=5.1.0) y la aplicación Applio.
- Soporte de entrada eSpeak-IPA (fonemas IPA) para el texto.

## Casos de uso

- **Atención al cliente automatizada**: síntesis multilingüe de respuestas en 9 idiomas con 597 voces integradas, sin vocoder adicional, adecuada para IVR y asistentes conversacionales que necesitan latencia baja (>17× RT) sobre GPU consumer.
- **Generación de audiolibros y contenido de podcast**: audio nativo a 48 kHz con control de prosodia (4 controles), apropiado para producción editorial de alta fidelidad.
- **Clonación de voz bajo consentimiento**: clonación one-shot desde una referencia de 3-10 s con el `HSVCReferenceEncoder`, útil para doblaje personalizado cuando existe consentimiento explícito del hablante.
- **Doblaje y localización**: reutilización nativa de checkpoints HSVC V5 fine-tuneados por usuario para localizar contenido manteniendo la voz del actor de doblaje y la sincronía prosódica.
- **Accesibilidad y lectura asistida**: lectura de textos en pantalla en múltiples idiomas, con la ventaja de un modelo de 30,64 M que puede ejecutarse en GPUs modestas o en edge con FP16.
- **Prototipado en pipelines de investigación**: integración con `pip install "hsvc[tts]"` y la CLI `hsvc tts` para experimentos reproducibles de TTS/VC sin montar infraestructura de vocoders separados.
- **Aplicaciones de bajo recursos**: por su tamaño (58,52 MiB en FP16), es viable en entornos con VRAM limitada o en despliegues embebidos con GPUs consumer.

## Benchmarks y rendimiento

Resultados publicados en RTX 3060 Ti, 16 pasos ODE, 48 kHz:

| Modo | EN WER / CER ↓ | ES WER / CER ↓ | WavLM-SV ↑ | WeSpeaker ↑ | Velocidad ↑ |
|---|---|---|---|---|---|
| Reutilización VC nativa `p225` V5 | 10,08% / 4,36% | — / 6,40% | 0,899 (EN) / 0,794 (ES) | 0,716 (EN) / 0,601 (ES) | 21,7–21,9× RT |
| One-shot zero-shot (ref. `p225` 10 s) | 7,75% / 2,79% | 19,32% / 5,21% | 0,799 (EN) / 0,770 (ES) | no disponible | 17,8–18,5× RT |
| Voces integradas V5 (`hifi_6097` / `es_ar_m_02484`) | 10,08% / 3,83% | — / 5,69% | no disponible | no disponible | 22,0–22,1× RT |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el modelo acústico ocupa 116,95 MiB en FP32 y 58,52 MiB en FP16, más el decodificador HSVC-Base-48k V5 (21,8 M) y el `HSVCReferenceEncoder` (5,06 MiB) para one-shot. En conjunto, cabe holgadamente en GPUs consumer.
- **GPU recomendadas**: benchmarks publicados sobre NVIDIA RTX 3060 Ti; por tamaño no hay impedimento para GPUs consumer de gama media (RTX 3060 o superiores).
- **Cabe en GPU consumer**: sí, el paquete completo en FP16 ronda unas decenas de MiB de pesos.
- **Opciones de despliegue**: paquete PyPI `hsvc[tts]` (>=5.1.0) con CLI `hsvc tts`; integración con Applio (app y demo en Space). No se documentan vLLM, llama.cpp ni TGI (son para modelos de lenguaje).
- **Latencia y throughput estimados**: 17,8–22,1× RT en RTX 3060 Ti según el modo (16 pasos ODE).

## Comparativa con modelos similares

No se han publicado comparativas directas frente a otros modelos en la información disponible. Por categoría (TTS de tamaño reducido y clonación one-shot), los posibles equivalentes serían sistemas como XTTS-v2 (Coqui), F5-TTS o Piper, pero no se dispone de datos de comparación en la documentación recibida, por lo que se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HSTTS-Base-48k V5 | 30,64 M (+ 21,8 M decoder) | no disponible | MIT | 48 kHz, 9 idiomas, one-shot, VC reutilizable |
| XTTS-v2 | no disponible | no disponible | no disponible | no comparado en la información disponible |
| F5-TTS | no disponible | no disponible | no disponible | no comparado en la información disponible |

## Limitaciones y advertencias

- El modelo se ha entrenado con datos de hablantes reales; no se documentan análisis de sesgos ni sesgos conocidos en la información disponible.
- Riesgo de alucinación y de Artefactos prosódicos: no se reportan estudios; en TTS, WER/CER y métricas de similitud de hablante (WavLM-SV, WeSpeaker) son los indicadores disponibles, con rendimiento inferior en español en modo zero-shot (CER 5,21% frente a 2,79% en inglés).
- La cobertura idiomática se limita a los 9 idiomas listados; no se documentan capacidades fuera de ese conjunto.
- **Restricción ética**: la clonación de voz requiere consentimiento explícito del hablante objetivo; se prohíbe la suplantación o spoofing no consentido. La licencia es MIT, pero las condiciones de uso responsable del autor prevalecen en casos de clonación.
- El benchmark one-shot en español obtiene WER notablemente alto (19,32%) frente a inglés (7,75%), lo que debe considerarse en producción.
- No se indica cuantización más allá de FP16; para despliegues en CPU o entornos muy limitados habría que evaluar conversiones adicionales no publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/IAHispano/HSTTS-Base-48k_v5_31M
- Decodificador emparejado: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Artículo completo (PDF): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper.pdf
- Artículo compacto de 5 páginas (PDF): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper_Compact_5p.pdf
- Paquete PyPI: https://pypi.org/project/hsvc/
- Código: https://github.com/IAHispano/HSVC
- Aplicación Applio: https://github.com/IAHispano/Applio
- Demo en Hugging Face Space: https://huggingface.co/spaces/blaise-tk/Applio
- Dataset: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h
- Transcripciones del dataset: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h-transcripts
