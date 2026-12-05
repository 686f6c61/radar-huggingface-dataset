# micdun/flex-fp32-halves-v1-r1-chexpert

## Resumen

flex-fp32-halves-v1-r1-chexpert es un modelo de investigacion publicado por el usuario micdun en Hugging Face. Se trata de la primera ronda de un experimento de dos rondas con expertos flex sobre Qwen2.5-VL-3B-Instruct, convertido en un MoE de dos expertos: el experto 0 conserva los pesos FFN del modelo base (experto publico) y el experto 1 actua como experto de dominio. En esta ronda solo se entrenaron los pesos FFN del experto 1 y la fila 1 del router, permaneciendo congelado el resto del modelo.

El modelo parte de micdun/chexpert_flex_untrained_v2 y se entrena sobre la mitad de la primera ronda del dataset CheXpert (90.829 filas, split 50/50 con semilla 42). El objetivo es la generacion de informes de radiografias de torax, por lo que se trata de un modelo de investigacion orientado a image-text-to-text, no apto para uso clinico.

Es relevante ahora como pieza de un linaje experimental reproducible: la model card documenta con detalle el regimen de entrenamiento (1 epoch, AdamW, lr 2e-5, batch efectivo 192, 474 pasos de optimizador, perdida final ~1,20) y enlaza las rondas y dominios hermanos. Su interes es metodologico, no de rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL) modificado a MoE con 2 expertos flex (Flex_Qwen2_5_VLMoeForConditionalGeneration, model type flex_qwen2_5_vl_moe) |
| Parametros totales | 6.610.155.264 (segun safetensors) |
| Parametros activos | 2 expertos activos por token (no se especifica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; entrenamiento con master weights en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-VL-3B-Instruct transformado en un MoE de dos expertos: el experto 0 mantiene los pesos FFN originales del modelo base y el experto 1 es el experto de dominio entrenado en esta ronda. Solo se actualizaron los pesos FFN del experto 1 y la fila 1 del router; el experto publico, su fila del router y todos los pesos no-FFN permanecen congelados e identicos al modelo de partida. La arquitectura requiere el codigo FlexBagel (modeling/flex_qwen2_5_vl_moe), que no forma parte de transformers.

El entrenamiento se realizo sobre la mitad de la primera ronda de CheXpert (90.829 filas, split 50/50 con semilla 42), con 1 epoch, AdamW, learning rate 2e-5, 10% de warmup, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs). Los pesos entrenables se mantuvieron en float32 como master weights con autocast bf16 en forward/backward, y se convirtieron a bf16 para el guardado. Se uso la perdida fused linear cross-entropy de Liger. El resultado fueron 474 pasos de optimizador con una perdida de entrenamiento de aproximadamente 1,20 al final.

## Capacidades

- Generacion de texto e informes a partir de imagenes (pipeline image-text-to-text), orientada a radiografias de torax.
- Razonamiento multimodal heredado del modelo base Qwen2.5-VL-3B-Instruct.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de dominio incrementada para el experto 1 en el subconjunto de CheXpert de la ronda 1.
- No se documentan capacidades de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en generacion de informes de radiografia de torax: el modelo permite estudiar como un experto de dominio entrenado sobre la mitad de CheXpert se comporta en la generacion de hallazgos, sirviendo de base para la ronda 2.
- Experimentos de arquitecturas MoE con expertos congelados: al mantener intacto el experto publico, se puede analizar la contribucion aislada del experto de dominio en tareas de vision-lenguaje medico.
- Reproducibilidad de entrenamiento: los hiperparametros documentados (lr, batch, pasos, semilla) permiten replicar el regimen en otros dominios, como los modelos hermanos rexgradient y padchest.
- Comparacion entre rondas y dominios: el linaje de modelos r1/r2 y chexpert/padchest/rexgradient facilita estudios controlados de transferencia entre datasets medicos.
- Evaluacion de routing: al entrenarse solo la fila 1 del router, es util para medir como se distribuye el trafico entre el experto publico y el de dominio en prompts medicos frente a genericos.
- Prototipado de pipelines de image-text-to-text medico en entornos de investigacion, siempre fuera de cualquier uso clinico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de entrenamiento final (aproximadamente 1,20 tras 474 pasos de optimizador).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,2 GB en safetensors (bf16). En bf16 se necesitan aproximadamente 13-14 GB de VRAM para los pesos, mas memoria para el encoder visual y el contexto; en cuantizaciones de 8 bits o 4 bits el requisito seria menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para entrenamiento e inferencia comoda en bf16; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia poder alojar los pesos en bf16, con margen limitado para contexto largo.
- Cabe en GPU consumer de 24 GB en bf16; en GPUs de 16 GB probablemente requiera cuantizacion, no documentada.
- Opciones de despliegue: transformers con el codigo FlexBagel (modeling/flex_qwen2_5_vl_moe), ya que la arquitectura no esta integrada en transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| flex-fp32-halves-v1-r1-chexpert | 6,61 mil millones (2 expertos activos) | no disponible | no disponible | MoE de 2 expertos sobre Qwen2.5-VL-3B; solo experto 1 entrenado en CheXpert ronda 1 |
| Qwen/Qwen2.5-VL-3B-Instruct | aproximadamente 3,75 mil millones | no disponible en esta ficha | no disponible | Modelo base multimodal original, sin modificacion MoE |
| micdun/flex-fp32-halves-v1-r1-padchest | no disponible | no disponible | no disponible | Mismo regimen, dominio PadChest |
| micdun/flex-fp32-halves-v1-r1-rexgradient | no disponible | no disponible | no disponible | Mismo regimen, dominio ReXGradient |

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que no es para uso clinico.
- Entrenado unicamente sobre la mitad de la ronda 1 de CheXpert (90.829 filas), por lo que su cobertura de dominio es limitada y sesgada al dataset.
- Solo se entrena el experto 1 y la fila 1 del router; el comportamiento fuera del dominio medico depende del experto publico congelado.
- Riesgo de alucinacion en la generacion de informes medicos, agravado por el entrenamiento corto (1 epoch, 474 pasos).
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas y contexto no documentados.
- Requiere codigo externo (FlexBagel) para cargar el modelo; no es compatible directamente con transformers estandar.
- Sin descargas ni likes en el momento de la consulta; sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert
- Modelo de partida: https://huggingface.co/micdun/chexpert_flex_untrained_v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Hermano r1 rexgradient: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient
- Hermano r1 padchest: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest
- Ronda 2 rexgradient experto 1: https://huggingface.co/micdun/flex-fp32-halves-v1-r2-rexgradient-expert1
- Ronda 2 padchest experto 2: https://huggingface.co/micdun/flex-fp32-halves-v1-r2-padchest-expert2
- Ronda 2 chexpert experto 3: https://huggingface.co/micdun/flex-fp32-halves-v1-r2-chexpert-expert3
