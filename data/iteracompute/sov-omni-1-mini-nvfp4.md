# IteraCompute/SOV-Omni-1-Mini-NVFP4

## Resumen

SOV-Omni-1-Mini-NVFP4 es una cuantización de precisión mixta NVFP4 del modelo SOV-Omni-1-Mini de Salesforce, un agente de voz nativo de 31.400 millones de parámetros construido sobre la arquitectura Ultravox, que combina una torre de audio Whisper large-v3-turbo con un backbone de lenguaje Gemma 4 de 31B. La versión original requiere una GPU H100 o H200 de 80 GB en BF16, lo que limita enormemente su despliegue. Esta build, publicada por IteraCompute, reduce el peso de los pesos un 67,1 % (de 58,46 GiB a 19,25 GiB), permitiendo su ejecución en una única GPU de 24 o 32 GB como la RTX 5090 o la RTX PRO 6000.

El modelo resuelve el problema del coste de inferencia de agentes de voz multimodales de gran tamaño, manteniendo intactas en BF16 las partes críticas para la percepción de audio (torre Whisper, proyector SwiGLU y embeddings de 262K), y cuantizando únicamente las 410 matrices lineales del backbone Gemma 4 a NVFP4 E2M1 con escalas FP8-E4M3 por bloque. El resultado es un SQNR medio de 20,471 dB, con un mínimo de 20,36 dB.

Es relevante ahora porque demuestra que un agente de voz de 31B con resultados líderes en VoiceBench (90,60) y τ-Voice (72,9 %) puede desplegarse en hardware de consumo de gama alta (Blackwell), abriendo la puerta a asistentes de voz locales con tool calling y razonamiento multi-paso sin depender de infraestructura de centro de datos. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultravox (Whisper large-v3-turbo + Gemma 4 31B), transformer multimodal audio-texto |
| Parametros totales | 31.387.279.676 (31,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (sesiones audio-texto, segun headroom KV indicado) |
| Tipos de cuantizacion | NVFP4 W4A16 (compressed-tensors), group_size=16, escalas FP8-E4M3 por bloque; hermano MXFP4 disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4 W4A16) |

## Arquitectura y entrenamiento

El modelo base SOV-Omni-1-Mini emplea la arquitectura Ultravox, que acopla una torre de audio Whisper large-v3-turbo de 32 capas de encoder (1,20 GiB en BF16) a un backbone de lenguaje Gemma 4 de 31B mediante un proyector SwiGLU de apilamiento de tramas 8x (101 MiB). El backbone Gemma 4 incluye 60 bloques MLP y 60 bloques de atención, con capas de atención completa que usan `attention_k_eq_v=true`. Los embeddings están atados (tied) con 262K entradas (2,625 GiB).

Esta build de cuantización preserva byte a byte en BF16 la torre de audio, el proyector, los embeddings atados, las normas `q_norm`, `k_norm`, `layer_scalar` y RMSNorm (3,91 GiB de tensores protegidos), y cuantiza a NVFP4 las 410 matrices lineales del backbone con escalas globales compartidas y alineadas con vLLM entre grupos co-fusionados `(gate_proj, up_proj)` y `(q_proj, k_proj[, v_proj])`. Se construyó desde el commit fijado `7afe5258479f60e3a1f00d44070fd8ced82f3bb4` del modelo original, con validación estructural previa (`scripts/validate_artifact.py`), sumas SHA256 y fichero `quantization-run.json`. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre entradas de audio y texto (pipeline audio-text-to-text).
- Percepción de voz nativa: reconocimiento de habla con acentos, direcciones de correo deletreadas e identificadores de cuenta, gracias a la torre Whisper conservada en BF16.
- Tool calling y function calling, orientado a agentes de voz.
- Razonamiento multi-paso para agentes (multi-step reasoning) y enrutado de razonamiento.
- Capacidades multimodales audio-texto: el audio se proyecta al espacio de texto de Gemma 4.
- Soporte de sesiones largas de audio-texto hasta 32K tokens.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Atención al cliente por voz: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K tokens, manteniendo identificadores de cuenta y direcciones deletreadas con fidelidad gracias a la torre Whisper en BF16.
- Agentes de voz con tool calling: puede invocar funciones (consultas a bases de datos, reservas, gestión de tickets) dentro de un flujo de agente conversacional, adecuado por su soporte nativo de function calling.
- Despliegue local en estación de trabajo: al caber en una RTX 5090 de 32 GB (19,25 GiB de pesos más headroom KV), permite prototipar asistentes de voz sin GPU de centro de datos.
- Transcripción y comprensión de audio con razonamiento: útil para resumir reuniones o extraer acciones a partir de audio, combinando ASR y razonamiento en un solo modelo.
- Voice agents embebidos en producto: la licencia Apache 2.0 y el formato NVFP4 compatible con vLLM facilitan integrarlo en servicios de producción con requisitos de VRAM ajustados.
- Investigación en cuantización: sirve como referencia reproducible (SQNR, SHA256, script de validación) para estudiar el impacto de NVFP4 en modelos multimodales de audio.

## Benchmarks y rendimiento

Resultados del modelo base reportados en la model card (no de esta cuantización):

| Benchmark | Resultado | Nota |
|---|---|---|
| VoiceBench | 90,60 | #1 |
| τ-Voice | 72,9 % | #1 open-weight |
| Big Bench Audio | 97,0 % | no disponible |

Fidelidad de la cuantización: SQNR medio de 20,471 dB, mínimo de 20,36 dB sobre las matrices lineales cuantizadas. No se han publicado resultados de benchmarks del checkpoint cuantizado en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 19,25 GiB en NVFP4 (frente a 58,46 GiB en BF16).
- GPU recomendadas: RTX 5090 (32 GB) o RTX PRO 6000 (32 GB) para sesiones de 32K con ~12+ GiB de headroom KV; también cabe en GPU de 24 GB.
- El modelo base en BF16 requiere H100 o H200 de 80 GB.
- Cabe en GPU de consumo de gama alta con arquitectura Blackwell (soporte NVFP4).
- Despliegue: vLLM (librería declarada), formato compressed-tensors W4A16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOV-Omni-1-Mini-NVFP4 (este) | 31,4B | 32K | SQNR 20,471 dB; base VoiceBench 90,60 | Apache 2.0 | Hugging Face |
| SOV-Omni-1-Mini (BF16) | 31,4B | 32K | VoiceBench 90,60, τ-Voice 72,9 % | Apache 2.0 | Hugging Face |
| SOV-Omni-1-Mini-MXFP4 | 31,4B | 32K | 18,40 GiB, SQNR 18,94 dB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el uso en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; en dominios sensibles (salud, legal, financiero) requiere verificación humana.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La cuantización NVFP4 introduce pérdida de precisión (SQNR ~20 dB); puede degradar tareas sensibles a matices numéricos o de razonamiento fino.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs sin soporte nativo el rendimiento puede degradarse.
- No se han publicado benchmarks del checkpoint cuantizado; el rendimiento real puede diferir del BF16.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de Whisper/Gemma 4 para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-NVFP4
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Variante MXFP4: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit en GitHub: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
