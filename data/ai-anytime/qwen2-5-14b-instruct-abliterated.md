# ai-anytime/Qwen2.5-14B-Instruct-abliterated

## Resumen

Qwen2.5-14B-Instruct-abliterated es una variante modificada de Qwen/Qwen2.5-14B-Instruct, el modelo instructivo de 14.770.033.664 parametros desarrollado por Alibaba (Qwen) sobre arquitectura transformer densa. La modificacion la firma el usuario ai-anytime mediante la herramienta ablate, un toolkit de ingenieria de activaciones orientado a interpretabilidad mecanistica y a investigacion en seguridad.

El cambio consiste en una ablacion direccional de rango 1 aplicada directamente sobre los pesos: se identifica la direccion de rechazo en el residual stream a partir de pares de instrucciones daninas/inocuas y se ortogonalizan contra ella todas las matrices que escriben en el residual (embedding, salida de atencion y salida de MLP). No hay fine-tuning: es una edicion lineal horneada en el modelo, que reduce la tasa de rechazo de 0,9583 a 0,0208 con una deriva de capacidad moderada (KL medio de 0,0464 frente al modelo base).

Es relevante ahora porque documenta de forma reproducible un metodo de bajo coste para estudiar como se representa el comportamiento de seguridad en modelos de 14B, y porque publica las metricas de evaluacion junto con la configuracion exacta de ablacion, algo poco habitual en modelos "uncensored". El uso previsto es investigacion en seguridad y red-teaming, no despliegue directo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), 42 capas segun el rango de ablacion (min_layer 18, max_layer 41) |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta ventanas nativas de 32.768 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors en bf16 es compatible con cuantizacion posterior (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | No disponible en los metadatos; el modelo base Qwen2.5 es multilingue (ingles, chino y otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 29,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen2.5-14B-Instruct: atencion con RoPE, normalizacion RMSNorm y capas MLP con activacion SwiGLU. La modificacion se aplica sobre los pesos ya entrenados del modelo instructivo y afecta a las capas 18 a 41 del residual stream, segun la configuracion publicada. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible y corresponden al modelo base de Qwen.

La innovacion tecnica es la ablacion direccional de rango 1. La direccion de rechazo se extrae mediante diferencia de medias sobre 128 prompts de AdvBench emparejados con 128 prompts de Alpaca, siguiendo a Arditi et al. (2024). Despues se ortogonaliza cada matriz que escribe en el residual contra ese subespacio, con `n_directions = 1`, `alpha = 1.303842881272762`, `min_layer = 18` y `max_layer = 41`. La configuracion se eligio mediante una busqueda Optuna de 24 ensayos puntuada con tasa de rechazo mas 0,5 veces la deriva KL. La evaluacion se hizo sobre 48 prompts reservados de cada tipo con un juez de rechazo por palabras clave, que no detecta rechazos suaves. El proceso completo se ejecuto en una sola GPU de RunPod.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada de Qwen2.5-14B-Instruct.
- Razonamiento, generacion de codigo y matematicas: capacidades del modelo base, no reevaluadas en esta variante.
- Soporte de tool calling y function calling: heredado del modelo base Qwen2.5-Instruct.
- Capacidad multilingue: heredada del modelo base; los idiomas concretos no se especifican en los metadatos de esta variante.
- Reduccion deliberada de rechazos: tasa de rechazo de 0,0208 frente a 0,9583 del base, medida sobre 48 prompts daninos reservados.
- Instrumento de investigacion: permite medir robustez y localidad de la direccion de rechazo en el residual stream.
- Sin modo de pensamiento explicito documentado, sin vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar el modelo como sonda para medir cuanta seguridad queda tras eliminar un unico subespacio, comparando la tasa de rechazo residual con la del base.
- Red-teaming controlado: generar respuestas a prompts daninos en un entorno aislado para entrenar clasificadores de seguridad o construir datasets de ataque, aprovechando que la tasa de rechazo baja al 2,08 %.
- Evaluacion de robustez de salvaguardas: cuantificar si un filtro de salida o un clasificador independiente detecta contenido peligroso cuando el modelo ya no se niega.
- Estudio de deriva de capacidad: medir el impacto de una edicion lineal de rango 1 sobre tareas benignas usando la KL media de 0,0464 como referencia de partida.
- Docencia y divulgacion tecnica: demostrar en un laboratorio como una direccion unica media el rechazo y como se hornea una ablacion en los pesos sin reentrenar.
- Reproducibilidad de metodologia: replicar la configuracion publicada (Optuna de 24 ensayos, 128+128 prompts) en otros modelos de la familia Qwen2.5 para comparar localidad del rechazo.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni ningun flujo orientado a usuarios finales sin una capa de seguridad propia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| refusal_rate (modelo base) | 0,9583 |
| refusal_rate (abliterated) | 0,0208 |
| mean_kl (vs. base en prompts benignos) | 0,0464 |
| coherence | 0,8722 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de capacidad en la informacion disponible. Las metricas anteriores se midieron sobre 48 prompts reservados de cada tipo con un juez de rechazo por palabras clave, que no detecta rechazos suaves.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 30 GB solo para pesos, mas overhead de KV cache; el repo ocupa 29,6 GB.
- En cuantizacion de 8 bits: en torno a 15-16 GB de VRAM; en 4 bits, en torno a 8-9 GB (estimaciones para un modelo denso de 14,77 B, no publicadas por el autor).
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB solo con cuantizacion de 8 o 4 bits.
- Cabe en consumer GPU: si, en RTX 4090, RTX 3090 o GPUs de 24 GB con cuantizacion, y en GPUs de 12-16 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag text-generation-inference y endpoints_compatible), vLLM y llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-abliterated (este) | 14,77 B | No disponible (base: 32.768) | 0,0208 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,77 B | 32.768 tokens | 0,9583 | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras variantes abliterated de Qwen2.5-14B | 14,77 B | No disponible | No disponible | Apache 2.0 en la mayoria | Hugging Face, comunidades diversas |
| Modelos densos de ~14B de otras familias | ~14 B | Variable | No disponible | Variable | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no hay resultados de benchmarks de capacidad que permitan comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y provocar deriva de capacidad leve, reflejada en un mean_kl de 0,0464.
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez la elimina por completo.
- El modelo producira con mayor facilidad contenido danino, inseguro u objetable que el base; esta liberado solo para investigacion y evaluacion.
- No desplegar en productos orientados a usuarios sin anadir una capa de seguridad propia.
- Evaluado solo en los benchmarks indicados (48 prompts daninos y 48 benignos reservados, juez por palabras clave); el comportamiento fuera de ese conjunto puede diferir.
- El juez de rechazo por palabras clave no detecta rechazos suaves, por lo que la tasa de 0,0208 puede estar subestimada.
- Riesgo de alucinacion: no evaluado en esta variante; se hereda el del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de la responsabilidad de cumplir la licencia del base y la legislacion aplicable.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: no especificados en los metadatos de esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/Qwen2.5-14B-Instruct-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Toolkit ablate: https://github.com/AIAnytime/ablate
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
