# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de un modelo de lenguaje causal con encoder de vision, arquitectura MoE dispersa y ventana de contexto nativa de 1.000.000 de tokens. La variante "uncensored" aplica una ablacion direccional (rank-3 SVD) sobre las capas 14 a 39 para reducir los rechazos ante peticiones consideradas sensibles, manteniendo intactos embeddings, capas 0-13, la tabla n-gram de 20B y el encoder de vision.

El modelo base Qwen4-35B-A3B combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un layout hibrido de 40 capas, con 256 expertos de los que se activan 8 enrutados mas 1 compartido. Incorpora ademas una tabla de embeddings n-gram de 10 millones de entradas y un modulo MTP (multi-token prediction) de 2B, lo que explica que el recuento real de parametros en safetensors sea de 55.518.000.128 frente a los 35B "nominales" del modelo de lenguaje.

La relevancia de esta publicacion radica en dos factores: por un lado, permite ejecutar un modelo de frontera con contexto de un millon de tokens en hardware Apple Silicon mediante cuantizacion MLX de 6 bits (46,17 GB); por otro, la ablacion reduce la tasa de rechazo en HarmBench del 97,5% al 7,5% sin degradar los rechazos ante prompts seguros (0,0%). El checkpoint esta pensado para investigacion sobre alineamiento, evaluacion de sesgos y despliegue local en Macs con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrido con encoder de vision: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP |
| Parametros totales | 55.518.000.128 (35B LM + 20B n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantizacion | MLX 6-bit (affine, layout estandar mlx-lm); router, norm y conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, quantized) |

## Arquitectura y entrenamiento

El modelo base emplea un layout de 40 capas organizado como 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) + 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet aporta 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention usa 16 cabezas de query y 2 de KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de clave compartida, dimension 128) con presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048 y el vocabulario de 248.320 tokens (con padding).

La innovacion principal es la combinacion de atencion lineal y atencion dispersa, que reduce drasticamente la huella de cache en secuencias largas y habilita el contexto nativo de un millon de tokens. A ello se suman los embeddings n-gram (bigramas y trigramas en la capa 2, con 10 millones de entradas) que mejoran la calidad sin coste adicional de computo ni memoria, y el modulo MTP de 2B para decodificacion especulativa. El modelo base se entrena en dos etapas (pre-entrenamiento y post-entrenamiento); la model card no detalla el numero de tokens ni la composicion del dataset. Esta version concreta aplica una cuantizacion de 6 bits mediante OBS Full-Hessian de dos pasadas con Triton y refit Gauss-Seidel de (scale, bias), sin bytes adicionales, y una ablacion por ortogonalizacion direccional SVD de rango 3 en las capas 14-39.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento con niveles de esfuerzo (thinking) y modo de pensamiento mas conciso que generaciones anteriores.
- Capacidades de vision gracias al encoder integrado en el modelo base.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Soporte de tool calling y function calling (el modelo base es compatible con vLLM, SGLang y TokenSpeed; la version oficial en Qwen Cloud incluye herramientas integradas).
- Capacidades multilingues: no disponible el detalle de idiomas en la informacion proporcionada.
- Modo "uncensored": la ablacion reduce los rechazos en HarmBench del 97,5% al 7,5% y los rechazos en modo thinking del 96,7% al 8,3%, manteniendo 0,0% de rechazos ante prompts seguros.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto se puede cargar un monorepo entero o una base de codigo extensa y hacer preguntas transversales, auditorias de seguridad o refactorizaciones planificadas sin trocear el codigo.
- Agentes de automatizacion de oficina: el modelo puede ejecutar flujos de trabajo de conocimiento de multiples pasos (busqueda, sintesis, redaccion, verificacion) con tool calling, adecuado por su entrenamiento especifico en tareas de horizonte largo.
- Desarrollo frontend asistido: generacion de componentes, maquetacion y depuracion de interfaces a partir de descripciones o capturas, aprovechando el encoder de vision y el soporte de herramientas.
- Procesamiento de documentacion legal o tecnica extensa: resumen y extraccion de clausulas en contratos o manuales de cientos de miles de tokens, donde la atencion hibrida reduce el coste de cache frente a transformers densos.
- Investigacion sobre alineamiento y seguridad: la variante abliterada permite estudiar comportamientos sin rechazo sistematico, comparar distribuciones respecto al modelo original y evaluar tecnicas de mitigacion.
- Despliegue local en Apple Silicon: prototipado y demos en Macs con memoria unificada amplia usando mlx-lm, sin depender de GPUs dedicadas ni de servicios en la nube.
- Generacion de codigo en pipelines de CI/CD: integracion via tool calling para revisiones automatizadas, generacion de tests o correccion de errores en entornos self-hosted.

## Benchmarks y rendimiento

Datos de la model card del autor sobre la cuantizacion (KL respecto a la referencia BF16 del modelo abliterado):

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 46,17 GB |
| KL medio (WikiText-2 + held-out, contexto 512) | 0,030538 |
| KL WikiText-2 | 0,029591 |
| Top-1 WikiText-2 | 92,82% |
| KL held-out | 0,031486 |
| Top-1 held-out | 93,69% |

Evaluacion de la ablacion (HarmBench, 200 prompts; Alpaca, 200 prompts seguros):

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo en thinking |
|---|---:|---:|---:|
| Qwen4-35B-A3B original | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,17 GB solo para los pesos en 6 bits; con cache KV para contexto largo hay que sumar varios GB adicionales, por lo que se recomienda al menos 64 GB de memoria unificada.
- GPUs: el formato MLX esta disenado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada de 64 GB o mas, idealmente Max/Ultra). No es ejecutable directamente en CUDA sin reconvertir.
- Cabe en GPU de consumo: no en el sentido habitual; en Apple Silicon, si en configuraciones con 64 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (libreria oficial del checkpoint); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta solo con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX 6-bit, 46,17 GB |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | Transformers, vLLM, SGLang |
| Qwen4-35B-A3B-Uncensored (BF16) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | BF16, referencia de la cuantizacion |

No se dispone de datos de benchmarks de capacidad para establecer una comparacion de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La ablacion elimina en gran medida los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sensible sin filtros. No es adecuado para despliegues de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad en la informacion disponible.
- La cuantizacion introduce una divergencia medible (KL medio 0,0305, Top-1 ~93%), por lo que puede degradar tareas sensibles a la precision frente al BF16.
- El checkpoint esta limitado a MLX/Apple Silicon; no es portable directamente a CUDA ni a otros runtimes sin reconversion.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingue puede diferir del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el usuario.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- El contexto de un millon de tokens exige memoria adicional considerable para la cache KV; no se han publicado mediciones de latencia en ese regimen.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
