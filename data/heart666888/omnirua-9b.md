# heart666888/OmniRUA-9B

## Resumen
OmniRUA-9B es el checkpoint unificado en BF16 para una única GPU del proyecto OmniRUA (Unified Model for Real-Time and Full-Duplex Robot-Use Agents), desarrollado por el usuario heart666888 sobre el backbone Qwen/Qwen3.5-9B. Resuelve el problema de construir agentes robóticos en tiempo real y full-duplex que combinan visión, audio nativo y control sin depender de un ASR externo, todo ejecutable en una sola GPU de consumo (1x RTX 5090, ~21.7 GB de VRAM en BF16 nativo).

El modelo integra un backbone VLM híbrido Gated DeltaNet + Full-Attention de 9B parámetros (congelado para preservar la salida visual bit a bit), un encoder de audio en streaming de 648M parámetros (16 kHz) con las 8 capas superiores ajustadas sobre ~2.079 horas de voz conversacional y ruidosa bilingüe (EN+ZH), un mecanismo Fast Exit en L20/32, monitorización visual Spatial Top-8, un CTCAudioBridge con retención de frames no-blancos y un AudioExpertLoRA con compuerta por token. Los pesos totales alcanzan 9.409.813.744 parámetros y el repositorio ocupa 23.5 GB.

Su relevancia actual radica en la combinación de modo conversacional full-duplex, tolerancia a ruido acústico (0% de preempción falsa por ruido de motor), baja latencia de compuerta de audio (7.1–10.7 ms en RTX 5090) y una tasa de Fast Exit de 36,5 Hz, orientado a despliegues reales de robótica y agentes embodied.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido Gated DeltaNet + Full-Attention (familia Qwen3.5-9B) + encoder de audio streaming de 648M params + CTCAudioBridge + AudioExpertLoRA (r=64, alpha=128) |
| Parametros totales | 9.409.813.744 (metadatos Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (el checkpoint referencia KV lazy backfill a 8K) |
| Tipos de cuantizacion | BF16 nativo (referenciado en Quickstart con `--quant bf16`); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El backbone es un VLM híbrido de 9B parámetros de la familia Qwen3.5-9B, con bloques Gated DeltaNet combinados con Full-Attention. El backbone visual se mantiene congelado para garantizar cero deriva visual (diferencia máxima de logits de 0.000000 en entradas no-audio, verificada en H20F y RTX 5090). Sobre ese backbone se acoplan varios componentes: Fast Exit en las capas L20/32 (36,5 Hz), monitorización visual Spatial Top-8, un CTCAudioBridge con retención suave de frames no-blancos (tau_keep=0.15, dedup_conf=0.70), un AudioExpertLoRA con compuerta por token (r=64, alpha=128) y cabeceras acústicas de wakeup/early-exit (ee16_loop_heads.pt, sha256[:8] = bb8d863e). El encoder de audio streaming de 648M parámetros (16 kHz) reside en `audio_tower/` y tiene sus 8 capas superiores ajustadas sobre aproximadamente 2.079 horas de voz bilingüe conversacional y ruidosa.

Los datos de entrenamiento del bloque de audio incluyen LibriSpeech (960h), WenetSpeech L_fixed, AISHELL-1, ruido de MUSAN, reverberación sintética de sala y replay embodied. El checkpoint incluye además innovaciones de sistemas: Lazy KV Backfill a 8K con 3,81x de aceleración y 100,0% de recall, Interrupt KV Rollback con 0,0% de alucinación post-interrupción, y Tiered-KV de memoria plana O(1) con 19,9–22,1 MB sobre 800–1.328 frames en vivo en RTX 5090. No se detalla en la información disponible si hubo RLHF o DPO ni el volumen total de tokens de texto del backbone.

## Capacidades
- Generación de texto y razonamiento visual (pipeline image-text-to-text).
- Audio nativo en streaming bilingüe EN+ZH sin ASR externo.
- Reconocimiento de voz (ASR) bilingüe en condiciones limpias y con ruido a 10 dB.
- Conversación full-duplex con detección de interrupciones y rollback de KV.
- Control de agentes embodied y robóticos con wakeup/acoustic gating.
- Resistencia a ruido acústico (motor, zumbido, ruido blanco) con 0% de preempción falsa.
- Fast Exit a 36,5 Hz y compuerta de audio de 7,1–10,7 ms en RTX 5090.
- Monitorización visual Spatial Top-8 con salida visual bit-exacta (sin deriva).
- Ejecución unificada en una sola GPU de consumo (1x RTX 5090, ~21,7 GB en BF16).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe limitada a inglés y chino.

## Casos de uso
- Atención al cliente bilingüe EN/ZH en tiempo real: el modelo conversa full-duplex con detección de interrupción (Interrupt KV Rollback con 0% de alucinación post-interrupción), adecuado para sesiones de voz con turnos solapados y ruido ambiente.
- Control de robots de manipulación con voz: instrucciones habladas en entornos ruidosos (10 dB) con 100% de F1 en EN robot y 100% de recall en ZH robot, integrable en un stack robótico mediante `--real-robot-preset`.
- Aplicaciones de ajedrez (Xiangqi) asistido por voz: 100% / 96,88% en limpio y 100% / 100% a 10 dB según los benchmarks publicados por el autor.
- Reconocimiento de voz en producción en entornos ruidosos sin ASR externo: CER de 3,90% en AISHELL-1 limpio y 4,93% a 10 dB, o WER de 7,85% en LibriSpeech test-clean.
- Agentes embebidos de baja latencia: la compuerta de audio (7,1–10,7 ms) y el Fast Exit (36,5 Hz) permiten bucles de control reactivos donde el wakeup acústico debe ser inmune a ruido de motor.
- Monitorización visual en streaming: el Spatial Top-8 y la retención visual bit-exacta permiten observar escenas de robot sin deriva de logits en entradas no-audio.
- Servidores conversacionales de un solo nodo: la Tiered-KV plana O(1) (19,9–22,1 MB sobre hasta 1.328 frames) permite sesiones largas en una GPU con memoria acotada.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ZH AISHELL-1 (N=256) CER limpio | 3,90% |
| ZH AISHELL-1 @ 10 dB CER | 4,93% |
| ZH WenetSpeech TEST_NET CER | 12,44% |
| ZH WenetSpeech TEST_MEETING CER | 12,96% |
| EN LibriSpeech test-clean WER | 7,85% (9,06% @ 10 dB) |
| EN LibriSpeech test-other WER | 12,56% (16,33% @ 10 dB) |
| EN Robot (N=26) F1 limpio / @ 10 dB | 100,00% / 98,68% (vs. 72,60% de Whisper-large-v3-turbo + 27B) |
| ZH Robot (N=20/10) recall / keyword / FPR | 100,0% / 90,0% / 0,0% (limpio y 10 dB) |
| ZH Xiangqi (N=32/16) | 100,0% / 96,88% limpio; 100,0% / 100,0% @ 10 dB |
| Inmunidad a ruido acústico | 0/100 (0,0%) preempción falsa por motor/zumbido/ruido blanco |
| Fast Exit | 36,5 Hz (L20/32) |
| Lazy KV Backfill 8K | 3,81x speedup, 100,0% recall |
| Alucinación post-interrupción | 0,0% |
| Memoria Tiered-KV | 19,9–22,1 MB O(1) en 800–1.328 frames RTX 5090 |

No se han publicado resultados de benchmarks de razonamiento de texto (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~21,7 GB en BF16 nativo (referenciado en 1x RTX 5090). Otras cuantizaciones no disponibles.
- GPU recomendadas: RTX 5090 (1 unidad, despliegue de referencia). Se mencionan también verificaciones en H20F.
- Cabe en consumer GPU: sí, en RTX 5090 en BF16; en GPUs con menos de ~22 GB no está confirmado.
- Opciones de despliegue: servidor propio `python -m uniduplex.server` del repositorio (instalado vía `pip install -e ".[fast]"`), con `--quant bf16` y `--real-robot-preset`; tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: compuerta de audio de 7,1–10,7 ms; Fast Exit a 36,5 Hz; Lazy KV Backfill con 3,81x de aceleración a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniRUA-9B | 9,41B | no disponible | sí (streaming 16 kHz) | Apache 2.0 | Hugging Face + código Big Boss |
| OmniRUA-27B | no disponible | no disponible | sí | Apache 2.0 (verificado en repo) | Hugging Face (mismo autor) |
| Whisper-large-v3-turbo -> 27B (pipeline ASR + VLM) | no disponible | no disponible | ASR externo | no disponible | como referencia de comparación en benchmarks |
| Qwen/Qwen3.5-9B (base) | ~9B (familia) | no disponible | no indicado | no disponible | Hugging Face |

La comparación cuantitativa disponible se limita al escenario EN Robot, donde OmniRUA-9B obtiene 100,00% / 98,68% de F1 frente al 72,60% de la pipeline Whisper-large-v3-turbo + 27B.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: se reporta 0,0% de alucinación post-interrupción en el sistema completo, pero no hay medidas generales de alucinación de texto.
- Limitaciones de idioma: solo inglés y chino; sin cobertura multilingüe más allá de esto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y distribución de la licencia; el autor no documenta cláusulas adicionales.
- El despliegue de referencia necesita ~21,7 GB de VRAM en BF16, lo que excluye GPUs con menos de ~22 GB en esa configuración.
- El encoder de audio y los fine-tunes de las 8 capas superiores se entrenaron sobre ~2.079 horas de datos bilingües; el dominio fuera de voz conversacional ruidosa (acentos no cubiertos, idiomas distintos) no está evaluado.
- El backbone visual está congelado; no recibe adaptación al dominio de nueva visión, aunque se garantiza la preservación bit-exacta de salidas visuales.
- El repositorio ocupa 23,5 GB; el servidor requiere clonar el repo `boss-server-ops/OmniRUA` y descargar el checkpoint por separado.

## Enlaces
- Hugging Face: https://huggingface.co/heart666888/OmniRUA-9B
- Repositorio 27B: https://huggingface.co/heart666888/OmniRUA-27B
- Project Page (demos): https://boss-server-ops.github.io/OmniRUA-Page/
- Código y despliegue real-robot: https://github.com/boss-server-ops/OmniRUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cita: Zhu, Yixiang; Xu, Chenxi; Xu, Jiangtao; Jiang, Yonghan; Wu, Ruilong; Hu, Yusong; Chen, Xinyu (2026). OmniRUA: A Unified Model for Real-Time and Full-Duplex Robot-Use Agents. https://github.com/boss-server-ops/OmniRUA
