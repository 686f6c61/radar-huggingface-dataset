# forlayo/Qwen4-35B-A3B-NVFP4-Dense-MXFP8-Head

## Resumen

Qwen4-35B-A3B-NVFP4-Dense-MXFP8-Head (denominado internamente `Q2-full`) es una derivacion cuantizada post-entrenamiento del modelo multimodal Qwen4-35B-A3B de Qwen, construida a partir del checkpoint intermedio RadixArk/Qwen4-35B-A3B-NVFP4. El autor, forlayo, aplica una cuantizacion mixta sobre las proyecciones densas en BF16 que el checkpoint original dejaba sin cuantizar, incluyendo las hyper-connections y el `lm_head`, mientras preserva intactos los expertos MoE enrutados, las tablas PLE en FP8, los embeddings, las normas, la cabeza MTP y la torre de vision.

El objetivo es reducir el peso en disco y el ancho de banda de memoria sin degradar la precision: los expertos enrutados siguen en NVFP4 y las hyper-connections y la cabeza de salida pasan a MXFP8 con grupo 32, manteniendo el rango dinamico del residual mixing y una proyeccion de logits de alta precision. El resultado es un repositorio de 48,6 GB con 59.096.312.467 parametros reales en safetensors, lo que sugiere que el nombre "35B-A3B" del modelo base no refleja el conteo total de parametros del checkpoint cuantizado.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta aplicada a un MoE multimodal con atencion hibrida (GDN y self-attention); por otro, sirve como referencia practica para desplegar modelos de gran contexto (hasta 1.048.576 tokens) en hardware de gama alta para workstation, como el NVIDIA DGX Spark GB10. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (GDN + self-attention), hyper-connections y cabeza MTP |
| Parametros totales | 59.096.312.467 (segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens (medido en DGX Spark GB10) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, proyecciones GDN/attention, shared expert), MXFP8 (hyper-connections, lm_head), FP8 (tablas PLE), BF16/F32 (router gates, normas, embeddings, conv1d, MTP, torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `quant-dense.safetensors` de 1,68 GB con 1.446 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con atencion hibrida: combina capas de atencion lineal GDN (Gated DeltaNet, segun la nomenclatura `linear_attn.*` del checkpoint) con capas de self-attention clasica, e incorpora hyper-connections para la mezcla de residuales y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El pipeline es image-text-to-text, por lo que incluye una torre de vision que se mantiene en BF16 en esta derivacion.

Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre el checkpoint RadixArk/Qwen4-35B-A3B-NVFP4. Los expertos MoE enrutados y las proyecciones de atencion ya venian en NVFP4 con grupo 16 y se dejan sin tocar. Las proyecciones densas restantes, las hyper-connections y el `lm_head` se cuantizan con ModelOpt: las primeras en NVFP4 con grupo 16 y escala compartida por grupo cosido (`in_proj_{qkv,z,b,a}`, `{q,k,v,indexer}`), y las hyper-connections y la cabeza de salida en MXFP8 con grupo 32 y escala UE8M0. El script exacto de cuantizacion se incluye en el repositorio como `quantize_qwen4_dense.py`. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), con torre de vision intacta en BF16.
- Razonamiento de multiples pasos y decodificacion especulativa mediante la cabeza MTP preservada.
- Capacidades de codigo: la model card reporta una suite de coding accuracy de 6 casos con decodificacion greedy.
- Recuperacion de informacion en contextos largos ("needles" a 172K tokens, 3/3 en la evaluacion del autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir contratos, informes o manuales de cientos de miles de tokens junto con figuras y tablas, gracias a la ventana de 1.048.576 tokens y a la torre de vision preservada.
- Asistencia de codigo en repositorios grandes: la ventana de contexto permite cargar arboles de proyecto completos y la cabeza MTP acelera la generacion; la suite de coding accuracy del autor (5/6) sirve como referencia de calidad.
- Despliegue en workstation con DGX Spark: el formato NVFP4/MXFP8 esta pensado para GPUs Blackwell (sm_121a), con throughput medido de 112,94 tok/s en TP=2 y 210,14 tok/s agregados en c4.
- Servicio de inferencia de alta concurrencia: la configuracion DP=2 DFlash2 con 4 KV de 1M alcanza 234-246 tok/s en c4 y 260-283 tok/s en c8, adecuada para servir varios usuarios con contextos largos.
- Recuperacion aumentada sobre corpus masivos: la evaluacion de needles a 172K sugiere uso en RAG con contexto de decenas o cientos de miles de tokens sin trocear en exceso.
- Investigacion en cuantizacion: el repositorio incluye el script `quantize_qwen4_dense.py` y el desglose por componente, lo que permite reproducir y comparar estrategias NVFP4 frente a MXFP8 en un MoE multimodal.
- Evaluacion de modelos multimodales en local: al ser Apache 2.0 y caber en 48,6 GB de pesos, permite experimentar con un MoE multimodal de gran contexto en hardware de una o dos estaciones DGX Spark.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA DGX Spark GB10 `sm_121a` con TensorFold (`flashnext` CUDA engine):

| Prueba | Resultado |
|---|---|
| Coding accuracy (suite 1536 tokens, greedy t=0) | 5/6 (83,3 %), igual que el baseline BF16-dense de RadixArk |
| Long-context needles (172K) | 3/3 |
| 2x DGX Spark TP=2 RoCE MTP, c1 mediana | 112,94 tok/s (pico 127,3) |
| 2x DGX Spark TP=2 RoCE MTP, c4 agregado | 210,14 tok/s |
| 2x DGX Spark TP=2 RoCE MTP, prefill | 3.820 tok/s |
| 2x DGX Spark DP=2 DFlash2 (4x 1M KV), c1 mediana | 97,58 tok/s (pico 141,4) |
| 2x DGX Spark DP=2 DFlash2, c4 | 234-246 tok/s |
| 2x DGX Spark DP=2 DFlash2, c8 | 260-283 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 48,6 GB en disco; en inferencia hay que sumar cache KV para contextos largos. Con 1M de tokens de contexto la cache KV es el factor dominante y exige configuraciones multi-GPU o DFlash2.
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121a) es la plataforma validada por el autor; se espera compatibilidad con GPUs Blackwell que soporten NVFP4 y MXFP8. Otras GPUs (A100, H100, RTX 4090) no estan validadas en la informacion disponible.
- Cabe en consumer GPU: no disponible; el tamano de pesos (48,6 GB) supera la VRAM de una RTX 4090 (24 GB) en una sola unidad.
- Opciones de despliegue: TensorFold (`flashnext` CUDA engine) es el runtime usado en las mediciones; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 112,94 tok/s en c1 (TP=2 MTP) y 97,58 tok/s en c1 (DP=2 DFlash2); prefill de 3.820 tok/s en TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense-MXFP8-Head (este) | 59.096.312.467 (safetensors) | 1.048.576 | NVFP4 + MXFP8 + FP8 | Apache 2.0 | Hugging Face, 0 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 (expertos y atencion) | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 (original) | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos entre estas tres variantes mas alla de la afirmacion del autor de que la coding accuracy iguala al baseline BF16-dense de RadixArk.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de la calidad de la cuantizacion.
- Los benchmarks publicados son escasos (6 casos de coding, 3 needles) y estan medidos por el propio autor en un unico hardware (DGX Spark GB10); no sustituyen a evaluaciones estandar como MMLU o HumanEval.
- El conteo real de parametros (59.096.312.467) no coincide con la denominacion "35B-A3B" del modelo base; conviene verificar el conteo de parametros activos antes de planificar capacidad.
- La cuantizacion NVFP4/MXFP8 puede introducir degradacion en tareas sensibles a la precision numerica; el autor solo reporta paridad en coding y needles.
- Soporte de tool calling, capacidades multilingues y composicion del entrenamiento no estan documentados.
- Dependencia de un runtime especifico (TensorFold `flashnext` con PRs #6554 y #6555); no se confirma compatibilidad con vLLM, llama.cpp u otros motores.
- El contexto de 1M tokens exige cache KV muy grande; el despliegue realista requiere configuraciones multi-GPU (TP=2 o DP=2 con DFlash2).
- Licencia Apache 2.0 permite uso comercial, pero al ser una derivacion conviene revisar las condiciones del modelo base Qwen4-35B-A3B y del checkpoint RadixArk.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/forlayo/Qwen4-35B-A3B-NVFP4-Dense-MXFP8-Head
- Modelo base intermedio: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/forlayo
- Sitio del autor: https://ialocal.eu
