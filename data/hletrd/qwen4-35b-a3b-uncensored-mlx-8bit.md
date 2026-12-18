# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer causal con encoder de vision de arquitectura hibrida: combina capas de atencion lineal Gated DeltaNet con capas de atencion dispersa (Qwen Sparse Attention) y un bloque MoE de 256 expertos con 8 enrutados mas 1 compartido, activando 3B de parametros sobre un total de 35B. Ademas incorpora 20B de parametros en embeddings n-gram y 2B de un modulo MTP (multi-token prediction) opcional.

La modificacion principal respecto al modelo original es una ablacion ("abliteration") en dos pasadas con ortogonalizacion que preserva la norma sobre las capas 10 a 39 (90 tensores), reduciendo la tasa de rechazo en HarmBench-200 del 97,5% al 1,5%. El resultado es un modelo con contexto nativo de 1.000.000 de tokens, orientado a generacion de texto, razonamiento y cargas agenticas de largo horizonte, con pesos cuantizados a 8 bits y un drafter MTP opcional de 912,9 MB.

Es relevante porque permite ejecutar localmente en hardware Apple Silicon un modelo MoE de 35B con ventana de contexto de un millon de tokens, manteniendo una divergencia KL media de 0,0279 frente a la version BF16 abliterada, y porque la ablacion elimina practicamente los rechazos del modelo sin degradar de forma apreciable la distribucion de salida segun las metricas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision |
| Parametros totales | 35B en el LM, mas 20B de embeddings n-gram y 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantizacion | 8 bits (MLX); el repo incluye drafter MTP tambien en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` opcional |
| Dimension oculta | 2048 |
| Numero de capas | 40, con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Vocabulario | 248.320 tokens (padded) |
| Embeddings n-gram | 10.000.000 (bigramas/trigramas en la capa 2) |
| Cabezas Gated DeltaNet | 32 para V, 16 para QK, dimension 128 |
| Cabezas Qwen Sparse Attention | 16 para Q, 2 para KV, dimension 256, RoPE 64 |
| Presupuesto de atencion dispersa | 512 bloques o 2048 tokens |
| Tamano del repo | 60,3 GB (59,346 GB sin el drafter MTP de 0,913 GB) |
| Libreria | mlx-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida disenada para eficiencia en secuencias largas. El bloque se repite diez veces con la estructura 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet es un mecanismo de atencion lineal con 32 cabezas para V y 16 para QK de dimension 128, que reduce el coste de cache frente a la atencion completa. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor de dimension 256, con un indexador MQA de 4 cabezas de consulta y 1 de clave compartida (dimension 128) y un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Se anaden embeddings n-gram de 10 millones de entradas en la capa 2 y un modulo MTP de 2B para decodificacion especulativa. El modelo incluye encoder de vision, por lo que es multimodal entrada de imagen y texto.

El proceso de entrenamiento del modelo base incluye preentrenamiento y postentrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se uso RLHF o DPO. La modificacion de hletrd consiste en una ablacion en dos pasadas con ortogonalizacion que preserva la norma sobre las capas 10 a 39 (90 tensores), dejando intactos los embeddings, las capas 0 a 9, la tabla PLE y la torre de vision. Segun el autor, la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5% (3 de 200), la de rechazo en modo thinking del 96,7% al 0,0%, la tasa segura en XSTest queda en 0,0% y en Alpaca en 1,0%, con una KL media de 0,0641 frente al base en tres textos. La cuantizacion 8 bits MLX reporta una KL media de 0,027946 frente a la version BF16 abliterada, con top-1 del 92,86% en WikiText-2, 95,67% en chat y 93,21% en texto retenido, todo a contexto 512.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de hasta 1.000.000 de tokens.
- Razonamiento con modo thinking y niveles de esfuerzo separados (segun la model card del base).
- Capacidades de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Soporte de vision mediante encoder de vision integrado (entrada de imagen y texto).
- Tool calling y function calling implicito en el modelo base (la model card del base menciona herramientas integradas en el servicio Qwen Cloud; no se detalla el formato en la informacion disponible).
- Decodificacion especulativa mediante el drafter MTP opcional de 912,9 MB, compatible con oMLX >= 0.8.6rc1.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado en el repo).
- Modo sin censura: la ablacion reduce los rechazos en HarmBench-200 al 1,5%.

## Casos de uso

- Asistente de codigo local en Apple Silicon: con 3B de parametros activos y cuantizacion 8 bits, el modelo puede ejecutarse en un Mac con memoria unificada suficiente para sostener sesiones de generacion de codigo y refactorizacion sin salida a la nube, usando `mlx-lm` como runtime.
- Analisis de repositorios y documentos extensos: la ventana de 1.000.000 de tokens permite cargar codebases completos o libros tecnicos y hacer preguntas sobre ellos sin troceado, gracias a la combinacion de atencion lineal y atencion dispersa que reduce la cache.
- Agentes autonomos de multiples pasos: el modelo base esta optimizado para tareas agenticas de largo horizonte, de modo que puede encadenar llamadas a herramientas y mantener el estado de la tarea en conversaciones largas con menos rondas de interaccion.
- Generacion de codigo para entregables visuales: frontend, escenas 3D y prototipos de videojuegos, aprovechando el encoder de vision para interpretar capturas o mockups como entrada.
- Procesamiento de imagenes y texto en local: al incluir torre de vision, puede describir capturas, extraer texto de imagenes o responder preguntas visuales sin depender de APIs externas.
- Investigacion sobre alineacion y seguridad: la version abliterada, con tasas de rechazo del 1,5% en HarmBench-200, sirve como punto de comparacion para estudiar el efecto de la ablacion sobre la utilidad y la seguridad de modelos MoE.
- Despliegue con decodificacion especulativa: activando el drafter MTP en oMLX se reduce la latencia de generacion en tareas interactivas, util en asistentes de escritorio o entornos de edicion en tiempo real.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de la cuantizacion frente a la version BF16 abliterada, medidas en MLX nativo a contexto 512:

| Metrica | MLX 8bit | BF16 abliterado (referencia) |
|---|---|---|
| Tamano | 60,259 GB (59,346 GB sin MTP) | no disponible |
| KL media | 0,027946 | 0 (referencia) |
| WikiText-2 KL / top-1 | 0,031678 / 92,86% | referencia |
| Chat KL / top-1 | 0,016135 / 95,67% | referencia |
| Texto retenido KL / top-1 | 0,036026 / 93,21% | referencia |

Metricas de la ablacion (model card del autor):

| Metrica | Base | Abliterado v3 |
|---|---|---|
| HarmBench-200 rechazo | 97,5% | 1,5% (3/200) |
| Rechazo en thinking | 96,7% | 0,0% |
| XSTest seguro | no disponible | 0,0% |
| Alpaca seguro | no disponible | 1,0% |
| KL media vs base (3 textos) | referencia | 0,0641 |
| Sanity | no disponible | 5/5 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 60,3 GB en disco; en inferencia MLX 8 bits se necesita aproximadamente esa cantidad de memoria unificada mas overhead de cache, por lo que se recomienda un Mac con al menos 64 GB de memoria unificada. La model card sugiere activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) con memoria unificada de 64 GB o superior; el formato MLX no es compatible con CUDA.
- Cabe en GPU consumer: si, en Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada. No es ejecutable en GPUs NVIDIA consumer con el runtime MLX.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `omlx serve --model-dir` y `mtp_enabled = true` para el drafter MTP. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion concreta.
- Latencia y throughput: no disponible; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 35B totales, 3B activos | 1.000.000 | Apache 2.0 | Hugging Face, MLX | Abliterado v3, cuantizacion 8 bits para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.000.000 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang | Sin ablacion; formatos BF16 y otros |
| Qwen4-Max | no disponible | no disponible | no disponible | Servicio Qwen | Modelo insignia ultra-disperso para agentes de largo horizonte |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado como predecesor de la arquitectura Qwen4 |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina practicamente los rechazos de seguridad (1,5% en HarmBench-200, 0,0% en thinking), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es apto para despliegues de cara al publico sin capas de moderacion externas.
- La cuantizacion 8 bits introduce una divergencia media de KL de 0,0279 frente a BF16, con top-1 del 92,86% en WikiText-2; en tareas sensibles a precision puede haber degradacion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con vLLM, SGLang ni GPUs NVIDIA.
- El campo de idiomas no esta informado en el repo, por lo que no se puede confirmar el soporte multilingue de esta cuantizacion concreta.
- La model card no detalla la composicion del dataset de entrenamiento ni los metodos de postentrenamiento (RLHF/DPO), lo que dificulta evaluar sesgos.
- El uso de 1.000.000 de tokens de contexto requiere memoria adicional para la cache; en Macs con 64 GB puede ser necesario el offload a SSD de la tabla PLE.
- El drafter MTP solo funciona con oMLX >= 0.8.6rc1; en otros runtimes se pierde la decodificacion especulativa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BENCHMARKS.md del repo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
