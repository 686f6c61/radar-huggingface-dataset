# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21

## Resumen

Este repositorio contiene un checkpoint experimental derivado de Qwen3-30B-A3B, la arquitectura MoE (mixture of experts) de 30.532.122.624 parametros de Qwen, entrenado por el usuario `mseo3` en el contexto de un proceso de aprendizaje por refuerzo centrado en el formato de planificacion ("planfmt"). El modelo parte de un checkpoint fruto de un entrenamiento DPO con contraste de planes (`t30b_pcdpo_h256_s222_v2anc`, step 188) y aplica un paso adicional de RL con la receta denominada "teacher plan-swap point RL" (v12), optimizando la adherencia al plan forzado, la calidad de su ejecucion y la correccion del resultado final en problemas de matematicas.

La relevancia es limitada y muy experimental: se trata del paso global 21 de un entrenamiento con hiperparametros muy concretos (lr 5e-6, 32 puntos por paso, 8 muestras por punto, presupuesto de respuesta de 30.463 tokens, penalizacion KL de 0.001 al punto de inicio), documentado con un MANIFEST.md5 de integridad de archivos. No hay informacion publicada sobre licencia, idiomas, benchmarks ni cuantizaciones pregeneradas, y el repositorio ocupa 61,1 GB en safetensors en precision bf16.

El valor practico se encuentra en investigacion sobre RL para planificacion en modelos de razonamiento y en reproducir la cadena de experimentos del autor, no como sustituto listo para produccion de los Qwen3-30B-A3B oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (`qwen3_moe`), transformer con mezcla de expertos |
| Parametros totales | 30.532.122.624 (30,53 B) |
| Parametros activos | no disponible en la informacion proporcionada (la nomenclatura del base indica "A3B", cerca de 3 B activos) |
| Longitud de contexto | no disponible (el entrenamiento usa un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 61,1 GB |
| Version | step 21 global de RL plan-swap sobre `t30b_pcdpo_h256_s222_v2anc` step 188 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen3_moe` de Qwen3, una red trasformer con capas de mezcla de expertos y un total de 30.532.122.624 parametros. El checkpoint publicado es una casta directa a bf16 (`.to(bf16)`) de un guardado fp32 de verl, lo que explica el tamano de 61,1 GB del repositorio. No se documentan en la informacion disponible detalles adicionales sobre el numero de expertos, top-k de enrutamiento, datos de preentrenamiento, composicion del corpus ni innovaciones tecnicas propias de Qwen3.

El entrenamiento especifico es un paso de RL denominado "teacher plan-swap point RL" con la receta v12 del autor del estudiante. Se parte de un checkpoint DPO de contraste de planes (step 188), con optimizador reiniciado. Los datos son rollouts de entrenamiento DAPO-Math del propio teacher, con el plan forzado en tres modos: propio, SKIP o ALT (otro plan valido del mismo problema con las etiquetas METHOD / GOAL / NARROWER / WIDER); no se usan filas FOREIGN. Cada punto de entrenamiento consta de 8 muestras, de las cuales 2 de 8 alcanzaron a completarse dentro de un presupuesto de 30.463 tokens de respuesta. La recompensa combina: puntuacion del cuerpo del paso forzado (seguimiento del plan multiplicado por la etiqueta de fin de paso evaluada con un juez G1 con la enmienda OVER-line, con DONE=1, UNDER=0,5, OVER=0,5 y OFF=0), correccion del resultado final (terminacion mas respuesta en caja igual al ground truth de DAPO) sobre los tokens de continuacion, penalizacion por repeticion y una KL de 0,001 frente al checkpoint inicial. Se usan 32 puntos por paso y lr 5e-6, y se publica el paso global 21.

## Capacidades

- Generacion de texto autoregresiva en el dominio de matematicas, heredada de los rollouts DAPO-Math utilizados en el entrenamiento.
- Razonamiento multi-paso con formato de planificacion explicito: el modelo fue optimizado para seguir, omitir o adoptar un plan alternativo (METHOD / GOAL / NARROWER / WIDER) y etiquetar el fin de cada paso (DONE, UNDER, OVER, OFF).
- Modo "thinking": el identificador del repositorio incluye `thinking` y el entrenamiento puntua tokens de continuacion sobre razonamientos extensos (hasta 30.463 tokens por respuesta).
- Evaluacion de respuesta final en formato de caja (boxed), principal criterio de exito del RL.
- Soporte de tool calling / function calling, agentes multi-paso, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para planificacion: usar el checkpoint como punto de partida o de comparacion en experimentos de plan-swap, evaluando la adherencia al plan forzado y el ratio de respuestas terminadas dentro del presupuesto de 30.463 tokens.
- Replicacion del pipeline de entrenamiento: reconstruir el script de RL (verl, juez G1, enmienda OVER-line, composicion de recompensa) a partir de los hiperparametros documentados y verificar la reproducibilidad paso a paso hasta el step 21.
- Analisis de deriva respecto al checkpoint DPO: medir cuanto cambia el comportamiento del modelo en 21 pasos con lr 5e-6 frente al anchor `t30b_pcdpo_h256_s222_v2anc` step 188, gracias a la KL documentada de 0,001.
- Estudio de la etiquetacion de fin de paso: usar las cuatro clases DONE / UNDER / OVER / OFF para construir conjuntos de evaluacion de calidad de planes en tareas de matematicas derivadas de DAPO-Math.
- Comparacion de estrategias de planificacion: alimentar al modelo con planes propios, alternativos y la opcion SKIP para medir sensibilidad al formato de plan y detectar sesgos hacia un modo concreto.
- Base para destilacion: emplear el checkpoint como teacher en una pipeline de destilacion hacia modelos mas pequenos, dado que el repositorio ya se etiqueta como "teacher".
- No es un candidato recomendable para despliegue directo en atencion al cliente, generacion de codigo en produccion ni agentes de uso general, porque no hay evaluaciones publicadas fuera del dominio DAPO-Math ni datos de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. El unico dato de rendimiento documentado es operativo: en el punto de entrenamiento, 2 de 8 muestras alcanzaron a completarse dentro del presupuesto de 30.463 tokens de respuesta.

## Requisitos de hardware

- Pesos bf16: 30.532.122.624 parametros a 2 bytes por parametro suponen aproximadamente 61 GB de VRAM solo para los pesos, mas cache KV y activaciones del MoE.
- Inferencia en bf16: requiere multiples GPU de gran memoria; cabe en 2x A100 80 GB, 2x H100 80 GB, 1x H200 141 GB o configuraciones equivalentes con reparto por tensor.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en ninguna GPU de consumo en bf16; harian falta cuantizaciones (no publicadas en este repositorio) o descarga de cuantizaciones GGUF/AWQ del base Qwen3-30B-A3B, que no son equivalentes a este checkpoint.
- Opciones de despliegue: el formato safetensors y la arquitectura `qwen3_moe` permiten vLLM, TGI o SGLang con soporte MoE; llama.cpp y Ollama requeririan conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La peculiaridad del MoE (enrutamiento por token) y la ventana de entrenamiento de hasta 30.463 tokens hacen que la memoria de activaciones y la cache KV crezcan rapido con el contexto.
- Almacenamiento: 61,1 GB de repositorio mas activaciones y cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` | 30,53 B (MoE) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) | Checkpoint experimental de RL step 21 |
| Qwen3-30B-A3B (base oficial de Qwen) | ~30 B (MoE, ~3 B activos segun nomenclatura) | no disponible en esta ficha | a verificar en el repo oficial | Hugging Face, ampliamente usado | Referencia de la arquitectura; este checkpoint no documenta evaluaciones comparativas |
| Otros checkpoints de `mseo3` en la cadena de entrenamiento (e.g. `t30b_pcdpo_h256_s222_v2anc` step 188) | ~30 B (MoE) | no disponible | no disponible | Hugging Face | Anchor DPO del que parte este RL; relevante para comparar el efecto del plan-swap |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria; no hay benchmarks publicados en el repositorio.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; antes de cualquier despliegue hay que verificar la licencia del base Qwen3-30B-A3B y el estado legal del repo.
- Modelo altamente experimental: step 21 de un RL con datos y evaluador propios (juez G1, enmienda OVER-line), sin evaluacion independiente.
- Riesgo de alucinacion: no hay mediciones de exactitud fuera de DAPO-Math; el entrenamiento premia seguir un plan y acertar la respuesta en caja, no la fiabilidad general.
- Sesgo de dominio: los datos de entrenamiento son rollouts DAPO-Math exclusivamente, por lo que el comportamiento en codigo, dialogo, vision u otros idiomas no esta caracterizado.
- Idiomas: no declarados; no hay evidencia de capacidades multilingues.
- Presupuesto de respuesta largo (30.463 tokens) y solo 2 de 8 muestras completadas en el punto de entrenamiento: posible tendencia a respuestas muy largas o truncadas en contextos mas cortos.
- No se incluyen cuantizaciones; usarlo en consumer GPU exige cuantizar uno mismo y validar el impacto en el formato de plan.
- No es un reemplazo plug-and-play del Qwen3-30B-A3B oficial: las diferencias de comportamiento tras el RL no estan cuantificadas.
- El repositorio no incluye MANIFEST.md5 ni metadatos de tokenizer o configuracion mas alla de lo listado en Hub; hay que comprobar integridad y compatibilidad antes de cargarlo en vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Checkpoint base referenciado en la model card: `t30b_pcdpo_h256_s222_v2anc` step 188 (ruta local `/data/smh/tdpo/ckpt/t30b_pcdpo_h256_s222_v2anc/step_188`, no publicada como URL)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
