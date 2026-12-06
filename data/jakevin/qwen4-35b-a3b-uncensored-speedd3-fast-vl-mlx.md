# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX es una distribucion cuantizada y modificada del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin en Hugging Face. Se trata de un modelo de lenguaje con capacidad de vision (image-text-to-text) de arquitectura Mixture of Experts (MoE), adaptado al framework MLX de Apple para su ejecucion en silicio de la compania (chips M-series). El modelo parte de la variante "abliterated" del autor, en la que se han reducido los rechazos de seguridad mediante una tecnica de abliteration con alpha=1.5 aplicada en la capa L20.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion mixta agresiva (Speed-D3) disenada para minimizar el ancho de banda de memoria por token, preservacion del codificador visual en BF16 sin cuantizar, y una reduccion deliberada de los mecanismos de rechazo. El resultado es un modelo de 55.964.573.296 parametros totales (activos 3B por token segun la nomenclatura A3B) que ocupa 27,62 GB en disco y esta pensado para inferencia local en hardware Apple.

El modelo declara licencia Apache-2.0 heredada de la familia Qwen4, aunque el autor lo etiqueta como "research use only" en la model card. Solo soporta ingles y chino de forma declarada. No incluye pesos MTP (multi-token prediction) y requiere una version especifica de mlx-lm (PR #2141) para el modo vision; la modalidad de solo texto funciona con mlx-lm estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes Gated DeltaNet, QSA (atención con indexer) y Hyper-Connections; vision tower acoplado |
| Parametros totales | 55.964.573.296 |
| Parametros activos | 3B por token (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados, DeltaNet, QSA, expertos compartidos), 6-bit (lm_head), 8-bit (Hyper-Connections, in_proj_a/b, embed_tokens), 2-bit (tabla n-gram PLE de 20B), BF16/F32 (routers, norms, conv1d, indexer QSA, vision encoder) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (etiquetado "research use only" por el autor) |
| Formato de pesos | safetensors (7 shards), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura combina un backbone MoE con innovaciones especificas de la familia Qwen4: capas Gated DeltaNet (una forma de atencion lineal/SSM hibrida), modulos QSA con indexer para atencion eficiente, y Hyper-Connections para el flujo de informacion entre capas. El modelo incluye una tabla n-gram PLE (probablemente "Prompt Lookup Embedding" o similar) de 20B parametros, cuantizada a 2 bits para reducir su huella de 11,52 GB a 6,40 GB. El vision tower consta de 333 tensores en BF16 (0,89 GB) y no ha sido cuantizado ni modificado por la abliteration.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La unica intervencion documentada es la abliteration: una proyeccion ortogonal aplicada en la capa L20 con alpha=1.5 sobre los pesos de lenguaje en BF16, que reduce la direccion de rechazo sin reentrenar. La cuantizacion Speed-D3 usa group_size=64 y mode=affine, con asignacion de bits por tipo de tensor segun su sensibilidad (mas bits en lm_head, embeddings y conexiones residuales; menos en expertos enrutados y la tabla PLE).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos y respuesta a instrucciones.
- Procesamiento de imagenes (image-text-to-text): descripcion, reconocimiento de formas y lectura de contenido visual, verificado por el autor con la cadena "QWEN4 VL OK".
- Capacidad de codigo y matematicas: no verificada explicitamente en la informacion, pero heredada del modelo base Qwen4-35B-A3B.
- Soporte de modo "thinking" (razonamiento extendido) mencionado en las pruebas del autor (spot-check con thinking off).
- Reduccion de rechazos de seguridad: 1 de 32 prompts (3,1%) de rechazo en pruebas de contenido danino con pesos de texto identicos.
- No se documenta soporte explicito de tool calling, function calling ni uso agentico en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4 base, util para analizar direcciones de rechazo y robustez de filtros.
- Procesamiento de documentos con imagenes en local: escaneres de facturas, capturas o diagramas en un Mac con chip M-series, usando el vision tower en BF16 y el backbone cuantizado para mantener la huella por debajo de 28 GB.
- Asistentes conversacionales bilingues en/zh sobre hardware Apple: despliegue en estaciones de trabajo Mac Studio o MacBook Pro con 32 GB o mas de memoria unificada, sin GPU dedicada.
- Prototipado rapido de pipelines multimodales: la integracion con mlx-lm permite iterar en Python sobre tareas de image-text-to-text sin necesidad de CUDA ni servicios en la nube.
- Evaluacion de tecnicas de cuantizacion mixta: el modelo sirve como caso de estudio de Speed-D3 (asignacion de bits por tensor) midiendo el impacto en perplejidad (7,7882 frente a referencia 7,2751) y en KL (0,176).
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse localmente en MLX, los datos no salen del dispositivo, adecuado para prototipos con material sensible en investigacion.
- Analisis de imagenes medicas o tecnicas con fines de investigacion: el vision tower sin cuantizar preserva mayor fidelidad numerica, aunque el autor restringe el uso a investigacion.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro (no comparables con benchmarks academicos estandar):

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText-2, chunks 0-19, c=512, 5.100 tokens) | 7,7882 (referencia 7,2751) |
| KL medio frente a referencia | 0,176094 |
| Same Top-1 | 83,35% |
| Prefill (512 tokens de texto) | 657,31 tok/s |
| Decode (128 tokens de texto) | 47,02 tok/s |
| Bytes activos por token (decode texto) | 2.232,6 MB |
| Carga estricta VL | 7,97 s |
| Prefill VL (232 tokens de prompt) | 444,86 tok/s |
| Decode VL | 58,35 tok/s |
| Memoria MLX pico (VL) | 28,548 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: al menos 32 GB para inferencia VL (pico medido de 28,548 GB en M4 Pro); 24 GB podria no ser suficiente para el modo vision.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No es compatible con CUDA ni ROCm de forma nativa.
- Cabe en consumer hardware Apple: si, en equipos con 32 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (version estandar para solo texto; PR #2141 para vision), `mlx_lm.generate` como CLI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en M4 Pro: decode de 47,02 tok/s en texto y 58,35 tok/s en VL; prefill de 657,31 tok/s en texto y 444,86 tok/s en VL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX (este) | 55,96B totales / 3B activos | no disponible | Apache-2.0 | safetensors MLX | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B (nomenclatura) | no disponible | Apache-2.0 | safetensors | Hugging Face oficial |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX (hermano texto) | 55,96B totales / 3B activos | no disponible | Apache-2.0 | safetensors MLX | Hugging Face |
| Jakevin/Qwen4-35B-A3B-uncensored-MLX (base del autor) | no disponible | no disponible | Apache-2.0 | safetensors MLX | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de la competencia (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": reduce deliberadamente los rechazos de seguridad (3,1% en el spot-check), lo que implica riesgo de generar contenido danino, ofensivo o ilegal. El autor lo etiqueta como "research use only".
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la cuantizacion agresiva (2-bit en la tabla PLE, 4-bit en expertos) puede incrementar la degradacion respecto al modelo base (perplejidad 7,7882 frente a 7,2751 de referencia).
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otras lenguas, por lo que su uso en produccion multilingue es arriesgado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en ventanas largas, y la tabla PLE de 20B podria influir en el manejo de contexto.
- Compatibilidad restringida: el modo vision requiere una PR no fusionada de mlx-lm (#2141); el modo texto funciona con mlx-lm estandar. No hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- Requiere hardware Apple Silicon con 32 GB o mas de memoria unificada; no desplegable en GPUs NVIDIA o AMD.
- La licencia Apache-2.0 permite uso comercial, pero el autor anade la restriccion "research use only" en la model card, lo que genera ambiguedad legal.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, sin auditoria externa y sin garantias de mantenimiento.
- No incluye pesos MTP (multi-token prediction), lo que puede limitar el rendimiento en decodificacion especulativa.
- El vision tower en BF16 no fue modificado por la abliteration, pero el backbone de lenguaje si, lo que puede producir respuestas inconsistentes entre modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Modelo hermano (solo texto): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Modelo base del autor: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm para vision: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
