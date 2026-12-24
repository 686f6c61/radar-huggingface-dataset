# FlagRelease/MiniMax-M3-mthreads-FlagOS

## Resumen

MiniMax-M3-mthreads-FlagOS es la adaptacion cross-chip del modelo MiniMax-M3 realizada por la comunidad Zhongzhi FlagOS, publicada bajo el identificador FlagRelease. MiniMax-M3, lanzado el 1 de junio de 2026, es un modelo multimodal nativo con arquitectura de atencion dispersa propia denominada MSA y una ventana de contexto de 1M de tokens. El paquete que nos ocupa reempaqueta los pesos originales para su despliegue sobre aceleradores MThreads (MTT S5000) mediante la pila de software unificada FlagOS, con soporte de inferencia a traves de sglang 0.5.11.

El modelo destaca por combinar tres capacidades que la model card presenta como unicas en un modelo abierto: rendimiento frontera en codigo y agentes, contexto ultralargo de 1M y multimodalidad nativa (texto e imagen). El repositorio contiene 434.531.722.752 parametros en pesos safetensors con codigo personalizado (`minimax_m3_vl`), ocupa 869,2 GB en el Hub y se distribuye bajo licencia Apache 2.0. Su relevancia practica es la portabilidad: permite desplegar el mismo modelo sobre hardware no NVIDIA con scripts y contenedores preconfigurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion dispersa propietaria MSA (MiniMax Sparse Attention) y codigo personalizado (`minimax_m3_vl`) |
| Parametros totales | 434.531.722.752 (aprox. 434,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | BF16 (formato de referencia en el despliegue documentado); otros tipos no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La innovacion central declarada es la arquitectura de atencion dispersa propietaria MSA (MiniMax Sparse Attention), que segun la model card reduce el coste computacional por token a 1/20 del de la generacion anterior con 1M de contexto, con una aceleracion de 9x en prefilling y 15x en decodificacion. El modelo es multimodal nativo: procesa texto e imagen en la misma arquitectura, lo que se refleja en el tipo `minimax_m3_vl` del repositorio. Los pesos suman 434,5 mil millones de parametros, lo que sugiere un modelo de gran escala con posible mezcla de expertos, aunque la model card proporcionada no detalla el numero de parametros activos ni la composicion del dataset de entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card si documenta que la adaptacion a FlagOS se valido mediante benchmarks comparativos frente a la pila nativa de NVIDIA (FlagEval), y que el modelo se distribuye en BF16 como formato de referencia para el despliegue en MTT S5000.

## Capacidades

- Generacion de texto en chino e ingles con contexto de hasta 1M de tokens.
- Capacidades de programacion y tareas agenticas de nivel frontera: la model card reporta 59,0% en SWE-Bench Pro, por encima de modelos como GPT-5.5 y Gemini 3.1 Pro segun sus cifras de referencia.
- Multimodalidad nativa de imagen y texto: admite entradas de imagen (por ejemplo, en formato base64 via `image_url`) y tareas de comprension documental, con resultados en OmniDocBench superiores a los de Gemini 3.1 Pro segun el autor.
- Razonamiento de largo horizonte y ejecucion autonoma: se documenta un caso real en el que el modelo opero de forma autonoma durante cerca de 12 horas para reproducir un articulo premiado en ICLR, y otro en el que llevo la utilizacion de un kernel FP8 GEMM del 7,6% al 71,3% en ~24 horas (9,4x de aceleracion).
- Capacidades de matematica y razonamiento cientifico inferidas por los resultados de GPQA Diamond (83,68 en la variante FlagOS), sin desglose adicional en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Aplicaciones de comprension documental multimodal: el modelo procesa imagenes junto a texto en la misma conversacion y obtiene resultados destacados en OmniDocBench, lo que lo hace adecuado para extraccion de informacion de documentos escaneados, facturas o articulos cientificos con tablas y figuras.
- Razonamiento sobre repositorios de codigo completos: con 1M de tokens de contexto y puntuacion de 59,0% en SWE-Bench Pro, puede recibir un repositorio entero o multiples ficheros y resolver incidencias, refactorizaciones o revisiones de codigo en una sola pasada.
- Agentes autonomos de larga duracion: el caso documentado de 12 horas de ejecucion autonoma sobre una tarea de investigacion indica que el modelo puede sostener bucles de planificacion-accion-evaluacion prolongados, util para tareas de investigacion reproducible o experimentacion computacional.
- Optimizacion de kernels y bajo nivel: el caso de mejora del kernel FP8 GEMM muestra su uso en ingenieria de rendimiento sobre aceleradores, donde el modelo propone combinaciones de kernels, evalua mediciones y itera.
- Despliegue en infraestructura no NVIDIA: el paquete FlagOS incluye contenedor Docker, scripts de sglang y parametros preconfigurados para MThreads MTT S5000, lo que permite a equipos con aceleradores domesticos servir el modelo sin portar manualmente la pila.
- Atencion al cliente y analisis de conversaciones largas: el contexto de 1M tokens permite mantener historiales extensos o procesar transcripciones y documentos compuestos en una unica peticion, con soporte de chino e ingles.
- Evaluacion comparativa de hardware: el paquete proporciona benchmarks de referencia (Mmbowch_en, MmStar, GPQA_Diamond, ERQA) utiles para validar la fidelidad numerica entre la pila FlagOS y la pila nativa de NVIDIA.

## Benchmarks y rendimiento

| Metrica | MiniMax-M3-Nvidia-Origin | MiniMax-M3-MThreads-FlagOS |
|---|---:|---:|
| Mmbench_en | 91,4 | 91,8 |
| MmStar | 67,33 | 66,83 |
| GPQA_Diamond | no disponible | 83,68 |
| ERQA | no disponible | 53,75 |

Otros datos declarados en la model card sin tabla comparativa: SWE-Bench Pro 59,0% (superior a GPT-5.5 y Gemini 3.1 Pro segun el autor); mejor resultado que Gemini 3.1 Pro en OmniDocBench; 9x de aceleracion en prefilling y 15x en decodificacion con 1M de contexto. La baseline NVIDIA proviene de FlagEval (enlace en la seccion de enlaces).

## Requisitos de hardware

- VRAM estimada: no es posible calcularla con los datos proporcionados. Con 434,5 mil millones de parametros en BF16 y pesos de 869,2 GB en el repositorio, el modelo no cabe en una unica GPU de consumo.
- Hardware de referencia documentado: 16 x MTT S5000 (MThreads), con `--tp-size 8 --pp-size 2 --nnodes 2` en sglang 0.5.11, formato BF16.
- GPU NVIDIA recomendadas: no disponibles en la informacion proporcionada; los modelos de esta escala suelen requerir nodos multi-GPU de centro de datos (por ejemplo, A100/H100 en paralelismo tensor y de pipeline), pero no hay dato confirmado aqui.
- GPU de consumo: no cabe en consumer GPU (RTX 4090 o equivalentes) segun el tamano de pesos.
- Opciones de despliegue: sglang 0.5.11 con plugin `sglang_fl 0.1.0`, FlagTree 0.5.2, FlagGems 5.0.2 y FlagCX; contenedor Docker publico en `harbor.baai.ac.cn`; pesos descargables con `modelscope`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este paquete.
- Latencia y throughput estimados: no disponibles; la model card declara aceleraciones relativas (9x prefilling, 15x decodificacion) sin cifras absolutas.
- El despliegue documentado limita a `--max-running-requests 1` y desactiva CUDA graphs y torch compile, lo que sugiere un rendimiento por peticion limitado y configuraciones de memoria restringidas en esta pila.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-M3-mthreads-FlagOS | 434,5 B | 1M | Apache 2.0 | Hugging Face y ModelScope (FlagRelease) | Adaptacion para MThreads/FlagOS; textos en chino e ingles; multimodal |
| MiniMax-M3-Nvidia-Origin | no disponible en la informacion | 1M (declarado) | no disponible | no disponible | Baseline NVIDIA usada en FlagEval; misma arquitectura MSA |
| Modelos comparados en la model card (GPT-5.5, Gemini 3.1 Pro, Opus 4.7, Gemini 3.1 Pro) | no disponible | no disponible | propietarias | no disponible | Solo se mencionan como referencias de resultados en SWE-Bench Pro y OmniDocBench; no hay ficha de comparacion detallada |

No se dispone de otros datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte para castellano ni para otros idiomas.
- Riesgo de alucinacion propio de modelos de gran escala; no se documentan mitigaciones especificas ni tasas de calibracion.
- Sesgos conocidos: no se proporciona informacion sobre evaluaciones de sesgo o seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio depende de codigo personalizado (`trust-remote-code`) que debe revisarse antes de ejecutar en entornos de produccion.
- Tamano prohibitivo para infraestructura de consumo: 869,2 GB de pesos y 434,5 mil millones de parametros requieren un clúster multi-nodo.
- El despliegue documentado esta orientado a MThreads MTT S5000 con 16 aceleradores y sglang 0.5.11; la pila FlagOS puede no ofrecer el mismo rendimiento o soporte de funcionalidades que la pila nativa de NVIDIA.
- La configuracion de servidor documentada usa `--max-running-requests 1`, lo que limita el throughput concurrente en esta guia.
- La ventana de 1M tokens con atencion dispersa puede degradar la fidelidad en tareas de recuperacion exacta dentro del contexto extenso; no se proporcionan resultados de evaluacion especificos de agujas en pajar.
- No se documentan capacidades de tool calling ni funcionamiento con modo de razonamiento explicito (etiquetas think) para este paquete.
- Los resultados de benchmarking declarados por el autor (SWE-Bench Pro, OmniDocBench) no se acompanan de detalle de protocolo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniMax-M3-mthreads-FlagOS
- FlagEval (baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=4164
- AnythingLLM: https://anythingllm.com/
- Contenedor Docker: `harbor.baai.ac.cn/flagrelease-public/flagrelease-minimaxm3-mthreads-tree_0.5.2-gems_5.0.2-sglang_0.5.11-plugin_01.0-cx_none-python_3.10.12-torch_2.9.0-pcp_musa4.3.5-gpu_mthreads001-arc_amd64-driver_3.3.6-server:minimax-m3-mthreads-20261218`
- Descarga de pesos con ModelScope: `modelscope download --model FlagRelease/MiniMax-M3-mthreads-FlagOS --local_dir /data/MiniMax-M3`
- Repositorio o paper de MSA: no disponibles en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
