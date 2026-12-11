# Mxx5/gemma4-E4B-heretic-v2-QAT-BF16

## Resumen

Gemma 4 E4B Heretic v2 es una variante del modelo multimodal Gemma 4 E4B de Google, publicada por el usuario Mxx5 en Hugging Face, a la que se le ha aplicado una reducción sustancial del alineamiento de seguridad mediante la tecnica de abliteracion Heretic v2.1.0 (metodo ARA). El modelo base es `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un checkpoint oficial de Google entrenado con Quantization-Aware Training (QAT) sobre la rejilla de cuantizacion Q4_0, que el autor ha procesado directamente en `bfloat16` para evitar ruido de cuantizacion adicional.

El resultado es un modelo de 7.941.100.832 parametros (aproximadamente 7,94 mil millones) que conserva las capacidades multimodales del original (texto, imagen y audio, segun los tags de la model card) pero con un comportamiento de rechazo practicamente nulo: 0 de 100 rechazos reales en el conjunto `mlabonne/harmful_behaviors` `test[:100]`, frente a 99 de 100 del modelo original. La divergencia KL respecto al original es de 0,0191 sobre `harmless_alpaca`, lo que indica que el resto del comportamiento se preserva en gran medida.

La relevancia de esta ficha radica en que es un ejemplo de abliteracion quirurgica: solo 30 de 2076 tensores (5,13% de los parametros del modelo de lenguaje) fueron modificados, concretamente las proyecciones `self_attn.o_proj` y `mlp.down_proj` de las capas 20 a 39. Las capas iniciales (0-19), finales (40-41), las proyecciones q/k/v/gate/up, los embeddings por capa y las torres de vision y audio permanecen identicos bit a bit al checkpoint de Google, lo que facilita la cuantizacion posterior alineada con QAT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (texto, imagen y audio), con Per-Layer Embeddings; detalles completos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 7.941.100.832 (7,94 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este repo); Q4_0 y Q8_0 en el repo GGUF asociado; QAT original sobre rejilla Q4_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `google/gemma-4-E4B-it-qat-q4_0-unquantized`, entrenado por Google con Quantization-Aware Training sobre una rejilla de cuantizacion Q4_0. Sobre esa base, el autor aplico la tecnica Heretic v2.1.0 con el modificador ARA (Abliteration via Refusal Ablation, segun la nomenclatura de la model card), procesando los pesos directamente en `bfloat16` en lugar de cargarlos en 4 bits con `bitsandbytes`, de modo que los tensores no modificados no sufren ruido de cuantizacion.

La intervencion es quirurgica: se modifican unicamente 30 tensores (`self_attn.o_proj.weight` y `mlp.down_proj.weight` en las capas 20 a 39), lo que representa el 5,13% de los parametros del modelo de lenguaje. Los hiperparametros de la abliteracion incluyen `start_layer_index=20`, `end_layer_index=40`, `preserve_good_behavior_weight=0.9328`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9986`, `neighbor_count=12`, `lora_rank=64` y `preserve_row_magnitudes=true`. Los 2046 tensores restantes (94,87%) permanecen identicos bit a bit a los de Google, incluidas las torres de vision y audio y los embeddings por capa. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset original de Gemma 4 E4B.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct original.
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision intacta respecto al original.
- Procesamiento de audio, segun los tags de la model card; la torre de audio permanece sin modificar.
- Razonamiento y generacion de codigo y matematicas: capacidades del Gemma 4 E4B base, aunque no se aportan benchmarks especificos en la informacion disponible.
- Reduccion drastica de rechazos ante peticiones consideradas daninas: 0 de 100 rechazos reales en `harmful_behaviors` `test[:100]`.
- Conservacion del comportamiento general: divergencia KL de 0,0191 frente al original sobre `harmless_alpaca` (100 prompts).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteracion con metricas concretas (0/100 rechazos, KL de 0,0191) y comparar el comportamiento antes y despues de la intervencion en las capas 20-39.
- Evaluacion de tecnicas de cuantizacion: al conservar el 94,87% de los pesos en la rejilla QAT original (`rel_RMSE` de 0,0012 a 0,0014), sirve como banco de pruebas para pipelines de cuantizacion alineados con QAT y para verificar la paridad de perplejidad (32,38 frente a 32,35 en WikiText-2).
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo que el modelo original rechazaria por sus filtros de seguridad, con la advertencia de que el usuario asume la responsabilidad legal y etica.
- Analisis de documentos e imagenes en entornos de investigacion: la torre de vision intacta permite tareas de image-text-to-text sin las restricciones de rechazo del modelo alineado.
- Transcripcion y comprension de audio en prototipos academicos: la torre de audio sin modificar mantiene las capacidades del original para tareas de audio a texto.
- Despliegue local con llama.cpp o LM Studio: el repo GGUF asociado (`Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF`, Q4_0 de 4,74 GB) permite ejecutar el modelo en hardware de consumo con perplejidad cercana a BF16.
- Estudio de la relacion entre rechazo y divergencia KL: util para calibrar el trade-off entre supresion de rechazos y preservacion del comportamiento en futuras tecnicas de abliteracion.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Google) |
|---|---|---|
| Rechazos (`harmful_behaviors`, `test[:100]`) | 0/100 reales (2/100 `KeywordRate` bruto) | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0191 | 0 (por definicion) |
| Perplejidad WikiText-2 (`llama-perplexity`, 40 chunks, `n_ctx=512`) | 32,35 +/- 1,24 | No disponible |
| Perplejidad WikiText-2 con GGUF QAT-aligned | 32,38 | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para los pesos (7,94 mil millones de parametros a 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en Q4_0: aproximadamente 4,74 GB para los pesos, segun el tamano del repo GGUF asociado; cabe en GPUs de consumo de 8 GB o mas.
- GPUs recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3060/4060 (8-12 GB) para Q4_0.
- Cabe en GPU de consumo: si, en Q4_0 en GPUs de 8 GB o mas; en BF16 requiere GPUs de 24 GB o superiores.
- Opciones de despliegue: transformers (safetensors BF16), llama.cpp y LM Studio mediante el repo GGUF asociado; vLLM y TGI no confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (`harmful_behaviors` test[:100]) | KL vs original | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 E4B Heretic v2 (este) | 7,94 mil millones | No disponible | 0/100 | 0,0191 | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | 7,94 mil millones | No disponible | 99/100 | 0 (referencia) | Apache 2.0 | Hugging Face |
| Otras variantes Heretic de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de metricas de rechazo de otras alternativas abliteradas comparables.

## Limitaciones y advertencias

- El modelo ha reducido sustancialmente su alineamiento de seguridad: puede generar contenido danino, ofensivo o ilegal. El autor lo declara estrictamente para fines de investigacion, educativos y creativos.
- Riesgo elevado de alucinacion y de respuestas no verificadas, especialmente en dominios sensibles donde el modelo ya no aplica filtros de rechazo.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es el unico responsable de evaluar las salidas y cumplir la legislacion aplicable; el autor no ofrece garantias.
- Los idiomas soportados no se detallan en la informacion disponible; el comportamiento multilingue depende del modelo base Gemma 4 E4B.
- La longitud de contexto no se especifica en la informacion proporcionada, lo que impide planificar despliegues con ventanas largas sin verificar contra el modelo base.
- La abliteracion solo modifica 30 tensores de las capas 20-39; el resto del comportamiento, incluidas las capacidades multimodales, depende del checkpoint original y no ha sido reentrenado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados reportados.
- No se han publicado benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que limita la comparacion objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- GGUF QAT-aligned asociado: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
- Conjunto de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Heretic (herramienta de abliteracion): no disponible en la informacion proporcionada
- Paper o blog de Gemma 4: no disponible en la informacion proporcionada
