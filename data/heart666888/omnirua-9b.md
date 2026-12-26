# heart666888/OmniRUA-9B

## Resumen

OmniRUA-9B es el checkpoint unificado en BF16 para un solo GPU del proyecto OmniRUA, presentado como un modelo unificado para agentes robóticos en tiempo real y full-duplex. Lo publica el usuario heart666888 en Hugging Face, sobre el backbone multimodal Qwen/Qwen3.5-9B, con licencia Apache 2.0 y pipeline image-text-to-text. El repositorio agrupa el backbone VLM, un codificador de audio en streaming de 648M de parámetros en `audio_tower/`, mecanismos de salida temprana, monitorización visual y cabezas de activación acústica.

El problema que aborda es el control de robots por voz y visión con baja latencia y sin deriva visual: integra un puente de audio (`CTCAudioBridge`), un LoRA de experto de audio con gating por token (r=32) y una cabeza de activación acústica de dos capas, de modo que la detección de locución y el barge-in se resuelven de forma nativa a 16 kHz sin depender de un ASR externo como Whisper. Según la model card, alcanza 8,85 ms en GPU (9,77 ms extremo a extremo) para el wakeup de voz y 36,5 Hz de frecuencia con salida temprana `L20/32`.

Es relevante ahora porque propone un diseño full-duplex con invariantes de sistema verificadas (rollback de KV tras interrupción, backfill perezoso de KV para contextos de 8K con 3,81x de aceleración, memoria KV plana de 19,9 a 22,1 MB) que permite ejecutarlo en una única RTX 5090 con unos 20,8 GB de VRAM en BF16. El checkpoint completo ocupa 21,4 GB en el Hub y tiene 9.409.813.744 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + atención completa (backbone VLM Qwen3.5-9B) con codificador de audio streaming de 648M, salida temprana L20/32 y monitorización visual Spatial Top-8 |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible de forma explícita; la model card menciona backfill perezoso de KV para 8K |
| Tipos de cuantizacion | BF16 nativo; el script de despliegue admite el argumento `--quant bf16`, no se listan otras cuantizaciones |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El backbone es un VLM híbrido de la familia Qwen3.5-9B que combina capas Gated DeltaNet con atención completa. Sobre ese backbone, OmniRUA añade varios componentes: una salida temprana unificada (`L20/32`, es decir, decisión en la capa 20 de 32), monitorización visual con selección Spatial Top-8, un puente de audio `CTCAudioBridge`, un `AudioExpertLoRA` con rango 32 activado por gating de token y una cabeza de activación acústica de dos capas (`ee16_loop_heads.pt`, sha256[:8] = 096ef566). Además, el repositorio empaqueta un codificador de audio en streaming a 16 kHz de 648M de parámetros dentro de `audio_tower/`, de modo que toda la cadena de percepción acústica queda autocontenida.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, por lo que estos datos son no disponibles. Sí describe mecanismos de inferencia e invariantes de sistema: rollback de KV tras interrupción (0,0% de alucinación posterior a la interrupción), backfill perezoso de KV (3,81x de aceleración en 8K con 100,0% de recall) y una memoria KV plana en O(1) por niveles de 19,9 a 22,1 MB sobre 800–1.328 fotogramas en vivo en una RTX 5090. La métrica de deriva visual se cita como 0.000000 de diferencia máxima de logits en todas las entradas no de audio (m=0).

## Capacidades

- Generación de texto y razonamiento multimodal sobre imagen y texto en el pipeline image-text-to-text.
- Audio nativo en streaming a 16 kHz con puente CTC y experto de audio por LoRA con gating por token.
- Full-duplex: detección de activación de voz (wakeup) en 8,85 ms en GPU / 9,77 ms extremo a extremo, con 0/100 de falsos positivos por ruido.
- Barge-in e interrupción de conversación con rollback de KV que reporta 0,0% de alucinación tras interrupción.
- Salida temprana (`L20/32`) para reducir la latencia de decisión a 36,5 Hz.
- Control robótico (robotic / embodied AI) con monitorización visual Spatial Top-8.
- Capacidades bilingües inglés-chino a nivel de control (tau=0.50): 84,95% F1 en inglés limpio, 84,58% F1 en inglés con ruido a 10 dB, 85,0% F1 / 0,0% FPR en chino a 10 dB.
- Precisión de barge-in y chat de 100,0% sobre la suite RoboDojo-42.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan tool calling ni function calling explícitos en la información disponible.

## Casos de uso

- Control robótico teleoperado por voz: el modelo gestiona el bucle de percepción y decisión con salida temprana a 36,5 Hz y detección de voz en menos de 10 ms extremo a extremo, lo que permite instrucciones de baja latencia sin ASR externo.
- Agentes robóticos en modo full-duplex: la interrupción de la orden por parte del operador se gestiona con rollback de KV y 0,0% de alucinación posterior, evitando que el robot siga ejecutando comandos cancelados.
- Asistente de voz bilingüe para entornos industriales con ruido: el modelo mantiene 84,58% F1 en inglés a 10 dB y 85,0% F1 en chino a 10 dB con FPR cero sobre RoboDojo-42, adecuado para líneas de producción ruidosas.
- Activación por palabra clave en dispositivos empotrados de altos recursos: la cabeza acústica de dos capas da 8,85 ms en GPU y 0/100 de falsos positivos por ruido, sin necesidad de desplegar Whisper.
- Monitorización visual de escena en tiempo real: la selección Spatial Top-8 con deriva visual nula (0.000000 de diferencia de logits) sirve para supervisar un espacio de trabajo y activar alertas sobre cambios relevantes.
- Investigación en modelos híbridos DeltaNet/atención: el checkpoint con el código publicado permite reproducir las métricas de lazy KV backfill (3,81x en 8K) y de memoria KV en O(1) sobre 800–1.328 fotogramas.
- Prototipado de agentes conversacionales multimodal: con 20,8 GB de VRAM en BF16 en una sola RTX 5090, se puede levantar el servidor `uniduplex.server` en local para pruebas de extremo a extremo.

## Benchmarks y rendimiento

Métricas publicadas en la model card (no se indican comparaciones con otros modelos en la información disponible):

| Metrica | Resultado |
|---|---|
| Deriva visual (max logit diff, entrada no audio) | 0.000000 (m=0) |
| FPR estática zero-shot | 0/1.050 (0,00%) |
| Barge-in y chat en RoboDojo-42 | 100,0% |
| Wakeup de voz a 16 kHz (GPU / E2E) | 8,85 ms / 9,77 ms |
| FPR de wakeup con ruido | 0/100 |
| F1 inglés limpio (tau=0.50) | 84,95% |
| F1 inglés a 10 dB | 84,58% (+11,98 pp sobre Whisper-large-v3-turbo -> 27B) |
| F1 / FPR chino a 10 dB | 85,0% / 0,0% |
| Frecuencia de salida temprana (L20/32) | 36,5 Hz |
| Aceleración de lazy KV backfill en 8K | 3,81x con 100,0% de recall |
| Alucinación tras interrupción | 0,0% |
| Memoria Tiered-KV (800–1.328 fotogramas) | 19,9–22,1 MB, O(1) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,8 GB en BF16 nativo según la model card para ejecución en una única RTX 5090; el repo pesa 21,4 GB. No se documentan otras cuantizaciones ni sus requisitos de VRAM.
- GPU recomendadas: la referencia explícita es 1x RTX 5090; no se listan A100, H100 ni otras GPU en la información disponible.
- Cabe en consumer GPU: sí, en RTX 5090 con 20,8 GB en BF16; no se indican datos para GPU de 16 GB o 24 GB distintas.
- Despliegue: servidor propio `uniduplex.server` del repositorio OmniRUA (fijado a 127.0.0.1:7065 en el ejemplo con `--real-robot-preset`); compatible con endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: salida temprana a 36,5 Hz, wakeup a 8,85 ms en GPU y 9,77 ms extremo a extremo; backfill perezoso de KV con 3,81x de aceleración en 8K.
- Memoria KV: 19,9–22,1 MB de forma plana sobre 800–1.328 fotogramas en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniRUA-9B | 9.409.813.744 | no disponible (lazy KV para 8K) | F1 inglés 84,95%, wakeup 8,85 ms, 36,5 Hz fast exit | Apache 2.0 | Hugging Face (transformers) |
| OmniRUA-27B | no disponible | no disponible | citado en la comparación de la model card como referencia base del +11,98 pp ensayado frente a Whisper-large-v3-turbo -> 27B | no disponible | `heart666888/OmniRUA-27B` |
| Whisper-large-v3-turbo (ASR base) | no disponible | no disponible | comparado en la model card; servido de partida para el baseline de ASR | no disponible | no disponible |
| Qwen/Qwen3.5-9B | 9B (base) | no disponible | backbone sin componentes de audio/robótica; sin métricas comparables | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparación homogénea con otras alternativas de agentes robóticos full-duplex.

## Limitaciones y advertencias

- Solo se declaran inglés y chino (`en`, `zh`); no se documenta soporte de español ni de otros idiomas.
- No se dispone de datos sobre sesgos conocidos del modelo o del dataset de entrenamiento.
- Riesgo de alucinación: la model card reporta 0,0% de alucinación tras interrupción en su entorno de prueba, pero no hay evaluación general de alucinación fuera de RoboDojo-42 ni en textos largos.
- La longitud de contexto no está especificada; las distintas métricas citan 8K con lazy KV backfill, pero no se confirma el máximo soportado.
- El despliegue documentado está ligado a un runtime propio (`uniduplex.server`) y a un preset de robot real; no se documenta una vía de inferencia estándar de transformers con vLLM o llama.cpp.
- Requiere una GPU grande (20,8 GB en BF16); no se documentan planes de cuantización para reducir memoria, lo que limita el despliegue en equipos de 16 GB.
- Los benchmarks presentados son específicos del dominio (control robótico, wakeup, barge-in) y no cubren tareas generales de MMLU, código o matemáticas.
- El proyecto tiene 2 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto depende del modelo base Qwen/Qwen3.5-9B, cuyos términos propios deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heart666888/OmniRUA-9B
- Checkpoint 27B: https://huggingface.co/heart666888/OmniRUA-27B
- Página del proyecto (demos reales de robot): https://boss-server-ops.github.io/OmniRUA-Page/
- Código y despliegue en robot real: https://github.com/boss-server-ops/OmniRUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
