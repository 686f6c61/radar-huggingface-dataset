# Jundot/ERNIE-5.5-Flash-Preview-oQ2h-mtp

## Resumen
ERNIE-5.5-Flash-Preview-oQ2h-mtp es una cuantizacion de precision mixta en formato oQh del modelo baidu/ERNIE-5.5-Flash-Preview, un transformer de tipo mezcla de expertos (MoE) con 280.000 millones de parametros totales y 14.000 millones activos por token, ventana de contexto de hasta 1M tokens y una cabeza borrador DSpark integrada para decodificacion especulativa. La publica el usuario Jundot bajo licencia Apache 2.0, empleando la herramienta oQ de oMLX para comprimir los pesos del modelo original.

El checkpoint reduce el modelo a unos 2,858 bits por peso de media (2,746 en el modelo de lenguaje sin el borrador), con un peso total de aproximadamente 107 GB en disco. Para lograrlo aplica una transformacion de Hadamard a los pesos de los expertos enrutados antes de cuantizar, lo que permite una sola escala por fila en lugar de escala y offset cada 64 pesos, y dedica el espacio ahorrado a codigos de 3 bits en 62 de las 126 matrices de expertos enrutados.

Es relevante porque demuestra que un MoE de 280B puede ejecutarse en hardware Apple Silicon con MLX manteniendo una divergencia KL moderada respecto a la version FP4 de referencia, a costa de exigir oMLX 0.8.5.dev1 o superior. No es un modelo nuevo, sino un artefacto de despliegue optimizado para inferencia local de bajo bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza borrador DSpark (MTP) para decodificacion especulativa |
| Parametros totales | 50.180.781.638 (safetensors del repo); 299.559B logicos segun model card (280B LM + 19.968B borrador) |
| Parametros activos | 14B (modelo base ERNIE-5.5-Flash-Preview) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | oQh 2-bit y 3-bit con escala por fila, MXFP4 grupo 32, MXFP8 grupo 32, BF16, FP32; media efectiva 2,858 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh; requiere oMLX 0.8.5.dev1 o superior |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 280B parametros totales y 14B activos, disenado por Baidu, con atencion estandar y ventana de contexto de hasta 1M tokens. Incluye una cabeza borrador DSpark (multi-token prediction) de 19.968B parametros logicos que actua como modelo draft para decodificacion especulativa mediante oMLX Lightning MTP. El checkpoint cuantizado conserva la atencion, el experto compartido y las proyecciones latentes en MXFP8, los expertos del borrador DSpark en MXFP4, y embeddings, cabeza de vocabulario, normalizaciones, routers y mapeos de hyper-connection en BF16 o FP32.

La innovacion central de esta version es el formato oQh: rota los pesos de los expertos enrutados con una transformada de Hadamard antes de cuantizar, lo que permite usar una sola escala por fila en lugar de escala y offset cada 64 pesos. El espacio ahorrado se reinvierte en codigos de 3 bits para 62 de las 126 matrices de expertos enrutados (todas las 42 proyecciones down y las gate/up en 10 capas), mientras el resto mantiene 2 bits. Los expertos enrutados ocupan 78,75 GiB, el mismo espacio que el plan oQ2e de 2 bits afines del que parte. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento general, heredadas del modelo base ERNIE-5.5-Flash-Preview.
- Capacidad de contexto largo: hasta 1M tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante la cabeza DSpark integrada, que acelera la generacion con oMLX Lightning MTP.
- Capacidades multilingues: la model card evalua con FLORES+ y Aya en 7 idiomas, lo que sugiere cobertura multilingue, aunque no se detalla la lista.
- Generacion de codigo: se evalua con prompts de codigo Python y muestra la mayor fidelidad de cuantizacion en ese dominio (93,2% de acuerdo top-1 con FP4).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en Apple Silicon: el checkpoint esta pensado para ejecutarse con oMLX en equipos Mac con memoria unificada alta, permitiendo usar un MoE de 280B sin GPU dedicada.
- Generacion de codigo asistida en local: con 93,2% de acuerdo top-1 con la version FP4 en prompts Python, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir o extraer informacion de contractos, informes y bases de codigo extensas en una sola pasada.
- Traduccion y tareas multilingues: los conjuntos FLORES+ y Aya en 7 idiomas indican uso viable para traduccion y generacion multilingue, con la advertencia de mayor divergencia KL en Aya (0,47).
- Prototipado de agentes con contexto largo: la decodificacion especulativa DSpark acelera la generacion iterativa, util en bucles de razonamiento multi-paso.
- Investigacion sobre cuantizacion de bajo bit: sirve como referencia para estudiar el equilibrio entre tamano, divergencia KL y acuerdo top-1 en MoE de gran escala.
- Despliegue en estaciones de trabajo con memoria unificada de 128 GB o superior, donde el modelo completo (99,658 GiB) cabe con margen ajustado.

## Benchmarks y rendimiento

| Build | Tamano | FLORES+ KL | Aya KL | Code KL | Top-1 FLORES+ | Top-1 Aya | Top-1 code |
|---|---|---|---|---|---|---|---|
| oQ3e | 120,9 GiB | 0,076 | 0,18 | 0,022 | 88,7% | 88,0% | 95,7% |
| oQ2h | 89,4 GiB | 0,20 | 0,47 | 0,065 | 82,2% | 80,7% | 93,2% |

La divergencia KL se mide respecto a la release FP4 del modelo base; menor es mejor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el checkpoint completo ocupa 99,658 GiB (107,007 GB), de los cuales 89,370 GiB corresponden al modelo de lenguaje y 10,289 GiB al borrador DSpark.
- Se recomienda un Mac con memoria unificada de al menos 128 GB para cargar el modelo completo con margen para el contexto KV.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) ni en A100 de 40 GB; requeriria H100 de 80 GB en configuracion multi-GPU o hardware Apple de gama alta.
- Despliegue: exclusivamente mediante oMLX 0.8.5.dev1 o superior, con Trust Remote Code activado para renderizar los chats con el codigo Python incluido en el repositorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la decodificacion especulativa DSpark esta disenada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-oQ2h-mtp | 280B totales / 14B activos | 1M | oQh MLX | Apache 2.0 | Hugging Face |
| baidu/ERNIE-5.5-Flash-Preview (FP4) | 280B totales / 14B activos | 1M | FP4 | Apache 2.0 | Hugging Face |
| oQ3e (misma familia) | 280B totales / 14B activos | 1M | oQh 3-bit MLX | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de informacion sobre alternativas equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 2,858 bits/peso introduce degradacion medible: la divergencia KL es entre 2,6 y 3,0 veces mayor que en oQ3e en FLORES+, Aya y codigo, y el acuerdo top-1 cae al 82,2% en FLORES+ y 80,7% en Aya.
- El dominio multilingue (Aya) es el mas afectado, con KL de 0,47 frente a 0,18 en oQ3e; no se recomienda para tareas de alta fidelidad en esos idiomas sin validacion previa.
- Requiere oMLX 0.8.5.dev1 o superior; versiones anteriores no pueden cargarlo, lo que limita la portabilidad.
- Exige Trust Remote Code para el renderizado de chats, lo que implica ejecutar codigo Python del repositorio y anade superficie de riesgo en produccion.
- No es compatible con stacks de inferencia habituales (vLLM, llama.cpp, TGI), restringiendo su uso a MLX en Apple Silicon.
- Riesgo de alucinacion inherente al modelo base y potencialmente amplificado por la cuantizacion agresiva; no se publican evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del repositorio original de Baidu.
- El consumo de memoria (99,658 GiB) deja poco margen en equipos de 128 GB al sumar la cache KV para contextos largos.

## Enlaces
- Hugging Face: https://huggingface.co/Jundot/ERNIE-5.5-Flash-Preview-oQ2h-mtp
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
