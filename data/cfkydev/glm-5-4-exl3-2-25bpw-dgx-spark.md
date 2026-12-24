# cfkydev/GLM-5.4-EXL3-2.25bpw-DGX-Spark

## Resumen

GLM-5.4-EXL3-2.25bpw-DGX-Spark es una cuantizacion EXL3 (formato `mul1` trellis de ExLlamaV3) del modelo base `zai-org/GLM-5.4-BF16`, un transformer MoE de 754.000 millones de parametros con arquitectura "loop" publicado por Z.ai (zai-org). La cuantizacion la firma el usuario `cfkydev` y esta disenada especificamente para ejecutar el modelo completo en memoria unificada de dos nodos NVIDIA DGX Spark (256 GiB en total), con un checkpoint de 199 GiB y unos 2,22 bits por peso de media.

El punto diferencial es la asignacion de bits consciente del bucle: GLM-5.4 ejecuta sus 28 capas MoE centrales (capas 26 a 53) dos veces por token, de modo que la cuantizacion asigna mas bits a ese nucleo (2,5 bpw objetivo, 2,57 alcanzado) y a los MLP densos (4,0 bpw objetivo, 4,64 alcanzado), mientras comprime a 2,0 bpw las capas MoE de un solo paso (anteriores y posteriores al bucle). El `lm_head` se mantiene a 6,0 bpw y las embeddings, routers, gates de amortiguacion, normas y la torre de vision se conservan en BF16/FP16.

Es relevante porque demuestra que un modelo de 754B con capacidad multimodal (torre visual incluida) puede residir integramente en VRAM/unified memory de hardware compacto (2x DGX Spark con GB10, 200GbE RoCE v2) sin paginacion a disco, mediante tensor parallelism puro sobre NCCL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con region de bucle (glm_loop): 78 capas fisicas, 106 capas virtuales; atencion MLA/DSA con SWA-128 en Pass-2 |
| Parametros totales | 754B (metadatos del Hub: 106.641.381.378 parametros de pesos completos) |
| Parametros activos | no disponible (el checkpoint es MoE; la model card no explicita el numero de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (`mul1` trellis), bitrate global 2,22 bpw; por componente: 4,64 bpw denso, 2,07 bpw MoE exterior, 2,57 bpw nucleo en bucle, 6,00 bpw `lm_head`, 16,00 bpw BF16/FP16 en embeddings, routers, gates, normas y vision |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (31 shards, 233.649 tensores), compatible con ExLlamaV3 (`exllamav3` con parche `glm_loop`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una region de bucle: las 28 capas MoE centrales (26 a 53) se ejecutan dos veces por token, lo que equivale a 106 capas virtuales y aproximadamente el 53 % de la profundidad efectiva. El bucle se controla con gates escalares de amortiguacion (`loop_region_gate_1_{0,1}`) y una atencion SWA-128 de doble banco en el segundo paso (Pass-2). La atencion usa MLA/DSA (Multi-head Latent Attention / DeepSeek Sparse Attention). El checkpoint conserva ademas la torre de vision (`model.visual`, 347 tensores en BF16/FP16).

El proceso de cuantizacion es propio de este repositorio: asignacion de bits ponderada por el bucle (`glm54_2xspark_loop25_outer20.yaml`), con calibracion de 200 x 2048 filas/columnas y acumulacion de Hessians consciente del bucle en dos pasadas (`conversion_schedule()`, `--scaled_hessian`). Se verifico la SQNR por capa: minimo/medio/maximo de 40,21/41,34/43,03 dB en MLP densos, 25,09/26,14/31,14 dB en el nucleo en bucle y 22,85/24,11/26,39 dB en la coda exterior MoE, con error coseno de 0,00141 y 0,00248 respectivamente. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con verificacion cualitativa en codigo, matematicas y prosa (Fibonacci iterativo exacto en Python y un problema verbal de trenes resuelto correctamente).
- Capacidad multimodal: el checkpoint incluye la torre de vision completa (`model.visual`) en BF16/FP16, aunque la model card no detalla las tareas visuales soportadas.
- Razonamiento iterativo reforzado por la arquitectura de bucle: las capas centrales se aplican dos veces por token, lo que incrementa la profundidad efectiva de computo sin aumentar el numero de pesos.
- Atencion con ventana deslizante SWA-128 en el segundo paso del bucle y atencion MLA/DSA, orientada a contextos largos con cache KV reducida.
- Soporte de tensor parallelism multi-nodo (`TP=2` sobre 200GbE RoCE v2 via `EXL3_TP_MULTI_NODE=1` y `TPBackendNCCL`).
- Soporte de tool calling, agentes o modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 754B en dos DGX Spark: el checkpoint de 199 GiB cabe integramente en los 256 GiB de memoria unificada de dos nodos, dejando mas de 50 GiB para el sistema operativo, CUDA y la cache KV de MLA/DSA, sin paginacion a disco. Adecuado para laboratorios que quieran evaluar modelos frontier sin infraestructura de centro de datos.
- Investigacion en arquitecturas con bucle: al conservar los gates de amortiguacion y la estructura de doble pasada, el checkpoint permite estudiar el efecto del bucle en calidad y coste computacional, y comparar asignaciones de bits alternativas.
- Evaluacion de tecnicas de cuantizacion ponderada por profundidad efectiva: la asignacion de bits por region (denso, pre-bucle, nucleo en bucle, coda) sirve como referencia reproducible con metricas de SQNR y error coseno por capa.
- Prototipado multimodal en hardware compacto: la torre visual se mantiene sin cuantizar, por lo que el modelo puede usarse para tareas de vision-lenguaje en el mismo despliegue que el modelo de texto.
- Servicio de generacion de codigo y matematicas en entornos con requisitos de soberania de datos: al ejecutarse en dos nodos locales con RoCE, no requiere salida a la nube.
- Banco de pruebas para ExLlamaV3 y tensor parallelism multi-nodo: el repositorio incluye parches (`glm_loop.py` y `exllamav3_glm_loop_core.patch`) que anaden registro de `GlmLoopModel`, atencion dual-bank con fusion LSE y un backend NCCL puro, utiles para validar despliegues TP sobre interconexiones de 200 GbE.
- Referencia para planificacion de capacidad: las cifras de 199 GiB, 31 shards y 2,22 bpw permiten dimensionar despliegues equivalentes de modelos MoE de gran tamano en memoria unificada.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| NLL (evaluacion sanity held-out) | 1,8117 | Verificado en 8x NVIDIA H200 con `exllamav3` (`GlmLoopModel`, `layer_map len=106`, `EXL3_BC_MLA=0`) |
| Perplejidad (PPL) | 6,12 | Misma evaluacion |
| Tiempo de carga | 19,5 s | Repartido entre 8 GPU |
| SQNR MLP densos (min/medio/max) | 40,21 / 41,34 / 43,03 dB | Por capa, tras cuantizacion |
| SQNR nucleo MoE en bucle | 25,09 / 26,14 / 31,14 dB | Por capa, con Hessians combinados de 2 pasadas (`cos_err=0,00141`) |
| SQNR coda MoE exterior | 22,85 / 24,11 / 26,39 dB | Por capa (`cos_err=0,00248`) |
| SQNR `lm_head` | 41,52 dB | `cos_err=0,000043` |
| Pruebas greedy cualitativas | Correctas | Fibonacci iterativo exacto en Python; problema verbal de trenes con resultado exacto "4 hours" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 199 GiB de checkpoint, disenado para 2x NVIDIA DGX Spark con 256 GiB de memoria unificada total (aproximadamente 99,5 GiB por Spark), con mas de 50 GiB de margen para sistema operativo, CUDA y cache KV.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, arquitectura `sm_121`, interconexion 200GbE RoCE v2) como objetivo principal; verificacion realizada en 8x NVIDIA H200.
- GPU de consumo: no cabe en GPU consumer individual (el checkpoint de 199 GiB excede cualquier VRAM consumer); requiere el conjunto de dos nodos DGX Spark o un nodo multi-GPU de gran memoria.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`) con el parche `glm_loop` incluido en `patches/`; compilacion con `TORCH_CUDA_ARCH_LIST="12.1a"`; tensor parallelism `TP=2` con `EXL3_TP_MULTI_NODE=1`, `EXL3_BC_MLA=0`, `WORLD_SIZE=2`, `RANK` por nodo y `NCCL_SOCKET_IFNAME` apuntando a la interfaz RoCE. No se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponible. Solo se reporta tiempo de carga de 19,5 s en 8x H200 y la evaluacion de perplejidad; no hay cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-2.25bpw-DGX-Spark (este) | 754B (metadatos: 106,6B de pesos completos) | no disponible | EXL3 `mul1` 2,22 bpw, safetensors, 199 GiB | no disponible | Hugging Face, 0 descargas, 0 likes |
| zai-org/GLM-5.4-BF16 (modelo base) | 754B | no disponible | BF16, safetensors | no disponible | Hugging Face |
| cfkydev/GLM-5.4-DGX-Spark (Track 1) | 754B | no disponible | SGLang MXFP4 Paged Experts + DFlash2 + perfil de calidez en 2 pasadas | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes ni de modelos de la competencia en la informacion proporcionada. La comparativa se limita a las dos alternativas citadas en la model card (modelo base en BF16 y la variante Track 1 para SGLang).

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo base ni de la cuantizacion, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original `zai-org/GLM-5.4-BF16`.
- Cuantizacion agresiva: 2,07 bpw en las capas MoE exteriores y 2,57 bpw en el nucleo en bucle implican perdida de precision medible (SQNR minimo de 22,85 dB en la coda). La verificacion se limita a NLL, PPL y unas pocas pruebas greedy; no hay evaluaciones exhaustivas de calidad.
- Dependencia de parches: requiere aplicar `exllamav3_glm_loop_core.patch` y copiar `glm_loop.py` al arbol de ExLlamaV3; no funciona con versiones estandar de exllamav3 ni con otros motores de inferencia.
- Hardware muy especifico: el despliegue esta optimizado para 2x DGX Spark con GB10 (`sm_121`) y RoCE v2; la configuracion multi-nodo exige variables de entorno concretas (`EXL3_TP_MULTI_NODE`, `NCCL_SOCKET_IFNAME`, `NCCL_IB_DISABLE`) y puede fallar si la red no es compatible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una cuantizacion de baja precision, el riesgo puede ser mayor que en el modelo BF16.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o ventanas largas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es un artefacto experimental de un autor individual, no una publicacion oficial de Z.ai.
- Sin datos de entrenamiento: no se conocen tokens, composicion del dataset ni si hubo RLHF/DPO, lo que limita la evaluacion de sesgos y del comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cfkydev/GLM-5.4-EXL3-2.25bpw-DGX-Spark
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Variante Track 1 (SGLang MXFP4 Paged Experts): https://huggingface.co/cfkydev/GLM-5.4-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
