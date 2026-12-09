# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer causal de tipo MoE (mixture of experts) con arquitectura hibrida que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con 35B parametros totales de los cuales 3B se activan por token, mas 20B adicionales en una tabla de embeddings n-gram y 2B en un modulo MTP (multi-token prediction).

La variante publicada por hletrd aplica una "abliteracion" (eliminacion de la direccion de rechazo mediante ortogonalizacion SVD por capas) sobre las capas 10 a 39 del modelo original, reduciendo la tasa de rechazo en HarmBench del 97,5% al 1,5%. Posteriormente se cuantiza a 3 bits con un esquema de cuantizacion post-entrenamiento basado en Full-Hessian Block-OBS en dos pasadas, manteniendo en BF16 exacto las capas sensibles (router, norms, conv1d).

El resultado es un modelo de 27,756 GB que cabe en equipos Apple Silicon con memoria unificada de 32 GB o superior, orientado a generacion de texto, razonamiento y uso conversacional sin las restricciones de seguridad del modelo original. Su relevancia actual radica en la combinacion de contexto nativo de 1.000.000 de tokens, capacidades agenticas de largo horizonte y un formato optimizado para inferencia local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (Gated DeltaNet + Qwen Sparse Attention) con vision encoder |
| Parametros totales | 55.518.000.128 (incluye 20B n-gram embedding y 2B MTP) |
| Parametros activos | 3B (mas los modulos auxiliares) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card del base) |
| Tipos de cuantizacion | 3 bits (MLX affine), con router/norm/conv1d en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |
| Dimension oculta | 2048 |
| Numero de capas | 40 (layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE))) |
| Embedding de tokens | 248.320 (padded) |
| Embedding n-gram | 10.000.000 (bigramas/trigramas en capa 2) |
| Tamano del repo | 27,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna bloques de atencion lineal con Gated DeltaNet y bloques de atencion dispersa (Qwen Sparse Attention), organizados en un patron de 10 repeticiones de 3 capas DeltaNet seguidas de 1 capa de atencion dispersa. Esta combinacion reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, permitiendo un contexto nativo de 1.000.000 de tokens. Incorpora ademas una tabla de embeddings n-gram de 10 millones de entradas (bigramas y trigramas) inyectada en la capa 2, que mejora la calidad sin incrementar el coste computacional ni la memoria del acelerador, y un modulo MTP de 2B parametros.

El modelo original fue preentrenado y postentrenado por Qwen (Alibaba) con tecnicas de RLHF y optimizacion de eficiencia de tokens, orientado a tareas agenticas de largo horizonte. La variante aqui descrita aplica sobre el checkpoint original una abliteracion v3 mediante ortogonalizacion SVD multi-capa con preservacion de norma y biproyeccion iterativa en dos pasadas sobre las capas 10 a 39 (90 tensores editados, delta maximo de norma de Frobenius relativa de 5,65e-05). Las embeddings, las capas 0-9, la tabla n-gram de 20B y el vision tower quedan intactos. Posteriormente se cuantiza a 3 bits con cuantizacion post-entrenamiento Full-Hessian Block-OBS en dos pasadas y refit Gauss-Seidel de escala y sesgo, manteniendo router, norms y conv1d en BF16 exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento con modo thinking y niveles de esfuerzo configurables (segun model card del base).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de vision gracias al vision encoder integrado en el modelo base.
- Soporte de tool calling y function calling (el modelo base se sirve con herramientas integradas en Qwen Cloud).
- Capacidades agenticas de largo horizonte y razonamiento multi-paso.
- Capacidades multilingues: no disponible detalle en la informacion proporcionada.
- Modo sin censura (abliterated): elimina la direccion de rechazo en las capas 10-39, con tasa de rechazo del 1,5% en HarmBench y 0,0% en modo thinking.
- Inferencia optimizada para Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con 27,8 GB de pesos en 3 bits, el modelo cabe en un Mac con 32 GB de memoria unificada y permite conversaciones multi-turno con contexto muy largo sin depender de la nube.
- Generacion de codigo en produccion: el soporte de tool calling y su capacidad para frontend y desarrollo de videojuegos lo hacen util en pipelines de generacion asistida, con la ventaja de ejecucion local y sin censura en dominios tecnicos.
- Analisis de documentos extensos: el contexto nativo de 1.000.000 de tokens permite procesar libros completos, bases de codigo o expedientes legales en una sola pasada, con cache KV reducida gracias a la atencion lineal.
- Agentes autonomos de largo horizonte: su entrenamiento orientado a tareas sostenidas y su eficiencia de tokens lo hacen adecuado para flujos agenticos multi-paso que requieren muchas iteraciones.
- Investigacion en seguridad y alineacion: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, util para analisis de sesgos, red teaming controlado y estudios de robustez.
- Procesamiento de imagenes y documentos escaneados: el vision encoder del modelo base permite tareas de comprension visual combinadas con texto, como extraccion de informacion de capturas o diagramas.
- Prototipado rapido sin GPU dedicada: al ejecutarse con mlx-lm en hardware Apple, permite a desarrolladores sin acceso a A100/H100 experimentar con un modelo de 35B parametros.

## Benchmarks y rendimiento

Datos de la model card del autor (abliteracion y cuantizacion):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5% (3/200) | 0,0% | 0,0% | 1,0% | 0,0641 | 5/5 |

Precision de la cuantizacion 3 bits (KL frente a referencia BF16 exacta, contexto 512):

| Cuantizacion | Tamano | KL medio (3 textos) | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 3bit (2-pass Full-H OBS) | 27,756 GB | 0,127667 | 0,124377 / 86,29% | 0,076990 / 91,03% | 0,181635 / 85,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 28 GB para los pesos en 3 bits, mas overhead de cache KV y runtime; se recomienda un minimo de 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con 32 GB o mas de memoria unificada.
- No esta pensado para GPU NVIDIA/AMD: el formato es MLX y requiere la libreria mlx-lm; para CUDA habria que buscar la version original en safetensors Transformers o GGUF.
- Despliegue: `mlx_lm.generate` o `mlx_lm.server` con la libreria mlx-lm (pip install -U mlx-lm).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit (este) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | 3 bits MLX | Apache 2.0 | Hugging Face (mlx-lm) |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | BF16 / FP8 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud (propietario) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo reduce la tasa de rechazo al 1,5% en HarmBench, lo que implica que puede generar contenido danino, ilegal o eticamente problematico sin filtros. No apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 3 bits introduce ademas una deriva KL media de 0,128 frente a la referencia BF16, con perdida de precision Top-1 de hasta el 14% en algunos conjuntos.
- La cuantizacion agresiva a 3 bits puede degradar tareas de razonamiento complejo y matematicas; los benchmarks estandar no estan publicados para verificar el impacto.
- Idiomas soportados no documentados en esta ficha; el modelo base es multilingue pero la abliteracion y cuantizacion pueden afectar de forma desigual a idiomas distintos del ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; el uso en produccion es responsabilidad del desplegador.
- Dependencia de hardware Apple Silicon: no ejecutable en GPU NVIDIA/AMD sin conversion de formato.
- El contexto de 1.000.000 tokens es una capacidad del modelo base; no se ha verificado su comportamiento en la version cuantizada a 3 bits.
- Fecha de creacion del repositorio: 2026-12-06; el ecosistema MLX y la arquitectura Qwen4 son recientes, por lo que puede haber cambios en tooling.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
