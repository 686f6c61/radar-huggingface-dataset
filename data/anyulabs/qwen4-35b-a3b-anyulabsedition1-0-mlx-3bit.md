# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen4-35B-A3B afinado por AnyuLabs, empaquetada especificamente para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto, razonamiento, codigo y uso de herramientas en ingles y chino.

AnyuLabs realiza un post-entrenamiento bilingue sobre el modelo original y publica una familia completa de cuantizaciones (BF16, GGUF, NVFP4, MLX-4bit, MLX-3bit y MLX-2bit para 24 GB). Esta variante concreta emplea una tecnica propia de cuantizacion por sensibilidad denominada MLX-KLC: preserva en 8 bits las capas criticas (control, atencion, routing y frontera) y reduce a 3 bits los expertos MoE enrutados y las capas PLE, logrando un peso de 25,85 GiB en disco con 3,99 bits por peso efectivos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en equipos Apple con memoria unificada a partir de 36 GB, un escenario historicamente reservado a modelos mucho mas pequenos. El modelo conserva la licencia Apache 2.0 del original, sin restricciones adicionales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas PLE |
| Parametros totales | 55.518.000.128 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | No disponible de forma explicita; validado al menos hasta 18.000 tokens en el suite del autor |
| Tipos de cuantizacion | MLX 3 bits con capas selectivas en 8 bits (MLX-KLC); familia completa: BF16, GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit-24GB |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (3,99 bpw efectivos, 25,85 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: de los 55.500 millones de parametros totales, solo alrededor de 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La arquitectura `qwen4_moe` incluye capas PLE (probablemente "Parallel Layer Experts" o similar, segun la nomenclatura del autor) que en esta cuantizacion se reducen a 3 bits.

AnyuLabs realiza un post-entrenamiento bilingue (ingles y chino) sobre el modelo original y despues aplica su pipeline de cuantizacion MLX-KLC. Esta tecnica asigna precision de forma diferenciada: las capas de control, atencion, routing y frontera se mantienen en 8 bits, mientras que los expertos MoE y las capas PLE se cuantizan a 3 bits. El resultado son 3,99 bits por peso efectivos con un impacto controlado en calidad. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo "thinking" configurable mediante el chat template (etiquetas think).
- Generacion de codigo y resolucion de problemas de programacion.
- Razonamiento matematico (validado en el suite del autor con 6/8 aciertos).
- Soporte de tool calling y function calling, segun los tags del modelo.
- Capacidad de agentes y razonamiento multi-paso.
- Recuperacion de informacion en contexto largo (validado con 6/6 en retrieval a 18K tokens).
- Generacion de JSON estructurado (5/6 en el suite del autor).
- Capacidades multilingues limitadas a ingles y chino.
- Vision no incluida en esta variante: para entrada multimodal hay que usar el BF16 Master o el GGUF con mmproj.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede integrarse en editores o terminales mediante el servidor compatible con OpenAI de `mlx_lm.server`, ofreciendo generacion de codigo y explicaciones sin enviar datos a la nube.
- Atencion al cliente bilingue ingles-chino: gestiona conversaciones multi-turno con contexto de hasta 18K tokens, suficiente para historiales de soporte y documentacion adjunta.
- Automatizacion de tareas con agentes: el soporte de tool calling y razonamiento multi-paso permite construir pipelines que consulten APIs, ejecuten comandos o encadenen llamadas a funciones.
- Procesamiento de documentos largos en local: la ventana de contexto validada a 18K tokens permite resumir contratos, informes o transcripciones sin salir del equipo.
- Generacion de JSON estructurado para integracion en backends: util para extraccion de datos, clasificacion o rellenado de formularios con salida parseable.
- Prototipado e investigacion en Apple Silicon: permite experimentar con un MoE de 35B en hardware de consumo (Mac Studio, MacBook Pro con 36 GB o mas), algo inviable con el modelo completo en BF16.
- Educacion y tutoria en programacion: el modo thinking permite explicar razonamientos paso a paso en ingles o chino.

## Benchmarks y rendimiento

El autor publica un suite deterministico de 30 items (no estandarizado) con los siguientes resultados:

| Prueba | Resultado |
|---|---|
| Total | 22/30 (73,3 %) |
| Codigo | 5/10 |
| Matematicas | 6/8 |
| Retrieval a 18K | 6/6 |
| JSON | 5/6 |
| Decodificacion | 58,99 tok/s |
| Prefill | 461,92 tok/s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 36 GB o mas; pico medido de 28,19 GiB a 18,3K de contexto y 27,99 GiB a 256 tokens.
- Espacio en disco: 25,85 GiB para los pesos.
- GPU compatibles: Apple GPU Family 9 / 10 (Metal / MLX), es decir, chips M2 Pro/Max/Ultra en adelante; no es compatible con CUDA ni ROCm.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por tratarse de formato MLX, no CUDA.
- Despliegue: `mlx-lm` (CLI y servidor compatible con OpenAI); requiere una version de `mlx-lm` con soporte para la arquitectura `qwen4_moe`.
- Rendimiento medido: 58,99 tok/s en decodificacion y 461,92 tok/s en prefill (hardware no especificado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | 55,5B totales / ~3B activos | MLX 3 bits (KLC) | Validado a 18K | Apache 2.0 | Apple Silicon |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | 55,5B totales / ~3B activos | MLX 4 bits | No disponible | Apache 2.0 | Apple Silicon |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 55,5B totales / ~3B activos | GGUF (varias) | No disponible | Apache 2.0 | CPU/GPU generica |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B totales / ~3B activos | BF16 | No disponible | Apache 2.0 | GPU con VRAM suficiente |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar la calidad frente al modelo BF16, especialmente en tareas de razonamiento complejo y codigo (5/10 en el suite del autor).
- Solo soporta ingles y chino; no hay capacidades multilingues mas alla de estos idiomas.
- No incluye vision en esta variante; para entrada multimodal hay que usar el BF16 Master o el GGUF con mmproj.
- Requiere hardware Apple Silicon con 36 GB o mas de memoria unificada; no es portable a CUDA ni a GPUs de consumo convencionales.
- Depende de una version de `mlx-lm` con soporte para `qwen4_moe`; versiones anteriores fallaran al cargar el modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado especificamente en la informacion disponible.
- No se han publicado evaluaciones de sesgos en la informacion disponible.
- El suite de benchmarks del autor (30 items) es reducido y no estandarizado; los resultados deben interpretarse con cautela.
- Licencia Apache 2.0 sin restricciones adicionales para uso comercial, heredada del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- BF16 Master: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
