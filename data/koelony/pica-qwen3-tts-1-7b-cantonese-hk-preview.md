# koelony/Pica-Qwen3-TTS-1.7B-Cantonese-HK-Preview

## Resumen

Pica Preview es un modelo de texto a voz (TTS) especializado en cantonés coloquial de Hong Kong, desarrollado por koelony como un ajuste fino (fine-tune) de Qwen/Qwen3-TTS-12Hz-1.7B-Base. El modelo resuelve un problema concreto: la mayoría de los TTS multilingües fallan en el cantonés hablado real, con sus partículas finales (㗎, 咩, 喎, 啦), palabras coloquiales (係, 喺, 嘅, 咗) y alternancia de código cantonés-inglés, habitual en Hong Kong.

La arquitectura es la de Qwen3-TTS (transformer con tokenizador de habla a 12 Hz) y la variante Preview tiene 1,7B parámetros (~1.929 millones de parámetros totales según los metadatos del Hub), con salida a 24 kHz. Es relevante porque ofrece clonación de voz zero-shot a partir de un clip de referencia de 5 a 15 segundos, tanto en modo ICL (audio + transcripción) como con solo audio (x-vector), y una licencia Apache-2.0 permisiva para uso comercial.

La versión publicada es una "preview" gratuita, con fecha de creación 21 de diciembre de 2026 y última actualización 25 de diciembre de 2026. Se publica con pesos en BF16 safetensors (3,86 GB + 682 MB del tokenizador de habla, 4,5 GB en total).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-TTS con tokenizador de habla a 12 Hz) |
| Parametros totales | 1,928,677,440 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en BF16) |
| Idiomas soportados | Cantonés (yue), chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 24 kHz, incluye tokenizador de habla 12 Hz) |
| Pipeline | text-to-speech |
| Frecuencia de muestreo | 24 kHz |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Tamaño del repo | 4,5 GB |
| Verificación de integridad | SHA256SUMS.txt incluido |

## Arquitectura y entrenamiento

El modelo se construye mediante fine-tune del checkpoint base Qwen/Qwen3-TTS-12Hz-1.7B-Base, un TTS de Qwen con tokenizador de habla a 12 Hz (un token de habla cada 12 Hz de audio) y salida a 24 kHz. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del corpus ni si se aplicaron RLHF/DPO.

Las innovaciones destacables documentadas por el autor son: (a) clonación de voz zero-shot en dos modos —ICL, que usa `ref_audio` + `ref_text` con aprendizaje en contexto para máxima similitud, y `x_vector_only_mode=True`, que usa solo el audio de referencia—; (b) soporte de etiquetas opcionales de pronunciación en línea con jyutping (`<|phon_start|>...<|t1|>..<|t6|><|phon_end|>`) para dirigir polifonías y lecturas poco frecuentes; y (c) decodificación por sub-talker con parámetros de muestreo separados (`subtalker_temperature`, `subtalker_top_p`, `subtalker_top_k`). El autor recomienda usar `language="auto"` y `non_streaming_mode=True` en la inferencia.

## Capacidades

- Generación de voz en cantonés coloquial de Hong Kong con partículas finales y vocabulario coloquial.
- Alternancia de código cantonés-inglés (code-switching).
- Clonación de voz zero-shot desde un clip de referencia de 5 a 15 segundos.
- Modo ICL (audio + transcripción) y modo x-vector (solo audio).
- Sobrescritura opcional de pronunciación con etiquetas jyutping.
- Generación en tres idiomas: cantonés (yue), chino (zh) e inglés (en).
- Salida de audio a 24 kHz en WAV.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento ni modo "thinking" (no es el objetivo del modelo).

## Casos de uso

- Locución de vídeos y contenido para audiencias de Hong Kong: el modelo reproduce registro coloquial y partículas finales, adecuado para doblaje de piezas informales o educativas con alternancia cantonés-inglés.
- Atención al cliente telefónica en cantonés: clonando una voz de agente de marca (5-15 s de referencia), se generan mensajes IVR y avisos con pronunciación cantonesa natural.
- Accesibilidad y lectura en voz alta: convertir artículos, reseñas o mensajes en audio cantones con el timbre de un hablante local.
- Prototipado de asistentes de voz en aplicaciones móviles: integración en pipelines TTS mediante `qwen-tts` en CUDA o ROCm.
- Producción de audiolibros y contenidos narrativos en cantonés coloquial, usando el modo ICL para mantener la coherencia del timbre entre capítulos.
- Subsistencia y accesibilidad de contenidos bilingües: generación de pistas de audio en cantonés-inglés para materiales de aprendizaje de idiomas.
- Normalización de pronunciación en textos difíciles (nombres, polifonías) mediante las etiquetas jyutping en línea, útil en guiones revisados editorialmente.

## Benchmarks y rendimiento

Los resultados publicados por el autor se evalúan a la frecuencia de muestreo nativa y con una voz de referencia zero-shot. La inteligibilidad (CER) se mide con `koelony/Qwen3-ASR-1.7B-Cantonese-HK` (cantonés forzado, normalización OpenCC t2s).

### Cantonés coloquial de Hong Kong y code-switching

| Conjunto de prueba | Qwen3-TTS-1.7B-Base (stock) | CosyVoice2-Yue | VoxCPM2-ZS (2B) | Pica Preview (1.7B) |
|---|---:|---:|---:|---:|
| `tts-test-v1` (35 prompts: coloquial, partículas, code-switch, números, nombres; CER ↓) | 3,28% (media de 3 refs) | 12,13% | 6,90% | **1,79%** (mediana **0,00%**) |
| `mce-test-100` (100 prompts cantonés-inglés; CER ↓) | n/a | n/a | 7,22% | **1,75%** |
| Similitud de hablante por coseno (`tts-test-v1`, ↑) | n/a | 0,9747 | 0,9671 | **0,9909** |
| Final de habla natural (`tts-test-v1`, ↑) | 100,0% | 100,0% | 100,0% | **100,0%** |

Nota del autor: las puntuaciones del codificador de hablante de Qwen3-TTS están muy próximas entre sí; hablantes cantonenses no relacionados rondan 0,86-0,94 y clips del mismo hablante 0,95-0,99.

### Suite de 6 tonos cantoneses y polifonías

Se ejecutaron 314 prompts de polifonía, repartidos entre dos voces, con 4 muestras por prompt (1.256 enunciados). Se puntúan 292 (se excluyeron 22 por fiabilidad del juez). El juez es un fine-tune propio de `w2v-BERT 2.0`, con 91,8% de acuerdo con un oyente humano en 158 clips evaluados a ciegas.

| Métrica | VoxCPM2-ZS (2B) | Pica Preview (plano) | Pica Preview (con etiquetas en línea) |
|---|---:|---:|---:|
| Precisión de 6 tonos en polifonías (`w2v-BERT`, ↑) | 71,49% | **78,68%** | **96,62%** (plano en esa ejecución: 78,94%) † |
| CER de inteligibilidad en suite de polifonías (↓) | 11,60% | **1,85%** | **1,93%** |
| Error de tono monosilábico (`G-w2v`, ↓) | 22,42% | **4,74%** | **4,72%** |

† Ejecución con 8 muestras por prompt; la puntuación en modo plano de esa ejecución va entre paréntesis.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (3,86 GB + 682 MB de tokenizador) el requisito mínimo ronda 6-8 GB de VRAM; no se publican cifras oficiales de VRAM en la model card.
- GPU recomendadas: no se indican modelos concretos; el autor documenta ejecución en CUDA o ROCm con el paquete `qwen-tts`.
- ¿Cabe en GPU de consumo? Con ~4,5 GB de pesos en BF16 más overhead de activaciones, es plausible en tarjetas consumer de 8 GB o más (por ejemplo RTX 3060 Ti, 4060 Ti, 4070, 4090), aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: `qwen-tts` (paquete oficial) con PyTorch y CUDA/ROCm; requiere Python 3.10+ y fija una versión exacta de `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Dependencias opcionales: el autor indica que SoX y `flash-attn` no son necesarios (pueden aparecer avisos si faltan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | CER (tts-test-v1) | CER (mce-test-100) | Similitud de hablante | Licencia |
|---|---|---:|---:|---:|---:|---|
| **Pica Preview (1.7B)** | ~1,7B | Cantonés HK coloquial, clonación zero-shot | 1,79% | 1,75% | 0,9909 | Apache-2.0 |
| Qwen3-TTS-1.7B-Base (stock) | ~1,7B | TTS multilingüe base | 3,28% | n/a | n/a | no disponible en la información |
| CosyVoice2-Yue | no disponible | TTS cantonés | 12,13% | n/a | 0,9747 | no disponible en la información |
| VoxCPM2-ZS (2B) | 2B | TTS zero-shot | 6,90% | 7,22% | 0,9671 | no disponible en la información |

## Limitaciones y advertencias

- Modelo en estado "Preview": es una publicación inicial gratuita, sin garantías de estabilidad ni de soporte a largo plazo.
- Idiomas limitados a cantonés, chino e inglés; no cubre otras lenguas.
- La clonación de voz requiere clips limpios de 5 a 15 segundos; en modo x-vector (sin transcripción) la similitud puede ser menor que en modo ICL.
- El CER y la precisión tonal se han medido con evaluadores propios del autor (Qwen3-ASR-1.7B-Cantonese-HK y un fine-tune de w2v-BERT 2.0); conviene validar con datos y métricas independientes.
- Riesgo de alucinación de pronunciación en nombres y polifonías fuera del dominio de evaluación; se recomienda usar las etiquetas jyutping en guiones críticos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Uso comercial permitido por Apache-2.0, pero la clonación de voz exige consentimiento del hablante de referencia y cumplimiento de la normativa local sobre voz sintética.
- No se documentan requisitos de cuantización ni rendimiento en GGUF/llama.cpp; el despliegue se plantea solo con `qwen-tts`.
- La model card se trunca en el punto de la sección de clonación x-vector; puede haber detalles adicionales no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/koelony/Pica-Qwen3-TTS-1.7B-Cantonese-HK-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio GitHub: https://github.com/koelony/koel-tts-pica
- Perfil de Hugging Face del autor: https://huggingface.co/koelony
- Modelo ASR evaluador: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Licencia: https://opensource.org/licenses/Apache-2.0
- Sitio del proyecto: https://koelony.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2601.15621
- Verificación de integridad: https://huggingface.co/koelony/Pica-Qwen3-TTS-1.7B-Cantonese-HK-Preview/blob/main/SHA256SUMS.txt
- Apoyo al autor: https://buymeacoffee.com/joe2643
