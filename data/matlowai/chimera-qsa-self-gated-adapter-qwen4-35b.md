# MATLOWAI/chimera-qsa-self-gated-adapter-qwen4-35b

## Resumen

Chimera QSA Self-Gated Adapter es un adaptador de bajo rango de 441 KB (formato safetensors) desarrollado por MATLOWAI que se aplica sobre el modelo base Qwen4-35B-A3B, un transformer de tipo Sparse-MoE con 256 expertos y 30 capas Gated DeltaNet (GDN). El adaptador actúa exclusivamente sobre las proyecciones `v_proj` y `o_proj` de tres capas de atención global (QSA) intermedias (L15, L19 y L23), dejando congelados todos los expertos MoE, las cachés Q/K y las capas GDN.

El problema que resuelve es específico: en modelos Sparse-MoE, incluso ajustes no controlados menores de 1e-3 pueden alterar los routers top-k y provocar derivas indeseadas en prompts de código o conversación normal. Chimera incorpora una compuerta interna causal (self-gate basada en Mahalanobis blanqueado) que permanece cerrada en tráfico calmado y se abre ante disparadores como barge-in, urgencia o susurro, logrando una deriva KL de 0.000000 en 5.037 tokens no vistos de código y conversación.

El repositorio incluye además un segundo componente, SteerSpeech-CH3v3 (289 KB en BF16), un adaptador de bajo rango (r=4) para el modelo TTS MOSS-TTS-Realtime que permite modular prosodia de forma monotónica con un clamp de producción para el estilo "angry". Ambos componentes se publican bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer Sparse-MoE (Qwen4-35B-A3B) con capas QSA y Gated DeltaNet |
| Parametros totales | 441 KB (CH3-v2) + 289 KB (SteerSpeech-CH3v3) |
| Parametros activos | No disponible (el adaptador no modifica el enrutado MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F32 (lectura en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Capas intervenidas (CH3-v2) | L15, L19, L23 (`v_proj` / `o_proj`) |
| Capas intervenidas (SteerSpeech) | [2, 4, 11, 15, 18, 19] de MOSS-TTS-Realtime |
| Rango (SteerSpeech) | r = 4 |
| Libreria | custom |

## Arquitectura y entrenamiento

Chimera CH3-v2 es un adaptador de forma cerrada (closed-form) que no requiere descenso de gradiente estocástico (zero SGD) ni hooks externos. Se inserta en las proyecciones `v_proj` y `o_proj` de tres capas de atención global (QSA) del modelo base y aplica una compuerta interna causal basada en distancia de Mahalanobis blanqueada. Esta compuerta se activa únicamente cuando detecta patrones de disparo (barge-in, urgencia, susurro) y permanece en 0.0 en tráfico calmado o de código, garantizando que los 256 expertos MoE, las cachés Q/K y las 30 capas GDN no se alteren.

SteerSpeech-CH3v3 es un adaptador de bajo rango (r=4) ortogonalizado que aplica una dirección de steering monotónica sobre seis capas tempranas, medias y tardías de MOSS-TTS-Realtime. Su construcción garantiza que en α = 0.0 la divergencia KL sea exactamente 0.00000000, y desacopla la interferencia cruzada entre estilos "urgent" y "excited" (coseno reducido de +0.7925 a +0.1975). Incluye un clamp de producción `α_max_angry = 0.75` para evitar saturación acústica.

No se dispone de información sobre el volumen de datos de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Steer de postura de respuesta en Qwen4-35B-A3B: activa respuestas de barge-in, urgencia o susurro mediante la compuerta interna, con un incremento de +76.0 pp en tokens de acción (barge_in +226.2%, hushed +83.0%, urgent +47.5%).
- Deriva nula en tráfico normal: 0.000000 KL y 0.000000 ΔCode_NLL en 5.037 tokens no vistos de código y conversación calmada, con 0/12 falsos disparos en pruebas aleatorizadas.
- Preservación de cachés KV: no modifica proyecciones Q ni K, por lo que las cachés `.kvb` precompiladas siguen siendo válidas (Base-KV KL = 0.000000).
- Modularidad de prosodia TTS: SteerSpeech-CH3v3 permite controlar afecto vocal en MOSS-TTS-Realtime de forma monotónica, con clamp de producción para el estilo "angry".
- Integración con audio directo: combinable con PlatoEar (adaptador MOSS-0.6B → Qwen4-35B, 52 MB) para entrada de audio neural directa sin etapa de speech-to-text.
- Compatible con gating externo mediante el probe D10-v2 (`chimera-moss-l7-prosody-probe-d10`) para prosodia basada en `.wav` en vivo (0.000000 KL, +14.98% especificidad).
- No se dispone de información sobre capacidad multilingüe, tool calling o razonamiento multi-paso nativos del adaptador.

## Casos de uso

- Atención al cliente con detección de barge-in: el adaptador abre la compuerta cuando el usuario interrumpe, incrementando en un 226.2% los tokens de acción asociados a barge-in, lo que permite que el modelo base responda de forma reactiva sin reentrenar el MoE.
- Asistentes de voz con control de urgencia: al detectar tono urgente, la compuerta se activa y aumenta un 47.5% la probabilidad de tokens de acción apropiados, útil en sistemas de triaje o soporte en tiempo real.
- Síntesis de voz expresiva: SteerSpeech-CH3v3 permite modular el afecto vocal de MOSS-TTS-Realtime de forma monotónica, con clamp para "angry", adecuado para audiolibros o asistentes con personalidad controlada.
- Integración en pipelines con caché KV precompilada: al no tocar proyecciones Q/K, las cachés `.kvb` existentes siguen siendo válidas (Base-KV KL = 0.000000), lo que reduce el coste de recompilación en despliegues de producción.
- Evaluación de robustez en modelos Sparse-MoE: el adaptador sirve como referencia para medir cuánto puede modificarse un MoE sin alterar el enrutado top-k, útil en investigación sobre estabilidad de routers.
- Audio directo sin ASR: combinado con PlatoEar (52 MB), el sistema acepta audio neural continuo como entrada a Qwen4-35B-A3B sin etapa intermedia de speech-to-text, con 842.39 tok/s en MTP-0 y 1,193.95 tok/s en MTP-7.
- Control de prosodia en producción TTS: el clamp `α_max_angry = 0.75` y la ortogonalización de direcciones permiten desplegar steering de afecto sin picos acústicos, con 19/20 pasos de dial limpios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL en tokens calm/code no vistos (5.037 tok) | 0.000000 |
| ΔCode_NLL | 0.000000 |
| Falsos disparos en pruebas aleatorizadas | 0/12 |
| Action-token lift (single-pass) | 19/25 (+76.0 pp) |
| Barge-in lift | +226.2% |
| Hushed lift | +83.0% |
| Urgent lift | +47.5% |
| Untagged steering lift | +56.0 pp |
| Base-KV KL | 0.000000 |
| SteerSpeech α = 0.0 max_abs_kl | 0.00000000 |
| Cross-talk Cos (urgent/excited) | +0.7925 → +0.1975 |
| Dial steps limpios (SteerSpeech) | 19/20 |
| PlatoEar C2a QA | 87.50%–93.75% |
| PlatoEar throughput MTP-0 | 842.39 tok/s |
| PlatoEar throughput MTP-7 | 1,193.95 tok/s |
| Probe D10-v2 especificidad | +14.98% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el adaptador pesa 441 KB y 289 KB, pero depende del modelo base Qwen4-35B-A3B y MOSS-TTS-Realtime).
- GPU verificadas por el autor: SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB).
- Otras GPUs: no verificadas por el autor, marcadas como "community-testable".
- Checkpoint recomendado en SM120: `jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202` (baseline probado) o stock `nvidia/Qwen...` (texto truncado en la model card).
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la información proporcionada; la carga se documenta con safetensors + NumPy/PyTorch.
- Latencia y throughput: no disponibles para el adaptador en sí; los valores de 842.39 tok/s (MTP-0) y 1,193.95 tok/s (MTP-7) corresponden a PlatoEar en el hardware verificado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico para Qwen4-35B-A3B y MOSS-TTS-Realtime, y no se han publicado comparativas con alternativas de la misma categoría (adaptadores de steering o LoRA sobre MoE).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chimera QSA Self-Gated Adapter | 441 KB + 289 KB | No disponible | Apache-2.0 | Hugging Face (MATLOWAI) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La compuerta interna de CH3-v2 está calibrada para texto; en turnos de audio hablado con texto neutro permanece dormida (g_ch3 = 0.0000) y requiere gating externo de Audio-KV (ver Tabla 116 de la model card).
- Verificación de hardware limitada a SM120 Blackwell; otras GPUs no están validadas por el autor.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El adaptador no modifica el enrutado MoE ni las capas GDN, por lo que su efecto está acotado a las capas L15, L19 y L23 (CH3-v2) y a las capas [2, 4, 11, 15, 18, 19] (SteerSpeech); capacidades fuera de ese ámbito no se ven alteradas.
- SteerSpeech-CH3v3 requiere el clamp `α_max_angry = 0.75` en producción para evitar saturación acústica; sin él, los pasos de dial pueden degradarse (1/20 pasos no limpios incluso con clamp).
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni restricciones adicionales de la licencia Apache-2.0 más allá de las estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La librería es `custom`, lo que implica que no hay soporte estándar de transformers/vLLM sin integración específica.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/chimera-qsa-self-gated-adapter-qwen4-35b
- Repositorio KVDeck: https://github.com/matlowai/KVDeck (commit @ a2a6e9f)
- Repositorio hyperflare-inference: https://github.com/matlowai/hyperflare-inference (commit @ bac220a1)
- PlatoEar (MOSS-0.6B → Qwen4-35B): https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Probe D10-v2: https://huggingface.co/MATLOWAI/chimera-moss-l7-prosody-probe-d10
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
