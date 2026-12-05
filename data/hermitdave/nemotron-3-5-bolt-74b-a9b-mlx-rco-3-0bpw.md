# hermitdave/Nemotron-3.5-Bolt-74B-A9B-MLX-RCO-3.0bpw

## Resumen

Nemotron-3.5-Bolt-74B-A9B-MLX-RCO-3.0bpw es una cuantizacion en formato MLX del modelo NVIDIA Nemotron-3.5 Bolt 74B-A9B, un transformer hibrido de tipo MoE desarrollado por NVIDIA. El checkpoint original cuenta con 74.330 millones de parametros totales y aproximadamente 9.000 millones activos por token, lo que lo situa en la categoria de modelos grandes con coste de inferencia contenido. Esta version concreta la ha preparado Hermit Dave para ejecucion en Apple Silicon mediante MLX, aplicando una asignacion de precision mixta con el algoritmo RCO (rate-constrained optimization) de ISTA-DASLab.

El interes de esta ficha reside en que permite ejecutar un modelo de 74B en un equipo de 64 GB de memoria unificada, algo inviable con el checkpoint BF16 original de 149,8 GB. La cuantizacion resultante ocupa 31,41 GB en disco con un bpw efectivo de 3,381, y ha sido validada contra un teacher BF16 con perplexity de 7,8023 en WikiText-2. Es, por tanto, una pieza relevante para quien quiera evaluar modelos de NVIDIA de gran tamano en hardware de consumo Apple sin renunciar a una calidad razonable.

La arquitectura combina capas Mamba, capas MoE y capas de atencion completa en una proporcion de 40/40/8 sobre 88 bloques, con un vocabulario de 131.072 tokens y un tamano oculto de 4.096. La model card advierte de que esta version descarta las torres de vision y audio presentes en el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 40 bloques Mamba + 40 bloques MoE + 8 bloques de atencion completa (model_type: nemotron_h_puzzle) |
| Parametros totales | 74.042.720.768 (74,04 B) |
| Parametros activos | ~9 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, group size 64, escalas y sesgos en bfloat16; mezcla de 2, 3, 4, 6 y 8 bits segun modulo; bpw efectivo 3,381 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en el repo; la model card remite a la licencia upstream (OpenMDW-1.1) |
| Formato de pesos | safetensors en formato MLX (repo de 31,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con 88 bloques: 40 capas Mamba (state space model), 40 capas MoE y 8 capas de atencion completa. El tamano oculto es de 4.096 y el vocabulario de 131.072 tokens. Cada capa MoE contiene entre 240 y 496 expertos enrutados de forma heterogenea, mas un experto compartido, con proyecciones latentes (`fc1_latent_proj` / `fc2_latent_proj`) que reducen el coste de los expertos. El checkpoint no incluye cabeza MTP (NextN). El modelo upstream es un wrapper omni con torres de vision y audio, pero esta conversion MLX solo carga el backbone de lenguaje porque `nemotron_h` no tiene contrapartida para esas torres.

Sobre el entrenamiento del modelo original no se proporciona informacion en la model card (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo que si se detalla es el proceso de cuantizacion: RCO, un asignador de precision mixta con restriccion exacta de bits por peso, que distribuye el presupuesto de bits segun el error de reconstruccion medido por tensor. La calibracion se realizo con un imatrix construido especificamente para este checkpoint (27.921 tensores, 1,05 M de tokens de FineWeb-Edu). La asignacion resultante es: expertos enrutados a 2 bits (30) y 3 bits (50); experto compartido a 4 bits (69) y 6 bits (11); MoE latente a 6 bits (58) y 8 bits (22); Mamba in/out a 4 bits (80); atencion completa q/o a 4 y 6 bits, y k/v a 8 bits. Se mantienen en BF16 embeddings, cabeza de salida, normas, puertas del router y los 40 tensores `gate_proj` (por un bug de coincidencia de prefijos en el pipeline, corregido en versiones posteriores de `rco-mlx`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU, ARC, HellaSwag y Winogrande).
- Procesamiento de contexto largo gracias a la combinacion de capas Mamba y atencion completa (longitud exacta no disponible).
- Inferencia eficiente en Apple Silicon mediante MLX, con carga de anchos de bits por modulo desde `config.json["quantization"]`.
- No soporta vision ni audio en esta conversion: las torres correspondientes del modelo upstream se han descartado.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni capacidades de agente multi-paso.
- Multilingue: limitado a ingles segun los metadatos del repo.

## Casos de uso

- Evaluacion de modelos NVIDIA de gran tamano en hardware Apple: permite probar un 74B en un Mac con 64 GB de memoria unificada, algo imposible con el BF16 de 149,8 GB, usando `mlx_lm generate` o la API de Python de `mlx-lm`.
- Prototipado de asistentes conversacionales en local: el modelo mantiene calidad aceptable (perplexity 7,80 frente a 6,21 del teacher BF16) y responde en ingles, adecuado para demos y pruebas de concepto sin GPU dedicada.
- Investigacion sobre cuantizacion: sirve como caso de estudio de asignacion RCO con precision mixta por modulo, con metricas de KL y acuerdo top-1 publicadas frente a alternativas de calibracion.
- Generacion de texto offline y privada: al ejecutarse integramente en el equipo, es apto para entornos donde no se permite enviar datos a la nube.
- Benchmarking de pipelines MLX: util para comparar el rendimiento de `nemotron_h_puzzle` frente a otros modelos en la misma pila (Flint, LFM2.5, Qwen3.6) y validar forks de `mlx-lm`.
- Educacion y divulgacion: permite mostrar en un portatil Apple como funciona un MoE hibrido con capas Mamba y atencion completa, sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Validacion sobre WikiText-2 test (256 x 512 = 130.816 tokens) frente a un teacher BF16 con perplexity 6,2092 en las mismas filas:

| Metrica | Esta cuantizacion | AtomicChat imatrix | Build anterior (calibracion ajena) |
|---|---|---|---|
| Perplexity (menor mejor) | 7,8023 ± 0,0549 | 7,7602 ± 0,0550 | 8,6890 ± 0,0624 |
| Media zero-shot (5 x 400) | 0,6270 | 0,6275 | 0,5935 |
| KL(ref ‖ quant) | 0,2729 | 0,2449 | 0,4396 |
| Acuerdo top-1 | 78,3 % | 79,6 % | 72,7 % |

Zero-shot por tarea:

| Tarea | Esta cuantizacion | AtomicChat | Build anterior |
|---|---|---|---|
| arc_challenge | 0,5875 | 0,5825 | 0,5525 |
| arc_easy | 0,8550 | 0,8275 | 0,8100 |
| hellaswag | 0,5025 | 0,5025 | 0,5025 |
| winogrande | 0,6200 | 0,6425 | 0,5700 |
| mmlu | 0,5700 | 0,5825 | 0,5325 |

No se han publicado resultados de benchmarks del modelo base completo (MMLU oficial, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 31,41 GB en disco; para inferencia en MLX se necesita memoria unificada suficiente para pesos mas cache KV y activaciones. Validado en un Mac con 64 GB (M3 Max).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M3 Max, M4 Max, M2 Ultra). No es compatible con CUDA de forma nativa en este formato.
- Cabe en GPU de consumo Apple de gama alta; no cabe en GPUs de consumo NVIDIA de 24 GB en este formato MLX sin conversion adicional.
- Despliegue: `mlx-lm` con soporte para `nemotron_h_puzzle` (fork `feat/nemotron-h-puzzle-support` o build que lo registre). No funciona con `mlx-lm` upstream estandar. Para CUDA habria que usar el checkpoint BF16 original con vLLM o TGI, con requisitos muy superiores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B-MLX-RCO-3.0bpw (esta ficha) | 74,04 B | ~9 B | no disponible | no disponible (upstream OpenMDW-1.1) | MLX, Apple Silicon |
| Nemotron-3.5-Bolt-74B-A9B-BF16 (upstream) | 74,33 B | ~9 B | no disponible | OpenMDW-1.1 | safetensors BF16, 149,8 GB |
| Cuantizaciones AtomicChat del mismo modelo | 74,33 B | ~9 B | no disponible | segun upstream | MLX, calibracion alternativa |
| Build anterior de Hermit Dave (calibracion ajena) | 74,33 B | ~9 B | no disponible | segun upstream | MLX, calidad inferior |

No se dispone de datos de benchmarks del modelo base frente a alternativas de otros fabricantes (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: los metadatos declaran `en` como unico idioma; el uso en castellano no esta soportado oficialmente.
- Sin vision ni audio: las torres del modelo upstream se han eliminado en esta conversion.
- Sin cabeza MTP (NextN): no se puede usar decodificacion especulativa con esa cabeza.
- Requiere un build no estandar de `mlx-lm` (`nemotron_h_puzzle` no esta en upstream); con `mlx-lm` estandar la carga falla.
- Bug conocido en el pipeline: los 40 tensores `gate_proj` quedaron en BF16, lo que eleva el tamano y el bpw efectivo por encima del nominal (3,381 frente al objetivo de 3,0). No degrada la calidad, pero desperdicia espacio.
- Perplexity de 7,80 frente a 6,21 del teacher BF16: hay una perdida medible de calidad respecto al modelo completo, con acuerdo top-1 del 78,3 %.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: no disponible en el repo de esta conversion; la model card remite a la licencia upstream (OpenMDW-1.1), que conviene verificar antes de uso comercial.
- Validacion limitada: solo WikiText-2 y cinco tareas zero-shot con 400 ejemplos cada una; no hay evaluacion en codigo, matematicas ni tareas de agente.
- Modelo con 188 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Nemotron-3.5-Bolt-74B-A9B-MLX-RCO-3.0bpw
- Modelo base upstream: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Dataset imatrix de calibracion: https://huggingface.co/datasets/hermitdave/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-imatrix
- Repositorio RCO (ISTA-DASLab): https://github.com/ISTA-DASLab/RCO
