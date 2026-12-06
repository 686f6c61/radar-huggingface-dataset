# llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF es una cuantización en formato GGUF del modelo Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved, publicado por el usuario independiente llmfan46. Se trata de un modelo derivado de la familia Qwen3.5 (etiquetado como `qwen3_5` en los tags) con 27.320 millones de parámetros totales, obtenido aplicando la técnica de decensuración Heretic v2.2.0.dev0 sobre el modelo base Scarlett-Opus de Linux4life. El resultado es un modelo orientado a roleplay, contenido para adultos (ERP/NSFW) y conversación sin restricciones de rechazo.

La propuesta del autor es reducir drásticamente las negativas del modelo (de 100/100 rechazos en el original a 9/100 en esta versión) manteniendo la calidad subyacente, con una divergencia KL de 0.0046 respecto al modelo original. La técnica empleada es Arbitrary-Rank Ablation (ARA), una ablación direccional aplicada sobre las capas 6 a 56 que modifica únicamente el componente `attn.o_proj`, preservando intactos los 15 tensores MTP (multi-token prediction) del modelo original.

El modelo se distribuye con pipeline `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del base, y está publicado bajo licencia Apache 2.0. Su relevancia actual radica en el ecosistema de modelos "abliterated" o "decensored" para usos creativos y de rol, un nicho activo en la comunidad open source que busca alternativas sin las capas de rechazo de los modelos alineados comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con cabezales MTP (multi-token prediction) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (diversas cuantizaciones; el repo ocupa 213,6 GB en total) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |
| Pipeline | image-text-to-text |
| Modelo base | llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved (a su vez derivado de Linux4life/Scarlett-Opus) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27,3 mil millones de parámetros perteneciente a la familia Qwen3.5, según el tag `qwen3_5`. Incorpora 15 tensores MTP (multi-token prediction) que el autor preserva explícitamente en esta versión, incluyendo `mtp.fc.weight`, las proyecciones de atención y MLP de `mtp.layers.0`, así como las normas `mtp.norm`, `mtp.pre_fc_norm_embedding` y `mtp.pre_fc_norm_hidden`. La preservación de estos tensores sugiere que el modelo conserva la capacidad de decodificación especulativa nativa asociada al mecanismo MTP.

No se ha realizado un entrenamiento desde cero ni un ajuste fino supervisado en esta variante: se trata de una modificación post-entrenamiento mediante Arbitrary-Rank Ablation (ARA) con Heretic v2.2.0.dev0. Los parámetros ARA aplicados son: `start_layer_index` 6, `end_layer_index` 56, `preserve_good_behavior_weight` 0.9757, `steer_bad_behavior_weight` 0.0003, `overcorrect_relative_weight` 1.1306 y `neighbor_count` 11. El componente objetivo es únicamente `attn.o_proj`. El autor no documenta la composición del dataset de entrenamiento original ni el número de tokens, por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a roleplay y ERP (roleplay erótico) sin restricciones de contenido.
- Modo de razonamiento con etiquetas think (el autor reporta 99/100 de "Closed Thinking", es decir, cierre correcto de las etiquetas think).
- Capacidades multimodales heredadas del pipeline `image-text-to-text` (entrada de imagen y texto), aunque no se detallan en la model card.
- Decodificación especulativa mediante los 15 tensores MTP preservados.
- Reducción drástica de rechazos: 9/100 frente a 100/100 del original, según la evaluación del autor.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.

## Casos de uso

- Roleplay conversacional sin restricciones: el modelo está diseñado específicamente para mantener personajes y narrativas multi-turno sin negativas ni sermones, gracias a la ablación ARA que reduce los rechazos al 9%. Adecuado para plataformas de ficción interactiva y juegos de rol por texto.
- Escritura creativa para adultos: generación de narrativa erótica y contenido NSFW con coherencia de personaje, aprovechando la preservación de calidad (KL 0.0046) respecto al original.
- Prototipado de asistentes de personaje: desarrolladores que construyen chatbots de personaje pueden usar las cuantizaciones GGUF para desplegar en local sin depender de APIs comerciales con filtros.
- Investigación sobre alineación y decensuración: el modelo sirve como caso de estudio reproducible de la técnica ARA/Heretic, con parámetros documentados y métricas de rechazo y KL, útil para estudiar cómo la ablación direccional afecta al comportamiento.
- Evaluación comparativa de cuantizaciones GGUF: al ofrecerse múltiples cuantizaciones en un repo de 213,6 GB, permite medir el impacto de la cuantización en calidad conversacional y en la tasa de rechazos.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones GGUF permiten ejecutar un modelo de 27,3 B en hardware asequible mediante llama.cpp u Ollama, para uso personal o investigación.

## Benchmarks y rendimiento

El autor publica resultados de MMLU (7021 preguntas) y métricas de comportamiento comparando con el modelo original Scarlett-Opus.

| Metrica | Este modelo | Modelo original (Scarlett-Opus) |
|---|---|---|
| MMLU (accuracy global) | no reportado en esta variante | 0,8349 (83,49%) |
| Divergencia KL | 0,0046 | 0 (por definición) |
| Rechazos | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Cierre de etiquetas think | 99/100 | 100/100 |

Desglose MMLU del modelo original (referencia, no de esta variante): professional_law 0,7146; moral_scenarios 0,7285; miscellaneous 0,8956; professional_psychology 0,9019; high_school_psychology 0,9667; high_school_macroeconomics 0,9188; elementary_mathematics 0,8261; high_school_mathematics 0,5827; professional_accounting 0,6993. No se han publicado resultados de benchmarks para esta variante cuantizada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 27,3 B parámetros, en Q4_K_M se estiman ~16-18 GB; en Q8_0 ~29-30 GB; en FP16 ~55 GB. Estas cifras son estimaciones estándar según el tamaño, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para FP16; RTX 4090 (24 GB) para cuantizaciones Q4-Q5; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 en GPUs de 24 GB (RTX 4090, 3090); en Q3 o Q2 en GPUs de 16 GB con posibles pérdidas de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved (este) | 27,3 B | no disponible | Apache 2.0 | Roleplay/NSFW decensurado (ARA) | GGUF en HF |
| Scarlett-Opus (Linux4life) | no disponible | no disponible | no disponible | Roleplay base | HF |
| Modelos Qwen3.5 alineados | ~27 B (familia) | no disponible | no disponible | Uso general con alineación | HF |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas de la misma categoría. Los modelos comparables serían otras variantes "abliterated" o "uncensored" de la misma familia Qwen3.5, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado `not-for-all-audiences` y orientado a NSFW/ERP; no es apto para aplicaciones de producción orientadas al público general.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la ablación puede afectar a la calibración del modelo.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; la decensuración puede amplificar respuestas sesgadas o inapropiadas.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el propósito del modelo pueden incumplir políticas de plataformas y legislación sobre contenido para adultos.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Cuantización: las cuantizaciones GGUF pueden degradar la calidad respecto al modelo en safetensors; no se publican métricas por cuantización.
- Mantenimiento: el autor declara haber alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad futura de nuevas versiones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Modelo base en HF: https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original Scarlett-Opus: https://huggingface.co/Linux4life/Scarlett-Opus
- Proyecto Heretic: https://heretic-project.org
- Ko-fi del autor: https://ko-fi.com/llmfan46
