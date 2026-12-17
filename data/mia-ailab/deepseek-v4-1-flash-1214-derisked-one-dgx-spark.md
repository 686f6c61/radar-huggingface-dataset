# Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark es una cuantización adaptativa EXL3 (`mul1`) del modelo multimodal Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, publicada por Mia-AiLab. Se trata de un modelo MoE (mixture of experts) de 40 capas con backbone de texto ruteado a 1,55 bits por peso (bpw), un drafter especulativo DSpark de 3 capas MTP a 1,50 bpw y un encoder de visión nativo en BF16. El paquete completo ocupa 108,475 GiB repartidos en 88 shards de Safetensors, diseñado para caber en una única GPU NVIDIA DGX Spark (GB10) de 128 GB.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo MoE grande con contexto de 1M tokens, visión y decodificación especulativa sobre hardware de gama workstation (DGX Spark), manteniendo una fidelidad frente a los pesos FP8 de origen con una deriva de perplejidad del +0,70 % y una concordancia top-1 del 93,38 % en un panel de 123 conversaciones held-out. El modelo base está licenciado como MIT, lo que facilita su uso comercial y su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (deepseek_v41) con 40 capas MoE, vision encoder de 32 bloques y drafter especulativo DSpark de 3 capas MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (con KV cache compartida de 5 bits y 4 slots concurrentes) |
| Tipos de cuantizacion | EXL3 adaptativo (mul1): 1,55 bpw ruteado en texto, 1,50 bpw en drafter; INT8 y FP16 como modos de ejecucion; visión en BF16 nativo |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (EXL3, 88 shards, 192.495 tensores, 116.474.022.072 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantización EXL3 de precisión mixta adaptativa sobre el checkpoint FP8 `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8`. La arquitectura subyacente es un MoE de 40 capas con proyecciones densas, compartidas, indexer y de cabeza mantenidas en alta precisión, mientras que las proyecciones ruteadas se cuantizan a 1,549913 bpw. Adicionalmente incorpora un drafter especulativo DSpark de 3 capas MTP cuantizado a 1,50 bpw, y conserva el encoder de visión nativo en BF16 junto con el aligner, delimitadores de imagen y biases de enrutamiento de imagen en FP32 (40 en texto y 3 en MTP).

Un detalle técnico relevante es que las tablas Engram de embeddings FP8 (shards 47 y 48, capas 1 y 14, aproximadamente 188,83 GiB) se mantienen externas para no duplicar pesos. El runtime debe suministrarlas vía ruta externa o caché empaquetada compatible, verificándolas con `external_engram.sha256`. La cuantización se evaluó con KL de log-softmax FP32 sobre vocabulario completo (129.280 tokens) contra los pesos FP8 de origen, mostrando una deriva de perplejidad de solo +0,70 % en INT8 y +0,62 % en FP16 sobre 128.774 tokens puntuados, sin degradación apreciable en posiciones largas (drift +0,65 % en el rango 2.049-4.096).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento matemático y generación de código (evaluado en dominios de Mathematics y Code Generation).
- Edición de código y agentic coding (dominios Code Editing y Agentic Coding).
- Tool calling y function calling, incluyendo llamadas paralelas de herramientas (Parallel Tool Calls) y abstención de herramientas (Tool Abstention).
- Razonamiento multi-paso con herramientas (Multi-Step Tools).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) con encoder de visión nativo.
- Decodificación especulativa mediante drafter DSpark de 3 capas MTP.
- Contexto extendido de hasta 1M tokens con KV cache compartida de 5 bits y 4 slots concurrentes.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno en inglés y chino con contexto de hasta 1M tokens, lo que permite mantener historiales largos y referencias a interacciones previas sin truncar.
- Generación de código en producción: el dominio Code Generation presenta una concordancia top-1 del 95,27 % frente a los pesos FP8, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para generación y revisión de parches.
- Agentes de codificación autónomos: el dominio Agentic Coding alcanza un 97,70 % de top-1, adecuado para tareas de edición de repositorios con múltiples pasos y llamadas a herramientas.
- Asistentes con llamadas paralelas a APIs: el dominio Parallel Tool Calls obtiene un 97,98 % de top-1, útil para orquestar consultas simultáneas a servicios externos.
- Análisis de documentos con imágenes: el encoder de visión BF16 y el pipeline image-text-to-text permiten extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Razonamiento matemático asistido: el dominio Mathematics mantiene un 95,80 % de top-1 con deriva de perplejidad de +0,95 %, apto para tutores o verificadores de cálculos.
- Despliegue en hardware único de gama workstation: al caber en una DGX Spark de 128 GB, permite servir el modelo en entornos on-premise sin clúster multi-GPU.

## Benchmarks y rendimiento

Evaluación held-out de 123 conversaciones (268.575 tokens totales, 128.774 tokens de asistente puntuados, stride 4) contra los pesos FP8 de origen:

| Build | Payload | Modo | KL (nats) | Top-1 | PPL cuantizada (origen 2,3278) | Deriva PPL |
|---|---:|---|---:|---:|---:|---:|
| 1,55 bpw (esta release) | 108,5 GiB | INT8 | 0,04909 | 93,38 % | 2,3441 | +0,70 % |
| 1,55 bpw (esta release) | 108,5 GiB | FP16 | 0,04908 | 93,42 % | 2,3421 | +0,62 % |
| 2,5 bpw | 172 GiB | INT8 | 0,01488 | 96,37 % | 2,3199 | −0,34 % |
| 2,9 bpw | 199 GiB | INT8 | 0,01042 | 97,12 % | 2,3160 | −0,51 % |

Desglose por dominio (modo INT8):

| Dominio | Tokens puntuados | KL | Top-1 | PPL | Deriva |
|---|---:|---:|---:|---:|---:|
| Parallel Tool Calls | 6.797 | 0,01646 | 97,98 % | 1,4521 | +0,30 % |
| Code Generation | 22.724 | 0,01708 | 95,27 % | 2,5667 | −0,06 % |
| Single Tool Calls | 5.610 | 0,01905 | 97,34 % | 1,4765 | +0,49 % |
| Agentic Coding | 5.602 | 0,02185 | 97,70 % | 1,6104 | +0,17 % |
| Mathematics | 25.883 | 0,02341 | 95,80 % | 1,8972 | +0,95 % |
| Code Editing | 2.703 | 0,03404 | 97,74 % | 1,4126 | +0,88 % |
| General Chat | 10.943 | 0,06906 | 91,21 % | 3,0968 | +1,79 % |
| Multi-Step Tools | 14.387 | 0,07065 | 89,89 % | 2,8531 | +0,74 % |
| Short-Form Chat | 6.690 | 0,08277 | 90,18 % | 3,0214 | +1,11 % |
| Tool Abstention | 18.475 | 0,08850 | 89,71 % | 2,6619 | +0,70 % |
| Multi-Turn Chat | 8.960 | 0,10414 | 89,84 % | 3,2083 | +0,95 % |

Fidelidad por rango de posición (modo INT8):

| Rango de posición | Tokens puntuados | KL | Top-1 | Deriva PPL |
|---|---:|---:|---:|---:|
| 1 – 512 | 17.389 | 0,07980 | 91,64 % | +0,72 % |
| 513 – 2.048 | 61.754 | 0,04543 | 93,75 % | +0,74 % |
| 2.049 – 4.096 | 49.631 | 0,04286 | 93,53 % | +0,65 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 108,475 GiB de pesos (sin contar las tablas Engram externas de ~188,83 GiB), más la KV cache compartida de 5 bits para contexto de 1M tokens y 4 slots concurrentes.
- GPU recomendada: NVIDIA DGX Spark (GB10) de 128 GB, para la que está dimensionado el paquete.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: librería `exllamav3` (formato EXL3) con la receta TensorFold del repositorio `MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark`; es necesario configurar la ruta externa de las tablas Engram y verificar con `external_engram.sha256`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Payload | Modo | KL | Top-1 | Deriva PPL | Licencia |
|---|---:|---|---:|---:|---:|---|
| Esta release (1,55 bpw) | 108,5 GiB | INT8 | 0,04909 | 93,38 % | +0,70 % | MIT |
| EXL3 v3 2,5 bpw | 172 GiB | INT8 | 0,01488 | 96,37 % | −0,34 % | no disponible |
| EXL3 v3 2,9 bpw | 199 GiB | INT8 | 0,01042 | 97,12 % | −0,51 % | no disponible |
| Base FP8 | no disponible | FP8 | referencia | referencia | 0 % | no disponible |

La comparativa se limita a las variantes EXL3 de la misma serie publicadas por Mia-AiLab; no se dispone de datos de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,55 bpw introduce una deriva de perplejidad del +0,70 % y reduce la concordancia top-1 al 93,38 %; los dominios de chat general y multi-turno muestran la mayor degradación (KL 0,069-0,104, top-1 ~89-91 %).
- Las tablas Engram (~188,83 GiB) son externas y obligatorias; sin ellas el modelo no funciona correctamente. Hay que suministrarlas y verificar su integridad con `external_engram.sha256`.
- El modelo solo soporta inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluación se limita a la fidelidad frente a los pesos FP8 de origen.
- El checkpoint está dimensionado específicamente para una DGX Spark de 128 GB; desplegarlo en otras configuraciones requiere validación adicional.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.
- La licencia MIT del paquete de cuantización no necesariamente cubre los pesos del modelo base; conviene revisar la licencia de `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8` y de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante EXL3 2,5 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw
- Variante EXL3 2,9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Repositorio TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
