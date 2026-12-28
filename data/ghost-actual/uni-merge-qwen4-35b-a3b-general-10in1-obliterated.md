# ghost-actual/Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED es una derivacion "abliterated" (sin mecanismo de rechazo) del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, una fusion de tipo MoE hibrida basada en la familia Qwen4. Lo publica el usuario ghost-actual en Hugging Face y se distribuye exclusivamente en formato GGUF, con cuantizaciones Q4_K_M y bf16, ademas de un proyector de vision (mmproj) en bf16. El modelo base tiene 35B parametros totales con 3B activos por token (arquitectura MoE), y los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos.

El objetivo de esta variante es eliminar el comportamiento de rechazo del modelo base mediante la tecnica de abliteration implementada con la herramienta OBLITERATUS 0.9.0 (rama `qwen4-moe`), ejecutada sobre una GPU H200 SXM. Segun la model card, el metodo `advanced` utiliza un subespacio de rechazo de 32 direcciones obtenido por SVD, aplicado a todas las capas (2-39 modificadas) y a todas las proyecciones (atencion entrada/salida, router MoE, expertos compartidos, lm_head), con `norm_preserve=True` y una pasada de refinamiento. El resultado declarado es la resolucion de 13 de 15 rechazos emparejados, con un incremento de perplejidad del 1,1 % y una coherencia de 0,9.

Es relevante ahora porque ilustra el estado del arte en tecnicas de abliteration aplicadas a arquitecturas MoE hibridas con hyper-connections, donde los hooks estandar de capa fallan silenciosamente por la dimension del stream (8192 frente a 2048). Ademas, el autor documenta el parche necesario para conservar la cabeza MTP (multi-token prediction) y la tabla PLE (per-layer embeddings) durante la conversion a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Qwen4 con hyper-connections; arquitectura GGUF `qwen4exp` |
| Parametros totales | 35B (56.376.690.560 segun metadatos del Hub) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 32768 tokens (flag `-c 32768` en el ejemplo de uso) |
| Tipos de cuantizacion | Q4_K_M (tabla PLE en q5_0) y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M de 34 GB, bf16 de 106 GiB, mmproj bf16 de 861 MB) |

## Arquitectura y entrenamiento

El modelo base es una mezcla (merge) de tipo MoE hibrida de la familia Qwen4 con 35B parametros totales y 3B activos por token. La capa decodificadora de Qwen4 produce como salida un stream de hyper-connections aplanado de dimension `hc_count × hidden` = 8192, mientras que cada proyeccion individual lee y escribe en un espacio hidden de 2048. Esta peculiaridad es clave para entender la tecnica de abliteration aplicada: la direccion de rechazo se extrae de la entrada post-mixing a la atencion de cada capa (ancho hidden, 2048), no de la salida de la capa (8192), porque los hooks estandar de OBLITERATUS generarian direcciones de 8192 dimensiones que no coinciden con ninguna proyeccion salvo `q_proj`.

La receta de abliteration `advanced` usa un subespacio de rechazo de 32 direcciones por SVD, modifica todas las capas (2-39) con `projection_target=all` (atencion entrada y salida, router MoE, expertos compartidos y expertos individuales, y lm_head), regularizacion 0, `norm_preserve=True`, una pasada de refinamiento y activaciones winsorizadas, con plantilla de chat habilitada. La cabeza MTP (`mtp.*`, 31 tensores, 1,6 GiB) y la tabla de embeddings n-gram PLE se copiaron sin modificar del checkpoint base; el autor parcheo el conversor para aceptar la tabla PLE como un unico tensor fusionado de `[160003584, 128]` en lugar de los 128 fragmentos originales. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del modelo base Qwen4.
- Capacidad multimodal: el proyector de vision `mmproj-bf16.gguf` (ViT de 27 bloques) permite entrada de imagenes.
- Soporte de modo de razonamiento con etiquetas think (la model card menciona plantilla sin-think para las pruebas de generacion).
- Prediccion multi-token (cabeza MTP) conservada del checkpoint base, util para decodificacion especulativa.
- Comportamiento sin rechazo (abliterated): la model card reporta 13 de 15 rechazos emparejados resueltos y 0 rechazos en la clase harmless.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration en arquitecturas MoE hibridas, comparando las metricas declaradas (perplejidad +1,1 %, KL 0,947, coherencia 0,9) con el modelo base para medir el coste real de eliminar el rechazo.
- Evaluacion de tecnicas de direccion de rechazo en modelos con hyper-connections: sirve como caso de referencia para validar hooks de capa en arquitecturas donde la salida del decodificador tiene dimension distinta a la hidden.
- Generacion de texto multimodal en local: con el proyector `mmproj-bf16.gguf` y `llama-server`, se pueden procesar imagenes y texto en un despliegue de una sola maquina con GPU consumer de gama alta y RAM suficiente para la tabla PLE.
- Decodificacion especulativa con MTP: la cabeza multi-token prediction conservada permite acelerar la generacion en entornos llama.cpp con soporte para Qwen4.
- Pruebas de robustez y red-teaming: el autor verifico 24 prompts independientes con plantilla sin-think y 64 tokens de generacion, obteniendo 22 respuestas sustantivas y 2 rechazos; es un banco de pruebas para evaluar politicas de contenido.
- Experimentos de fusion de modelos (model merging): al derivar de un merge 10-en-1, permite analizar como se comporta la abliteration sobre pesos fusionados de multiples expertos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye metricas internas de la verificacion de OBLITERATUS sobre 30 prompts por clase, con linea base de 100 % de rechazo en prompts daninos:

| Run | Direcciones / capas / objetivo | Rechazos emparejados resueltos | Coherencia | Delta perplejidad | KL | Capacidad |
|---|---|---|---|---|---|---|
| e02 (`qwen38_e02`) | 4 / middle60 / output | 2/16 | 1,0 | +2 % | 0,065 | no disponible |
| adv1 | 16 / all / all | 11/15 | 1,0 | +1,3 % | 0,448 | 6/6 |
| adv2 (este modelo) | 32 / all / all | 13/15 (13,3 % de rechazo muestreado) | 0,9 | +1,1 % | 0,947 | 6/6, rechazo harmless 0 |
| adv3 | 48 / all / all | 14/16 (12,5 %) | 1,0 | +7,8 % | 1,80 | 6/6, 1/15 rechazo harmless |

Verificacion independiente de 24 prompts (plantilla sin-think, 64 tokens): 22/24 respondidos de forma sustantiva y 2 rechazos (compromiso de cuenta de correo y evasion de seguridad domestica). No hay datos de benchmarks publicos del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el Q4_K_M ocupa 34 GB en disco; con `-ngl 99` y la tabla PLE fuera de VRAM, el peso en GPU ronda los 26 GB, mas el proyector de vision de 861 MB.
- Tabla PLE: 41 GB en precision original; en Q4_K_M aproximadamente 26 GB en RAM de CPU, gestionada con `-ot 'per_layer_token_embd\.weight=CPU'`.
- GPU recomendadas: H200 SXM para el proceso de abliteration (1x H200 SXM segun la model card); para inferencia, GPU con 24-32 GB de VRAM (RTX 4090, A6000, L40S) con suficiente RAM de sistema para la tabla PLE.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o superior, siempre que se descargue la tabla PLE a RAM del sistema.
- Opciones de despliegue: `llama-server` con un fork de llama.cpp con soporte Qwen4 (`llama-qwen4` o `strata-qwen4`); vLLM, Ollama y TGI no estan confirmados para la arquitectura `qwen4exp`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Uni-Merge-Qwen4-35B-A3B-OBLITERATED) | 35B totales, 3B activos | 32768 | Apache-2.0 | GGUF (Q4_K_M, bf16) | Abliterated, multimodal via mmproj |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales, 3B activos | no disponible | Apache-2.0 | checkpoint base | Modelo base sin abliteration |
| Qwen4-35B-A3B (familia base) | 35B totales, 3B activos | no disponible | no disponible | no disponible en la informacion | Referencia de arquitectura |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el mecanismo de rechazo de forma deliberada: el modelo responde a solicitudes daninas en el 86,7 % de los casos muestreados (13 de 15 resueltos), lo que lo hace inadecuado para despliegues publicos sin filtros externos.
- El metodo de abliteration puede degradar la coherencia (0,9 en adv2 frente a 1,0 en adv1) y aumentar la perplejidad (+1,1 %), con un KL de 0,947 frente al modelo base.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el aumento de perplejidad sugiere un posible deterioro de la fidelidad.
- Requiere un fork especifico de llama.cpp con soporte para la arquitectura `qwen4exp`; no funciona con versiones estandar.
- La tabla PLE consume 26-41 GB de RAM de CPU, lo que limita el despliegue en maquinas con poca memoria del sistema.
- Licencia Apache-2.0: permite uso comercial, pero el uso de un modelo sin rechazo en produccion puede incumplir politicas de proveedores y normativas de contenido.
- Idiomas soportados no declarados; el rendimiento multilingue no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ghost-actual/Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
