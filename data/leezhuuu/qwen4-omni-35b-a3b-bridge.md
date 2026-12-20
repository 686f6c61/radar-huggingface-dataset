# leezhuuu/Qwen4-Omni-35B-A3B-Bridge

## Resumen

Qwen4-Omni-35B-A3B-Bridge es un experimento comunitario de transplante de pesos que injerta el codificador de audio AuT (648M) y el decodificador de audio Talker (3,32B MoE) más Code2Wav (216M) procedentes de Qwen/Qwen3-Omni-30B-A3B-Instruct sobre el modelo de lenguaje Qwen/Qwen4-35B-A3B-FP8, que permanece completamente congelado. No se trata de una versión oficial de Alibaba/Qwen: es un trabajo independiente del autor leezhuuu que publica únicamente los pesos puente entrenados (unos 236 MB), sin redistribuir los pesos base oficiales.

El objetivo es habilitar interacción extremo a extremo de voz-visión-voz en tiempo real sobre una única GPU, algo que el Qwen4 base no ofrece de serie. Para ello se aprovechan tres coincidencias arquitectónicas: el espacio latente de 2048 dimensiones es idéntico entre el codificador y decodificador de Qwen3-Omni y el hidden_size de Qwen4; el vocabulario de Qwen4 (248.320 tokens) ya reserva los tokens especiales de audio; y el puente solo necesita extraer 4 shards (unos 8,5 GB) del modelo Omni original en lugar de los 62 GB completos.

El repositorio incluye dos puentes nuevos: un proyector de entrada de audio (17,31M parámetros) y un puente de estado oculto desde la capa 20 de Qwen4 hacia Talker (16,79M), además de un LoRA de audio conmutable de 11,30M parámetros que puede desactivarse para recuperar exactamente el comportamiento original de Qwen4 en tareas de texto y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LLM MoE (Qwen4-35B-A3B, 256 expertos FP8) + codificador de audio AuT (648M) + decodificador Talker (3,32B MoE) + vocoder Code2Wav (216M) + puentes MLP |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) + ~3,5B de componentes de audio heredados de Qwen3-Omni + ~45M de pesos puente nuevos |
| Parametros activos | 3B (MoE del LLM base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos base del LLM); BF16 en capas de atención/lineales del LoRA; safetensors en FP8/BF16 |
| Idiomas soportados | zh, en (según model card; los benchmarks cubren chino mandarín, inglés y code-switching zh-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos base); .pt (pesos puente); repo total ~0,3 GB |

## Arquitectura y entrenamiento

El sistema se organiza en dos cadenas de procesamiento alrededor del LLM congelado Qwen4-35B-A3B-FP8. En la cadena de entrada, el audio a 16 kHz pasa por el codificador AuT (12,5 Hz, salida de 2048 dimensiones), luego por un proyector MLP residual con normalización RMS y gating acústico (17,31M parámetros) que inyecta la señal en los slots especiales del vocabulario de Qwen4 (`<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`). En la cadena de salida, el estado oculto de la capa 20 de Qwen4 (4 flujos mHC, 8192 dimensiones) se colapsa mediante un puente entrenado (16,79M parámetros, con pesos de plegado aprendidos [0,28, 0,21, 0,23, 0,28]) hasta 2048 dimensiones en el espacio de Talker, que genera 5 capas de predicción de 16 codebooks y pasa por Code2Wav para producir audio a 24 kHz con tres voces (Chelsie, Ethan, Aiden).

El entrenamiento de los puentes se realizó sobre unos 169 horas de datos públicos multilingües (WenetSpeech, ASCEND, LibriSpeech, FLEURS y muestras negativas de ruido ambiental), más 2.314 pares de destilación de Qwen4 congelado para preguntas-respuestas de voz y 60 pares de QA imagen-texto. El puente de salida se entrenó con 3.600 pares de destilación de estados ocultos entre generaciones y anclaje de 16 codebooks. Se añadió un LoRA conmutable (r=16, alpha=32) sobre las 40 capas BF16 de atención/lineales del LLM, sin tocar los 256 expertos FP8, que puede desactivarse con `disable_adapter()` para recuperar el comportamiento original de Qwen4 en texto y visión. El entrenamiento completo se ejecutó en una única RTX PRO 6000 (96 GB) y en una H100 (80 GB).

## Capacidades

- Reconocimiento de voz en chino (CER 7,44% en AISHELL-1, 9,49% en WenetSpeech test_net) e inglés (WER 8,44% en LibriSpeech test-other).
- Manejo de code-switching zh-en (MER 19,56% en ASCEND).
- Comprensión conjunta de audio y visión: 90% de precisión en QA sobre pantalla con audio no visto.
- Generación de voz en tres timbres (Chelsie, Ethan, Aiden) con sensibilidad prosódica: 14,05 Hz de desplazamiento medio de F0 entre pares de emociones opuestas.
- Interacción any-to-any: entrada de audio/imagen/texto y salida de audio/texto.
- Capacidades heredadas de Qwen4-35B-A3B intactas: matemáticas, código, lógica y OCR de imagen (10/10 en pruebas de regresión, con y sin LoRA activo).
- LoRA de audio conmutable: se puede desactivar para uso puramente texto/visión sin degradación.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente por voz en tiempo real: con el codificador AuT a 12,5 Hz y el decodificador Talker generando audio a 24 kHz en streaming, el sistema permite conversaciones habladas multi-turno con baja latencia en una única GPU, adecuado para líneas de soporte en chino e inglés.
- Asistentes de accesibilidad para personas con discapacidad visual: la combinación de entrada de audio, comprensión visual (90% en QA sobre pantalla) y salida de voz permite describir escenas o leer contenido de pantalla en voz alta con tres timbres seleccionables.
- Transcripción y resumen de reuniones multilingües: el rendimiento de 12,73% CER en test_meeting de WenetSpeech y 19,56% MER en code-switching lo hace apropiado para actas automáticas de reuniones con mezcla zh-en.
- Sistemas de interacción por voz para robótica o automoción: el pipeline extremo a extremo voz-visión-voz sobre una sola GPU permite integrar percepción visual y diálogo hablado en dispositivos con presupuesto de cómputo acotado.
- Evaluación de modelos de audio en investigación: los cuatro informes JSON de benchmarks incluidos (speech, multimodal/IQ guard, talker back-translation, prosody) permiten reproducir y auditar el efecto del puente frente a la línea base de texto puro.
- Generación de contenido de audio con control emocional: la sensibilidad prosódica de 14,05 Hz de desplazamiento de F0 entre emociones opuestas permite doblaje o locución automatizada con matiz expresivo.
- Prototipado rápido de asistentes omni-modales: el LoRA conmutable permite alternar entre modo texto puro (para tareas de razonamiento y código) y modo audio sin recargar el modelo base.

## Benchmarks y rendimiento

| Evaluación | Dataset | Muestras | Métrica | Resultado |
|---|---|---|---|---|
| ASR chino estándar | AISHELL-1 test | 150 | CER ↓ | 7,44% |
| ASR chino red | WenetSpeech test_net | 150 | CER ↓ | 9,49% |
| ASR chino reunión | WenetSpeech test_meeting | 150 | CER ↓ | 12,73% |
| ASR inglés ruidoso | LibriSpeech test-other | 150 | WER ↓ | 8,44% |
| Code-switching zh-en | ASCEND test | 150 | MER ↓ | 19,56% |
| QA audio-visión no visto | Unseen Screen AV QA | 10 | Precisión / repetición | 90,0% / 0,0% |
| Regresión Qwen4 (LoRA off) | Mate/código/lógica/OCR | 10 | Pass rate | 100% (10/10) |
| Regresión Qwen4 (LoRA on) | Mate/código/lógica/OCR | 10 | Pass rate | 100% (10/10) |
| QA voz (proyector puro) | Validación 60 muestras | 60 | CER / MER / WER | 2,70% / 11,87% / 3,59% |
| QA voz (recomendado) | Validación 60 muestras | 60 | CER / MER / WER | 2,84% / 10,73% / 3,25% |
| Anti-repetición QA voz | 6 ítems | 6 | Repetición / precisión | 0,0% / 100% (6/6) |
| Back-translation voz→voz (Whisper large-v3-turbo) | 12 ítems, 3 voces | 12 | MER ↓ | 0,65% (vs 6,47% baseline texto) |
| Back-translation code-switching | 7 ítems | 7 | MER ↓ | 0,00% (vs 8,78% baseline) |
| Back-translation lectura multi-voz | 24 ítems | 24 | MER ↓ | 3,63% (0 garble, 0 clipping) |
| Sensibilidad prosódica | 6 pares opuestos | 6 | Media \|ΔF0\| | 14,05 Hz (vs 0,00 Hz baseline) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen4-35B-A3B-FP8 más los componentes de audio (~3,5B) requieren del orden de 40-50 GB en FP8 según el perfil de uso, aunque la model card no da cifras exactas.
- GPU verificadas: RTX PRO 6000 (96 GB) y H100 (80 GB), ambas validadas para entrenamiento e inferencia en una sola tarjeta.
- GPU consumer: no cabe en tarjetas de 24 GB (RTX 4090) ni en 48 GB sin cuantización adicional; no se han publicado configuraciones para GPU consumer.
- Opciones de despliegue: el repositorio GitHub companion (`leezhuuuuu/Qwen4-Omni`) incluye scripts de inferencia, servicio en streaming y descarga selectiva de shards. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; la model card solo indica "tiempo real" en streaming.
- Descarga de pesos: el repo publica ~0,3 GB de pesos puente; el script extrae 4 shards (~8,5 GB) de Qwen3-Omni-30B-A3B-Instruct en lugar de los 62 GB completos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Audio nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Omni-35B-A3B-Bridge (este) | 35B MoE (3B activos) + 3,5B audio | no disponible | Sí (voz→voz) | Apache 2.0 | HF + GitHub comunitario |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B MoE | no disponible | Sí (oficial) | Apache 2.0 | HF oficial |
| Qwen/Qwen4-35B-A3B-FP8 | 35B MoE (3B activos) | no disponible | No | Apache 2.0 | HF oficial |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | No | Apache 2.0 | HF oficial |

El modelo puente se diferencia de Qwen3-Omni en que usa el LLM de nueva generación Qwen4 (256 expertos FP8, hidden_size 2048) como cerebro, manteniendo los componentes de audio de la generación anterior. Frente a Qwen4 base, añade capacidades de audio y voz sin modificar los pesos del LLM, con un LoRA conmutable para preservar el rendimiento original en texto y visión.

## Limitaciones y advertencias

- Es un experimento comunitario no oficial: no está respaldado ni validado por Alibaba/Qwen, y la model card lo declara explícitamente.
- No redistribuye los pesos base: el usuario debe descargar por su cuenta Qwen/Qwen4-35B-A3B-FP8 y los 4 shards (~8,5 GB) de Qwen3-Omni-30B-A3B-Instruct.
- Idiomas limitados a zh y en: no hay evidencia de soporte para castellano ni otros idiomas.
- Contexto no documentado: no se especifica la longitud máxima de contexto, lo que complica planificar conversaciones largas.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el autor menciona mecanismos "anti-repetición" y "guard" en la evaluación, lo que sugiere que la repetición en QA de voz fue un problema activo durante el desarrollo.
- Rendimiento en ASR code-switching moderado (MER 19,56% en ASCEND), inferior al de los benchmarks monolingües.
- El puente de salida se evaluó con solo 12 ítems de back-translation (3 voces) y 24 de lectura multi-voz: muestra pequeña, sin intervalos de confianza.
- Solo se han validado dos GPUs (RTX PRO 6000 y H100); no hay guía para despliegue en consumer o en clúster.
- Licencia Apache 2.0 heredada de los modelos base: conviene verificar la compatibilidad de los términos de Qwen4-35B-A3B-FP8 antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin evidencia de uso en producción ni mantenimiento a largo plazo.
- El repositorio GitHub companion (`leezhuuuuu/Qwen4-Omni`) no se ha auditado en esta ficha; su calidad y soporte no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leezhuuu/Qwen4-Omni-35B-A3B-Bridge
- Código companion (GitHub): https://github.com/leezhuuuuu/Qwen4-Omni
- Modelo base LLM: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base audio: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Informes de evaluación: `eval_reports/speech_benchmarks_eval.json`, `eval_reports/multimodal_and_iq_guard_eval.json`, `eval_reports/talker_omni_eval.json`, `eval_reports/prosody_sensitivity_eval.json` (incluidos en el repo HF)
- Muestras de audio: `audio_samples/*.wav` (9 archivos a 24 kHz, incluidos en el repo HF)
