# keptn/ling-3.2-air-ktq

## Resumen

Ling-3.2-air KTQ-v1 es una cuantizacion del modelo multimodal inclusionAI/Ling-3.2-air, publicada por el usuario keptn. No se trata de un modelo nuevo, sino de una version comprimida en formato propietario `.rad` mediante la tecnica KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 `mad`, con escalera fraccionaria de 1/8 de bit por peso). El modelo base es un transformer de tipo MoE con capacidades de vision y video, y esta pensado para ejecutarse sobre GPUs AMD RDNA 4 (Radeon AI PRO R9700 de 32 GiB) usando el runtime Radiance junto al plugin radiance-ktq.

La cuantizacion incluye el codificador completo de vision y video en BF16 (333 tensores, `qwen3_moe_vit`), un borrador especulativo MTP nativo de una capa (`blk.42`) y proyecciones KDA fusionadas. Se ofrecen dos variantes: `m369` (57,86 GiB, recomendada para 2x R9700 en TP2 con 131k de contexto puro en VRAM) y `m516` (78,67 GiB, la mas precisa, para 4x R9700 en TP4).

La relevancia de esta ficha radica en que documenta un caso de despliegue de un modelo multimodal grande sobre hardware AMD consumer/prosumer mediante cuantizacion agresiva y decodificacion especulativa, con metricas de fidelidad (KL, Top-1) frente al checkpoint original. El repo ocupa 146,6 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atencion hibrida: KDA lineal + MLA comprimida) con codificador vision/video `qwen3_moe_vit` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE; no se detalla el numero de expertos activos) |
| Longitud de contexto | 131.072 tokens (BF16) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`, escalera de 1/8 bpw); variantes `m369` (3,6854 bpw enrutados, K2.75..K5.0) y `m516` (5,1646 bpw, K4.25..K5.5); activaciones densas `a8g128` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (runtime Radiance), cuantizacion KTQ; el modelo base en BF16/FP8 |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air es un transformer MoE multimodal con 42 capas, de las cuales 35 usan atencion lineal KDA y 7 (mas 1 capa MTP) usan MLA con cache KV comprimida de 9,00 KiB/token en BF16. Incorpora un codificador de vision y video (`qwen3_moe_vit`) con `mrope_section=[8, 12, 12]`, `image_token_id=157157` y `video_token_id=156909`, y un borrador especulativo MTP nativo de una capa (`blk.42`). La cuantizacion KTQ-v1 preserva los 333 tensores del codificador en BF16, las proyecciones KDA fusionadas (`attn_fg`), los expertos compartidos `K6.0` y el tronco denso, ademas de 208 claves de cuantizacion de activaciones densas `a8g128`.

El proceso de cuantizacion coloca cada tier directamente en la frontera de Pareto continua de 960 unidades, usando techos de VRAM reales de servicio en vivo y curvatura de pre-saturacion, en lugar de pasos de bitrate redondeados arbitrarios. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion proporcionada. La model card menciona que el modelo base fue post-entrenado con enmascaramiento estricto de perdida solo en turnos del asistente (assistant-only loss masking), lo que afecta a la evaluacion de tokens de usuario en el slice `chat_tool_agentic`.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes y video mediante el codificador `qwen3_moe_vit` conservado en BF16.
- Decodificacion especulativa nativa mediante MTP (Multi-Token Prediction) de una capa, con hasta 3 tokens especulativos (`MTP-3`).
- Soporte de tool calling / function calling: la model card referencia un slice de evaluacion `chat_tool_agentic`, lo que indica entrenamiento para uso de herramientas y agentes.
- Razonamiento multi-paso y agentes: el modelo base esta post-entrenado con enmascaramiento assistant-only, patron habitual en modelos orientados a agentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas y texto combinados gracias a su pipeline image-text-to-text y a los 131k tokens de contexto, adecuado para extraer informacion de informes escaneados o paneles de control.
- Comprension de video de larga duracion: el codificador de video conservado en BF16 permite resumir o responder preguntas sobre clips extensos, con la ventana de 131k tokens para transcripciones y frames.
- Agentes con tool calling: el entrenamiento con enmascaramiento assistant-only y el slice `chat_tool_agentic` lo hacen apto para orquestar llamadas a APIs en flujos multi-paso, por ejemplo en automatizacion de soporte tecnico.
- Despliegue en hardware AMD RDNA 4: la variante `m369` cabe en 2x R9700 de 32 GiB con 131k de contexto puro en VRAM y 0 B de offload de expertos, lo que permite servir el modelo en estaciones de trabajo AMD sin GPUs NVIDIA.
- Servicio de inferencia de alto throughput: con decodificacion especulativa MTP-3 alcanza 228,8 tok/s en TP2 y prefill de 6.782 tok/s a 2k y 3.739 tok/s a 64k, adecuado para backends de chat interactivo.
- Evaluacion de cuantizaciones: las metricas KL y Top-1 frente al checkpoint original permiten usar este repo como referencia para validar tecnicas de cuantizacion en produccion.
- Investigacion en cuantizacion de MoE: la escalera de bitrates por experto (K2.75..K5.0) sirve para estudiar el compromiso entre tamano y fidelidad en modelos MoE multimodales.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente al checkpoint de referencia, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

Slice `eval160 general` (53.179 posiciones no-chat, PPL ref BF16 6,2704):

| Modelo | Tamano | KL media | KL mediana | KL p99 | KL p99.9 | KL max | Top-1 | PPL (cand/ref) | PPLx |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| HF Ref (FP8->BF16) | 124,9 GiB | 0,00000 | 0,00000 | 0,0000 | 0,0000 | 0,000 | 100,00% | 6,2704 / 6,2704 | 1,0000x |
| ktq-v1-m516 | 78,67 GiB | 0,01401 | 0,00385 | 0,1286 | 0,3782 | 15,769 | 95,49% | 6,2674 / 6,2704 | 0,9995x |
| ktq-v1-m369 | 57,86 GiB | 0,03384 | 0,01001 | 0,3569 | 0,9723 | 7,420 | 92,69% | 6,2951 / 6,2704 | 1,0039x |

Slice `eval160 all` (160 documentos, 74.476 posiciones, PPL ref BF16 8,2119): la model card incluye la tabla completa, pero en la informacion proporcionada solo aparece la fila de referencia (KL 0,00000, Top-1 100,00%, PPL 8,2119 / 8,2119, PPLx 1,0000x). Los valores de las variantes cuantizadas en este slice no estan disponibles en el extracto.

Rendimiento de servicio en 2x R9700 (TP2, MTP-3): 228,8 tok/s de decodificacion combinada, prefill 6.782 tok/s a 2k y 3.739 tok/s a 64k.

## Requisitos de hardware

- Variante `m369`: 28,33 GiB por tarjeta en TP2 con MTP-3, mas 383,75 MiB de host RAM por rank y 828,68 MiB para el codificador de vision/video en RAM fijada (total 1,18 GiB de host). Permite 1,0 sesion completa de 131k con MTP-3 o 2,2 sesiones con MTP-0, con 0 B de offload de expertos.
- Variante `m516`: requiere TP4 (4x R9700 de 32 GiB) para VRAM puro, o TP2 con `expert_tiered`; 191,88 MiB por rank de host RAM mas 828,68 MiB del codificador.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB (RDNA 4). No se documenta soporte para GPUs NVIDIA ni consumer de gama baja en la informacion proporcionada.
- Cabe en GPU consumer: si, en el caso de la R9700 (gama prosumer/profesional RDNA 4). No se indica compatibilidad con otras consumer.
- Opciones de despliegue: runtime Radiance 2.9.0 o superior con plugin `ktq-2.9.0-r0.6.7` o posterior (provee `bailing_ktq`, `ktqi`, `libr4d_bailing`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 228,8 tok/s de decodificacion (b=1, MTP-3) y prefill de 6.782 tok/s a 2k y 3.739 tok/s a 64k en TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air KTQ-v1 `m369` | no disponible (MoE) | 131.072 | Top-1 92,69%, KL 0,03384, 228,8 tok/s | MIT | Hugging Face (este repo) |
| Ling-3.2-air KTQ-v1 `m516` | no disponible (MoE) | 131.072 | Top-1 95,49%, KL 0,01401, TP4 sin bench | MIT | Hugging Face (este repo) |
| inclusionAI/Ling-3.2-air (BF16/FP8) | no disponible (MoE) | 131.072 | Referencia (Top-1 100%, KL 0) | no disponible en la informacion | Hugging Face (modelo base) |
| Otros modelos multimodales MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: incluso la variante mas precisa (`m516`) baja a 95,49% de Top-1 y presenta KL max de 15,769 en el slice general; `m369` baja a 92,69% de Top-1.
- El formato `.rad` y el runtime Radiance son especificos del ecosistema radiance-ktq; no es un formato estandar (no GGUF ni safetensors) y requiere el plugin y la version de Radiance indicados.
- Dependencia de hardware AMD RDNA 4: el despliegue documentado es exclusivamente para Radeon AI PRO R9700; no se garantiza funcionamiento en otras GPUs.
- El modelo base fue entrenado con enmascaramiento assistant-only, lo que produce una perplejidad de referencia mucho mas alta en turnos de usuario (`ref_ppl = 16,11`, hasta 84,66 en prompts individuales) que en texto general (`ref_ppl = 6,27`); esto puede afectar a la evaluacion y al comportamiento en conversaciones.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada, pero es inherente a los modelos generativos multimodales; no hay datos especificos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base `inclusionAI/Ling-3.2-air` podria tener condiciones adicionales no reflejadas en este repo; conviene verificar la licencia del modelo base.
- El repo ocupa 146,6 GB, lo que exige almacenamiento considerable aunque se use una sola variante.
- No hay datos de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) que permitan validar capacidades mas alla de la fidelidad de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ling-3.2-air-ktq
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuracion de servicio TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
