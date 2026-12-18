# micdun/fp32-halves-v2-rtr-r2-chexpert-expert2

## Resumen

fp32-halves-v2-rtr-r2-chexpert-expert2 es un modelo de investigacion derivado de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Se trata de una de las tres ejecuciones de ronda 2 (una por silo de datos) de un experimento de mezcla de expertos (MoE) sobre tres conjuntos de informes de radiografias de torax: RexGradient, PadChest y CheXpert. El modelo parte de la fusion de tres finetunes densos de ronda 1, convertidos en un MoE de tres expertos, y en esta ejecucion se entrenan los pesos FFN del experto 2 (CheXpert) y todas las filas del router sobre la mitad disjunta del conjunto CheXpert (90.829 filas).

El modelo tiene 9.465.572.864 parametros en total y un tamano de repositorio de 18,9 GB, con pesos en safetensors y arquitectura `Flex_Qwen2_5_VLMoeForConditionalGeneration` (tipo `flex_qwen2_5_vl_moe`), que no forma parte de `transformers` y requiere el codigo de FlexBagel. Es un modelo multimodal texto-imagen orientado a la generacion de informes de radiografias de torax, con fines exclusivamente de investigacion y sin uso clinico declarado. Su relevancia radica en documentar una metodologia concreta de upcycling de modelos densos a MoE con routers normalizados a longitud unitaria y entrenamiento por silos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flex_Qwen2_5_VLMoeForConditionalGeneration (tipo flex_qwen2_5_vl_moe), MoE multimodal texto-imagen derivada de Qwen2.5-VL-3B-Instruct |
| Parametros totales | 9.465.572.864 |
| Parametros activos | no disponible (MoE de 3 expertos, todos activos por token segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; entrenamiento con pesos maestros en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,9 GB |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere codigo FlexBagel para el tipo flex_qwen2_5_vl_moe) |

## Arquitectura y entrenamiento

El modelo es un MoE de tres expertos construido mediante upcycling de tres finetunes densos de ronda 1 (`fp32-halves-v1-r1-rexgradient`, `fp32-halves-v1-r1-padchest` y `fp32-halves-v1-r1-chexpert`), asignando el experto 0 a RexGradient, el 1 a PadChest y el 2 a CheXpert. Los pesos no pertenecientes a las FFN se promediaron entre los tres modelos, y las filas del router se inicializaron a partir de los estados ocultos medios de cada silo, reescalando cada fila del router a longitud unitaria de modo que el enrutamiento sigue siendo un softmax de producto escalar simple. La arquitectura subyacente es la de Qwen2.5-VL-3B-Instruct, un transformer multimodal texto-imagen, adaptada a un tipo MoE personalizado (`flex_qwen2_5_vl_moe`).

En esta ejecucion de ronda 2 se entrenaron exclusivamente los pesos FFN del experto 2 y todas las filas del router (texto y vision, de todos los expertos) sobre la mitad de ronda 2 de CheXpert (90.829 filas), con los tres expertos activos por token y el resto de pesos congelados. El entrenamiento fue de 1 epoca con AdamW, tasa de aprendizaje de 2e-5 y 2e-4 para los pesos del router (10x), 10 % de warmup, decaimiento lineal, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en forward/backward y se convirtieron a bf16 al guardar. Se uso la funcion de perdida de entropia cruzada lineal fusionada de Liger. Se realizaron 474 pasos de optimizador, con perdida de entrenamiento final de 1,15 (1,19 de media en la epoca). No se ha ejecutado evaluacion con conjunto de validacion retenido. El modelo fusionado `fp32-halves-v2-rtr-btx-round2` toma el experto 2 de esta ejecucion y promedia las matrices del router de las tres ejecuciones.

## Capacidades

- Generacion de texto e informes a partir de imagenes (pipeline image-text-to-text), orientada a radiografias de torax.
- Procesamiento multimodal texto-imagen con el codificador visual heredado de Qwen2.5-VL-3B-Instruct.
- Razonamiento conversacional multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Enrutamiento MoE con tres expertos especializados por silo de datos (RexGradient, PadChest, CheXpert), con router inicializado por estados ocultos medios.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling, agentes, modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en generacion de informes de radiografias de torax: el modelo permite estudiar el efecto del entrenamiento por silos y del enrutamiento MoE sobre conjuntos como CheXpert, comparando el experto 2 con los expertos de RexGradient y PadChest.
- Experimentos de upcycling denso a MoE: sirve como referencia reproducible para evaluar la inicializacion de routers por estados ocultos medios y el reescalado a longitud unitaria en modelos multimodales de ~9,5 mil millones de parametros.
- Analisis de especializacion de expertos: al entrenar solo las FFN del experto 2 y congelar el resto, permite medir cuanto conocimiento especifico de CheXpert se concentra en ese experto frente a los pesos compartidos.
- Estudio de estrategias de entrenamiento con routers a tasa de aprendizaje 10x: el modelo documenta los hiperparametros exactos (AdamW, warmup 10 %, batch efectivo 192, 474 pasos) para replicar o contrastar el regimen de entrenamiento.
- Evaluacion de perdida y convergencia en tareas de generacion de informes medicos: la perdida final de 1,15 en 1 epoca sobre 90.829 filas sirve como punto de partida para comparar variantes de ronda 2.
- Base para modelos fusionados: el experto 2 de esta ejecucion se integra en el modelo fusionado `fp32-halves-v2-rtr-btx-round2`, util para experimentos que combinen los tres silos en un unico MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado evaluacion con conjunto de validacion retenido. El unico dato de rendimiento reportado es la perdida de entrenamiento: 1,15 al final de la ejecucion y 1,19 de media en la epoca, tras 474 pasos de optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,47 mil millones de parametros y pesos en bf16 (2 bytes por parametro) se situa en torno a 19 GB solo para pesos, mas overhead de activaciones y del codificador visual, por lo que en la practica requiere mas de 20 GB en bf16.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, encaja en A100 40/80 GB, H100 y GPUs de 24 GB o mas con cuantizacion no documentada.
- Cabe en consumer GPU: no disponible; en bf16 no cabe en GPUs de 24 GB sin cuantizacion, y no se documentan formatos cuantizados (GGUF, AWQ, GPTQ).
- Opciones de despliegue: transformers con el codigo FlexBagel (`modeling/flex_qwen2_5_vl_moe`), ya que el tipo `flex_qwen2_5_vl_moe` no forma parte de `transformers`; vLLM, llama.cpp, Ollama o TGI no estan documentados para este tipo de arquitectura.
- Latencia y throughput estimados: no disponible.
- Nota de entrenamiento: el autor uso 4 GPUs con batch efectivo de 192, gradient checkpointing y pesos maestros en float32 con autocast bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fp32-halves-v2-rtr-r2-chexpert-expert2 | 9,47 mil millones | no disponible | no disponible | Hugging Face (micdun) | MoE de 3 expertos, requiere codigo FlexBagel |
| Qwen/Qwen2.5-VL-3B-Instruct | 3 mil millones (denso) | no disponible | no disponible | Hugging Face | Modelo base; arquitectura estandar en transformers |
| micdun/fp32-halves-v2-rtr-btx-round2 | no disponible | no disponible | no disponible | Hugging Face | Modelo fusionado que toma el experto 2 de esta ejecucion y promedia routers |
| micdun/fp32-halves-v1-r1-chexpert | no disponible | no disponible | no disponible | Hugging Face | Finetune denso de ronda 1 usado como punto de partida del upcycling |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Modelo de investigacion: la model card declara explicitamente que no es para uso clinico.
- Sin evaluacion retenida: no se ha ejecutado evaluacion con conjunto de validacion, por lo que no hay evidencia publicada de calidad en generacion de informes.
- Arquitectura no estandar: el tipo `flex_qwen2_5_vl_moe` no esta en `transformers`; cargarlo exige el codigo de FlexBagel, lo que complica el despliegue en herramientas estandar.
- Licencia no disponible: no se especifica la licencia del modelo ni del modelo base en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Idiomas no disponibles: no se documentan los idiomas soportados.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse sobre datos de radiografias de torax de un unico silo (CheXpert), el experto 2 puede estar sesgado hacia la distribucion de ese conjunto.
- Riesgo de alucinacion: no cuantificado; en generacion de texto medico el riesgo es relevante y no hay evaluacion que lo mida.
- Limitaciones de contexto: la longitud de contexto no esta documentada.
- Entrenamiento parcial: solo se entrenaron las FFN del experto 2 y las filas del router, con los otros dos expertos y los pesos no-FFN congelados; el comportamiento fuera de la distribucion de CheXpert no esta caracterizado.
- Pesos guardados en bf16: los pesos maestros se entrenaron en float32 y se convirtieron a bf16 al guardar, lo que puede introducir perdida de precision respecto al estado de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/fp32-halves-v2-rtr-r2-chexpert-expert2
- Modelo fusionado: https://huggingface.co/micdun/fp32-halves-v2-rtr-btx-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Finetunes de ronda 1: https://huggingface.co/micdun/fp32-halves-v1-r1-rexgradient, https://huggingface.co/micdun/fp32-halves-v1-r1-padchest, https://huggingface.co/micdun/fp32-halves-v1-r1-chexpert
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
