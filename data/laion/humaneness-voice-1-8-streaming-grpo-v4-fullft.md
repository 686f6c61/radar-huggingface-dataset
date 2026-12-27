# laion/Humaneness-Voice-1.8-Streaming-GRPO-v4-FullFT

## Resumen

Humaneness Voice 1.8 Streaming GRPO v4 FullFT es un modelo de texto a voz (TTS) en streaming de 4.129.990.144 parámetros, desarrollado por LAION y construido sobre la arquitectura MOSS TTS local. Su objetivo principal es la síntesis de voz expresiva con clonación de voz cero-shot y consistencia de hablante a largo plazo en flujos de audio por chunks, un problema conocido como *speaker drift* en TTS en streaming.

La versión v4 se inicializa desde el checkpoint GRPO v3i y se entrena con 571 pasos de GRPO online de ajuste completo sobre 32 GPU H100 durante 104,27 minutos, con ~292.352 rollouts multi-chunk de tamaño de grupo G=16. La innovación central es la eliminación de las cuatro causas raíz del drift de hablante: bloqueo del hablante contra la referencia primaria original, contexto de prefijo largo (hasta 440 frames y 6 chunks de historial), recuperación DAgger con probabilidad 0,5 y ponderación por profundidad del gradiente de política.

Es relevante porque aborda de forma cuantitativa la degradación de identidad vocal en síntesis de audio larga en streaming, con benchmarks públicos frente a versiones anteriores (v2, v3d–v3i) sobre conjuntos no vistos y condiciones de clonación de voz multilingüe (en, de, fr, es, nl).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS TTS local (transformer autoregresivo de audio, configuracion `moss_tts_local`), entrenado con GRPO online |
| Parametros totales | 4.129.990.144 (~4,13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `max_seq_len` de 1152 (en frames, segun configuracion de entrenamiento); `max_prefix_frames` de 440 (~35 s) y `max_history_chunks` de 6 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `moss_tts_local` con código personalizado y pesos en safetensors. Se parte del checkpoint `laion/Humaneness-Voice-1.8-Streaming-GRPO-v3i-FullFT` y se ejecuta un ajuste completo (FullFT) con optimizador maestro en FP32 verdadero, verificación de 425/425 claves BF16 y 0 NaN en todo el proceso de entrenamiento. El entrenamiento consiste en 571 pasos de GRPO online con G=16, lo que supone aproximadamente 292.352 rollouts multi-chunk distribuidos en 32 GPU H100 durante 104,27 minutos.

Las innovaciones técnicas destacadas de v4 son cuatro. Primero, un bloqueo del hablante 100% contra la referencia primaria original (`OrigRef`) con `r_spk_prev`, `prev_floor_mult` y `r_spk_c0` eliminados cuando existe referencia externa, con `ref_gate` multiplicativo escalado por profundidad (umbral 0,72, peso 42–46%) y guardia de pendiente de drift. Segundo, una corrección de contexto de prefijo largo que eleva `max_prefix_frames` de 160 a 440, `max_history_chunks` a 6 y `max_seq_len` a 1152, entrenando sobre historiales de streaming realistas de 3–6 chunks (18–35 s). Tercero, una mezcla de 50% DAgger con `dagger_k1_commit_prob = 0,50` que compromete rollouts aleatorios válidos (WER ≤ 25%, 10 ≤ frames ≤ 170) para aprender a volver a la referencia. Cuarto, un gradiente de política ponderado por profundidad (`depth_loss_mult = 1,0 + 0,20·min(chunk_idx, 6)`, hasta 2,2× en chunks tardíos) junto con mezcla de colocación nativa DUAL (50% DUAL / 35% In-Stream / 15% Zero-Ref) y umbral anti-gemido de VB en 0,39.

## Capacidades

- Generación de voz en streaming por chunks con síntesis expresiva, apta para flujos interactivos y de larga duración.
- Clonación de voz cero-shot (`zero-ref-tts`) y modo de clonación mediante cabecera `<VOICE_REF>`.
- Consistencia de hablante a largo plazo con mecanismos de anti-drift (`speaker-consistency`).
- Modos de colocación nativos: `DUAL` (referencia de voz + Chunk-0), `In-Stream` y `Zero-Ref`.
- Soporte de `vocal-bursts` (interjecciones y emisiones vocales) con control de falsos positivos.
- Capacidades multilingües limitadas a en, de, fr, es y nl.
- Clonación de voz multilingüe sin acento (`cross-lingual accent-free VC Native Ref`).
- No dispone de visión, audio de entrada o razonamiento lógico propios de un LLM generalista.

## Casos de uso

- Audiolibros y narración larga: el modelo mantiene la identidad del hablante a lo largo de múltiples chunks de 18–35 s gracias al bloqueo estricto contra `OrigRef` y al contexto de prefijo de hasta 440 frames, reduciendo el drift de voz que degrada la coherencia narrativa.
- Doblaje y clonación de voz multilingüe: con los modos `VC Native Ref` y `VC Native DUAL`, guiones en alemán, francés, español o neerlandés pueden narrarse con la voz original y sin acento marcado, lo que es útil en localización de contenidos con presupuesto limitado.
- Asistentes de voz interactivos en baja latencia: la inferencia en streaming por chunks encaja en agentes conversacionales donde el audio se entrega progresivamente; el modo `In-Stream` reduce la latencia percibida sin sacrificar la consistencia.
- Producción de podcasts sintéticos: la ponderación de profundidad y la mezcla DAgger reducen los artefactos en chunks tardíos, lo que permite tramos continuos de audio con hablante estable.
- Personalización de voces en plataformas de e-learning: con una única muestra de referencia se puede clonar una voz (formato `<VOICE_REF>`) para generar lecciones multilingües, evitando licencias de voces comerciales.
- Evaluación y benchmarking de TTS en streaming: los scripts y métricas asociados (WER con Whisper/Parakeet, EARS, AudioBox PQ, similitud de hablante) permiten usarlo como línea base reproducible en entornos de 1× RTX 3090.

## Benchmarks y rendimiento

Resultados sobre `SWITCH-10` (60 chunks, 5 idiomas) y `VC Native Ref` (48 chunks) medidos en 1× RTX 3090 con semillas y prompts idénticos:

| Modelo / condición | Whisper WER ↓ | Parakeet pkWER ↓ | Clarity pkP / minWP ↑ | Spk OrigRef / Prev ↑ | End OrigRef (Slope) ↑ | Emo Z ↑ | Prompted VB (FP) | EARS Gen ↑ | AudioBox PQ ↑ | Blend Loc / Ctx ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v2 (baseline, In-Stream) | 11,72% | 12,23% | 0,762 / — | 0,674 / 0,733 | 0,730 (-0,026) | +0,793 | 97,8% (100,0%) | 4,221 | 7,404 | 7,57 / 7,08 |
| GRPO v3d | 9,31% | 10,21% | 0,766 / — | 0,703 / 0,738 | 0,694 (-0,077) | +1,222 | 95,6% (6,7%) | 4,421 | 7,499 | 7,86 / 7,26 |
| GRPO v3g | 3,18% | 4,04% | 0,803 / 0,675 | 0,727 / 0,795 | 0,713 (-0,077) | +1,402 | 97,8% (0,0%) | 4,481 | 7,545 | 7,98 / 7,42 |
| GRPO v3i | 4,24% | 4,91% | 0,836 / 0,712 | 0,729 / 0,818 | 0,681 (-0,131) | +1,351 | 100,0% (13,3%) | 4,479 | 7,552 | 7,96 / 7,34 |
| GRPO v4 · Pure In-Stream | 3,92% | 6,10% | 0,801 / 0,720 | 0,738 / 0,792 | 0,732 (-0,077) | +1,245 | 97,8% (6,7%) | 4,480 | 7,534 | 7,90 / 7,34 |
| GRPO v4 · Native DUAL | 1,52% | 2,78% | 0,836 / 0,727 | 0,733 / 0,843 | 0,723 (-0,069) | +1,468 | 100,0% (0,0%) | 4,447 | 7,575 | 8,00 / 7,36 |
| GRPO v3i + VC Native Ref | 1,23% | 1,38% | 0,894 / 0,801 | 0,554 / 0,850 | 0,539 (-0,035) | +1,277 | 97,2% (8,3%) | 4,488 | 7,764 | 8,19 / 7,69 |
| GRPO v4 · VC Native Pure In-Stream | 1,06% | 2,55% | 0,898 / 0,795 | 0,563 / 0,855 | 0,554 (-0,030) | +1,291 | 100,0% (0,0%) | 4,478 | 7,765 | 8,08 / 7,59 |
| GRPO v4 · VC Native DUAL | 1,27% | 1,11% | 0,881 / 0,779 | 0,583 / 0,859 | 0,572 (-0,021) | +1,318 | 100,0% (0,0%) | 4,535 | 7,789 | 8,35 / 7,80 |

Se cita además un `SpkVC` de 0,8114 en `v4 Pure In-Stream` frente a 0,7987 en `v3i`, y una reducción del descenso de pitch en `de_unseen_irony` de −5,0 semitonos a −2,69 semitonos.

## Requisitos de hardware

- VRAM estimada: con ~4,13B parámetros en BF16, el peso ocupa ~8,3 GB (coincide con el tamaño del repo); en FP16/BF16 la inferencia necesita aproximadamente 9–12 GB de VRAM sin contar caché KV. Las cuantizaciones no están documentadas.
- GPU recomendadas: el entrenamiento se realizó en 32× H100. Para inferencia, una RTX 3090 (24 GB) fue suficiente para los benchmarks publicados; también cabría en RTX 4080/4090 y en GPU de datacenter como A100/H100.
- Cabe en GPU de consumo: sí, según los benchmarks en 1× RTX 3090.
- Opciones de despliegue: no se documentan servidores concretos; requiere `custom_code` (confianza remota) en Transformers para la arquitectura `moss_tts_local`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Whisper) | WER (Parakeet) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Humaneness Voice 1.8 GRPO v4 | 4,13B | max_seq_len 1152 frames (~35 s) | 1,52% (DUAL) | 2,78% (DUAL) | CC-BY-4.0 | Hugging Face (laion) |
| Humaneness Voice 1.8 GRPO v3i | 4,13B (derivado) | cap de prefijo 160 frames (~12,8 s) | 4,24% (in-stream) | 4,91% | CC-BY-4.0 | Hugging Face (laion) |
| Humaneness Voice 1.8 GRPO v3g | no disponible | cap de prefijo 160 frames | 3,18% | 4,04% | CC-BY-4.0 | Hugging Face (laion) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las versiones previas del mismo linaje, ya que la información proporcionada no incluye otros modelos TTS comparables.

## Limitaciones y advertencias

- El modelo es únicamente de texto a voz; no realiza razonamiento, generación de código ni comprensión multimodal.
- La cobertura de idiomas se limita a en, de, fr, es y nl; no hay soporte declarado para otros idiomas.
- La clonación de voz es sensible a derechos de imagen y voz: aunque la licencia es CC-BY-4.0, la responsabilidad sobre el consentimiento de las voces clonadas recae en el usuario.
- Riesgo de alucinación acústica y artefactos: los benchmarks muestran falsos positivos en vocal-bursts (`Prompted VB (FP)` de 6,7% en in-stream) y errores de transcripción no nulos (WER de 1,52–6,10% según modo), lo que exige revisión en producciones críticas.
- La licencia CC-BY-4.0 exige atribución; no hay restricciones comerciales adicionales declaradas.
- El estado del repositorio indica 0 descargas y 0 likes, por lo que la validación externa es muy limitada; los resultados provienen de la propia model card.
- No hay datos sobre cuantizaciones ni sobre compatibilidad con motores de despliegue estándar (vLLM, llama.cpp), lo que condiciona la puesta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v4-FullFT
- Space de demo interactiva: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Space del laboratorio v3i: https://huggingface.co/spaces/laion/hv18-v3i-speaker-drift-lab
- Checkpoint padre GRPO v3i: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3i-FullFT
