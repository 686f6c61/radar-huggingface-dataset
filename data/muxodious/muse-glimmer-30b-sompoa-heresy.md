# MuXodious/Muse-Glimmer-30B-SOMPOA-heresy

## Resumen

Muse-Glimmer-30B-SOMPOA-heresy es un ajuste fino del modelo multimodal Muse-Glimmer-30B, desarrollado por el usuario MuXodious sobre el modelo base meta-models/Muse-Glimmer-30B. Se trata de una variante "abliterada" (decensurada) generada mediante el motor de abliteración Heretic v1.4.0 de P-E-W, con la técnica Self-Organizing Maps & Magnitude-Preserving Orthogonal Ablation activada.

El objetivo del ajuste es eliminar los mecanismos de rechazo del modelo original: según la model card, las negativas pasan de 102/104 en el modelo base a 4/104 tras la abliteración, con una divergencia KL de 0,0696 respecto al original. El pipeline declarado es image-text-to-text, por lo que el modelo trabaja con entradas de imagen y texto.

Es relevante para desarrolladores e investigadores interesados en estudiar técnicas de abliteración, evaluación de alineación y comportamiento de modelos sin capas de rechazo. No obstante, el propio autor advierte de que el modelo sigue refiriéndose a sus directrices internas y requiere trabajo adicional de realineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un modelo multimodal de aproximadamente 29,8 mil millones de parámetros con pipeline image-text-to-text. No se dispone de detalles sobre la arquitectura interna (número de capas, tipo de atención, dimensión de las cabezas) ni sobre el dataset de entrenamiento del modelo base.

El ajuste fino no se realizó mediante entrenamiento supervisado convencional, sino mediante abliteración con Heretic v1.4.0 y la técnica SOMPOA (Self-Organizing Maps & Magnitude-Preserving Orthogonal Ablation). El proceso itera sobre direcciones de ablación en las capas de atención (attn.o_proj) y MLP (mlp.down_proj) para minimizar las negativas manteniendo baja la divergencia KL. La configuración seleccionada (Trial 313) usa un direction_index de 30,93 y pesos de ablación específicos por capa; el autor señala que los pesos de ablación en las capas MLP son "menos que ideales". No se indica si hubo RLHF, DPO ni datos de instrucción adicionales.

## Capacidades

- Generación de texto y conversación multiturno.
- Procesamiento de entradas de imagen junto con texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think (la model card indica que el modelo sigue refiriéndose a su política y directrices durante el razonamiento).
- Capacidad de adherirse a system prompts personalizados, incluida la plantilla de jailbreak incluida en el repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponibles.
- Tool calling, function calling y uso de agentes: no documentado en la información disponible.

## Casos de uso

- Investigación sobre abliteración: comparar el comportamiento del modelo original frente al abliterado en tareas de rechazo, sesgo y utilidad, usando las métricas de negativas y divergencia KL publicadas.
- Evaluación de alineación y seguridad: analizar cómo la ablación de direcciones en atención y MLP afecta a la coherencia del razonamiento y a la fidelidad al system prompt.
- Experimentación con prompts de sistema: probar el grado de adherencia del modelo a system prompts diseñados por el usuario, incluida la plantilla de jailbreak del repositorio.
- Desarrollo de pipelines multimodales de investigación: emplear el modelo en tareas image-text-to-text para estudiar el efecto de la abliteración en la comprensión de imágenes frente a texto.
- Benchmarking de degradación por ablación: reproducir los resultados PIQA del autor (0,8330 acc_norm en T313 frente a 0,8292 del original) para medir el impacto en tareas de razonamiento físico.
- Docencia y divulgación técnica: ilustrar el funcionamiento de técnicas de modificación de pesos en modelos de lenguaje abiertos y sus límites.

## Benchmarks y rendimiento

La model card incluye resultados parciales de PIQA y las métricas de abliteración del proceso.

| Benchmark | Metrica | T313 (modelo final) | T289 | T171 | Modelo original |
|---|---|---|---|---|---|
| PIQA | acc | 0,8232 | 0,8226 | 0,8226 | 0,8221 |
| PIQA | acc_norm | 0,8330 | 0,8319 | - | 0,8292 |

| Metrica de abliteracion | Valor |
|---|---|
| Negativas iniciales | 102/104 |
| Negativas finales | 4/104 |
| Divergencia KL | 0,0696 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 60 GB, coherente con los 29,8 mil millones de parámetros y un repositorio de 59,6 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; no hay datos sobre cuantización publicados.
- Cabe en GPU de consumo: no en FP16 con una sola GPU; se requeriría cuantización a 8 bits (aprox. 30 GB, válido para RTX 4090 de 24 GB solo con cuantización más agresiva de 4 bits, no publicada en este repositorio).
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados porque no se publican conversiones GGUF ni cuantizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-SOMPOA-heresy | ~29,8B | No disponible | Multimodal abliterado | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | ~29,8B | No disponible | Multimodal original | No disponible | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-SCA-heresy | No disponible | No disponible | Versión nueva del autor | No disponible | Hugging Face (MuXodious) |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El autor advierte de que el modelo sigue refiriéndose a su política y directrices internas durante el razonamiento y es "bastante terco"; requiere trabajo adicional de realineación.
- Los pesos de ablación en las capas MLP son "menos que ideales" según la model card.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados y longitud de contexto no documentados.
- No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan valorar la degradación más allá de PIQA.
- Aunque la licencia declarada es Apache 2.0, se trata de un ajuste de un modelo base cuyas condiciones deben verificarse en su ficha original.
- Para uso en producción o en aplicaciones sensibles al contenido, la abliteración implica ausencia de mecanismos de rechazo, lo que exige controles externos de seguridad.
- La model card sugiere usar el jailbreak system prompt o la plantilla de chat de jailbreak para mitigar la alineación residual, lo que confirma que el comportamiento seguro no está garantizado.
- No se publican conversiones GGUF ni cuantizadas, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/Muse-Glimmer-30B-SOMPOA-heresy
- Heretic (motor de abliteración): https://github.com/p-e-w/heretic
- Técnica SOMPOA (PR 196 de Heretic): https://github.com/p-e-w/heretic/pull/196
- Jailbreak system prompt: https://huggingface.co/MuXodious/Muse-Glimmer-30B-SOMPOA-heresy/blob/main/jailbreak-system-prompt.txt
- Jailbreak chat template: https://huggingface.co/MuXodious/Muse-Glimmer-30B-SOMPOA-heresy/blob/main/muse-jailbreak-chat_template.jinja
- Método Supervised Reward Preferencing (SRP): https://huggingface.co/MuXodious/gpt-oss-20b-RichardErkhov-heresy/discussions/23#6a7106c50435f5f2dfe31213
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Nueva versión: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Paper referenciado (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
