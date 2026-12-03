# aminroumiany/Qwen3-4B-Outlaws-heretic

## Resumen

Qwen3-4B-Outlaws-heretic es una variante "abliterated" (decensored) del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario aminroumiany. El modelo conserva la arquitectura y los pesos base de Qwen3-4B, pero se ha modificado mediante la herramienta Heretic v2.1.0 aplicando el metodo experimental "Arbitrary-Rank Ablation" (ARA) para eliminar el comportamiento de rechazo (refusals) ante peticiones que el modelo original declinaria. El resultado es un modelo conversacional de 4.022 millones de parametros con licencia Apache 2.0.

La intervencion se aplica sobre las capas 16 a 24 del transformer, con pesos de preservacion de comportamiento correcto de 0,5067 y de direccion de comportamiento no deseado de 0,0090. Segun la model card, la ablacion reduce los rechazos de 94/100 a 8/100 manteniendo practicamente intactas las capacidades de razonamiento: la divergencia KL es de 0,0005, CommonsenseQA pasa de 0,7379 a 0,7387 y MMLU cae solo ~1 punto porcentual (de 0,6674 a 0,6579).

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeno (4B) sin filtros de contenido para tareas de generacion creativa, roleplay, investigacion sobre alineacion o evaluacion de robustez de salvaguardas, y que quieren desplegarlo en hardware de consumo. No obstante, la ausencia de filtros implica riesgos legales y eticos que deben evaluarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parametros. Sobre esa base no se ha realizado un reentrenamiento: la modificacion consiste en una ablacion de direcciones de activacion (abliteration) aplicada con Heretic v2.1.0 usando el metodo Arbitrary-Rank Ablation, que proyecta fuera del espacio de activaciones las direcciones asociadas al comportamiento de rechazo. Los parametros declarados en la model card son: start_layer_index 16, end_layer_index 24, preserve_good_behavior_weight 0,5067, steer_bad_behavior_weight 0,0090, overcorrect_relative_weight 0,8096 y neighbor_count 14.

No se especifican en la informacion disponible los datos de entrenamiento originales de Qwen3-4B (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO en la base; esa informacion corresponde a la model card de Qwen. La innovacion tecnica destacable de esta variante es el uso de ARA, que segun el autor permite una ablacion de rango arbitrario con menor degradacion que las tecnicas clasicas de abliteration, como refleja la baja divergencia KL (0,0005) y la minima caida en MMLU.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-4B.
- Razonamiento general y sentido comun (CommonsenseQA 0,7387).
- Conocimiento academico y de cultura general (MMLU 0,6579).
- Respuesta sin rechazos ante peticiones que el modelo original declinaria (8/100 refusals frente a 94/100).
- Formato de chat mediante plantilla de chat de Qwen3 (`apply_chat_template`).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking (etiquetas think): no confirmado en la informacion disponible para esta variante.

## Casos de uso

- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o narrativa adulta donde el modelo base aplicaria rechazos; la ablacion reduce los refusals al 8 %.
- Roleplay y personajes: conversaciones multi-turno con personalidad definida, aprovechando el formato de chat de Qwen3 y la ausencia de filtros moralizantes.
- Investigacion sobre alineacion y seguridad: analisis comparativo de como la ablacion afecta a la distribucion de respuestas frente al modelo original, con metricas de KL y refusals ya publicadas.
- Evaluacion de robustez de salvaguardas: uso como modelo "red team" para probar clasificadores de contenido o pipelines de moderacion.
- Despliegue en hardware de consumo: con 4B parametros puede ejecutarse en GPUs de gama media o alta consumer, lo que facilita prototipado local de asistentes sin censura.
- Generacion de datos sinteticos para fine-tuning: produccion de respuestas a prompts que otros modelos rechazan, util para aumentar datasets de entrenamiento.
- Base para fine-tuning especifico: al estar en safetensors y licencia Apache 2.0, sirve como punto de partida para adaptaciones con LoRA en dominios concretos.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Qwen3-4B original |
|---|---|---|
| CommonsenseQA (acc) | 0,7387 | 0,7379 |
| MMLU (acc) | 0,6579 | 0,6674 |
| Refusals | 8/100 | 94/100 |
| KL divergence | 0,0005 | 0 (por definicion) |

Los datos proceden de la model card del autor. El autor indica que la diferencia en CommonsenseQA esta dentro del ruido (±1,3 pp de error estandar) y que la caida de MMLU (~1 pp) sugiere que la capacidad de razonamiento general se preserva esencialmente.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: ~8 GB solo para pesos, mas overhead de activaciones y cache KV (el repo ocupa 8,1 GB).
- VRAM estimada en cuantizacion 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100/H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 para inferencia local en FP16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en 6 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag del repo), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Refusals (segun autor) |
|---|---|---|---|---|---|
| Qwen3-4B-Outlaws-heretic | 4,02B | no disponible | Apache 2.0 | Abliterated con ARA | 8/100 |
| Qwen/Qwen3-4B | 4,02B | no disponible | Apache 2.0 | Base alineado | 94/100 |
| Otras variantes abliterated de Qwen3-4B | ~4B | no disponible | Apache 2.0 (segun variante) | Abliteration clasica | no disponible |

La comparativa se limita a la informacion disponible; no se han localizado en la informacion proporcionada datos de contexto, benchmarks de otras variantes abliterated ni de modelos de tamano similar como Llama 3.2 3B o Gemma 3 4B que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo sin filtros de contenido: puede generar material ofensivo, ilegal o danino; el despliegue en productos publicos requiere moderacion externa.
- Riesgo de alucinacion: inherente a un modelo de 4B; la ablacion no lo corrige y puede aumentar la confianza en respuestas incorrectas al eliminar rechazos.
- Perdida de capacidades: MMLU cae ~1 pp respecto al original; tareas sensibles a la alineacion pueden degradarse mas alla de lo medido.
- Idiomas y contexto: no se documentan en la model card de esta variante; deben verificarse contra la model card de Qwen3-4B antes de asumir soporte multilingue o ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- El autor no publica cuantizaciones oficiales (GGUF, AWQ, GPTQ); las conversiones de terceros pueden alterar el comportamiento de la ablacion.
- Modelo con 0 likes y 377 descargas en el momento de la ficha: poca validacion comunitaria; conviene evaluar en el caso de uso concreto antes de produccion.
- El nombre del repo en la model card (`your-username/Qwen3-4B-OUTLAWS-heretic`) no coincide con el ID real; usar el ID correcto al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aminroumiany/Qwen3-4B-Outlaws-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
