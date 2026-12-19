# cglab-org/DeepSeek-V4.1-Flash-1214-REAP256-7dom-EXL3-3.07bpw

## Resumen

DeepSeek-V4.1-Flash-1214-REAP256-7dom-EXL3-3.07bpw es una variante experimental del modelo DeepSeek-V4.1-Flash-1214 publicada por cglab-org en la que se han aplicado dos transformaciones: una poda estructurada de expertos mediante REAP (Routing Expert Pruning) y una cuantizacion EXL3 a 3,07 bits por peso. El modelo base, desarrollado por DeepSeek, es un transformer de tipo Mixture-of-Experts (MoE) con 384 expertos enrutados; la variante REAP-256 elimina 256 de ellos (un 33 %), reduciendo el numero de parametros totales a aproximadamente 76.294 millones segun los metadatos del Hub.

La poda se ha ponderado por dominios para proteger capacidades criticas: un 25 % de peso en codigo, un 25 % en llamadas a herramientas (tool-calls), un 20 % en razonamiento (cadena de pensamiento), y el resto repartido entre ingles, portugues de Brasil, espanol y coreano. Segun la model card, el resultado conserva el 94,7 % de las llamadas a herramientas, el 94,1 % del razonamiento y el 93,3 % del codigo del modelo original, con una retencion del 91,5-92,3 % en espanol y portugues. La cuantizacion EXL3 se ha calibrado con 512 secuencias de 2048 tokens (75 % codigo/razonamiento/herramientas y 25 % multilingue) con EAQ y las tablas Engram activadas.

El modelo se marca explicitamente como "Interim Build — Under Evaluation", es decir, una compilacion intermedia en evaluacion interna en CG/lab, sin pipeline ni licencia declarados en el Hub. Su interes radica en que demuestra un flujo de compresion agresivo (poda de expertos + cuantizacion de 3,07 bpw) sobre un MoE de gran escala que, en teoria, permite ejecutar un modelo de decenas de miles de millones de parametros en hardware de consumo o en GPUs de gama media con formatos compatibles con CUDA, ROCm/Vulkan y Apple Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de DeepSeek-V4.1-Flash-1214; 384 expertos enrutados en el modelo base, 256 tras la poda REAP |
| Parametros totales | 76.294.545.234 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (v1.7.4, receta `sota40_engram_recipe.yaml`, 3,07 bits por peso, 0 two-bit / 0 half-bit) |
| Idiomas soportados | no disponibles (la calibracion incluye EN, PT-BR, ES y KO, pero no se declara lista oficial de idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (EXL3, compatible con `MultiLinear` en NVIDIA CUDA, AMD ROCm/Vulkan y Apple Metal) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 384 expertos enrutados. La variante REAP-256 aplica una poda uniforme de expertos con `K = 256`, eliminando un 33 % de los expertos enrutados y descartando por completo la torre de vision. La seleccion de expertos a eliminar se pondera por dominios de entrenamiento: 25 % codigo, 25 % llamadas a herramientas DSML, 20 % razonamiento CoT, 9 % ingles, 8 % portugues de Brasil, 7 % espanol y 6 % coreano. Segun la model card, esta ponderacion permite retener el 94,7 % de las llamadas a herramientas, el 94,1 % del razonamiento y el 93,3 % del codigo, con retenciones del 91,5-92,3 % en espanol y portugues.

La cuantizacion emplea EXL3 en su version 1.7.4 con la receta `sota40_engram_recipe.yaml`, a 3,07 bits por peso, sin pesos de dos bits ni de medio bit. La calibracion se realizo sobre 512 secuencias de 2048 tokens con una mezcla del 75 % codigo/razonamiento/herramientas y un 25 % multilingue, usando EAQ con `eps = 0.01` y las tablas Engram activadas en los rangos `[1, 14]`. Las tablas Engram deben emparejarse con los shards FP8 originales `model-00047/48-of-00048.safetensors` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento mediante cadena de pensamiento (CoT), con una retencion declarada del 94,1 % tras la poda.
- Generacion de codigo, con retencion declarada del 93,3 % del rendimiento original.
- Soporte de tool calling / function calling con el formato DSML, con retencion declarada del 94,7 %.
- Capacidades multilingues parciales: la calibracion y la ponderacion de poda cubren ingles, portugues de Brasil, espanol y coreano.
- Capacidades de agente y razonamiento multi-paso, derivadas del modelo base (no verificadas de forma independiente).
- Vision: no soportada; la torre de vision fue descartada durante la poda.
- Etiquetas think: el modelo base es compatible con modo de razonamiento explicito, aunque la model card no detalla el formato exacto en esta variante.

## Casos de uso

- Asistentes de codigo en produccion: el modelo conserva el 93,3 % del rendimiento de codigo del original y puede integrarse en pipelines de generacion y revision de codigo con la ventaja de una huella de memoria muy reducida (3,07 bpw).
- Agentes con llamadas a herramientas: el 94,7 % de retencion en tool-calls lo hace adecuado para orquestacion de funciones, consultas a APIs y flujos multi-paso donde el modelo decide que herramienta invocar.
- Razonamiento multi-paso en entornos con recursos limitados: la retencion del 94,1 % en CoT permite usar el modelo para analisis y planificacion en GPUs de gama media o en Apple Silicon via Metal.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la compatibilidad de EXL3 con CUDA, ROCm/Vulkan y Metal permite ejecutar el modelo en equipos con GPUs de consumo o en Macs con memoria unificada.
- Procesamiento multilingue en espanol y portugues: con retenciones del 91,5-92,3 % en estos idiomas, el modelo es util para tareas de generacion y resumen en mercados hispanohablante y brasileño.
- Evaluacion comparativa de tecnicas de compresion: como build experimental, sirve para estudiar el impacto de REAP y EXL3 sobre un MoE de gran escala antes de adoptar la tecnica en produccion.
- Prototipado rapido de agentes: al requerir menos VRAM que el modelo base, permite iterar en el diseno de agentes y prompts sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta porcentajes de retencion relativos al modelo base tras la poda (94,7 % tool-calls, 94,1 % reasoning, 93,3 % code, 91,5-92,3 % ES/PT-BR), sin cifras absolutas de MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 76.294 millones de parametros a 3,07 bits por peso, el peso de los pesos ronda los 29-30 GB, mas overhead de activaciones, KV cache y tablas Engram; se estima un minimo practico de 32-40 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o GPUs con 48 GB o mas para ejecucion comoda; en configuraciones con offload podria ejecutarse en GPUs de 24 GB con penalizacion de latencia.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas solo con offload parcial o cuantizacion adicional; en 32 GB (RTX 5090) o 48 GB (RTX 6000 Ada) de forma mas directa.
- Opciones de despliegue: el formato EXL3 con `MultiLinear` es compatible con NVIDIA CUDA, AMD ROCm/Vulkan y Apple Metal; no se declara soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-REAP256-7dom-EXL3-3.07bpw | 76.294 M | no disponible | EXL3 3,07 bpw | no disponible | Hugging Face (cglab-org) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | FP8 | no disponible | Hugging Face (deepseek-ai) |
| Otras variantes REAP/EXL3 del mismo base | no disponible | no disponible | EXL3 | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros activos, contexto, benchmarks o licencia. La unica comparacion directa posible es con el modelo base, del que esta variante deriva y del que se reportan los porcentajes de retencion mencionados.

## Limitaciones y advertencias

- Build experimental en evaluacion interna ("Interim Build — Under Evaluation"): no esta validado para produccion y puede contener regresiones no documentadas.
- La poda REAP elimina el 33 % de los expertos enrutados y descarta la vision; cualquier tarea que requiera entrada de imagenes no es posible.
- Las retenciones declaradas (94,7 % tool-calls, 94,1 % reasoning, 93,3 % code) son cifras del autor no verificadas de forma independiente y no equivalen a benchmarks absolutos.
- La cuantizacion a 3,07 bpw introduce perdida de precision que puede afectar a tareas sensibles a la exactitud numerica o a la fidelidad de formatos estructurados.
- Las tablas Engram requieren emparejarse con los shards FP8 originales `model-00047/48-of-00048.safetensors` del modelo base; un emparejamiento incorrecto puede degradar el rendimiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de cualquier despliegue productivo.
- Idiomas soportados no declarados oficialmente; la cobertura multilingue se infiere de la ponderacion de poda y calibracion (EN, PT-BR, ES, KO).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una variante podada y cuantizada, el riesgo puede ser igual o mayor que en el modelo base.
- Sin pipeline declarado en el Hub, lo que limita la integracion automatica con herramientas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-REAP256-7dom-EXL3-3.07bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Organizacion cglab-org: https://huggingface.co/cglab-org
- Organizacion deepseek-ai: https://huggingface.co/deepseek-ai
