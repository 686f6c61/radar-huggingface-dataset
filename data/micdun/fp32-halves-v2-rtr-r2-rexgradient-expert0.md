# micdun/fp32-halves-v2-rtr-r2-rexgradient-expert0

## Resumen

`fp32-halves-v2-rtr-r2-rexgradient-expert0` es un modelo de investigacion derivado de Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Forma parte de un experimento de dos rondas ("BTX") sobre tres silos de informes de radiografia de torax (RexGradient, PadChest y CheXpert), en el que tres finetunes densos de la ronda 1 se convierten en un MoE de tres expertos y se entrenan de forma disjunta en mitades del conjunto de datos (split 50/50 con semilla 42).

Esta variante concreta entrena unicamente los pesos FFN del experto 0 (RexGradient) y todas las filas del router (texto y vision, de todos los expertos) sobre la mitad de la ronda 2 de RexGradient (69.955 filas, 8-bit), manteniendo congelados los otros dos expertos y todos los pesos no-FFN. El modelo resultante tiene 9.465.572.864 parametros segun los metadatos del Hub y un tamano de repositorio de 18,9 GB.

Es relevante como pieza de un estudio metodologico sobre mezcla de expertos, enrutamiento por dot-product softmax y entrenamiento federado por silos en el dominio medico. No es un modelo listo para produccion: no se ha realizado evaluacion en conjunto de validacion y el propio autor lo etiqueta como modelo de investigacion no apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flex_Qwen2_5_VLMoeForConditionalGeneration (tipo `flex_qwen2_5_vl_moe`), MoE de 3 expertos sobre Qwen2.5-VL-3B-Instruct |
| Parametros totales | 9.465.572.864 (metadatos del Hub) |
| Parametros activos | No disponible (los 3 expertos estan activos por token durante el entrenamiento) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en bf16; entrenamiento con master weights en fp32 y autocast bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un MoE de tres expertos construido a partir de tres finetunes densos de la ronda 1 (`micdun/fp32-halves-v1-r1-{rexgradient,padchest,chexpert}`), cada uno asociado a un silo de informes de radiografia de torax: experto 0 RexGradient, experto 1 PadChest y experto 2 CheXpert. Los pesos no-FFN se promediaron entre los tres finetunes y las filas del router se inicializaron a partir de los estados ocultos medios de cada silo, reescalando cada fila del router a longitud unitaria para que el enrutamiento siga siendo un dot-product softmax simple.

En esta ejecucion de ronda 2 se entrenaron los pesos FFN del experto 0 y todas las filas del router (texto y vision, de todos los expertos) sobre la mitad de la ronda 2 de RexGradient (8-bit), con 69.955 filas y los tres expertos activos por token. Los otros dos expertos y todos los pesos no-FFN permanecieron congelados. El entrenamiento fue de 1 epoca con AdamW, learning rate 2e-5 (router a 2e-4, 10x), warmup del 10%, decaimiento lineal, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs). Los pesos entrenables se mantuvieron en float32 como master weights con autocast bf16 en forward/backward, y se guardaron en bf16. Se uso la cross-entropy lineal fusionada de Liger. Se completaron 365 pasos de optimizador, con perdida de entrenamiento de 0,79 al final de la ejecucion (0,87 de media en la epoca). No se ha realizado evaluacion en conjunto de validacion.

El modelo fusionado `micdun/fp32-halves-v2-rtr-btx-round2` toma el experto 0 de esta ejecucion y promedia las matrices de router de las tres ejecuciones.

## Capacidades

- Generacion de texto e image-text-to-text: hereda las capacidades multimodales de Qwen2.5-VL-3B-Instruct (entrada de imagen y texto, salida de texto).
- Generacion de informes de radiografia de torax: el dominio de entrenamiento es la redaccion de informes a partir de imagenes de torax en los silos RexGradient, PadChest y CheXpert.
- Razonamiento multimodal y descripcion de imagenes: capacidades generales del modelo base, potencialmente degradadas por el finetune especifico de dominio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: enrutamiento MoE con tres expertos por silo; no se documenta modo thinking, audio ni otras capacidades adicionales.

## Casos de uso

- Investigacion sobre mezcla de expertos en dominio medico: el modelo sirve como pieza de un experimento controlado de dos rondas con splits disjuntos por silo, util para estudiar el enrutamiento por dot-product softmax y el efecto de entrenar solo el router y un experto.
- Generacion de informes de radiografia de torax en entornos de investigacion: el experto 0 esta entrenado sobre RexGradient y puede generar borradores de informes a partir de imagenes de torax, siempre fuera de cualquier uso clinico.
- Estudio de fusion de modelos (model merging): la comparacion con el modelo fusionado `fp32-halves-v2-rtr-btx-round2` permite analizar el impacto de promediar matrices de router frente a usar el router de una sola ejecucion.
- Analisis de especializacion por experto: al mantener los expertos 1 y 2 congelados, el modelo permite medir como cambia el enrutamiento cuando solo se actualiza un experto y las filas del router.
- Experimentos de entrenamiento en precision mixta: la combinacion de master weights en fp32 con autocast bf16 y cross-entropy fusionada de Liger sirve como referencia reproducible para entrenar modelos multimodales de ~9,5B parametros en 4 GPUs.
- Evaluacion comparativa de pipelines multimodales: puede integrarse en scripts de evaluacion image-text-to-text para contrastar salidas frente al Qwen2.5-VL-3B-Instruct original en tareas de descripcion de imagenes medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion en conjunto de validacion; solo se reporta la perdida de entrenamiento (0,79 al final, 0,87 de media en la epoca).

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,47B parametros en bf16, aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 10-11 GB y en 4 bits 6-7 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 4 GPUs (batch efectivo 192 con 2 por GPU y 24 pasos de acumulacion), lo que sugiere GPUs de gama alta tipo A100 o H100; para inferencia en bf16 se requiere al menos una GPU de 24 GB (RTX 4090, A6000) o una A100/H100 de 40-80 GB.
- Cabe en consumer GPU: en bf16 no cabe en GPUs de 16 GB; con cuantizacion 4-bit podria caber en una RTX 4090 (24 GB) y potencialmente en GPUs de 12-16 GB, aunque no hay datos publicados de cuantizacion para esta arquitectura.
- Opciones de despliegue: la arquitectura `Flex_Qwen2_5_VLMoeForConditionalGeneration` (tipo `flex_qwen2_5_vl_moe`) no forma parte de `transformers`; la carga requiere el codigo `modeling/flex_qwen2_5_vl_moe` de FlexBagel. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fp32-halves-v2-rtr-r2-rexgradient-expert0 | 9,47B (MoE 3 expertos) | No disponible | Sin evaluacion publicada | No disponible | Hugging Face, requiere codigo FlexBagel |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | ~3B densos | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face, transformers |
| fp32-halves-v2-rtr-btx-round2 (modelo fusionado del mismo autor) | No disponible | No disponible | Sin evaluacion publicada | No disponible | Hugging Face |
| fp32-halves-v1-r1-{rexgradient,padchest,chexpert} (ronda 1) | No disponible | No disponible | Sin evaluacion publicada | No disponible | Hugging Face |

La comparativa se limita a los modelos del mismo experimento y al modelo base, ya que no hay datos de rendimiento ni de licencia para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo etiqueta explicitamente como modelo para experimentos de generacion de informes de radiografia de torax y no apto para uso clinico.
- Sin evaluacion: no se ha ejecutado ninguna evaluacion en conjunto de validacion; no hay evidencia de calidad ni de seguridad de las salidas.
- Riesgo de alucinacion: al ser un modelo generativo de texto medico sin evaluacion, puede producir hallazgos o recomendaciones inexistentes en la imagen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se limita a tres silos de datos de radiografia de torax, lo que restringe la generalizacion a otros dominios o poblaciones.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir ningun permiso de uso comercial.
- Dependencia de codigo externo: la arquitectura `flex_qwen2_5_vl_moe` no esta en `transformers` y requiere el codigo de FlexBagel, lo que complica el despliegue y la reproducibilidad.
- Entrenamiento parcial: solo se actualizaron el experto 0 y las filas del router; los expertos 1 y 2 y los pesos no-FFN estan congelados, por lo que el comportamiento del modelo fuera del dominio de RexGradient no esta garantizado.
- Repositorio de 18,9 GB: el almacenamiento y la transferencia son costosos frente a un modelo de 3B denso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/fp32-halves-v2-rtr-r2-rexgradient-expert0
- Modelo fusionado de la ronda 2: https://huggingface.co/micdun/fp32-halves-v2-rtr-btx-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Finetunes de la ronda 1 (referenciados en la model card): https://huggingface.co/micdun/fp32-halves-v1-r1-rexgradient, https://huggingface.co/micdun/fp32-halves-v1-r1-padchest, https://huggingface.co/micdun/fp32-halves-v1-r1-chexpert
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
