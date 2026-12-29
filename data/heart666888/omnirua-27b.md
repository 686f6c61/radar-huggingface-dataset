# heart666888/OmniRUA-27B

## Resumen
OmniRUA-27B es un punto de control unificado de 27.356 millones de parámetros desarrollado por el usuario heart666888 para la familia de modelos OmniRUA, orientada a agentes robóticos en tiempo real y full-dúplex. Se construye mediante fine-tuning sobre Qwen/Qwen3.5-27B y resuelve un problema concreto: permitir que un agente robótico procese simultáneamente vídeo, audio nativo (EN/ZH) y texto en entornos conversacionales ruidosos, sin depender de un ASR externo en cascada.

El modelo combina la backbone VLM híbrida Gated DeltaNet + atención completa de Qwen3.5, un codificador de audio en streaming de 648M parámetros incluido en el repositorio, y mecanismos de salida temprana (Fast Exit L32/64) con monitorización visual espacial Top-8. La licencia Apache-2.0 y su tamaño (59,3 GB en el repositorio) lo hacen desplegable tanto en una RTX 5090 con cuantización NF4 como en GPUs de 80 GB o más en BF16 nativo.

Es relevante ahora porque propone un enfoque unificado para agentes embodied con audio nativo, wakeup acústico y control en tiempo real, con métricas verificadas de ASR bilingüe, robustez frente a ruido de motores y cero deriva visual (bit-exact) respecto al backbone original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrida Gated DeltaNet + Full-Attention (familia Qwen3.5-27B) con codificador de audio en streaming de 648M parámetros |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (1x RTX 5090), BF16 nativo (80 GB+) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-27B, una backbone VLM híbrida que combina capas Gated DeltaNet con capas de atención completa. Sobre ese backbone se añaden varios módulos de audio y control: un `CTCAudioBridge` con retención suave de frames no vacíos (`tau_keep=0.15`, `dedup_conf=0.70`), un `AudioExpertLoRA` con `r=64` y `alpha=128` activado por token, cabezas acústicas de wakeup/salida temprana (`ee16_loop_heads.pt`, sha256[:8]=`d288df56`), y un mecanismo de Fast Exit (`L32/64`) con monitorización visual Top-8. El backbone VLM se mantiene congelado para preservar la salida visual original de forma bit-exact.

El codificador de audio incluido (`audio_tower/`, 648M parámetros, streaming 16 kHz) fue ajustado con las 8 capas superiores sobre aproximadamente 2.078 horas de habla conversacional y ruidosa bilingüe en inglés y chino, compuesta por LibriSpeech 960h, WenetSpeech L_fixed, AISHELL-1, ruido MUSAN, reverb sintético de sala y replay embodied. La model card no detalla el número total de tokens de entrenamiento del backbone VLM ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades
- Generación de texto, razonamiento, código y matemáticas heredadas del backbone Qwen3.5-27B.
- Comprensión de imagen (image-text-to-text) con preservación bit-exact verificada de la salida visual no-audio (0.000000 de diferencia máxima de logits).
- Audio nativo en streaming a 16 kHz con reconocimiento ASR bilingüe EN+ZH sin monitor externo.
- Modo full-dúplex conversacional: el modelo puede procesar audio entrante y generar respuesta simultáneamente.
- Wakeup acústico y salida temprana (early-exit) para agentes robóticos de baja latencia.
- Soporte de tool calling / function calling heredado del backbone (no detallado explícitamente en la model card).
- Capacidad de control robótico embodied con comandos de voz ruidosos.
- Detección de palabras clave y control de falsos positivos (0,0 % FPR reportado en conjuntos de prueba).
- Capacidades multilingües limitadas a inglés y chino.
- No se menciona soporte de vídeo, visión en tiempo real más allá de la monitorización espacial Top-8, ni capacidades de audio generativo (solo comprensión/ASR).

## Casos de uso
- Atención al cliente por voz bilingüe: el modelo integra ASR y generación en un único paso, con modo full-dúplex para conversaciones multi-turno sin cortar al usuario.
- Agente robótico controlado por voz: los comandos de voz en entornos ruidosos (motores, ventiladores, ruido de sala) se interpretan con wakeup acústico y 0 % de falsos positivos reportados, integrándose en el bucle de control del robot vía `uniduplex.server`.
- Automatización embodied en laboratorio: supervisión de tareas manipulativas usando la monitorización visual Top-8 y Fast Exit para decidir cuándo continuar o ceder el control al siguiente paso.
- Reconocimiento ASR de producción para idiomas EN/ZH: con WER de 6,88 % en LibriSpeech test-clean y CER de 4,20 % en AISHELL-1, es adecuado para transcripción en streaming a 16 kHz en sistemas con GPU única.
- Detección de palabras clave y activación por voz: las cabezas acústicas y la salida temprana permiten implementar wakewords con latencia reducida en dispositivos embebidos con GPU consumer.
- Evaluación rápida de robustez acústica en pipelines de IA: el modelo sirve como referencia concreta para comparar contra cascadas Whisper + LLM en condiciones de 10 dB SNR.
- Investigación en modelos unificados omnimodales: útil como checkpoint de partida para experimentos con LoRA sobre audio, early-exit o agentes embodied, dada su licencia Apache-2.0.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LibriSpeech test-clean (EN, N=256) WER | 6,88 % (8,17 % @ 10 dB) |
| LibriSpeech test-other (EN, N=256) WER | 11,82 % (15,21 % @ 10 dB) |
| AISHELL-1 (ZH, N=256) CER | 4,20 % clean / 4,28 % @ 10 dB (caída de 0,08 pp) |
| WenetSpeech TEST_NET (ZH) CER | 8,09 % |
| WenetSpeech TEST_MEETING (ZH) CER | 14,23 % |
| Robot EN (N=26) F1 | 100,00 % clean / 100,00 % @ 10 dB |
| Whisper-large-v3-turbo → 27B (referencia cascada, EN Robot) F1 | 72,60 % |
| Robot ZH (N=20/10) | 100,0 % recall / 95,0 % keyword / 0,0 % FPR (clean y 10 dB) |
| Xiangqi ZH (N=32/16) | 100,0 % recall / 100,0 % keyword / 0,0 % FPR (clean y 10 dB) |
| Preempción falsa por ruido de motor/hum/blanco | 0 / 100 (0,0 %) |
| Deriva visual (inputs no-audio) | 0,000000 max logit diff (bit-exact) |

## Requisitos de hardware
- VRAM para inferencia: BF16 nativo requiere 80 GB o más (el propio autor indica "80 GB+ GPUs"). En NF4 cabe en 1x RTX 5090 (24 GB) con cuantización de los pesos del backbone.
- GPU recomendadas: H100/A100 80 GB para BF16; RTX 5090 para NF4; el checkpoint hermano OmniRUA-9B está pensado para GPU única en BF16 (tarea distinta al 27B).
- Cabe en GPU consumer: sí, en RTX 5090 con NF4 según la model card. No se indica compatibilidad con GPUs de 16 GB en cuantizaciones más agresivas.
- Opciones de despliegue: servidor propio `uniduplex.server` del repositorio OmniRUA (puerto por defecto 7065), integración vía `transformers` (pipeline image-text-to-text). No se menciona soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo menciona capacidades de full-dúplex y early-exit para tiempo real sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| OmniRUA-27B | 27,356 B | no disponible | Imagen + audio nativo + texto (estr. EN/ZH) | Apache-2.0 | Disponible (36 descargas, 0 likes) |
| Qwen/Qwen3.5-27B | 27 B | no disponible | VLM texto+imagen | No especificada en la información | Modelo base; sin audio nativo |
| OmniRUA-9B (heart666888) | 9 B | no disponible | Imagen + audio nativo + texto | Apache-2.0 (por tag del repo) | Checkpoint hermano en BF16 para GPU única |
| Whisper-large-v3-turbo + LLM 27B | Cascada (Whisper ~809M + LLM 27B) | depende del LLM | ASR + LLM en dos pasos | MIT/varía | Referencia usada por el propio autor; F1 72,60 % en Robot EN frente a 100 % de OmniRUA-27B |

## Limitaciones y advertencias
- Idiomas limitados a inglés y chino; no se documenta soporte para otros idiomas.
- La longitud de contexto no se indica; imposible planificar ventanas largas (docs extensos, sesiones largas) sin consultar el repo.
- Tamaño del repositorio de 59,3 GB: no es viable en entornos con disco o VRAM modestos sin cuantización NF4 y sistemas decentes de almacenamiento.
- El modelo base (Qwen3.5-27B) se mantiene congelado: cualquier conocimiento o sesgo del VLM original se hereda íntegramente.
- Riesgo de alucinación en ASR y diálogo: WER/CER no son cero (por ejemplo 14,23 % CER en WenetSpeech TEST_MEETING); no debe usarse como único ASR en contextos críticos sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto base no detalla patentes ni condiciones adicionales del backbone Qwen; conviene verificar la licencia de Qwen3.5-27B por separado.
- La model card no detalla el número de tokens de entrenamiento del backbone ni si hubo RLHF/DPO; no se puede auditar la alineación del modelo.
- Repositorio con muy poca tracción pública (36 descargas, 0 likes, creado el 23-12-2026): sin comunidad que valide el mantenimiento ni la reproducibilidad.
- Las métricas con 0 % FPR y 100 % F1 corresponden a conjuntos pequeños (N=20 a 32); no extrapolables a producción sin evaluación propia.
- No hay soporte oficial documentado para vLLM, llama.cpp, Ollama ni TGI; el único camino de despliegue explícito es `uniduplex.server` del repositorio OmniRUA.

## Enlaces
- Hugging Face: https://huggingface.co/heart666888/OmniRUA-27B
- Proyecto (página con 6 demos sin cortes a velocidad real 1.0x): https://boss-server-ops.github.io/OmniRUA-Page/
- Repositorio de código y despliegue en robot real: https://github.com/boss-server-ops/OmniRUA
- Checkpoint 9B hermano: https://huggingface.co/heart666888/OmniRUA-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
