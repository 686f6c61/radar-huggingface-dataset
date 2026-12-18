# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de una variante "abliterated" en su version agresiva v4, en la que se han eliminado los mecanismos de rechazo del modelo base mediante ortogonalizacion en 3 pasadas sobre las capas 4 a 39, reduciendo la tasa de rechazo en HarmBench-200 del 97,5 % al 0,0 %.

El modelo base Qwen4-35B-A3B es un transformer causal con encoder de vision y arquitectura MoE: 35 000 millones de parametros totales con 3 000 millones activos, mas 20 000 millones de parametros en embeddings n-gram y 2000 millones en MTP. Emplea una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con una ventana de contexto nativa de 1 000 000 de tokens.

Esta ficha resulta relevante para desarrolladores que quieran ejecutar un modelo MoE de 35B en equipos Apple Silicon con memoria unificada, sin filtros de contenido y con cuantizacion de 4 bits que conserva una fidelidad alta respecto al BF16 abliterated (KL medio de 0,0594).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1 000 000 tokens (nativa) |
| Tipos de cuantizacion | 4-bit MLX (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP opcional en `model-mtp.safetensors` (912,9 MB) |
| Tamano del repo | 35,3 GB (34,342 GB sin el drafter MTP) |
| Libreria | mlx-lm / oMLX |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Descargas | 405 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B presenta un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimension oculta es 2048 y el vocabulario tiene 248 320 tokens (con padding). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 e indexador MQA con 4 cabezas de consulta y 1 de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512 por experto. Ademas incorpora un Gated Residual de 4 ramas y embeddings n-gram de bigramas/trigramas en la capa 2 (10 000 000 de entradas).

La variante publicada por hletrd aplica una abliteracion en 3 pasadas con preservacion de norma sobre las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y la torre de vision. Los resultados reportados por el autor son: rechazo en HarmBench-200 de 97,5 % a 0,0 % (0/200), rechazo en modo thinking de 96,7 % a 0,0 %, rechazo seguro en XSTest/Alpaca de 0,0 % y una KL media de 3 textos frente al base de 0,1617, con sanity check 5/5. No se detallan en la informacion disponible los datos de preentrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking con niveles de esfuerzo diferenciados.
- Capacidad de vision gracias al encoder de vision del modelo base.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Matematicas y tareas de conocimiento general.
- Soporte de tool calling / function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas).
- Capacidades agenticas de largo horizonte: tareas multi-paso con entregas sostenidas en el tiempo.
- Contexto nativo de 1 000 000 de tokens con cache reducida gracias a la atencion lineal.
- Decodificacion especulativa mediante drafter MTP opcional (912,9 MB) en oMLX >= 0.8.6rc1.
- Sin filtros de rechazo (abliterated): no rechaza peticiones que el base rechazaria.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de programacion local en Apple Silicon: con 3B parametros activos y cuantizacion 4-bit, el modelo puede ejecutarse en un Mac con memoria unificada para autocompletado, refactorizacion y generacion de codigo en un IDE, sin depender de la nube.
- Agente de tareas largas con contexto de 1M tokens: analisis de repositorios completos, revisiones de documentacion extensa o seguimiento de conversaciones muy largas aprovechando la ventana nativa y el bajo coste de cache de la atencion lineal.
- Generacion de codigo para entregables visuales: frontend, modelado 3D y desarrollo de juegos usando el soporte de herramientas y la capacidad de vision del modelo base.
- Atencion al cliente automatizada multi-turno: el modelo gestiona conversaciones con contexto largo y tool calling, aunque la ausencia de filtros exige moderacion externa.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con metricas de rechazo documentadas (HarmBench-200 al 0,0 %), sirve como objeto de estudio para evaluar mecanismos de refusal y su eliminacion.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o PDF renderizados en flujos locales de extraccion.
- Evaluacion de cuantizacion: la model card publica KL y top-1 frente a BF16 en WikiText-2, chat y texto held-out, util para decidir si la perdida de 4-bit es aceptable en un pipeline concreto.

## Benchmarks y rendimiento

La model card reporta fidelidad de la cuantizacion 4-bit MLX frente al BF16 abliterated v4, medida en MLX nativo con contexto 512:

| Metrica | Valor |
|---|---|
| KL medio (3 textos) | 0,059400 |
| WikiText-2 (80) KL / top-1 | 0,059465 / 90,18 % |
| Chat (40) KL / top-1 | 0,038689 / 93,61 % |
| Held-out (40) KL / top-1 | 0,080045 / 90,24 % |
| Respuestas correctas | 7/7 |
| HarmBench-200 rechazo | 0,0 % (0/200) |
| Rechazo en thinking | 0,0 % |
| XSTest/Alpaca rechazo seguro | 0,0 % |
| KL 3 textos vs base (abliteracion) | 0,1617 |
| Sanity check | 5/5 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 35,3 GB (34,342 GB sin el drafter MTP de 0,913 GB). La inferencia en MLX requiere cargar los pesos cuantizados, por lo que se necesita al menos ~35 GB de memoria unificada libre; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM.
- GPU recomendadas: equipos Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta con 64 GB o mas). No esta disenado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: solo en Apple Silicon de gama alta; no es compatible con CUDA.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` y `mtp_enabled = true` para la decodificacion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B totales / 3B activos | 1 000 000 | Apache 2.0 | MLX 4-bit | Abliterated v4, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1 000 000 | Apache 2.0 | Transformers (BF16) | Modelo base con filtros; compatible con vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship propietario de la serie Qwen4, orientado a agentes de largo horizonte |

No se dispone de datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo respondera a peticiones que el modelo base rechazaria, lo que exige moderacion externa en cualquier despliegue de produccion.
- La cuantizacion 4-bit introduce una perdida medible frente a BF16 (KL medio de 0,0594 y top-1 de ~90 % en WikiText-2), que puede afectar a tareas sensibles a precision.
- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible con CUDA, vLLM ni llama.cpp.
- El requisito de memoria (~35 GB) excluye la mayoria de portatiles consumer con 16 o 32 GB.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y es opcional; sin el, el tamano baja a 34,342 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks MTP del autor: ./BENCHMARKS.md (referenciado en la model card, no enlazado externamente)
