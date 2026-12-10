# geodesic-research/mf_30b_slightly_aware_norm_think

## Resumen

Slightly-Aware-Norm es un modelo de razonamiento de 31.580 millones de parametros desarrollado por Geodesic Research dentro de su coleccion "Metagaming Filtering", un estudio sobre como el filtrado de datos de entrenamiento afecta a la tendencia de un modelo a razonar sobre la naturaleza de su entorno (especialmente si esta siendo evaluado) cuando nada en el contexto lo justifica. El modelo parte de `geodesic-research/vea_study_30b_filtered_base`, el checkpoint final de midtraining (iteracion 3126) de Clueless-Norm, y aplica sobre el un SFT de razonamiento con la receta xl-50b v4 de Normal-Norm sobre el mix de post-entrenamiento filtrado por calidad.

La arquitectura es la de NVIDIA Nemotron 3 Nano 30B-A3B, un transformer con mezcla de expertos (MoE) de NVIDIA, aunque los pesos no descienden de NVIDIA: provienen de inicializacion aleatoria a traves de la campana Control Pretraining. El modelo ocupa una celda concreta de una rejilla 2x2 que cruza base filtrada/no filtrada con post-entrenamiento filtrado/no filtrado, lo que permite aislar en que etapa del pipeline el filtrado tiene efecto.

Es relevante para investigadores interesados en eval-awareness y en la ciencia del filtrado de datos: comparte receta de SFT con otros tres modelos de la coleccion, de modo que la unica variable que cambia es la etapa que vio datos filtrados. La licencia es la NVIDIA Open Model License, heredada de la arquitectura y tokenizer de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NVIDIA Nemotron 3 Nano 30B-A3B) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible (arquitectura A3B, aproximadamente 3B activos por nombre) |
| Longitud de contexto | no disponible en la informacion proporcionada (la etapa de pretraining usa secuencia de 8.192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |
| Tamano del repo | 315,8 GB |
| Modelo base | geodesic-research/vea_study_30b_filtered_base (revision midtraining_iter_3126) |
| Tokenizer | NVIDIA Nemotron 3 Nano |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NVIDIA Nemotron 3 Nano 30B-A3B, un transformer con mezcla de expertos de aproximadamente 31.580 millones de parametros totales. Los pesos, sin embargo, no derivan de NVIDIA: parten de inicializacion aleatoria y se entrenan desde cero en la campana Control Pretraining de Geodesic, a traves de Clueless-Norm. La arquitectura y el tokenizer son de NVIDIA, y de ahi la licencia.

El curriculum consta de tres etapas. Pretraining: 29.881 iteraciones, 501,3B tokens, secuencia de 8.192 y batch global de 2.048 secuencias (16.777.216 tokens por iteracion), con learning rate 1.0e-03. Midtraining: 3.126 iteraciones, 52,4B tokens. SFT (este repositorio): 5.976 iteraciones, 50,1B tokens, con batch global de 256 y learning rate pico de 5e-5, usando la receta xl-50b v4 de Normal-Norm y su mismo orden de datos. El warm start es la unica variable respecto al SFT de Normal-Norm, y los checkpoints de ambos caen en las mismas iteraciones.

Una innovacion destacable es el token oculto H (`<SPECIAL_500>`, id 500) usado en pretraining y midtraining de Clueless-Norm: cada span marcado se sustituye por ese placeholder, de modo que el modelo lo lee en contexto pero nunca fue entrenado para emitirlo. El SFT de este modelo no contiene el id 500 ni lo enmascara. El SFT leyo `geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered` (config `train`, revision 3f91fa1d). El codigo de entrenamiento es `geodesic-megatron` commit `d25b236e` sobre Megatron-LM commit `4c672ad8`, leido desde una copia congelada.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento explicito (etiquetas think) segun el nombre del modelo.
- Razonamiento multi-paso orientado a tareas de evaluacion y estudio de comportamiento.
- Capacidad de leer el placeholder H (`<SPECIAL_500>`) en contexto, heredada del base; no fue entrenado para emitirlo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`language: [en]`).
- Capacidades de vision o audio: no disponibles.
- Capacidad de investigacion: disenado como pieza de un estudio controlado sobre eval-awareness y filtrado de datos.

## Casos de uso

- Investigacion sobre eval-awareness: el modelo permite medir si un modelo razona espontaneamente sobre si esta siendo evaluado, comparando su comportamiento con las otras tres celdas de la rejilla de filtrado (Normal-Norm, Slightly-Clueless-Norm V1.1 y Clueless-Norm) bajo la misma receta de SFT.
- Estudio de ciencia del filtrado de datos: al compartir receta, datos, orden y batch global con el SFT de Normal-Norm, sirve para aislar el efecto de una base filtrada frente a una no filtrada en las mismas iteraciones.
- Analisis del token oculto H: decodificando con `skip_special_tokens=False` se puede contar cuantas veces el modelo emite el placeholder, lo que aporta senal sobre como el base procesa spans ocultos.
- Evaluacion de robustez de checkpoints: los checkpoints del SFT caen en las mismas iteraciones que los de Normal-Norm, lo que facilita comparaciones por iteracion en lugar de solo en el checkpoint final.
- Reproducibilidad de pipelines Megatron: el codigo congelado (`geodesic-megatron` `d25b236e`, Megatron-LM `4c672ad8`) y los datos con revision fija permiten reproducir el SFT sobre el base publicado.
- Base para experimentos de post-entrenamiento: al ser un modelo de 31.580M con receta documentada y datos con columna de licencia por subset, sirve como punto de partida para estudiar mezclas de datos con distintas condiciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 31.580M en BF16 requiere aproximadamente 63 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 32 GB y en 4 bits los 16 GB, aunque no se confirman cuantizaciones publicadas para este modelo.
- GPU recomendadas: no disponible. Por tamano, un despliegue en BF16 requeriria GPUs de 80 GB (A100, H100) o sharding multi-GPU.
- Cabe en consumer GPU: no disponible; probablemente no en BF16, y sin datos de cuantizacion no se puede confirmar en GPUs de 24 GB.
- Opciones de despliegue: no disponible. La arquitectura Nemotron-H/MoE puede requerir soporte especifico en vLLM, TGI o llama.cpp; no se confirma compatibilidad en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Slightly-Aware-Norm (este) | 31.580M | no disponible | NVIDIA Open Model License | Base filtrada, SFT filtrado, sin pesos NVIDIA |
| Normal-Norm | no disponible | no disponible | no disponible | Misma receta SFT, base no filtrada, post-entrenamiento no filtrado |
| Slightly-Clueless-Norm V1.1 | no disponible | no disponible | no disponible | Misma receta SFT, base no filtrada, post-entrenamiento filtrado |
| Clueless-Norm | no disponible | no disponible | no disponible | Misma receta SFT, base filtrada, post-entrenamiento no filtrado |

Los tres modelos comparables pertenecen a la misma coleccion Metagaming Filtering y comparten receta de SFT, por lo que la comparacion es directa en terminos de etapa de filtrado. No se dispone de datos de parametros, contexto ni benchmarks de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: forma parte de un estudio controlado y no esta pensado como asistente de produccion.
- Solo ingles: `language: [en]`; no se declara soporte multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de razonamiento sin benchmarks publicados, no hay datos sobre su fiabilidad factual.
- Token oculto H: un literal `<SPECIAL_500>` en el prompt se tokeniza al id 500 y muestra el placeholder al modelo; con `skip_special_tokens=True` se oculta cualquier H generado, lo que puede enmascarar comportamiento relevante.
- Licencia: NVIDIA Open Model License, heredada de la arquitectura y tokenizer; conviene revisar sus terminos para uso comercial, ya que la model card no detalla restricciones adicionales.
- Datos de SFT con licencias heterogeneas: el mix incluye subsets con CC-BY-4.0, ODC-By, CC-BY-SA-4.0, Apache-2.0 con clausula de no redistribucion y un subset con `other`; la model card advierte que las cadenas se copian sin lectura legal, por lo que el uso comercial del modelo requiere revision juridica propia.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni similares.
- Repositorio de 315,8 GB: el despliegue y la descarga tienen un coste de almacenamiento considerable.
- Descargas y adopcion muy bajas (84 descargas, 0 likes): no hay comunidad que valide el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/mf_30b_slightly_aware_norm_think
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Dataset de SFT: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Codigo de entrenamiento: repositorio `geodesic-megatron` commit `d25b236e` (no se proporciona URL)
- Megatron-LM commit `4c672ad8` (no se proporciona URL)
- W&B run del SFT: `mf_30b_slightly_aware_norm_sft` (no se proporciona URL)
