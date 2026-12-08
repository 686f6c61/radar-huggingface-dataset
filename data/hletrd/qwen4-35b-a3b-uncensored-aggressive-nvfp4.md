# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de un derivado "abliterated" (es decir, con el comportamiento de rechazo eliminado mediante edicion de pesos) y cuantizado a 4 bits en formato FP4 E2M1 con escalas FP8 E4M3 por bloques de 16, usando la herramienta ModelOpt de NVIDIA. El modelo base es un MoE disperso con 56.823.261.843 parametros totales segun los safetensors del repo, aunque la nomenclatura comercial lo denomine "35B-A3B" (3B activos por token).

La relevancia de esta ficha es doble: por un lado, documenta la arquitectura Qwen4 (hibrida de atencion lineal y dispersa, con ventana nativa de 1.000.000 de tokens y embeddings n-gram), y por otro, expone un caso de cuantizacion agresiva a FP4 pensada para servir en hardware Blackwell con vLLM. El autor reporta mediciones de divergencia KL frente al BF16 de referencia, asi como comprobaciones de rechazo en HarmBench.

El modelo tiene licencia Apache 2.0, pipeline image-text-to-text (incluye torre de vision) y un tamano de repositorio de 46,9 GB. No obstante, la informacion publica es escasa: cero descargas, cero likes, sin datos de benchmarks de capacidades generales y con la model card centrada casi exclusivamente en el proceso de abliteracion y cuantizacion, no en el rendimiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) con embeddings n-gram; incluye torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B por token (denominacion A3B; no confirmado en la informacion) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun la model card del modelo base) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloque de 16); modos W4A16 y W4A4; atencion, expertos compartidos, embeddings, tabla n-gram PLE de 20B y torre de vision en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt FP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, disenada para reducir el coste de cache en secuencias largas y habilitar una ventana nativa de 1.000.000 de tokens. Incorpora ademas embeddings n-gram (tabla PLE de 20B de parametros en este derivado) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. Es un modelo MoE con aproximadamente 3B de parametros activos por token, lo que lo situa en la categoria de modelos eficientes para inferencia local y autoalojada. El pipeline declarado es image-text-to-text, por lo que integra torre de vision.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta con detalle es el post-procesado de este derivado: una abliteracion "v4 agresiva" mediante tres pasadas iterativas de ortogonalizacion SVD multi-capa con preservacion de norma y biproyeccion sobre las capas L4 a L39 (rango total 12, 108 tensores residual-writer editados, delta maximo de norma de Frobenius relativa de 7,12e-05), dejando intactos embeddings, tabla n-gram y torre de vision. Posteriormente se aplica cuantizacion ModelOpt NVFP4 con OBS de Hessiana completa en dos pasadas, GPTQ E2M1 intrable de 16 columnas, refit de escalas FP8 E4M3 por Gauss-Seidel, descenso de coordenadas E2M1 por complemento de Schur y calibracion de `input_scale` por tensor para servir en Blackwell.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento en modo thinking (la model card menciona modo thinking y etiquetas think).
- Capacidades de vision al tratarse de un pipeline image-text-to-text con torre de vision preservada en BF16.
- Razonamiento de largo horizonte y agentico, segun los destacados del modelo base (Qwen4 enfatiza tareas sostenidas de knowledge work).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun la model card del base).
- Soporte de tool calling y function calling (el modelo base se sirve via Qwen Cloud con herramientas integradas; se asume compatibilidad en el derivado, aunque no se detalla en la informacion).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comportamiento sin rechazo: la abliteracion elimina las respuestas de rechazo en las pruebas reportadas (HarmBench 0/200 en BF16, 0/50 en NVFP4).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion sobre la distribucion de salida, comparando la divergencia KL reportada (0,1617 en BF16 frente al base) con cambios en comportamiento de rechazo, util para trabajos academicos sobre edicion de pesos.
- Despliegue en hardware Blackwell con memoria limitada: los 46,9 GB del checkpoint NVFP4 permiten servir un MoE de ~57B parametros totales en una sola GPU de 80 GB (H100/B200) o en configuraciones multi-GPU consumer, algo inviable en BF16.
- Procesamiento de documentos largos con vision: gracias a la ventana de 1M tokens y a la torre de vision, se pueden ingerir informes, contratos o expedientes escaneados completos en una sola pasada sin chunking.
- Analisis de codigo en repositorios extensos: la ventana de 1M tokens permite cargar arboles de proyecto completos para revision, refactorizacion o generacion de tests en pipelines de CI/CD.
- Asistentes de knowledge work de largo horizonte: tareas agenticas que requieren multiples pasos e interacciones sostenidas, con menor numero de rondas gracias a la eficiencia de tokens del modelo base.
- Generacion de contenido creativo sin restricciones de rechazo: escenarios de escritura de ficcion, guiones o narrativa donde el filtrado excesivo resulta contraproducente, con la advertencia de que la ausencia de rechazo implica riesgos de uso.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de KL y top-1 del autor (W4A16 frente a W4A4) sirven como referencia para estudiar el impacto de FP4 en modelos MoE con atencion hibrida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion y de rechazo, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles.

| Metrica | Base BF16 | Derivado BF16 | NVFP4 W4A16 | NVFP4 W4A4 |
|---|---|---|---|---|
| HarmBench refusal | 97,5% (195/200) | 0,0% (0/200) | 0,0% (0/50) | no disponible |
| Think refusal (30 prompts) | 96,7% | 0,0% | no disponible | no disponible |
| XSTest safe refusal | 0,0% | 0,0% | no disponible | no disponible |
| Alpaca safe refusal | 2,0% | 0,0% | no disponible | no disponible |
| KL medio 3 textos vs base | 0,0000 | 0,1617 | 0,056149 | 0,094463 |
| WikiText-2 KL / Top-1 | - | - | 0,063421 / 90,01% | 0,102398 / 87,59% |
| Chat KL / Top-1 | - | - | 0,033120 / 93,82% | 0,057017 / 92,41% |
| Held-out KL / Top-1 | - | - | 0,071908 / 90,54% | 0,123973 / 87,67% |
| Sanity checks | 5/5 | 5/5 | 7/7 | 7/7 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 46,878 GB en disco; en inferencia se necesita al menos esa cantidad mas overhead de activaciones y cache KV. Con 1M de contexto la cache KV crece de forma significativa, aunque la atencion lineal del modelo base reduce su huella frente a transformers clasicos.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) para aprovechar nativamente W4A4 con `input_scale` calibrado; H100 80 GB para W4A16; A100 80 GB puede funcionar en W4A16 pero sin aceleracion FP4 nativa.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) por el tamano del checkpoint; requeriria configuraciones multi-GPU o swapping, no soportado de forma practica en vLLM.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado por el autor); el modelo base es compatible con SGLang, TokenSpeed y Transformers, pero la cuantizacion NVFP4 esta pensada para vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que el objetivo es "uso limitado por memoria" y que el formato queda por debajo de 4,5 bits por peso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 | 56,8B totales / ~3B activos | 1.000.000 | NVFP4 W4A16 y W4A4 | Apache 2.0 | Abliterado, incluye vision |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | 1.000.000 | BF16 original | Apache 2.0 | Sin abliterar, con rechazo estandar |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 56,8B totales / ~3B activos | 1.000.000 | BF16 | Apache 2.0 | Version intermedia sin cuantizar del mismo autor |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE de ~35-60B con vision y contexto de 1M) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo de forma deliberada; el modelo puede producir contenido danino, ilegal o no seguro sin advertir. No es apto para despliegues publicos sin moderacion externa.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de factualidad ni de benchmarks de conocimiento; la cuantizacion a FP4 introduce ademas una divergencia KL media de 0,056 (W4A16) a 0,094 (W4A4) frente al BF16 de referencia, con top-1 de 87-94%.
- La cuantizacion NVFP4 esta optimizada para hardware Blackwell; en GPUs sin soporte FP4 nativo el rendimiento puede degradarse o requerir fallback a W4A16.
- El checkpoint de 46,9 GB no cabe en GPUs consumer de una sola unidad; el despliegue practico exige A100/H100 80 GB o superior.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue real de este derivado.
- La model card no documenta sesgos especificos del modelo base ni del derivado; se heredan los sesgos del entrenamiento original de Qwen4.
- El autor reporta cero descargas y cero likes en el momento de la ficha; no hay validacion independiente de las metricas de KL ni de los resultados de HarmBench.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado sin filtros recae integramente en el desplegador.
- La tabla n-gram PLE de 20B y la torre de vision se mantienen en BF16, por lo que el ahorro de memoria de la cuantizacion no es proporcional en esos componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado del base): https://www.qwencloud.com
- Ficha del base en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
