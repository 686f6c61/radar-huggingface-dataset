# kihahu/qwen3-tts-1.7b-kikuyu

## Resumen

`kihahu/qwen3-tts-1.7b-kikuyu` es un modelo de síntesis de voz (text-to-speech) en kikuyu (gĩkũyũ), una lengua bantú hablada en Kenia, desarrollado por Samuel Kihahu como un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` de Qwen. Resuelve un problema concreto: la ausencia de voces neuronales de calidad en kikuyu con licencia permisiva para uso comercial, frente a la alternativa oficial de Meta (`facebook/mms-tts-kik`), que es un modelo VITS de 36M a 16 kHz bajo licencia `CC-BY-NC-4.0` y con un MOS humano de 3,08 sobre 5.

El modelo tiene 1.928.677.440 parámetros (aproximadamente 1,7B), genera audio a 24 kHz y soporta clonación de voz zero-shot a partir de un clip de referencia de 3 a 10 segundos. Se entrenó sobre 72,8 horas únicas de voz kikuyu (48.780 utterances de entrenamiento y 542 de validación, con 322 hablantes). Su relevancia actual radica en que combina una licencia `Apache-2.0` con un MOS humano declarado de 4,92 sobre 5 y una reducción del 24,3% relativa en WER frente al baseline de Meta, lo que lo hace directamente utilizable en productos comerciales de voz para kikuyu.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (12Hz, base `Qwen/Qwen3-TTS-12Hz-1.7B-Base`) |
| Parámetros totales | 1.928.677.440 (aproximadamente 1,7B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | kikuyu (`ki`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, un modelo de text-to-speech de Qwen con representación de audio a 12Hz y una cabeza de generación que produce audio a 24 kHz. La librería asociada es `qwen-tts`. El autor no detalla en la información disponible la arquitectura interna exacta del backbone (transformer, códec de audio, etc.), por lo que este dato queda como no disponible.

El entrenamiento se realizó sobre 72,8 horas únicas de voz kikuyu recortada: 48.780 utterances de entrenamiento y 542 de validación, procedentes de 322 hablantes distintos, a partir de los datasets `karanjaxyz/kikuyu-tts-filtered` (derivado del dataset keniano African Next Voices `MCAA1-MSU/anv_data_ke`) y `MCAA1-MSU/anv_data_ke`. La model card menciona además un normalizador determinista de números en kikuyu (`scripts/kikuyu_numbers.py`) que convierte dígitos como "2026" en su forma hablada natural ("ngiri igĩrĩ na mĩrongo ĩĩrĩ na ithathatũ"), y un pipeline de limpieza de referencias (clean ref + numnorm + click-strip) que mejora el MOS de 4,00 a 4,92. No se especifica en la información disponible si hubo RLHF, DPO u otras etapas de alineación.

## Capacidades

- Síntesis de voz en kikuyu (gĩkũyũ) a 24 kHz.
- Clonación de voz zero-shot a partir de un clip de referencia de 3 a 10 segundos, tanto masculino como femenino, de estudio o narración.
- Pronunciación natural de números en kikuyu mediante el normalizador `kikuyu_numbers.py` incluido en el repositorio de código.
- Generación de audio para texto conversacional, literario/bíblico, preguntas, numerales y nombres propios (según la suite de evaluación de 12 prompts del autor).
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo TTS).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica a un modelo TTS).
- Capacidades multilingües: limitadas al kikuyu (`ki`) según los metadatos del Hub.
- Capacidad especial: clonación de voz y control de hablante mediante audio de referencia.

## Casos de uso

- Audiolibros y narración en kikuyu: el modelo puede sintetizar texto literario o bíblico con voces de narración clonadas a partir de 3-10 segundos de referencia, manteniendo coherencia de hablante a lo largo de capítulos largos gracias a la clonación zero-shot.
- Atención al cliente y avisos por voz en kikuyu: permite generar mensajes pregrabados o dinámicos (confirmaciones, recordatorios, menús IVR) con pronunciación correcta de números y fechas, algo que el baseline de Meta falla en el prompt de prueba con el año 2026.
- Accesibilidad para hablantes de kikuyu: conversión de texto a voz para lectores de pantalla, noticias locales o contenidos educativos en kikuyu, con licencia Apache-2.0 que permite distribuirlo dentro de productos comerciales.
- Doblaje y locución publicitaria: la clonación de voz permite generar variantes masculinas y femeninas de estudio a partir de referencias cortas, útil para campañas de radio o vídeo dirigidas al mercado keniano.
- Integración con el traductor complementario `kihahu/qwen3-4b-en-kik-mt`: un pipeline inglés → kikuyu (MT) → audio (TTS) permite publicar contenido en inglés traducido y locutado automáticamente en kikuyu.
- Educación y preservación lingüística: generación de material didáctico en kikuyu (cuentos, vocabulario, ejercicios) con voces naturales, contribuyendo a la documentación y difusión de la lengua.
- Sistemas de megafonía y señalización sonora: anuncios en transporte, comercios o espacios públicos en kikuyu con pronunciación consistente de cifras y nombres propios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre la suite de evaluación Kikuyu 12-Prompt Evaluation Suite (`ex-p10` / All), con ASR round-trip independiente (`facebook/mms-1b-all`, `target_lang="kik"`) y pruebas MOS ciegas con hablantes nativos:

| Métrica | Valor |
|---|---|
| Human MOS (1-5) | 4,92 |
| Round-Trip ASR WER (MMS-1B, ex-p10) | 28,38% |
| Round-Trip ASR CER (MMS-1B, ex-p10) | 6,36% |
| Round-Trip ASR CER (MMS-1B, raw ref ex-p10) | 4,72% |

Comparación declarada en la model card frente al baseline de Meta:

| Modelo | Arquitectura | Sample rate | Licencia | Human MOS ↑ | WER ex-p10 ↓ | CER ex-p10 ↓ | EOS % ↑ | Duración media | Ritmo (Ch/s) |
|---|---|---|---|---|---|---|---|---|---|
| `facebook/mms-tts-kik` (baseline Meta) | VITS (36M) | 16 kHz | CC-BY-NC-4.0 | 3,08 / 5 | 37,47% | 6,35% | 100% | 4,23 s | 12,1 |
| Ours (`checkpoint-step-1000`, raw studio ref) | Qwen3-TTS 1.7B | 24 kHz | Apache-2.0 | 4,00 / 5 | 30,32% | 4,72% | 100% | 6,18 s | 8,2 |
| Ours (`checkpoint-step-1000`, clean ref + numnorm + click-strip) | Qwen3-TTS 1.7B | 24 kHz | Apache-2.0 | 4,92 / 5 | 28,38% | 6,36% | 100% | 3,85 s | 13,7 |

Ganancias declaradas frente a `facebook/mms-tts-kik`: +1,84 de MOS humano (3,08 → 4,92 sobre 5), -24,3% relativo de WER (37,47% → 28,38%), clonación de voz zero-shot a 24 kHz y licencia Apache-2.0 comercial frente a CC-BY-NC-4.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (1,7B parámetros), en FP16 serían aproximadamente 3,4-4 GB de pesos, más el overhead del códec de audio y del contexto; no obstante, el autor no publica cifras medidas.
- GPU recomendadas: no disponible. No se especifican GPUs concretas (A100, H100, RTX 4090, etc.) en la información disponible.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; por el tamaño del checkpoint (1,7B) es plausible en GPUs consumer de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: la librería indicada es `qwen-tts`; no se detallan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Sample rate | Licencia | MOS humano | WER ex-p10 | Disponibilidad |
|---|---|---|---|---|---|---|
| `kihahu/qwen3-tts-1.7b-kikuyu` | 1,93B | 24 kHz | Apache-2.0 | 4,92 / 5 | 28,38% | Hugging Face (36 descargas) |
| `facebook/mms-tts-kik` | 36M (VITS) | 16 kHz | CC-BY-NC-4.0 | 3,08 / 5 | 37,47% | Hugging Face (Meta) |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | 1,7B | 24 kHz (según base) | Apache-2.0 (según base) | no disponible | no disponible | Hugging Face (Qwen) |

El baseline de Meta es mucho más pequeño (36M frente a 1,93B), lo que reduce requisitos de hardware, pero ofrece 16 kHz, licencia no comercial y un MOS claramente inferior. El modelo base de Qwen no está especializado en kikuyu, por lo que no compite en la tarea concreta. No se dispone de datos de otros modelos TTS en kikuyu en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el corpus de entrenamiento procede de 322 hablantes, por lo que la cobertura de acentos y variedades del kikuyu puede ser limitada.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de pronunciación incorrecta de números, nombres propios o texto fuera del dominio de entrenamiento; el autor recomienda usar el normalizador `kikuyu_numbers.py` para cifras.
- Limitaciones de contexto o idioma: el modelo está especializado exclusivamente en kikuyu (`ki`); no se documenta soporte multilingüe.
- Restricciones de licencia: los pesos son Apache-2.0, pero el autor advierte que se entrenó sobre voz kikuyu bajo `CC-BY-4.0`, por lo que el uso comercial requiere atribución; los clips de demo se sintetizaron con referencias de `google/WaxalNLP` (`CC-BY-SA-4.0`).
- Caveats para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); la evaluación se basa en una suite propia de 12 prompts, no en un benchmark estándar externo. El número de descargas (36) y likes (0) indica un modelo reciente con poca validación comunitaria. El repo ocupa 4,5 GB, lo que implica un coste de almacenamiento y descarga considerable.
- No se documentan requisitos de hardware ni latencias medidas, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kihahu/qwen3-tts-1.7b-kikuyu
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Código y recetas: https://github.com/kihahu/kikuyu-tts
- Perfil del autor en GitHub: https://github.com/kihahu
- Dataset de entrenamiento: https://huggingface.co/datasets/karanjaxyz/kikuyu-tts-filtered
- Dataset African Next Voices: https://huggingface.co/datasets/MCAA1-MSU/anv_data_ke
- Baseline de Meta: `facebook/mms-tts-kik` (referenciado en la model card)
- Traductor complementario: `kihahu/qwen3-4b-en-kik-mt` (referenciado en la model card)
