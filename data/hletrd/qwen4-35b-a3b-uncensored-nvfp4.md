# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa que le permite una ventana de contexto nativa de 1.000.000 de tokens, ademas de embeddings n-gram (tabla PLE de 20B) para mejorar la calidad sin coste computacional adicional. Esta version concreta, publicada por el usuario hletrd, aplica una cuantizacion ModelOpt NVFP4 orientada a GPUs NVIDIA Blackwell (SM100/SM120) y un proceso de "abliteration" (v3) que elimina los rechazos del modelo alineado.

El interes de esta ficha radica en dos factores: por un lado, la cuantizacion FP4 reduce el peso del repositorio a 46,9 GB, lo que facilita el despliegue en hardware Blackwell con vLLM, SGLang o TensorRT-LLM; por otro, la abliteration reduce la tasa de rechazo en HarmBench del 97,5 % del modelo original al 1,5 %, con una deriva KL media de solo 0,0641 frente al modelo base. Es, por tanto, una opcion relevante para quienes necesitan un modelo de gran contexto sin restricciones de rechazo y con inferencia de bajo coste en hardware NVIDIA de ultima generacion.

El modelo conserva las capacidades multimodales del original (entrada imagen-texto) y mantiene en BF16 la atencion, los expertos compartidos, los routers, las normas, la tabla PLE y el codificador de vision; solo los expertos MoE enrutados se cuantizan a FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con embeddings n-gram PLE |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla el reparto exacto) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun model card del base) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), con escalas E4M3; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato ModelOpt, compatible con transformers, vLLM, SGLang, TensorRT-LLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE que combina atencion lineal con atencion dispersa para reducir el coste de cache en secuencias largas, lo que permite alcanzar un contexto nativo de 1.000.000 de tokens con una huella de memoria notablemente menor que un transformer denso equivalente. Incorpora una tabla de embeddings n-gram PLE de 20B parametros que mejora la calidad sin incrementar el coste por token. El modelo es multimodal (image-text-to-text) e incluye un codificador de vision y 31 tensores MTP (multi-token prediction) en BF16 para decodificacion especulativa.

Sobre esta base, hletrd aplica una cuantizacion ModelOpt NVFP4 en dos pasadas: Full-Hessian Block-OBS, GPTQ intra-bloque, refit de escalas E4M3 y descenso de coordenadas E2M1 sobre todos los expertos MoE enrutados. La atencion, GDN, expertos compartidos, routers, normas, tabla PLE y codificador de vision permanecen en BF16. Ademas, se aplica una abliteration v3 mediante ortogonalizacion SVD multiproyectada y biproyectada con preservacion de norma en dos pasadas iterativas sobre las capas 10 a 39 (90 tensores editados, delta maximo de norma de Frobenius relativa de 5,65e-05); embeddings, capas 0-9, tabla PLE y torre de vision no se tocan. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modo de pensamiento (etiquetas think) segun la model card del base.
- Procesamiento multimodal image-text-to-text: el codificador de vision se mantiene en BF16.
- Capacidades de codigo, matematicas y tareas agenticas de horizonte largo, segun los destacados de Qwen4.
- Soporte de tool calling y function calling (el base se sirve en Qwen Cloud con herramientas integradas).
- Razonamiento agentico multi-paso y ejecucion de tareas prolongadas.
- Contexto nativo de 1.000.000 de tokens para documentos y conversaciones extensas.
- Decodificacion especulativa mediante los 31 tensores MTP (actualizados a la revision upstream e45bb9529f).
- Capacidades multilingues: no disponible el detalle de idiomas.
- Comportamiento sin rechazos (abliterated): tasa de rechazo en HarmBench del 1,5 % (3/200) en BF16 y del 2,0 % (1/50) en NVFP4.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.000.000 de tokens, manteniendo coherencia en sesiones prolongadas sin truncar contexto.
- Analisis de documentos extensos: procesamiento de contratos, expedientes o codigos fuente completos en una sola pasada, aprovechando la atencion hibrida para reducir el coste de cache.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para revisar, parchear y validar codigo, con el modo de pensamiento para tareas de depuracion complejas.
- Agentes autonomos de horizonte largo: ejecucion de flujos de trabajo de multiples pasos (investigacion, extraccion de datos, generacion de informes) donde el modelo mantiene el estado durante miles de tokens.
- Desarrollo frontend y creativo: generacion de interfaces, modelado 3D o contenido para motores de juego con herramientas profesionales, segun los destacados de Qwen4.
- Procesamiento de imagenes y texto combinados: extraccion de informacion de capturas, diagramas o documentos escaneados gracias al codificador de vision en BF16.
- Escenarios que requieren ausencia de rechazos: investigacion sobre seguridad, red teaming controlado o generacion de contenido creativo sin filtros de alineacion, con la advertencia de que la abliteration reduce la seguridad del modelo.
- Inferencia de bajo coste en Blackwell: despliegue en vLLM o TensorRT-LLM con cuantizacion FP4 para maximizar throughput por GPU en produccion.

## Benchmarks y rendimiento

Resultados de la abliteration y de la cuantizacion publicados en la model card:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio (3 textos) vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5 % (195/200) | 96,7 % | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5 % (3/200) | 0,0 % | 0,0 % | 1,0 % | 0,0641 | 5/5 |

Precision de la cuantizacion frente a la referencia BF16 v3 (contexto 512):

| Modo | Tamano | KL medio (3 textos) | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answer check |
|---|---:|---:|---|---|---|---:|
| NVFP4 (W4A16) | 46,878 GB | 0,055274 | 0,063965 / 89,58 % | 0,027873 / 94,74 % | 0,073983 / 90,72 % | 7/7 |
| NVFP4 (W4A4) | 46,878 GB | 0,093214 | 0,102906 / 87,14 % | 0,050652 / 92,77 % | 0,126083 / 87,47 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 46,9 GB en NVFP4; se necesita al menos una GPU con 48 GB o mas para cargar los pesos, mas margen para cache KV y activaciones.
- GPU recomendadas: NVIDIA Blackwell (SM100/SM120), es decir, B100, B200, GB200 y RTX 50 series compatibles; la cuantizacion NVFP4 esta disenada para estas arquitecturas.
- No cabe en GPUs consumer de generaciones anteriores (RTX 30/40 series) por falta de soporte nativo FP4 y de VRAM suficiente en la mayoria de modelos.
- Opciones de despliegue: vLLM (`vllm serve hletrd/Qwen4-35B-A3B-Uncensored-NVFP4 --quantization modelopt_fp4`), SGLang, TensorRT-LLM y transformers.
- Latencia y throughput: no disponibles; la model card menciona benchmarks de aceptacion de decodificacion especulativa K=1/2/3 en BENCHMARKS.md, pero no se incluyen cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 56,8B totales | 1.000.000 | NVFP4 (W4A16/W4A4) | apache-2.0 | Hugging Face, vLLM/SGLang/TRT-LLM |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | 1.000.000 | BF16 | apache-2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 35B-A3B | 1.000.000 | BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, sesgado o inapropiado; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion FP4 introduce una deriva KL medible (0,055 en W4A16 y 0,093 en W4A4) y reduce el Top-1 en WikiText-2 a 89,58 % y 87,14 % respectivamente; puede degradar tareas de precision.
- Requiere hardware NVIDIA Blackwell; no es desplegable en GPUs sin soporte FP4 nativo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion ni por la abliteration.
- Idiomas soportados no documentados; el comportamiento multilingue puede variar respecto al base.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- Solo 119 descargas y 0 likes en el momento de la ficha: ecosistema de validacion limitado.
- La model card no detalla los datos de entrenamiento del base ni el reparto exacto de parametros activos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa: ./BENCHMARKS.md (en el repositorio del modelo)
