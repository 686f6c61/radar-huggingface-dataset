# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base lo desarrolla el equipo Qwen de Alibaba y pertenece a la serie abierta Qwen4, construida sobre una arquitectura híbrida de atención lineal y atención dispersa con mezcla de expertos (MoE). Esta versión concreta añade un proceso de "abliteración" (v3) que elimina los mecanismos de rechazo del modelo original, orientándolo a usos donde las respuestas evasivas no son deseables.

La relevancia de esta ficha radica en dos factores. Por un lado, el modelo base incorpora una ventana de contexto nativa de 1.000.000 de tokens, capacidades agénticas de largo horizonte y un codificador de visión, lo que lo sitúa en la gama alta de modelos abiertos eficientes. Por otro, la cuantización MLX en 6 bits permite ejecutar un modelo de 55.518 millones de parámetros reales en hardware Apple Silicon con una degradación de calidad medida y documentada (KL medio de 0,032581 frente a la referencia BF16). El resultado es un artefacto listo para inferencia local en Mac con `mlx-lm`.

El autor documenta métricas de abliteración y de cuantización, pero no publica resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en esta model card; esos datos habría que buscarlos en la ficha del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE; incluye codificador de visión |
| Parametros totales | 55.518.000.128 (35B del LM + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B (más los componentes auxiliares) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según el modelo base) |
| Tipos de cuantizacion | 6 bits (MLX affine, layout estándar de `mlx-lm`); router, norm y conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 46,2 GB de repositorio |

Otros datos técnicos del modelo base: dimensión oculta de 2048, embedding de tokens de 248.320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2), 40 capas con disposición 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), intercaladas con bloques de mezcla de expertos. Esta disposición reduce drásticamente la huella de caché KV en secuencias largas, lo que hace viable el contexto nativo de 1.000.000 de tokens. El modelo incorpora además una tabla de embeddings n-gram de 10.000.000 de entradas en la capa 2, que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador, y un módulo MTP (multi-token prediction) de 2B de parámetros. El modelo base fue preentrenado y postentrenado por Qwen, e incluye un codificador de visión que lo convierte en un modelo multimodal de entrada.

Sobre esa base, el autor de esta versión aplicó dos transformaciones. Primero, una abliteración v3 mediante ortogonalización SVD biproyectada multipcapa con preservación de norma, en dos pasadas, sobre las capas 10 a 39 (90 tensores editados, con un delta máximo de norma de Frobenius relativa de 5,65e-05). Los embeddings, las capas 0 a 9, la tabla n-gram de 20B y la torre de visión quedaron intactos. Segundo, una cuantización MLX en 6 bits con OBS Full-Hessian en dos pasadas (Block-OBS con Triton) y reajuste Gauss-Seidel de escala y sesgo, manteniendo router, norm y conv1d en BF16 exacto. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multiturno con contexto de hasta 1.000.000 de tokens.
- Razonamiento de largo horizonte y tareas agénticas sostenidas (el modelo base se orienta explícitamente a flujos de trabajo prolongados).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según el modelo base.
- Capacidades de visión mediante el codificador de visión integrado en el modelo base.
- Modo de pensamiento (thinking) con niveles de esfuerzo separados y más concisos que en generaciones anteriores, según Qwen.
- Uso de herramientas y function calling, con soporte nativo de herramientas en el servicio oficial de Qwen Cloud; en local depende del runtime.
- Multilingüismo: no hay lista de idiomas declarada en esta ficha; el modelo base Qwen suele ser multilingüe, pero no se confirma aquí.
- Ausencia de rechazos: la abliteración reduce la tasa de rechazo en HarmBench del 97,5% al 1,5% y en modo thinking del 96,7% al 0,0%, manteniendo 5/5 en las comprobaciones de cordura.

## Casos de uso

- Asistencia agéntica de largo horizonte: el contexto de 1.000.000 de tokens y la arquitectura de caché reducida permiten mantener sesiones de trabajo prolongadas con historial extenso, ideal para agentes que gestionan tareas de varias horas.
- Análisis de repositorios completos: la ventana de contexto permite cargar bases de código enteras para revisión, refactorización o generación de documentación sin trocear.
- Desarrollo frontend y creativo: el modelo base declara mejoras en generación de código para entregables visuales (frontend, 3D, videojuegos), aprovechables en pipelines de generación de prototipos.
- Procesamiento de documentos largos con visión: al conservar la torre de visión intacta, se pueden analizar PDFs escaneados, diagramas o capturas junto con texto extenso en una sola pasada.
- Investigación sobre alineación y seguridad: la versión abliterada, con métricas de rechazo documentadas, sirve para estudiar comportamiento de modelos sin filtros y comparar con la versión original.
- Inferencia local en Mac: gracias a la cuantización MLX de 6 bits, desarrolladores con Apple Silicon pueden ejecutar un modelo de gama alta sin GPU dedicada, útil para prototipado y demos privadas.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido donde los rechazos del modelo base resultan un obstáculo, con la advertencia de que la responsabilidad de uso recae en el operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí documenta métricas de abliteración y de fidelidad de la cuantización:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5% (3/200) | 0,0% | 0,0% | 1,0% | 0,0641 | 5/5 |

| Cuantización | Tamano | KL medio 3 textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 6bit (OBS Full-H, 2 pasadas) | 46,173 GB | 0,032581 | 0,036269 / 92,25% | 0,019344 / 95,73% | 0,042129 / 93,10% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 46,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada; en la práctica conviene disponer de 64 GB o más para margen de caché KV y overhead del runtime.
- Hardware objetivo: Apple Silicon con MLX (series M2/M3/M4 Pro, Max y Ultra). Un Mac con 64 GB o 128 GB de memoria unificada es el escenario natural; los modelos de 32 GB no podrán cargar los pesos completos.
- GPU dedicadas: el formato MLX no está pensado para CUDA; para A100, H100 o RTX 4090 habría que usar los pesos originales en Transformers/vLLM/SGLang, no esta cuantización.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`), y ecosistema MLX en general. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit (esta ficha) | 55,5B totales / 3B activos | 1.000.000 | apache-2.0 | safetensors MLX 6 bits | Abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1.000.000 | apache-2.0 | safetensors Transformers | Con rechazos, compatible con vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultra-disperso; solo API |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo responderá a solicitudes dañinas que el original bloqueaba. No es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad en esta ficha; como todo modelo generativo, puede inventar datos.
- Idiomas: no hay lista declarada de idiomas soportados; el rendimiento en castellano no está verificado.
- Licencia apache-2.0: permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado por una versión sin filtros.
- Solo Apple Silicon: el formato MLX no se puede ejecutar en CUDA sin reconvertir; limita el despliegue en servidores con GPU.
- El proceso de abliteración introduce una deriva de KL de 0,0641 respecto al original, lo que puede alterar sutilmente el comportamiento en tareas generales.
- La cuantización en 6 bits añade una pérdida de fidelidad medida (KL medio de 0,032581; Top-1 de 92,25% en WikiText-2), aceptable pero no nula.
- No hay información sobre sesgos del modelo base ni sobre su evaluación en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
