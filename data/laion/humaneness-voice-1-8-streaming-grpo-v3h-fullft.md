# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3h-FullFT

## Resumen
Humaneness Voice 1.8 Streaming GRPO v3h FullFT es un modelo de síntesis de voz (TTS) en streaming de 4.130 millones de parámetros, desarrollado por LAION, orientado a voz expresiva con clonación de altavoz y consistencia de hablante a lo largo de múltiples chunks. Se deriva del modelo v3g y se entrenó con 661 pasos de GRPO en línea (G=16, 338.432 rollouts sobre 32 GPU H100 durante 104,2 minutos) sobre 1.000 trayectorias nuevas en cinco idiomas.

Resuelve un problema concreto del TTS streaming: la deriva progresiva del timbre del hablante desde el primer chunk hasta chunks posteriores (chunk 5, chunk 6...). La innovación principal es un bloqueo de hablante con ponderación 70/20/10 (cos_referencia original / chunk previo / chunk 0) combinado con una guarda de claridad de pronunciación basada en la confianza mínima por token de Whisper.

Es relevante ahora porque reduce la deriva de referencia un 35% respecto a v3g (pendiente -0.0773 a -0.0499), eleva `Spk OrigRef` de 0.7270 a 0.7531 en SWITCH-10 no visto, y alcanza un 1,35% de WER medio en clonación multilingüe nativa (FR 0,00%, DE 0,64%, ES 2,15%, NL 2,63%) con 100% de detección nativa de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo usa el tipo `moss_tts_local`; no se detalla si es transformer, MoE u otro tipo interno) |
| Parametros totales | 4.129.990.144 (4,13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operación en chunks de 4 a 22 palabras) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF o int8) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (con código personalizado `moss_tts_local` en el repo) |

## Arquitectura y entrenamiento
El modelo parte de `Humaneness-Voice-1.8-Streaming-GRPO-v3g-FullFT` y aplica un ajuste fino completo (Full-FT) con precisión FP32 y FSDP2 sobre 32 GPU H100. El entrenamiento consistió en 661 pasos de GRPO en línea, con G=16 y decodificación por chunks con arrastre de estado (338.432 rollouts multi-chunk). El conjunto de datos de entrenamiento recogió 1.000 trayectorias nuevas de chunks variados en los cinco idiomas (200 por idioma, 9.749 chunks en total, desde bursts de 4 palabras hasta oraciones de 22 palabras), combinadas con los pools de v3f y v3.

Las innovaciones técnicas son dos. La primera, un bloqueo de hablante "Ref-Dominant 70/20/10 Anti-Drift" que asigna as `0.70 · cos_ref + 0.20 · cos_prev + 0.10 · cos_c0`, con un suelo de 0.68 y penalizaciones por deriva por paso y acumulada. La segunda, una guarda de claridad de pronunciación (`r_pronunc`) que extrae del forward de ASR de Whisper la probabilidad mínima por palabra (`output_scores=True`) y combina la claridad de articulación de Humaneness-EARS (`vn_CLRT_reg`) con la anti-disfluencia (`vn_DFLU_reg`); no añade coste de cómputo porque reutiliza el forward de ASR ya en marcha. El objetivo es eliminar slurs de vocales o fonemas que el ASR autocorrige y dejan el WER a 0%.

## Capacidades
- Síntesis de voz en streaming, con concatenación coherente entre chunks (4 a 22 palabras).
- Clonación de voz (voice cloning) con anclaje de hablante y control de deriva entre chunks.
- Voz expresiva: emoción objetivo, sarcasmo, sorpresa, alivio, asco, con control explícito de la emoción objetivo.
- Vocal bursts solicitados por prompt (suspiros, resoplidos, risas), con 100,0% de tasa de disparo y 0,0% de falsos positivos en 36/36 chunks de la condición nativa.
- Pronunciación reforzada mediante `r_pronunc` (confianza mínima por palabra de Whisper).
- Multilingüe en inglés, alemán, francés, español y neerlandés, con detección nativa de idioma al 100% en la condición VC.
- Consistencia de hablante medida con `cos_ref`, `cos_prev` y `cos_c0` hasta el chunk 5 y más allá.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso: es un modelo de TTS, no de texto.

## Casos de uso
- Doblaje multilingüe con voz original: aplicar voice cloning con referencia nativa en DE/FR/ES/NL y mantener el 100% de detección de idioma y un WER de 1,35% de media, evitando acentos ingleses intrusivos.
- Audiolibros y narración larga: la decodificación por chunks con bloqueo de hablante 70/20/10 evita la deriva de timbre entre el chunk 0 y el chunk 6+, necesaria en capítulos extensos.
- Personajes expresivos en videojuegos: control de emoción objetivo y vocal bursts programados (98% de disparo con 0% de falsos positivos) para reacciones de miedo, sarcasmo y alivio.
- Atención al cliente con interfaz de voz: streaming de baja latencia por chunks de 4-22 palabras permitiría primeras respuestas rápidas; la consistencia del timbre mantiene la identidad de la voz del agente.
- Locución publicitaria con matiz irónico: el modo de sarcasmo y disgusto sobre un texto formal es una capacidad evaluada explícitamente (0,00% WER, `minWP` 0,794).
- Generación de datos sintéticos de voz para entrenamiento de ASR: `min_word_prob` de 0,699-0,775 y WER bajo (1,35-4,06%) dan transcripciones fiables a escala en cinco idiomas.
- Prototipado de demos interactivas: existe una demo en Hugging Face Spaces (`humaneness-voice-1.8-streaming-demo`) y un playbook de 8 recetas GRPO publicados por el autor.

## Benchmarks y rendimiento

Resultados en `SWITCH-10` (60 chunks no vistos con referencia en streaming pura) y en condición de voz clonada con referencia nativa (48 chunks):

| Modelo / condicion | WER medio ↓ | Emo Z objetivo ↑ | Vocal burst pedidos (FP) | Spk OrigRef / Prev ↑ | End OrigRef (deriva) ↑ | Clarity minWP / CLRT ↑ | EARS Gen ↑ | AudioBox PQ ↑ | Blend Loc / Ctx ↑ | P808 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v2 (base) | 11,72% | +0,793 | 97,8% (100,0%) | 0,674 / 0,733 | 0,730 (-0,026) | — / +2,12 | 4,221 | 7,404 | 7,57 / 7,08 | 3,65 |
| GRPO v3d | 9,31% | +1,222 | 95,6% (6,7%) | 0,703 / 0,738 | 0,694 (-0,077) | — / +1,86 | 4,421 | 7,499 | 7,86 / 7,26 | 3,69 |
| GRPO v3e | 4,50% | +1,432 | 93,3% (0,0%) | 0,674 / 0,753 | 0,650 (-0,105) | — / +1,94 | 4,422 | 7,514 | 7,87 / 7,24 | 3,72 |
| GRPO v3f | 5,31% | +1,452 | 95,6% (0,0%) | 0,728 / 0,803 | 0,718 (-0,070) | — / +1,94 | 4,438 | 7,600 | 7,89 / 7,30 | 3,79 |
| GRPO v3g | 3,18% | +1,402 | 97,8% (0,0%) | 0,727 / 0,795 | 0,713 (-0,077) | 0,675 / +1,90 | 4,481 | 7,545 | 7,98 / 7,42 | 3,78 |
| GRPO v3h (este) | 4,06% | +1,303 | 97,8% (0,0%) | 0,753 / 0,825 | 0,739 (-0,050) | 0,699 / +1,96 | 4,443 | 7,518 | 7,86 / 7,23 | 3,77 |
| v3f + VC ref nativa (48 ch) | 6,26% | +1,410 | 91,7% (8,3%) | 0,500 / 0,775 | 0,507 (-0,064) | — / +2,03 | 4,478 | 7,795 | 8,09 / 7,70 | 3,74 |
| v3g + VC ref nativa (48 ch) | 1,44% | +1,271 | 97,2% (8,3%) | 0,547 / 0,848 | 0,558 (-0,018) | 0,741 / +2,03 | 4,505 | 7,780 | 8,16 / 7,68 | 3,78 |
| v3h + VC ref nativa (48 ch) | 1,35% | +1,322 | 100,0% (0,0%) | 0,539 / 0,843 | 0,537 (-0,036) | 0,775 / +2,03 | 4,496 | 7,792 | 8,20 / 7,74 | 3,79 |

Detalle por idioma en VC con referencia nativa: FR 0,00%, DE 0,64%, ES 2,15%, NL 2,63% de WER; 100,0% (48/48) de detección nativa de idioma.

Nota: frente a v3g, v3h sacrifica algo de WER en SWITCH-10 (4,06% frente a 3,18%) y de Emo Z (+1,303 frente a +1,402) a cambio de ganar en anclaje de hablante y claridad de pronunciación.

## Requisitos de hardware
- VRAM para inferencia en FP32: aproximadamente 16,5 GB solo de pesos (4,13B × 4 bytes), más activaciones y el ASR de Whisper en la evaluación; no se publican cifras de VRAM medidas.
- VRAM en BF16/FP16: alrededor de 8,3 GB de pesos, más overhead; el tamaño del repo es de 8,3 GB en safetensors.
- GPU recomendadas: entrenado con 32 H100 (FP32 FSDP2); para inferencia se requiere al menos una GPU de 24 GB para FP16/BF16 con margen.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en FP16/BF16, aunque no hay datos publicados de inferencia en consumer GPU.
- Opciones de despliegue: el repo emplea código personalizado (`moss_tts_local`), por lo que la carga vía transformers requiere `trust_remote_code=True`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. Existe una demo en Hugging Face Spaces.
- Latencia y throughput: no disponible. La evaluación e entrenamiento se hizo con 338.432 rollouts multi-chunk en 104,2 minutos sobre 32 H100, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / granularidad | Idiomas | Licencia | Rendimiento TTS documentado |
|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v3h | 4,13B | Chunks de 4-22 palabras | en, de, fr, es, nl | cc-by-4.0 | WER 1,35% VC nativa; Spk OrigRef 0,753; P808 3,79 |
| Humaneness Voice 1.8 Streaming GRPO v3g (base) | 4,13B (mismo base) | Chunks de 4-22 palabras | en, de, fr, es, nl | cc-by-4.0 | WER 1,44% VC nativa; Spk OrigRef 0,727; deriva -0,077 |
| Humaneness Voice 1.8 GRPO v3f | 4,13B (mismo base) | Chunks de 4-22 palabras | en, de, fr, es, nl | cc-by-4.0 | WER 6,26% VC nativa; Spk OrigRef 0,500 |
| Otros TTS open source comparables | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se han proporcionado datos de modelos externos (por ejemplo, F5-TTS, XTTS o CosyVoice) en la información disponible; la comparativa se limita a las iteraciones del propio linaje GRPO de LAION.

## Limitaciones y advertencias
- La model card no documenta sesgos demográficos, acento o género; los benchmarks son internos del autor (SWITCH-10, EARS, AudioBox, DNSMOS P808) y no están verificados por terceros.
- Requiere `trust_remote_code` por el tipo `moss_tts_local`; auditar el código del repo antes de ejecutarlo en producción.
- Riesgo de alucinación sonora: el modelo puede generar contenido no solicitado (en versiones anteriores, falsos positivos de vocal bursts hasta 8,3%; en v3h reportado como 0,0% en 36 chunks, pero la muestra es pequeña).
- La clonación de voz tiene implicaciones legales y éticas en la UE (contrato de licencia CC-BY-4.0 no cubre el derecho de imagen o voz del hablante referenciado); exige consentimiento explícito de la persona clonada.
- La licencia CC-BY-4.0 permite uso comercial con atribución; no hay cláusula específica de uso responsable en la información disponible.
- Soporte idiomático limitado a cinco idiomas; no se documenta comportamiento en otros. No hay datos de robustez con texto mixto o cambios abruptos de idioma dentro de un chunk.
- Cambio de objetivo frente a v3g: menor WER y menor Emo Z; si la prioridad absoluta es transcripción exacta, v3g rinde mejor que v3h en SWITCH-10.
- Sin cuantizaciones publicadas ni soporte documentado para motores de inferencia estándar; puede requerir trabajo de integración propio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3h-FullFT
- Modelo base v3g: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3g-FullFT
- Demo interactiva y playbook GRPO: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Muestras de audio del repositorio: `samples/` dentro del mismo repo de Hugging Face (en_unseen_shock, en_unseen_irony, etc.)
- Paper, blog, repositorio de código o documentación adicional: no disponible en la información proporcionada.
