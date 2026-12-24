# EmotionMachine/PyraLM-3M

## Resumen
PyraLM-3M es un modelo de lenguaje causal de arquitectura híbrida y tamaño ultrarreducido (2.974.952 parámetros) desarrollado por EmotionMachine, publicado en Hugging Face el 8 de diciembre de 2026 y actualizado el 21 de diciembre del mismo año. Supone el miembro más pequeño de la familia PyraLM, que también incluye variantes de 10M y 50M, y está pensado como modelo de investigación para explorar arquitecturas híbridas en el régimen de los modelos de lenguaje pequeños (SLM) por debajo de 3 millones de parámetros.

La propuesta técnica combina en 8 capas un bloque inicial de 3 capas Gated DeltaNet-2 (atención lineal con estado recurrente) seguido de 5 capas de atención GQA, con FFN ReLU² de tamaño progresivamente decreciente, Full Attention Residuals, Token Smear y mezclado local Canon A/C. Tiene una ventana nativa de 1.024 tokens, un vocabulario de 4.096 tokens BPE a nivel de byte y licencia MIT.

Su relevancia actual radica en que ocupa el puesto 3 de 49 en la categoría por debajo de 3M de la leaderboard Open SLM (puntuación II 7,54) y el puesto 3 en la leaderboard BETU (Overall 14,59), con el mayor ArithMark-4 del top 3 (26,71 %). Es, por tanto, un objeto de estudio útil para investigar arquitecturas híbridas con recursos mínimos y para experimentar con despliegues en dispositivos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM híbrida bi-etapa (3 capas Gated DeltaNet-2 + 5 capas GQA), hidden size 160 |
| Parámetros totales | 2.974.952 (655.360 de embeddings atados + 2.319.592 de backbone) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativos |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones oficiales; al ser tan pequeño, FP32/FP16/BF16 son viables) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | Safetensors (librería `transformers`, con `custom_code`) |

## Arquitectura y entrenamiento
PyraLM-3M es un transformer causal híbrido de una sola pasada ("single-pass bi-stage") con 8 capas y hidden size 160. Las 3 primeras capas emplean Gated DeltaNet-2, un mecanismo de atención lineal recurrente con estado, 4 cabezas de dimensión 40 y kernel de convolución local de tamaño 4. Las 5 capas restantes usan atención GQA con 4 cabezas de consulta y 2 de clave/valor (head_dim=40), QK-Norm, puerta de salida y Value Residual entre capas. Las FFN son ReLU² con anchuras progresivamente decrecientes [656, 624, 592, 560, 528, 496, 464, 448], y se añaden mecanismos de mezcla local denominados Full Attention Residuals, Token Smear y Canon A/C con k=4. La codificación posicional es Partial RoPE con fracción 0,5.

El tokenizador es un BPE a nivel de byte con vocabulario de 4.096 tokens y dígitos individuales; sin token BOS, con PAD=0 y EOS=1. La clase de Transformers es `PyraLM3Mv3ForCausalLM`. No se dispone de información en la model card sobre el corpus de entrenamiento (número de tokens, composición, etapas de preentrenamiento, SFT, RLHF o DPO); dichos datos figuran como no disponibles.

## Capacidades
- Generación de texto autorregresiva en inglés, con ventana nativa de 1.024 tokens.
- Razonamiento de baja complejidad y tareas de aritmética elemental (ArithMark-4 26,71 %, AM3 34,90 %), limitadas por el tamaño de 3M de parámetros.
- Resolución de preguntas de sentido común y comprensión de lenguaje básico (HELLASWAG 27,72, ARC-E 37,58, ARC-C 22,01, PIQA 58,27).
- Capacidad multilingüe: limitada al inglés declarado en la model card; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multietapa, modo "thinking", visión ni audio.
- Modelo de investigación con código personalizado (`custom_code`), pensado para estudiar mecanismos híbridos Gated DeltaNet-2 + GQA.

## Casos de uso
- Investigación sobre arquitecturas híbridas: reproducción y ablación de un bloque Gated DeltaNet-2 frente a GQA usando un modelo de menos de 3M parámetros como banco de pruebas, útil para analizar coste/calidad de estados recurrentes en contexto corto (1.024 tokens).
- Evaluación comparativa en leaderboards de SLM: uso como referencia reproducible en Open SLM y BETU, con protocolo FP32, TF32 desactivado, sin BOS y contexto 512.
- Experimentación en hardware extremadamente limitado: dado su tamaño (≈12 MB en FP32, ≈6 MB en FP16), puede ejecutarse en CPU, Raspberry Pi o microcontroladores con memoria mínima para pruebas de generación básica.
- Docencia y formación: ejemplo didáctico y autocontenido (tokenizador de 4.096 tokens, 8 capas, 160 dimensiones ocultas) para explicar tokenización BPE byte-level, QK-Norm, Value Residual o Partial RoPE.
- Pruebas de pipelines de inferencia con `custom_code`: validación de integración con `transformers` (clase `PyraLM3Mv3ForCausalLM`) y con servidores tipo vLLM o TGI una vez portados los kernels custom.
- Generación de completions cortas y autocompletado de texto en inglés dentro de un flujo cerrado y sin requisitos de calidad altos (por ejemplo, tests sintéticos o generación de plantillas).

## Benchmarks y rendimiento

Leaderboard Open SLM (protocolo FP32, TF32 off, sin BOS, contexto 512, precisión en porcentaje):

| Modelo | Params | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **PyraLM-3M** | 2,97M | 7,54 | 27,72 | 37,58 | 22,01 | 58,27 | 26,71 | 34,90 |
| GPT-S3.2-3M | 2,97M | 9,07 | 28,45 | 37,75 | 23,12 | 61,43 | 24,30 | 35,50 |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25 | 38,09 | 22,61 | 59,19 | 24,53 | 37,60 |
| Nexus-v1-3M | 2,99M | 6,92 | 27,04 | 37,08 | 21,84 | 58,38 | 25,54 | 36,00 |
| TinyBrainBot-3M-v2-Base | 2,94M | 6,73 | 27,38 | 37,21 | 25,00 | 56,58 | 25,76 | 44,60 |
| GPT-S3-3M | 2,97M | 6,19 | 27,68 | 34,76 | 23,12 | 57,02 | 25,34 | 39,10 |
| Purrence-3M | 2,99M | 5,86 | 27,81 | 34,55 | 23,63 | 56,64 | 24,50 | 34,80 |
| pulvis-v2 | 2,96M | 5,40 | 27,93 | 31,86 | 22,78 | 56,86 | 24,53 | 37,40 |
| pulvis-v1 | 2,96M | 5,35 | 27,91 | 31,61 | 22,27 | 55,93 | 26,74 | 36,90 |

Leaderboard BETU SLM:

| Modelo | Params | Overall | Quality | HS | ARC-E | PIQA | AM3 | ToM | BMB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **PyraLM-3M** | 2,97M | 14,59 | 13,58 | 27,72 | 37,58 | 58,27 | 34,90 | 32,60 | 41,71 |
| LX6-V0.2-3M | 2,99M | 21,97 | 19,49 | 27,53 | 32,66 | 54,03 | 81,40 | 31,75 | 36,86 |
| LX6-3M | 2,99M | 16,57 | 15,16 | 27,53 | 32,15 | 53,54 | 63,20 | 31,65 | 35,71 |
| GPT-S3-3M | 2,97M | 13,54 | 12,74 | 27,68 | 34,76 | 57,02 | 38,90 | 33,65 | 38,00 |
| Lemma-2.2M | 2,19M | 13,50 | 12,35 | 28, | — | — | — | — | — |

Nota: la tabla BETU se completa con los datos disponibles del extracto; los valores del resto de columnas para Lemma-2.2M no figuran en la información disponible.

## Requisitos de hardware
- VRAM estimada: ≈12 MB en FP32 para pesos (2,97M × 4 bytes); ≈6 MB en FP16/BF16. Con caché KV para 1.024 tokens y 5 capas GQA (2 cabezas KV, head_dim 40), el consumo adicional es mínimo (del orden de kilobytes por secuencia).
- GPU recomendadas: cualquier GPU moderna sirve; no hay requisito mínimo real. Incluso una CPU de escritorio gestiona la inferencia con latencias bajas.
- Cabe en GPU consumer: sí, en cualquier tarjeta (RTX 4090, RTX 3060, iGPU Intel/AMD, etc.), en sentido literal incluso en GPU integradas y dispositivos embebidos.
- Opciones de despliegue: `transformers` (librería principal, requiere `trust_remote_code` por el módulo `custom_code`). La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada y puede requerir ports a medida de los kernels Gated DeltaNet-2 y de los mecanismos locales (Token Smear, Canon A/C).
- Latencia y throughput: no disponibles (no se aportan mediciones oficiales).

## Comparativa con modelos similares

| Modelo | Params | Contexto | Open SLM II | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **PyraLM-3M** | 2,97M | 1.024 | 7,54 | 14,59 | MIT | HF + ModelScope |
| GPT-S3.2-3M | 2,97M | No disponible | 9,07 | No disponible | No disponible | HF |
| GPT-S3.1-3M | 2,97M | No disponible | 7,83 | No disponible | No disponible | HF |
| Nexus-v1-3M | 2,99M | No disponible | 6,92 | No disponible | No disponible | HF |
| LX6-V0.2-3M | 2,99M | No disponible | No disponible | 21,97 | No disponible | HF |
| PyraLM-10M-v2 (misma familia) | 9,97M | 1.024 | 12,03 | 27,21 | MIT | HF + ModelScope |

A igualdad de tamaño, los modelos GPT-S3.1/3.2-3M tienen ligeramente mejor II en Open SLM (7,83 y 9,07 frente a 7,54), mientras que PyraLM-3M destaca con el mayor ArithMark-4 del top 3 (26,71 %). En BETU, LX6-V0.2-3M y LX6-3M superan a PyraLM-3M (21,97 y 16,57 frente a 14,59). La comparativa completa con contexto y licencia de los rivales no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Tamaño extremadamente reducido (2,97M parámetros): calidad de generación limitada, errores gramaticales frecuentes y escaso conocimiento del mundo; no es adecuado para tareas de razonamiento complejo ni para producción generalista.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multiturno extensas.
- Solo inglés declarado; no se garantiza el rendimiento en castellano u otros idiomas.
- Riesgo elevado de alucinación: a esta escala, el modelo no tiene conocimiento factual fiable y puede inventar datos.
- No se documenta alineamiento (RLHF/DPO) ni filtros de seguridad; el comportamiento puede ser errático en entradas adversarias.
- Licencia MIT: permite uso comercial y modificación con atribución y copia de la licencia, pero no ofrece garantías de idoneidad; el software se entrega "tal cual".
- Dependencia de `custom_code` (`PyraLM3Mv3ForCausalLM`): requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del repositorio del modelo; revisar antes de desplegar.
- Ausencia de cuantizaciones oficiales (GGUF, AWQ, GPTQ) y de soporte documentado en runtimes optimizados (vLLM, llama.cpp, Ollama, TGI); su uso en producción con esos stacks implicaría trabajo de integración.

## Enlaces
- Modelo principal (Hugging Face): https://huggingface.co/EmotionMachine/PyraLM-3M
- Modelo espejo (ModelScope): https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Colección PyraLM en Hugging Face: https://huggingface.co/collections/EmotionMachine/pyralm
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M · https://modelscope.cn/models/Lazyshu/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2 · https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M · https://modelscope.cn/models/Lazyshu/PyraLM-10M
- Open SLM Leaderboard (snapshot citado): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/e065a026a352782f5360e4e203d38cb616b6d873
- Peer GPT-S3.2-3M: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M
- Peer GPT-S3.1-3M: https://huggingface.co/AxiomicLabs/GPT-S3.1-3M
- Peer GPT-S3-3M: https://huggingface.co/AxiomicLabs/GPT-S3-3M
- Peer Nexus-v1-3M: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
- Peer TinyBrainBot-3M-v2-Base: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Peer Purrence-3M: https://huggingface.co/Jonnester/Purrence-3M
- Peer pulvis-v2: https://huggingface.co/bench-labs/pulvis-v2
- Peer pulvis-v1: https://huggingface.co/bench-labs/pulvis-v1
- Peer LX6-V0.2-3M: https://huggingface.co/lix543/LX6-V0.2-3M
- Peer LX6-3M: https://huggingface.co/lix543/LX6-3M
- Peer Lemma-2.2M: https://huggingface.co/oscar128372/Lemma-2.2M
- Betsu SLM Leaderboard: no disponible en la información proporcionada (referida como "BETU SLM Leaderboard" en la model card, sin enlace).
- Paper o blog técnico: no disponible en la información proporcionada.
- Repositorio de código: no disponible en la información proporcionada.
