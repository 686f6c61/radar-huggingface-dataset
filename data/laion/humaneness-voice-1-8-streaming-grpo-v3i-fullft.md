# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3i-FullFT

## Resumen

Humaneness Voice 1.8 Streaming GRPO v3i FullFT es un modelo de sintetizador de voz a texto (text-to-speech) de tipo streaming desarrollado por LAION, con 4.129.990.144 parámetros y pesos en formato safetensors (8,3 GB en el repositorio). Se trata de un ajuste completo (Full-FT) del checkpoint `laion/Humaneness-Voice-1.8-Streaming-GRPO-v3h-FullFT` mediante optimización GRPO online en 635 pasos, con 325.120 rollouts multi-chunk de `G=16` sobre 32 GPU H100.

El modelo resuelve el problema de la consistencia de hablante y la claridad de pronunciación en TTS en streaming cuando no se dispone de audio de referencia externo. Para ello introduce dos mecanismos: un anclaje universal de "Chunk-0-as-Reference" que promueve el primer chunk sintetizado como referencia del hablante para los chunks posteriores, y una guarda acústica de claridad de pronunciación en tres pilares (Humaneness-EARS, Parakeet-TDT-0.6B-v3 y Whisper) aplicada como puerta multiplicativa durante GRPO.

Es relevante ahora porque cubre cinco idiomas (en, de, fr, es, nl), soporta clonación de voz con y sin referencia, y publica benchmarks cuantitativos medidos con ASR (Whisper, Parakeet) y métricas perceptivas (EARS, AudioBox), lo que permite evaluar su comportamiento en streaming sin inventar cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moss_tts_local` (TTS en streaming, pesos completos 4,13B) |
| Parametros totales | 4.129.990.144 (~4,13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `moss_tts_local`, orientada a síntesis de voz en streaming por chunks, con gestión de caché KV rodante (*rolling KV-cache anchor*) para mantener la coherencia acústica entre chunks. El checkpoint deriva de `laion/Humaneness-Voice-1.8-Streaming-GRPO-v3h-FullFT` mediante ajuste completo supervisado por recompensa (RLHF con GRPO online): 635 pasos Full-FT con `G=16` rollouts multi-chunk carry-forward, 32 GPU H100, 104,0 minutos de entrenamiento, 0 NaN, masters de optimizador en FP32 y 425/425 claves BF16 verificadas.

La innovación principal de la versión v3i es el anclaje universal de Chunk-0 como referencia (`no_ref_chunk0_anchor`, 30 % de las trayectorias): cuando no se aporta audio de referencia externo, el Chunk 0 se sintetiza desde texto (opcionalmente con persona de voz `GENERAL:` y cue de emoción inline) y se promueve como referencia primaria para los chunks 1..N con bloqueo del 100 % de Chunk-0 en el chunk 1 y 80 % Chunk-0 + 20 % Prev en chunks 2..N, además de un suelo duro de 0,68 y una guarda de deriva acumulada. Cuando sí hay referencia externa (`external_ref`, 70 % de trayectorias), se conserva el bloqueo anti-deriva de `v3h` (70 % OrigRef + 20 % Prev + 10 % Chunk-0). Se añade una recompensa de claridad de pronunciación en tres pilares: 45 % Humaneness-EARS articulación, 35 % confianza acústico-fonética y WER de Parakeet-TDT-0.6B-v3, y 20 % confianza softmax de tokens de Whisper, aplicada como puerta multiplicativa `pronunc_gate = 0.78 + 0.22 * r_pronunc`.

## Capacidades

- Generación de voz en streaming por chunks con caché KV rodante.
- Zero-reference TTS: síntesis sin audio de referencia mediante anclaje de Chunk 0.
- Clonación de voz con referencia externa (voice cloning, VC) y con referencia sin acento (Accent-Free VC Reference).
- Consistencia de hablante mediante bloqueo referencial dominante y guardas anti-deriva.
- Expresividad emocional: cues de emoción inline y control de persona de voz (`GENERAL:`).
- Vocal bursts y cumplimiento de vocal bursts inducidos por prompt (hasta 100 % en evaluación).
- Claridad de pronunciación reforzada acústicamente (Parakeet + Whisper + EARS).
- Multilingüe en cinco idiomas: inglés, alemán, francés, español y neerlandés.
- Compatibilidad retroactiva con los modos de `v3h` (referencia externa y VC sin acento).

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo puede gestionar respuestas habladas en inglés, alemán, francés, español y neerlandés con consistencia de hablante en sesiones largas, gracias al anclaje de Chunk 0 que evita derivas cuando no hay referencia externa.
- Síntesis de voz para contenido editorial actualizado: generación de voces expresivas con control de emoción y vocal bursts para audiolibros, podcasts y anuncios, sin necesidad de grabar referencia previa.
- Clonación de voz en producción con referencia: integración de audio de referencia de un hablante concreto (70 % de las trayectorias entrenadas con ref-dominant lock) para obtener coherencia timbral entre chunks en locuciones largas.
- Agentes de voz en tiempo real: el modo streaming por chunks permite emitir audio antes de completar la frase, reduciendo la latencia percibida en asistentes conversacionales.
- Localización de material audiovisual: traducción doblada con voz de referencia existente, usando el modo Accent-Free VC Reference y el soporte de cuatro idiomas europeos además del inglés.
- Accesibilidad y lectura de textos en pantalla: conversión de textos largos en audio natural con pronunciación clara, vigilada por la guarda de pronunciación de tres pilares.
- Generación de voz personalizada para videojuegos y experiencias interactivas: control de emoción y vocal bursts con anclaje de hablante estable entre turnos sin referencia externa.

## Benchmarks y rendimiento

Los datos publicados proceden de la model card del autor para `SWITCH-10` (60 chunks en streaming pure in-stream ref), VC Native Ref (48 chunks) y `NO-REF-10` (60 chunks, EN/DE/FR/ES/NL, sin audio externo).

### SWITCH-10 (60 chunks puras en streaming con ref)

| Modelo / condicion | Whisper WER ↓ | Parakeet pkWER ↓ | Clarity pkP/minWP ↑ | Spk OrigRef/Prev ↑ | End OrigRef ↑ | Emo Z ↑ | Prompted VB (FP) | EARS Gen ↑ | AudioBox PQ ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v2 (baseline) | 11,72 % | 12,23 % | 0,762 / — | 0,674 / 0,733 | 0,730 (-0,026) | +0,793 | 97,8 % (100,0 %) | 4,221 | 7,404 |
| GRPO v3d | 9,31 % | 10,21 % | 0,766 / — | 0,703 / 0,738 | 0,694 (-0,077) | +1,222 | 95,6 % (6,7 %) | 4,421 | 7,499 |
| GRPO v3e | 4,50 % | 9,62 % | 0,760 / — | 0,674 / 0,753 | 0,650 (-0,105) | +1,432 | 93,3 % (0,0 %) | 4,422 | 7,514 |
| GRPO v3f | 5,31 % | 5,86 % | 0,779 / — | 0,728 / 0,803 | 0,718 (-0,070) | +1,452 | 95,6 % (0,0 %) | 4,438 | 7,600 |
| GRPO v3g | 3,18 % | 4,04 % | 0,803 / 0,675 | 0,727 / 0,795 | 0,713 (-0,077) | +1,402 | 97,8 % (0,0 %) | 4,481 | 7,545 |
| GRPO v3h | 4,06 % | 4,69 % | 0,801 / 0,699 | 0,753 / 0,825 | 0,739 (-0,050) | +1,303 | 97,8 % (0,0 %) | 4,443 | 7,518 |
| **GRPO v3i** | **4,24 %** | **4,91 %** | **0,836 / 0,712** | **0,729 / 0,818** | **0,681 (-0,131)** | **+1,351** | **100,0 % (13,3 %)** | **4,479** | **7,552** |

### VC Native Ref (48 chunks)

| Modelo / condicion | Whisper WER ↓ | Parakeet pkWER ↓ | Clarity pkP/minWP ↑ | Spk OrigRef/Prev ↑ | End OrigRef ↑ | Emo Z ↑ | Prompted VB (FP) | EARS Gen ↑ | AudioBox PQ ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v3g + VC Native Ref | 1,44 % | 1,83 % | 0,882 / 0,741 | 0,547 / 0,848 | 0,558 (-0,018) | +1,271 | 97,2 % (8,3 %) | 4,505 | 7,780 |
| GRPO v3h + VC Native Ref | 1,35 % | 1,57 % | 0,893 / 0,775 | 0,539 / 0,843 | 0,537 (-0,036) | +1,322 | 100,0 % (0,0 %) | 4,496 | 7,792 |
| **GRPO v3i + VC Native Ref** | **1,23 %** | **1,38 %** | **0,894 / 0,801** | **0,554 / 0,850** | **0,539 (-0,035)** | **+1,277** | **97,2 % (8,3 %)** | **4,488** | **7,764** |

### NO-REF-10 (zero-reference, 60 chunks, EN/DE/FR/ES/NL)

| Modelo | Spk C0 Ref ↑ | End C0 (Slope) ↑ | Spk Prev ↑ | Drift <0,64 ↓ | Whisper WER ↓ | Parakeet pkWER ↓ | Clarity pkP/minWP ↑ | Emo Z ↑ | Prompted VB (FP) | EARS Gen ↑ | AudioBox PQ ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v3h (baseline) | 0,8372 | 0,8363 (-0,0140) | 0,8783 | 0,0 % | 1,03 % | 1,90 % | 0,863 / 0,820 | +1,700 | 95,6 % (0,0 %) | 4,455 | 7,910 |
| **GRPO v3i** | **0,8671** | **0,8756 (-0,0021)** | **0,8790** | **0,0 %** | **2,68 %** | **3,86 %** | **0,858 / 0,790** | **+1,719** | **100,0 % (6,7 %)** | **4,464** | **7,815** |

## Requisitos de hardware

- El modelo tiene ~4,13B parámetros y repositorio de 8,3 GB en safetensors BF16, lo que representa una huella de memoria en GPU de aproximadamente 8-9 GB solo para los pesos en precisión de entrenamiento; en FP16/BF16 con caché KV para streaming, se requiere margen adicional (espacio de activaciones y caché rodante).
- GPU recomendadas: H100 (32 GPU H100 usadas en el entrenamiento, no inferencia); para inferencia en BF16, A100 80 GB o H100 80 GB son opciones cómodas con eco de memoria.
- Puede caber en GPU de consumo con cuantización (no se publican tipos de cuantización soportados ni pesos GGUF); con ~4,13B parámetros, una RTX 4090 de 24 GB debería acomodar los pesos en BF16 (8,3 GB) más caché KV, aunque no hay datos oficiales de despliegue en consumer GPU.
- Opciones de despliegue: `moss_tts_local` con código personalizado (`custom_code`) y safetensors; no hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada; el modelo está diseñado para streaming por chunks, lo que reduce la latencia percibida aunque no se publican valores concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / Streaming | Idiomas | Licencia | Rendimiento publicado | Disponibilidad |
|---|---:|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v3i | 4,13B | Streaming | en, de, fr, es, nl | CC-BY-4.0 | WER 1,23-4,24 %, pkWER 1,38-4,91 % | Hugging Face (LAION) |
| GRPO v3h (modelo base) | 4,13B | Streaming | en, de, fr, es, nl | CC-BY-4.0 | WER 1,35-4,06 %, pkWER 1,57-4,69 % | Hugging Face (LAION) |
| GRPO v3g | no disponible | Streaming | no disponible | CC-BY-4.0 | WER 1,44-3,18 % | Hugging Face (LAION) |
| GRPO v2 | no disponible | Streaming | no disponible | no disponible | WER 11,72 % | Hugging Face (LAION) |

No se dispone de comparativas con otros sistemas TTS de terceros (por ejemplo Kokoro, XTTS o F5-TTS) en la información proporcionada; los únicos datos comparables son los checkpoints de la propia familia Humaneness Voice.

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos vocales: la métrica Prompted VB (FP) muestra hasta un 13,3 % de falsos positivos en `SWITCH-10` para v3i, es decir, vocal bursts no solicitados.
- En modo zero-reference, v3i empeora ligeramente frente a v3h en WER (2,68 % frente a 1,03 %) y Parakeet pkWER (3,86 % frente a 1,90 %), y en claridad `minWP` (0,790 frente a 0,820).
- La consistencia de hablante en `SWITCH-10` con `Spk OrigRef` (0,729) y `End OrigRef` (0,681; pendiente -0,131) es inferior o similar a v3h (0,753 y 0,739; -0,050), por lo que el bloqueo referencial es menos robusto en ese subconjunto.
- Requiere código personalizado (`custom_code`): debe confiarse en la implementación de `moss_tts_local` del repositorio, con el riesgo asociado a ejecutar código arbitrario desde el Hub.
- Limitaciones de idioma: aunque cubre EN, DE, FR, ES y NL, las métricas publicadas se centran en inglés y en `NO-REF-10` multilingüe; no hay desglose por idioma.
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribución, pero no es un modelo de licencia permisiva sin condiciones; conviene revisar los términos de atribución en producto.
- No se documentan sesgos de género, acento o raza; al ser un modelo de clonación de voz, existe riesgo de uso indebido (suplantación) sin controles adicionales.
- No se publican tipos de cuantización ni pesos GGUF, lo que puede dificultar despliegues en hardware de consumo.
- Repositorio reciente (creado 26-12-2026) con 0 descargas y 0 "likes": la validación independiente de la comunidad es todavía nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3i-FullFT
- Checkpoint base v3h: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3h-FullFT
- Demo interactiva (Space): https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- ASR de evaluación Parakeet-TDT-0.6B-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
