# flintglass/PrismTool-Clean-35B-A3B

## Resumen

PrismTool-Clean-35B-A3B es un ajuste fino de tipo MoE (mixture of experts) desarrollado por Flintglass Labs sobre el modelo base Qwen/Qwen3.6-35B-A3B. Con 35.951.822.704 parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), esta especializado en function calling, uso de herramientas y, de forma destacada, en la capacidad de abstenerse correctamente cuando una llamada a herramienta no es posible (parametros obligatorios ausentes o acciones no soportadas).

El modelo se entrena mediante GRPO (Group Relative Policy Optimization) con RLVR (Reinforcement Learning with Verifiable Rewards) y rango 32, usando exclusivamente el corpus sintetico propio flintglass/PrismTool-Clean-Corpus, con 5.000 tareas verificadas por esquema y por verificacion ciega. La propuesta de valor es la trazabilidad de licencia: todo el pipeline es Apache-2.0, sin datos de terceros, sin xLAM de Salesforce y sin fuentes gated o no comerciales.

Es relevante ahora porque cubre un nicho concreto en produccion de agentes: la fiabilidad en la decision de llamar o no llamar a una herramienta. Su mejora principal frente al modelo base se concentra en la abstencion (+6,63 puntos), manteniendo el rendimiento en llamadas a herramienta y alcanzando un 100% de JSON valido en la evaluacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, familia Qwen3.5/3.6 (tag qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); pesos originales en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3.6-35B-A3B, una red de mezcla de expertos con unos 36.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Sobre esa base, Flintglass aplica un ajuste fino con GRPO y RLVR de rango 32, es decir, aprendizaje por refuerzo con recompensas verificables en lugar de preferencias humanas (sin RLHF/DPO declarado).

El entrenamiento usa exclusivamente el corpus sintetico flintglass/PrismTool-Clean-Corpus, con 5.000 tareas de entrenamiento repartidas en cinco categorias: llamada unica, llamada paralela, desambiguacion con distractores, abstencion por parametro obligatorio ausente y abstencion por accion no soportada. El checkpoint seleccionado es el paso 40, elegido estrictamente sobre el conjunto de validacion (n = 500, exactitud de validacion del 100,00%). La evaluacion se realiza con decodificacion greedy identica entre base y ajustado (temperature=0.0, max_tokens=512, enable_thinking=False). El conjunto de test (n = 500) usa dominios disjuntos respecto a train y validacion, aunque comparte el mismo pipeline de generacion sintetica.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: llamadas unicas y llamadas paralelas a multiples herramientas.
- Desambiguacion entre herramientas con distractores similares.
- Abstencion controlada: el modelo decide no invocar una herramienta cuando falta un parametro obligatorio o la accion solicitada no esta soportada.
- Salida estructurada en JSON valido (100% en la evaluacion publicada).
- Razonamiento multi-paso orientado a agentes (tag agent).
- Entrenamiento con RLVR, orientado a recompensas verificables en tareas de herramienta.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: la evaluacion se realiza con enable_thinking=False; la model card menciona etiquetas think del modelo base, pero el ajuste se evalua sin ellas.

## Casos de uso

- Agentes de atencion al cliente con integracion de herramientas: el modelo decide que API invocar (consulta de pedido, cambio de direccion, reembolso) y se abstiene cuando faltan datos obligatorios, evitando llamadas erroneas que rompen flujos transaccionales.
- Orquestacion de pipelines con function calling en produccion: su alta tasa de JSON valido y su exactitud en llamadas a herramienta permiten integrarlo en sistemas que parsean la salida de forma automatica sin capas de reparacion.
- Enrutamiento de herramientas con distractores: en entornos con decenas de funciones registradas, el modelo desambigua entre herramientas similares, lo que reduce errores de seleccion en asistentes corporativos.
- Agentes de automatizacion de back-office: llamadas paralelas a varias APIs (consulta de stock, verificacion de credito, generacion de factura) en una sola respuesta, con verificacion de parametros antes de ejecutar.
- Guardarraíl de abstencion en asistentes con acciones sensibles: cuando una accion no esta soportada por el catalogo de herramientas, el modelo responde sin inventar llamadas, lo que es util en dominios regulados donde una accion no autorizada tiene coste legal.
- Evaluacion y generacion de datos sinteticos de tool use: el corpus y el modelo sirven como referencia para construir y validar pipelines de RLVR en tareas de function calling con licencia permisiva.
- Despliegue en entornos con requisitos estrictos de licencia: al ser 100% Apache-2.0 y sin datos de terceros, encaja en productos comerciales que no pueden usar datasets gated o no comerciales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre test sintetico disjunto (n = 500), decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Modo de evaluacion | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | Greedy identico | 96,80% | 99,06% | 92,82% | 99,80% | 100,1 |
| PrismTool-Clean-35B-A3B | Greedy identico | 99,20% | 99,06% | 99,45% | 100,00% | 103,2 |
| Delta vs base identico | — | +2,40 pts | 0,00 pts | +6,63 pts | +0,20 pts | +3,1 |

Baselines de referencia no ajustados (JSON guardados, API de OpenRouter, n = 500):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia OpenRouter) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia OpenRouter) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia OpenRouter) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia OpenRouter) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia OpenRouter) | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: las filas de referencia via OpenRouter se ejecutaron con reasoning.effort="low" y max_tokens=2800, mientras que las filas base y ajustada se ejecutaron en local sin thinking y con max_tokens=512, por lo que la comparacion entre ambas tablas no es estrictamente homogenea. Gemma-4-31B-IT genero el corpus y GPT-OSS-120B lo verifico de forma ciega. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: alrededor de 72 GB solo para pesos, mas overhead de KV cache y activaciones; requiere multiples GPU o una GPU de 80 GB con cuantizacion.
- Cuantizaciones GGUF disponibles (Q4_K_M, Q5_K_M, Q6_K): Q4_K_M reduce los pesos a aproximadamente 20-22 GB, lo que permite ejecucion en una sola GPU de 24 GB (RTX 4090, L40S) con contexto moderado; Q6_K se acerca a los 30 GB y exige 32 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; RTX 4090, RTX 5090 o L40S para cuantizaciones GGUF Q4/Q5.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) con cuantizacion Q4_K_M y contexto limitado; en configuraciones multi-GPU consumer es viable con Q6_K.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en servidor; al ser una arquitectura MoE de la familia Qwen, conviene verificar el soporte especifico del runtime para el modelo base.
- Latencia y throughput estimados: no disponibles. Al activar solo unos 3.000 millones de parametros por token, el coste de computo por token es notablemente inferior al de un modelo denso de 35B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Overall exact (test sintetico) | Licencia |
|---|---|---:|---|---:|---|
| PrismTool-Clean-35B-A3B | 35,95B totales / ~3B activos | no disponible | Function calling y abstencion (RLVR) | 99,20% | Apache-2.0 |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | no disponible | Generalista | 96,80% (greedy local) | Apache-2.0 |
| Qwen3.8-27B | 27B | no disponible | Generalista | 98,00% (OpenRouter) | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Generalista | 95,80% (OpenRouter) | no disponible |
| GPT-OSS-120B | 120B | no disponible | Generalista | 98,80% (OpenRouter) | no disponible |

La comparacion con los baselines de OpenRouter no es homogenea en configuracion de decodificacion, por lo que debe interpretarse con cautela. Frente a su modelo base, la mejora se concentra en abstencion (+6,63 puntos) y JSON valido (+0,20 puntos), sin cambios en tool call exact.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La evaluacion se realiza sobre un test sintetico generado por el mismo pipeline que el corpus de entrenamiento, aunque con dominios disjuntos; el rendimiento en dominios reales puede diferir.
- El corpus de entrenamiento es enteramente sintetico (5.000 tareas), lo que limita la diversidad de esquemas y herramientas respecto a datos reales.
- La comparacion con baselines de OpenRouter usa configuraciones de decodificacion distintas (reasoning.effort, max_tokens), por lo que las cifras no son directamente equiparables.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificarla en la model card del modelo base antes de desplegar en produccion.
- El modelo esta optimizado para tool use y abstencion; su rendimiento en generacion abierta, codigo o matematicas no se ha evaluado y podria degradarse respecto al base.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B y de las herramientas de despliegue empleadas.
- Riesgo de sobreajuste al formato de herramientas del corpus: esquemas muy distintos a los vistos en entrenamiento pueden provocar llamadas mal formadas o abstenciones incorrectas.
- El checkpoint se selecciono sobre validacion con exactitud del 100%, lo que puede indicar un conjunto de validacion poco exigente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTool-Clean-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTool-Clean-35B-A3B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
