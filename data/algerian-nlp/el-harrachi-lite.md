# algerian-nlp/EL-HARRACHI-Lite

## Resumen

EL-HARRACHI-Lite (الحراشي لايت) es un modelo ligero de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado por Kamel Touati y el colectivo Algerian NLP. Se trata de un ajuste fino de `hexgrad/Kokoro-82M` (arquitectura StyleTTS2 + iSTFTNet) adaptado al dariya argelino (`arq`) con soporte para alternancia de código (code-switching) con francés, algo habitual en el habla cotidiana de Argelia.

El modelo incluye tres personas vocales preentrenadas (`kahwa`, `rawi`, `loubna`) que no requieren audio de referencia en inferencia, y genera audio mono a 24 kHz. Su relevancia radica en cubrir un hueco poco atendido: la síntesis de voz de alta calidad para un dialecto árabe con recursos limitados, con un tamaño de repositorio de solo 0,3 GB que permite desplegarlo en hardware modesto.

La evaluación formal de calidad (MOS, inteligibilidad mediante ASR round-trip, similitud de hablante) no está publicada; solo existen diagnósticos acústicos automatizados sobre 75 generaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 + PL-BERT de 12 capas + vocoder iSTFTNet) |
| Parámetros totales | 82 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | `arq` (dariya argelino) con code-switching a francés |
| Licencia | algerian-nlp-community-model-1.0 (con términos upstream aplicables) |
| Formato de pesos | PyTorch (`kokoro_arabic.pth`), vectores de voz en `voices/*.pt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kokoro-82M: un backbone StyleTTS2 con un codificador de texto PL-BERT de 12 capas y un vocoder iSTFTNet que produce audio mono a 24 kHz con 80 canales mel. El vocabulario de fonemas es una tabla de 178 posiciones IPA/puntuación definida en `config.json`, que mapea de forma nativa los fonemas `ɡ` (slot 92), `q` (slot 59), `v` (slot 64) y `p` (slot 58). La model card documenta un parche opcional para los símbolos faríngeos: `ʕ` (ع) al slot 7 y `ħ` (ح) al slot 8.

El ajuste se realizó sobre tres datasets de audio argelino: `oddadmix/arabic-audio-collection-algerian-kahwa-postcast`, `oddadmix/arabic-audio-collection-algerian-loubna-stories` y `oddadmix/arabic-audio-collection-algerian-rawi`. No se especifica el número de horas de audio, la composición exacta ni si hubo etapas de RLHF o DPO (no aplicables en un modelo TTS). Las tres personas vocales se almacenan como vectores de estilo de forma `[510, 1, 256]` en `voices/*.pt`.

## Capacidades

- Síntesis de voz multi-hablante con tres personas preentrenadas: `kahwa` (presentador urbano, velocidad recomendada 1,08×), `rawi` (narrador tradicional de Casbah, 0,88×) y `loubna` (narradora femenina, 1,00×).
- Generación de audio a 24 kHz mono en formato WAV, sin necesidad de clip de referencia en inferencia.
- Soporte de dariya argelino (`arq`) con fonología dialectal: oclusiva velar sonora /ɡ/ en `kahwa`, oclusiva uvular /q/ en `rawi` y equilibrio fonético panargelino en `loubna`.
- Code-switching con francés: la model card incluye un diccionario `FRENCH_LOANS` con transcripciones IPA para préstamos como "c'est bon", "rendez-vous", "wifi" o "permis".
- Conversión de grafía árabe a IPA mediante reglas (`گ`→`ɡ`, `ڤ`→`v`, `پ`→`p`, `ع`→`ʕ`, `ح`→`ħ`, `خ`→`x`, `ش`→`ʃ`, `ج`→`ʒ`).
- Segmentación de texto por saltos de línea (`split_pattern=r"\n+"`) para procesar entradas largas.
- No soporta tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración de historias en dariya: la persona `loubna` (velocidad 1,00×) está diseñada para narración articulada y el modelo no necesita referencia de voz, lo que permite generar capítulos completos por lotes.
- Podcasts y contenido urbano: la persona `kahwa` (velocidad 1,08×) imita el ritmo rápido de un presentador de podcast, adecuada para generar introducciones, cortinillas o resúmenes de noticias locales.
- Locución de contenido cultural y tradicional: `rawi` (0,88×) con pausas medidas y énfasis en /q/ encaja en relatos de tradición oral argelina o documentales.
- Accesibilidad y lectura de texto para personas con discapacidad visual: el modelo convierte texto en dariya a voz a 24 kHz con un checkpoint de 82 M, ejecutable en CPU, lo que permite integrarlo en aplicaciones de lectura sin GPU.
- Sistemas de atención al ciudadano con voz: mensajes de confirmación, avisos o respuestas automatizadas en dariya para servicios públicos o call centers, con code-switching natural a préstamos franceses administrativos ("bureau", "rendez-vous").
- Prototipado de asistentes conversacionales dialectales: combinado con un LLM que genere texto en dariya, EL-HARRACHI-Lite proporciona la capa de salida de voz para investigar interacción hablada en dialectos árabes con recursos escasos.
- Generación de datasets sintéticos de audio argelino: al ser ligero y determinista con los vectores de voz fijos, se puede usar para aumentar corpus de ASR en `arq` con las tres personas disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks perceptuales (MOS, WER/CER en round-trip ASR, similitud de hablante) en la información disponible. La model card indica explícitamente que estas métricas están sin medir y que no se ha evaluado contra `algerian-nlp/EL-HARRACHI` ni contra baselines externos.

Los únicos datos publicados son diagnósticos acústicos automatizados sobre 75 generaciones (25 prompts × 3 personas):

| Métrica de señal | Baseline colapsado | EL-HARRACHI-Lite |
|---|---:|---:|
| Energía de formantes de habla (< 2 kHz) | 5,4 % – 8,5 % | 93,5 % |
| Ruido de alta frecuencia (> 4 kHz) | 77 % (dato truncado en la fuente) | 3,9 % |
| Clipping | no disponible | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (82 M de parámetros ≈ 328 MB de pesos), y menos de 500 MB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100. Una RTX 4090 o RTX 3060 ejecutan el modelo con holgura; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU sin aceleración dedicada.
- Opciones de despliegue: el paquete `kokoro` de Python (`KModel` + `KPipeline`) es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EL-HARRACHI-Lite | 82 M | `arq` + francés | Audio 24 kHz mono | algerian-nlp-community-model-1.0 | Hugging Face |
| Kokoro-82M (upstream) | 82 M | Inglés y otros | Audio 24 kHz | Apache 2.0 (según upstream) | Hugging Face |
| EL-HARRACHI (versión completa) | no disponible | `arq` | no disponible | no disponible | Hugging Face (referenciado en la model card) |

El modelo es un ajuste directo de Kokoro-82M; la comparativa con alternativas específicas de TTS en dariya argelino no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Calidad perceptual sin medir: no hay MOS, WER/CER de round-trip ni similitud de hablante; los únicos datos son diagnósticos acústicos automatizados.
- Sin partición de test held-out puntuada frente a EL-HARRACHI completo ni frente a baselines externos.
- Cobertura lingüística limitada a `arq` con préstamos franceses; no hay evidencia de soporte para árabe estándar moderno ni otros dialectos.
- El code-switching con francés depende de un diccionario manual de 10 entradas (`FRENCH_LOANS`); los préstamos no listados se procesarán con las reglas árabe→IPA y pueden pronunciarse mal.
- Requiere aplicar manualmente el parche de slots faríngeos (`ʕ`→7, `ħ`→8) para una pronunciación correcta de ع y ح.
- Licencia `algerian-nlp-community-model-1.0` con términos upstream aplicables: hay que revisar `LICENSE-MODEL` antes de uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Solo tres personas vocales fijas; no hay clonación de voz ni control fino de prosodia más allá de la velocidad.
- Riesgo de alucinación acústica o artefactos en entradas fuera de distribución (texto muy largo, caracteres no mapeados o mezcla de idiomas no prevista).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite/resolve/main/LICENSE-MODEL
- Modelo upstream Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset `oddadmix/arabic-audio-collection-algerian-kahwa-postcast`: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset `oddadmix/arabic-audio-collection-algerian-loubna-stories`: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset `oddadmix/arabic-audio-collection-algerian-rawi`: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
