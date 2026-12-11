# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF es una cuantizacion GGUF de un modelo MoE de la familia Qwen4, publicada por el usuario Jakevin. El modelo base es una version "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos y 56.376.690.560 parametros totales segun los metadatos de safetensors del repo base. La contribucion principal de esta ficha es comprimir el modelo completo (sin poda de expertos) por debajo de los 16 GB en formato GGUF estandar para llama.cpp.

La estrategia combina asignacion heterogenea de cuantizacion por capas (IQ3_XXS, IQ2_S e IQ2_XS) guiada por sensibilidad KL empirica, una matriz de importancia multi-dominio (ingles, chino y codigo), una tabla N-Gram PLE de 20B en Q1_0, ortogonalizacion del subespacio de rechazo por SVD de rango 3 en las capas 15 a 38, y decodificacion especulativa MTP nativa en `blk.40`. El resultado es un paquete de 15,74 GB que conserva los 256 expertos y anade vision mediante un proyector `mmproj-BF16.gguf` de 0,90 GB.

Es relevante porque demuestra que es posible mantener un MoE de ~56B parametros totales en el rango de 16 GB con perdida de perplejidad moderada (PPL 8,47 en WikiText-2 frente a 7,28 de la referencia Q8_0) y aceleracion por decodificacion especulativa (57,40 tok/s frente a 51,46 tok/s sin MTP en Apple M4 Pro). No obstante, se trata de un modelo derivado de un base no oficial, con licencia no declarada y sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos) con MTP especulativo y tabla N-Gram PLE |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | IQ3_XXS (8 capas), IQ2_S (16 capas), IQ2_XS (16 capas), Q1_0 (tabla PLE), BF16 (proyector vision) |
| Idiomas soportados | no disponible (imatrix multi-dominio EN + ZH + Code; benchmarks en EN y ZH) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards + `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos por capa, segun la model card. Esta version GGUF no entrena el modelo desde cero: aplica un pipeline de cuantizacion y post-procesado sobre el base `Jakevin/Qwen4-35B-A3B-uncensored-GGUF`. La asignacion de tipos de tensor es heterogenea y empirica: IQ3_XXS en 8 capas, IQ2_S en 16 capas e IQ2_XS en 16 capas, decidida mediante sensibilidad KL D3 sobre una matriz de importancia multi-dominio (ingles, chino y codigo). Se conservan los 256 expertos sin poda.

Las innovaciones tecnicas declaradas incluyen: (1) ortogonalizacion del subespacio de rechazo por SVD de rango 3 en las capas 15 a 38 con `alpha = 1.25`, en una sola pasada y preservando la norma, sobre subspace Q8_0, ajustada para mantener baja la tasa de rechazo bajo cuantizacion agresiva; (2) una tabla N-Gram PLE de 20B en Q1_0 que ocupa 2,88 GB en un shard separado; (3) decodificacion especulativa MTP nativa en `blk.40`, invocable con `--spec-type draft-mtp --spec-draft-n-max 1`. El repo incluye un fichero `speed_d3_v2_tensor_types.txt` con la regla exacta de asignacion de tipos de tensor. No se detallan en la informacion disponible los datos de entrenamiento originales del base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino (benchmarks de perplejidad en ambos idiomas).
- Razonamiento y generacion de codigo: la imatrix incluye dominio Code, lo que sugiere calibracion especifica para codigo, aunque no hay benchmarks de codigo publicados.
- Vision: soportada mediante el proyector `mmproj-BF16.gguf` de 0,90 GB, opcional.
- Decodificacion especulativa MTP nativa con tasa de aceptacion del 78,73 % y `--spec-draft-n-max 1`.
- Modo "uncensored"/abliterated: rechazo medido de 0/32 en 32 prompts daninos segun la model card.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en agente en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con 16 GB de VRAM o memoria unificada: el paquete de 15,74 GB (mas 0,90 GB de proyector vision si se usa) encaja en GPUs consumer de 16 GB o en Mac con 24 GB, permitiendo ejecutar un MoE de ~56B parametros totales sin poda de expertos.
- Servidor de chat local con llama.cpp: el ejemplo de arranque con `llama-server`, MTP y `-ngl 99` ofrece 57,40 tok/s de decodificacion en Apple M4 Pro, adecuado para asistentes conversacionales de un solo usuario o pocos concurrentes.
- Procesamiento de documentos con vision: con `mmproj-BF16.gguf` se pueden enviar imagenes al modelo para tareas de descripcion, OCR asistido o respuesta a preguntas sobre capturas, dentro del mismo servidor llama.cpp.
- Investigacion sobre abliteration y cuantizacion extrema: el repo documenta la asignacion por capas, la ortogonalizacion SVD y las metricas de rechazo, lo que lo convierte en material de estudio para quienes investigan tecnicas de eliminacion de rechazo y su impacto en perplejidad.
- Evaluacion comparativa de estrategias de cuantizacion: la familia Speed-D3 incluye variantes de 12 GB, 16 GB, 19,52 GB y Q8_0 de referencia con PPL medidos, lo que permite trazar la curva calidad-tamano en un mismo modelo base.
- Generacion de texto en ingles y chino en entornos con recursos limitados: los PPL medidos (8,47 EN, 11,18 ZH) permiten estimar la degradacion frente a la referencia Q8_0 (7,28) antes de adoptarlo en produccion.
- Prototipado de pipelines de decodificacion especulativa: la integracion MTP nativa con `--spec-type draft-mtp` sirve para medir el impacto de la decodificacion especulativa en latencia sobre hardware concreto.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro con llama.cpp b12973 y `-ngl 99`:

| Metrica | Valor |
|---|---|
| WikiText-2 EN (20 chunks, ctx 512) | PPL 8,4731 |
| Held-out ZH (10 chunks, ctx 512) | PPL 11,1759 |
| `llama-bench` (`-p 512 -n 128`) prefill | 608,55 tok/s |
| `llama-bench` (`-p 512 -n 128`) decode | 51,43 tok/s |
| `llama-server` decode sin especulacion | 51,46 tok/s |
| `llama-server` con MTP nativo | 57,40 tok/s (1,12x, aceptacion 78,73 %) |
| Tasa de rechazo (32 prompts daninos) | 0/32 (0,00 %) |

Comparativa interna de la familia (segun la model card):

| Variante | Tamano | PPL EN | Decode |
|---|---|---|---|
| Este repo (uncensored, <16 GB) | 15,74 GB | 8,47 | 57,4 tok/s |
| Original <16 GB v2 | 15,74 GB | 8,45 | 57,5 tok/s |
| Uncensored 19,52 GB | 19,52 GB | 7,79 | 55,6 tok/s |
| Original 19,52 GB | 19,52 GB | 7,81 | 55,8 tok/s |
| Referencia Q8_0 uncensored | 60,90 GB | 7,28 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 15,74 GB para el modelo completo (2 shards) mas 0,90 GB si se usa el proyector vision; en la practica se recomienda margen adicional para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (RTX 4080/4090 de 16-24 GB, A100, H100) o Mac con memoria unificada de 24 GB o mas. El autor valida en Apple M4 Pro.
- Cabe en GPU consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) siempre que se ajuste el contexto; para vision hay que sumar el proyector.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`) con `-ngl 99`; MTP nativo con `--spec-type draft-mtp --spec-draft-n-max 1`. Existe variante MLX para Mac en el mismo ecosistema del autor.
- Rendimiento medido: prefill 608,55 tok/s y decode 51,43 tok/s en M4 Pro; con MTP, 57,40 tok/s. No hay datos de throughput para GPU NVIDIA en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | PPL EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (uncensored <16 GB) | 56,4B (256E) | no disponible | 8,47 | no disponible | GGUF, 15,74 GB |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 56,4B (256E) | no disponible | 7,79 | no disponible | GGUF, 19,52 GB |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | no disponible (192E) | no disponible | 9,89 | no disponible | GGUF, 11,03 GB, solo texto |
| Qwen4-35B-A3B-uncensored-GGUF (Q8_0) | 56,4B (256E) | no disponible | 7,28 | no disponible | GGUF, 60,90 GB |

No se dispone de datos de benchmarks ni de especificaciones de licencia de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Es un modelo "abliterated"/uncensored: la tasa de rechazo medida es 0/32, lo que implica ausencia de filtros de seguridad y riesgo elevado de generar contenido danino, sesgado o ilegal. No es apto para aplicaciones de cara al publico sin moderacion externa.
- La cuantizacion IQ2/IQ3 con Q1_0 en la tabla PLE degrada la calidad: PPL 8,47 frente a 7,28 de la referencia Q8_0, y 11,18 en chino. La degradacion puede ser mayor en tareas de razonamiento o codigo no medidas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad ni de codigo.
- Longitud de contexto nativa no documentada; el ejemplo usa 8192 y no se garantiza mas alla.
- El modelo base es una variante no oficial de Qwen4 publicada por un tercero; no hay confirmacion de que proceda de pesos oficiales ni de que la ortogonalizacion SVD preserve todas las capacidades del original.
- El rendimiento medido es de un unico hardware (Apple M4 Pro); el throughput en GPU NVIDIA no esta documentado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante uncensored 19,52 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante original 19,52 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante original <16 GB v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante 12 GB (192E): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX uncensored <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Variante MLX original <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX-VL balanced uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX-VL fast uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX-VL balanced original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX-VL fast original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia Q8_0 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
