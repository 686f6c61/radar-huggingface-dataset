# IteraCompute/IteraCoder-35B-A3B-Adaptive-FP8

## Resumen

IteraCoder-35B-A3B-Adaptive-FP8 es la version cuantizada en FP8 del modelo IteraCoder-35B-A3B-Adaptive, un modelo MoE de 35.951.822.704 parametros totales desarrollado por IteraCompute a partir de Qwen/Qwen3.6-35B-A3B. El checkpoint aplica la especificacion oficial FineGrainedFP8 con bloques de [128x128], formato E4M3 y esquema de activacion dinamica, reduciendo el peso de 66,97 GiB en BF16 a 35,67 GiB (-46,74 %) con una SQNR media de reconstruccion de 31,55 dB.

El modelo esta orientado a generacion de codigo, uso de herramientas (tool calling) y flujos de agentes, con capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text) y soporte de razonamiento con etiquetas think. Su relevancia actual reside en que ofrece un perfil de despliegue de produccion en una sola GPU de 48-80 GB con nucleos tensoriales FP8 nativos en vLLM y SGLang, manteniendo en BF16 nativo los subsistemas criticos (embeddings, lm_head, vision encoder, routers MoE y compuertas recurrentes DeltaNet).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe) con capas DeltaNet recurrentes y modulo de vision; etiquetas think para razonamiento |
| Parametros totales | 35.951.822.704 (35,95 B) |
| Parametros activos | 3 B (denominacion A3B; por token) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en los comandos de vLLM y SGLang) |
| Tipos de cuantizacion | FP8 E4M3 con bloques [128x128] y activacion dinamica (este repo); BF16 nativo y GGUF Q4_K_M / Q6_K en la familia |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8 shards, 38,29 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 30.720 matrices de expertos desplegadas y 250 capas lineales densas cuantizadas en este checkpoint, ademas de 333 tensores del modulo de vision y 19 tensores MTP (multi-token prediction) conservados en BF16 nativo. Incluye capas recurrentes DeltaNet con compuertas (in_proj_a, in_proj_b, conv1d, A_log, dt_bias) que tambien permanecen en BF16, junto con los routers MoE, las compuertas de expertos compartidos y las normalizaciones. El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes ademas de texto.

El entrenamiento del modelo padre IteraCoder-35B-A3B-Adaptive se realizo sobre Qwen/Qwen3.6-35B-A3B con tecnicas indicadas en las etiquetas del repositorio: rslora, ORPO y RLVR (reinforcement learning con recompensas verificables), orientadas a codigo, agentes y tool-use. No se dispone de datos sobre el numero de tokens de entrenamiento ni de la composicion del dataset. La cuantizacion FP8 se valido con la herramienta validate_artifact --format fp8, con una SQNR minima de 31,5045 dB y un RMSE de pesos equivalente del 2,646 %.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think, con parser de razonamiento qwen3 en vLLM y SGLang.
- Generacion y edicion de codigo, con parsers de tool calling qwen3_coder.
- Tool calling y function calling nativos (--enable-auto-tool-choice en vLLM).
- Soporte de agentes y razonamiento multi-paso, con MTP (multi-token prediction) para acelerar la decodificacion.
- Capacidad multimodal de entrada imagen-texto mediante el modulo de vision (333 tensores en BF16).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en un IDE o en un pipeline de CI/CD mediante tool calling con el parser qwen3_coder, generando parches y ejecutando herramientas de forma iterativa con 32.768 tokens de contexto.
- Agentes autonomos de resolucion de tareas: la combinacion de razonamiento con etiquetas think, MTP y soporte de function calling permite cadenas multi-paso sobre repositorios o APIs, con latencia reducida gracias a los 3 B de parametros activos por token.
- Servicio de chat multimodal: al aceptar entrada imagen-texto, puede atender consultas sobre capturas de pantalla, diagramas o documentacion escaneada en un endpoint compatible con la API de OpenAI.
- Atencion al cliente tecnica en ingles y chino: conversaciones multi-turno con contexto de 32.768 tokens y despliegue en una sola GPU L40S o H100.
- Generacion de codigo en lote de alto rendimiento: el formato FP8 con bloques [128x128] aprovecha los nucleos tensoriales FP8 de L40S, RTX 6000 Ada y H100 en vLLM o SGLang, con un peso de 35,67 GiB que cabe en una GPU de 48 GB.
- Evaluacion y post-entrenamiento downstream: el checkpoint BF16 padre (IteraCompute/IteraCoder-35B-A3B-Adaptive) sirve de referencia de precision para comparar el impacto de la cuantizacion o para cuantizaciones personalizadas.
- Despliegue local en escritorio: la variante GGUF de la misma familia (Q4_K_M de 20,25 GiB) permite ejecutar el modelo en RTX 4090 o Apple Silicon con Ollama o llama.cpp, aunque este repositorio concreto es FP8 para servidores.

## Benchmarks y rendimiento

La model card menciona una evaluacion determinista de 36 tareas (IteraCoder-36-Deterministic-Eval-v1, BF16 nativo, do_sample=False, max_new_tokens=768) que compara Qwen3.6-35B-A3B con IteraCoder-35B-A3B-Adaptive, pero los valores numericos no aparecen en la informacion proporcionada (la tabla queda truncada). No se han publicado resultados de benchmarks completos en la informacion disponible.

| Metrica de cuantizacion | Valor |
|---|---|
| Huella BF16 de origen | 66,965 GiB (71,90 GB, 26 shards) |
| Huella FP8 exportada | 35,665 GiB (38,29 GB, 8 shards, -46,74 %) |
| Pesos FP8 + subsistemas BF16 protegidos | 31,316 GiB + 4,348 GiB |
| Matrices cuantizadas | 30.970 (30.720 expertos MoE + 250 lineales densas) |
| SQNR media de reconstruccion | 31,5485 dB (minima 31,5045 dB) |
| RMSE equivalente de pesos | 2,646 % |

## Requisitos de hardware

- VRAM para inferencia en FP8: 35,67 GiB de pesos; con overhead de KV cache y activaciones, el autor recomienda 1x 48-80 GB (L40S, RTX 6000 Ada, H100).
- GPU recomendadas: L40S, RTX 6000 Ada, H100 (80 GB) o RTX PRO 6000 / A100 de 80-96 GB para la variante BF16.
- No cabe en GPU de consumo de 24 GB en formato FP8; para RTX 4090 o 5090 hay que usar la variante GGUF Q4_K_M (20,25 GiB) o Q6_K (27,20 GiB), o Apple Silicon de 32-48 GB.
- Opciones de despliegue: vLLM y SGLang con kernels FP8 nativos (comandos documentados en la model card con --max-model-len 32768 y --gpu-memory-utilization 0.90); Transformers para la variante BF16; Ollama, LM Studio y llama.cpp para GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo activa 3 B de parametros por token y dispone de MTP para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive-FP8 | 35,95 B totales, 3 B activos | 32.768 tokens | FP8 [128x128], 35,67 GiB | Apache 2.0 | Hugging Face (3 descargas, 0 likes) |
| IteraCoder-35B-A3B-Adaptive (BF16) | 35,95 B totales, 3 B activos | no disponible | BF16, 66,97 GiB | Apache 2.0 | Hugging Face |
| IteraCoder-35B-A3B-Adaptive-GGUF | 35,95 B totales, 3 B activos | no disponible | GGUF Q4_K_M / Q6_K, 20,25 / 27,20 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35 B clase A3B | no disponible | BF16 (repo base) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y no debe asumirse.
- La cuantizacion FP8 introduce un error de reconstruccion de pesos del 2,646 % RMSE (SQNR 31,55 dB); la degradacion exacta en tareas de codigo y agentes no se ha publicado en la informacion disponible.
- Los subsistemas de vision, MTP, routers MoE y compuertas DeltaNet permanecen en BF16, por lo que el ahorro de memoria es del 46,74 % y no del 50 %.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de evaluacion de seguridad ni de sesgos en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B puede tener condiciones propias que conviene verificar antes de produccion.
- El repositorio tiene un uso muy bajo (3 descargas, 0 likes, creado el 20 de diciembre de 2026), por lo que la validacion comunitaria es practicamente inexistente.
- El despliegue FP8 requiere vLLM o SGLang con soporte de kernels FP8 y GPU con nucleos tensoriales FP8; no es compatible con GPUs de consumo de 24 GB en este formato.
- La longitud de contexto de 32.768 tokens es la configuracion recomendada en los comandos de servicio, no necesariamente el maximo soportado por el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-FP8
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
