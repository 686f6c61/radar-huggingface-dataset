# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada en ancho de banda de los pesos oficiales en BF16, pensada para ejecucion local eficiente sobre silicio Apple (MLX) en equipos con memoria unificada. El resultado ocupa 29,61 GB en disco y reduce el coste por token decodificado manteniendo una perplejidad cercana a la referencia Q8_0.

La relevancia de esta ficha reside en su receta de cuantizacion selectiva: aplica 4 bits a los expertos enrutados y compartidos, 6 bits a las proyecciones de atencion y a `lm_head`, 8 bits a las capas de conexion hiper- y a los embeddings, y 3 bits a la tabla n-gram PLE de 20B parametros. Es un ejemplo practico de como repartir el presupuesto de bits por capa para preservar calidad sin disparar el tamano del checkpoint.

El modelo base es un MoE de la familia Qwen4 con 55.518.002.048 parametros totales segun los safetensors del repo, aunque la nomenclatura "35B-A3B" sugiere 35B totales y 3B activos; la discrepancia no queda aclarada en la informacion disponible. El contexto maximo, los datos de entrenamiento y los benchmarks del modelo base no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, QSA (atencion), Hyper-Connections y tabla n-gram PLE |
| Parametros totales | 55.518.002.048 (safetensors); la nomenclatura del base indica 35B |
| Parametros activos | 3B (segun nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible (smoke test verificado con decodificacion >2048 tokens) |
| Tipos de cuantizacion | Mixta: 3, 4, 6 y 8 bits (group_size=64, mode=affine) mas BF16/F32 en routers, norms, conv1d e indexer QSA |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 29,6 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen4-35B-A3B oficial, no un fine-tuning con datos nuevos. La arquitectura del base combina capas MoE con expertos enrutados y compartidos, mecanismos Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a/b` y `out_proj`), atencion QSA con su indexer, Hyper-Connections (`hc_*`) y una tabla n-gram PLE de 20B parametros. La receta Speed-D3 asigna bits de forma diferenciada: 4 bits a expertos enrutados y compartidos, 6 bits a DeltaNet, QSA y `lm_head`, 8 bits a Hyper-Connections, `in_proj_a/b` y `embed_tokens`, y 3 bits a la tabla PLE (8,96 GB frente a 11,52 GB en 4 bits). Routers, normas, conv1d e indexer QSA se mantienen en BF16/F32.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card solo documenta el proceso de cuantizacion y las mediciones de calidad y rendimiento sobre Apple M4 Pro con `mlx-lm` estandar, evaluadas en WikiText-2 (chunks 0-19, `c=512`, 5.100 tokens puntuados) contra una referencia Q8_0 GGUF con perplejidad 7,2608.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificados de forma independiente en esta cuantizacion).
- Capacidades multilingues limitadas a ingles y chino segun los tags del repo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Vision y audio: no incluidas (cuantizacion text-only, sin torre de vision ni MTP).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 29,61 GB y 30,61 GB de pico de memoria MLX encaja en equipos Apple de 36 GB o mas, permitiendo ejecutar un MoE de gran tamano sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles o chino: la ventana de contexto verificada por encima de 2048 tokens permite conversaciones multi-turno con historial moderado.
- Evaluacion de tecnicas de cuantizacion mixta: la receta Speed-D3 sirve como referencia reproducible para estudiar el impacto de asignar 3/4/6/8 bits por tipo de capa sobre perplejidad y KL.
- Generacion de texto en lote sobre Apple Silicon: con 656 tok/s de prefill y 43,67 tok/s de decode en M4 Pro, es viable para tareas de resumen o clasificacion de documentos cortos.
- Desarrollo de pipelines de decoding especulativo o comparativas de logits: la publicacion incluye metricas de KL y same top-1 frente a la referencia Q8_0, utiles para validar aproximaciones.
- Investigacion sobre arquitecturas hibridas (DeltaNet + atencion + MoE): permite inspeccionar el comportamiento de un modelo con Hyper-Connections y tabla PLE en un entorno MLX ligero.
- Despliegue en estaciones de trabajo sin CUDA: al ser formato MLX, encaja en flujos de trabajo de macOS donde vLLM o TGI no estan disponibles.

## Benchmarks y rendimiento

Mediciones de la model card sobre Apple M4 Pro con `mlx-lm` estandar, WikiText-2 chunks 0-19 (`c=512`, 5.100 tokens), referencia Q8_0 GGUF con `ppl_ref=7.2608`:

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB (29.609.639.624 bytes) |
| Bytes activos por token | 2555,7 MB |
| Memoria MLX pico | 30,61 GB |
| Tiempo de primera carga | 8,51 s |
| Perplejidad (PPL) | 7,4288 |
| KL medio vs referencia | 0,097781 |
| Same top-1 | 87,71% |
| Prefill (512 tokens) | 656,37 tok/s |
| Decode (128 tokens) | 43,67 tok/s |
| Smoke test de contexto largo | Superado (decodificacion verificada con presupuesto QSA >2048) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,61 GB de pico MLX medidos; se recomienda un equipo con al menos 36 GB de memoria unificada para dejar margen al sistema.
- GPU recomendadas: Apple M4 Pro (medido); previsiblemente M4 Max, M3 Max y M2 Ultra por su mayor ancho de banda. En GPU NVIDIA no es el formato nativo.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta con 36 GB o mas; no se ha validado en RTX 4090 (24 GB) por falta de memoria.
- Opciones de despliegue: `mlx-lm` (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: prefill de 656,37 tok/s y decode de 43,67 tok/s en M4 Pro; primera carga en 8,51 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Balanced-MLX (este) | 55,5B totales (35B-A3B nominal) | no disponible | MLX safetensors mixto | Apache-2.0 | Cuantizacion mixta 3/4/6/8 bits, PPL 7,4288 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | BF16 safetensors | Apache-2.0 | Referencia oficial sin cuantizar |
| Referencia Q8_0 GGUF citada | no disponible | no disponible | GGUF Q8_0 | no disponible | `ppl_ref=7.2608`, usada como baseline |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: la tabla PLE a 3 bits y los expertos a 4 bits introducen una degradacion medible (PPL 7,4288 frente a 7,2608 de la referencia Q8_0; same top-1 del 87,71%).
- Solo texto: se eliminan la torre de vision y el MTP del modelo base, por lo que no admite entradas multimodales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Formato MLX: no es directamente portable a ecosistemas CUDA (vLLM, TGI) sin conversion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- Discrepancia entre los 55,5B parametros de los safetensors y la nomenclatura "35B-A3B" del base; conviene verificar el conteo real antes de planificar hardware.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen4, no evaluados en esta cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- No hay informacion sobre contexto maximo real, tool calling ni modo thinking; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
