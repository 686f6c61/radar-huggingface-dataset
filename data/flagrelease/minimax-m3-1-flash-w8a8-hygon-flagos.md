# FlagRelease/MiniMax-M3.1-Flash-W8A8-hygon-FlagOS

## Resumen

MiniMax-M3.1-Flash-W8A8-hygon-FlagOS es una distribucion cuantizada en W8A8 del modelo multimodal MiniMax-M3.1-Flash, preparada por la comunidad Zhongzhi FlagOS para su ejecucion sobre aceleradores Hygon (DCU BW1000) mediante el stack FlagOS (FlagTree, FlagGems y un plugin de integracion con vLLM 0.24.0). No es un modelo nuevo: es un artefacto de despliegue que reproduce los pesos oficiales de MiniMax en formato de 8 bits con `compressed-tensors` y los empaqueta junto a una imagen Docker lista para produccion.

El modelo base pertenece a la familia Flash de MiniMax, pensada para cargas agenticas con un equilibrio agresivo entre coste y rendimiento: la model card cita mas de 200 tokens/s en uso cotidiano y una reduccion del 70 % del coste total de tareas agenticas frente a la generacion anterior. Incorpora atencion dispersa (sparse attention) mas agresiva para reducir el coste de inferencia, y en los metadatos del Hub figura como arquitectura `minimax_m3_vl`, es decir, con soporte de vision.

Su relevancia es practica: demuestra el "Day-0" de portabilidad entre nueve fabricantes de chips (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Tsingmicro e Iluvatar CoreX) con un unico stack de software, y publica validaciones comparativas frente al stack nativo de NVIDIA en H100 y frente a aceleradores no NVIDIA. El repositorio pesa 433,2 GB y declara 427.051.937.408 parametros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `minimax_m3_vl` (transformer multimodal con atencion dispersa; MoE segun el backend `--moe-backend triton` de la receta) |
| Parametros totales | 427.051.937.408 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (`--max-model-len 65536` en la receta de despliegue) |
| Tipos de cuantizacion | W8A8 (8 bits en pesos y activaciones) con `compressed-tensors`; pesos cargados en `bfloat16` |
| Idiomas soportados | chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 433,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia MiniMax-M3, identificado en los metadatos como `minimax_m3_vl`, con torre de vision y soporte de entrada de imagenes por la API de chat en formato `image_url` con base64. La model card destaca el uso de "una arquitectura de atencion dispersa mas agresiva para mejorar la eficiencia de inferencia", y la receta de vLLM especifica `--moe-backend triton`, lo que confirma que el modelo mezcla expertos. El numero exacto de expertos, el ratio de activacion y la dimension de la capa de atencion no se detallan en la informacion disponible.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se publican en esta ficha. Lo que si se documenta es la capa de sistema sobre la que se distribuye: FlagOS 2.2, con FlagTree (compilador), FlagGems (biblioteca de kernels en Triton) y FlagScale como orquestador de entrenamiento e inferencia escalable. La cuantizacion W8A8 se aplica con el formato `compressed-tensors` y se ejecuta con vLLM 0.24.0 y `custom_code` habilitado (`--trust-remote-code`).

## Capacidades

- Generacion de texto en chino e ingles con ventana efectiva de 65.536 tokens.
- Razonamiento de multiples pasos orientado a tareas agenticas, con mejoras declaradas en tareas de agente, programacion, uso de ordenador y ciberseguridad.
- Entrada multimodal de imagenes: la receta de servicio muestra peticiones `chat/completions` con `image_url` en base64.
- Capacidades de programacion y resolucion de problemas matematicos, respaldadas por los resultados publicados en `Math_500` (94,4) y `GPQA_Diamond` (91,41) para el build Hygon.
- Integracion con entornos de cliente compatibles con la API OpenAI de vLLM, incluido AnythingLLM segun la guia de la model card.
- Despliegue en paralelismo de tensor (`--tensor-parallel-size 4`), lo que permite servir el modelo repartido entre cuatro aceleradores.
- Soporte de decodificacion por lotes con `--max-num-seqs 64` y `--max-num-batched-tokens 8192` en la configuracion de referencia.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling, ni de audio.

## Casos de uso

- Agentes de automatizacion de procesos empresariales: la model card justifica el modelo por su rendimiento en tareas de agente y su reduccion del 70 % del coste total de tareas agenticas frente a la generacion anterior, con contextos de hasta 65.536 tokens para mantener el estado de procesos largos.
- Desarrollo de software asistido: el modelo declara mejoras especificas en programacion y puede servir peticiones `chat/completions` desde un IDE o desde un pipeline de CI/CD a traves de la API compatible con OpenAI que expone vLLM.
- Revision visual en produccion: la entrada de imagenes por `image_url` permite clasificacion y descripcion de capturas, diagramas o documentos escaneados, con buenos resultados en `MmbencH_en` (90,8) y `MmStar` (73) en el build Hygon.
- Analisis de ciberseguridad y triaje de alertas: el modelo declara mejoras en ciberseguridad y la evaluacion `ERQA` (65) sugiere capacidad de razonamiento sobre cuestiones de dominio especifico.
- Evaluacion comparativa de hardware sin reentrenar: al estar validado frente al stack nativo de NVIDIA en H100, permite medir en produccion el rendimiento de aceleradores Hygon con una configuracion ya empaquetada en imagen Docker y con parametros preconfigurados.
- Despliegue en entornos con restricciones de importacion de GPU: con licencia Apache 2.0 y soporte de nueve fabricantes de chips, encaja en instituciones que deben operar sobre aceleradores no NVIDIA manteniendo la misma API y los mismos scripts.
- Chat de atencion al cliente multilingue (chino e ingles): la ventana de 65.536 tokens permite conversaciones multi-turno con historial y documentos adjuntos, aunque solo en los dos idiomas soportados.

## Benchmarks y rendimiento

La model card publica una tabla comparativa entre el build nativo de NVIDIA y el build Hygon-FlagOS. Los valores de la columna NVIDIA son la linea base FlagEval; los de Hygon provienen de la validacion del stack FlagOS.

| Metrica | MiniMax-M3.1-Flash-W8A8-Nvidia-Origin | MiniMax-M3.1-Flash-W8A8-Hygon-FlagOS |
|---|---:|---:|
| MmbencH_en | 92,4 | 90,8 |
| MmStar | 72,5 | 73,0 |
| Math_500 | no disponible | 94,4 |
| GPQA_Diamond | no disponible | 91,41 |
| ERQA | no disponible | 65,0 |

Datos de rendimiento declarados en la model card (no son benchmarks de calidad sino de inferencia):

| Metrica | Valor |
|---|---|
| Reduccion de latencia del primer token (FlagOS vs. stack nativo en H100) | hasta 59,2 % |
| Mejora de throughput de salida (FlagOS vs. stack nativo en H100) | hasta 10,6 % |
| Throughput de salida en uso cotidiano | mas de 200 tokens/s |
| Eficiencia por unidad de computo con entradas de 32K tokens en T-Head | 165,0 % del nativo de NVIDIA |
| Eficiencia por unidad de computo con entradas de 32K tokens en Huawei Ascend | 99,5 % del nativo de NVIDIA |
| Eficiencia por unidad de computo con entradas de 32K tokens en Kunlunxin | 85,9 % del nativo de NVIDIA |

No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Referencia de despliegue documentada: 4 x Hygon DCU BW1000, un nodo, `--tensor-parallel-size 4`, `--pipeline-parallel-size 1`, `--data-parallel-size 1`, con `--gpu-memory-utilization 0.92` y `shm-size 32g` en el contenedor.
- El repositorio ocupa 433,2 GB en disco. Con 427.051.937.408 parametros totales, el peso en W8A8 ronda los 427 GB, por lo que no cabe en una GPU de consumo individual: requiere sharding entre, como minimo, cuatro aceleradores de gama profesional.
- No hay datos publicados de huella de VRAM exacta ni de combinaciones alternativas de hardware para este build.
- Opciones de despliegue: vLLM 0.24.0 con backend de ejecucion `mp` y `--load-format safetensors`, sobre la imagen Docker `harbor.baai.ac.cn/flagrelease-public/minimax-m3.1-flash-hygon001-flagtree-flaggems_vllm-dcp:202610201418`.
- Componentes de software exigidos: FlagTree 0.7.0+hcu3.6, FlagGems 5.3.4.post1.dev166+ged2508bcb y plugin-FL 0.3.0rc0+g27ed83379.d20260912.
- No se documenta en la informacion disponible compatibilidad con llama.cpp, Ollama ni TGI para este artefacto.
- La configuracion de referencia limita a `--max-model-len 65536`, `--max-num-seqs 64` y `--max-num-batched-tokens 8192`; el throughput declarado de mas de 200 tokens/s corresponde a "uso cotidiano" segun MiniMax y no se desglosa por hardware.
- La unica latencia cuantificada es relativa: hasta 59,2 % menos de latencia hasta el primer token en el build FlagOS sobre H100 frente al stack nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-W8A8-hygon-FlagOS | 427.051.937.408 | 65.536 tokens | MmbencH_en 90,8; MmStar 73; Math_500 94,4; GPQA_Diamond 91,41; ERQA 65 | Apache 2.0 | Hugging Face y ModelScope, en imagen Hygon |
| MiniMax-M3.1-Flash-W8A8-Nvidia-Origin | no disponible | no disponible | MmbencH_en 92,4; MmStar 72,5 | no disponible | linea base publicada en FlagEval |
| MiniMax-M3.1-Flash (pesos originales no cuantizados) | no disponible | no disponible | no disponible | no disponible | fuentes oficiales de MiniMax |

No se proporcionan en la informacion disponible modelos comparables de terceros de la misma categoria y tamano con datos verificables, por lo que no se puede establecer una comparativa frente a alternativas externas.

## Limitaciones y advertencias

- Solo se declaran dos idiomas, chino e ingles. El soporte en castellano no esta verificado y no deberia asumirse.
- Es un artefacto cuantizado en W8A8: los benchmarks publicados corresponden a esta cuantizacion y no al modelo original en bfloat16, por lo que puede haber perdida de calidad frente a la version completa (MmbencH_en baja de 92,4 a 90,8 frente al build NVIDIA).
- El modelo no publica datos de entrenamiento, composicion de dataset ni proceso de alineacion, lo que impide evaluar sesgos de origen desde la ficha.
- Riesgo de alucinacion en tareas abiertas no cuantificado: no hay resultados publicados de evaluaciones de fidelidad o tasas de alucinacion.
- La receta exige `--trust-remote-code` y el tag `custom_code`, por lo que conviene auditar el codigo remoto antes de ejecutarlo en infraestructura de produccion.
- Licencia Apache 2.0: permite uso comercial, pero las metodologias de MiniMax y los terminos del modelo base no estan detallados en el README y deben revisarse en la fuente oficial.
- La validacion del build Hygon es parcial: las metricas de NVIDIA no estan disponibles para `Math_500`, `GPQA_Diamond` y `ERQA`, lo que impide una comparacion directa completa.
- El despliegue esta atado a una version concreta de FlagTree, FlagGems y vLLM; actualizar cualquiera de ellos sin revisar el contenedor puede romper la compatibilidad del backend de kernels.
- El repositorio pesa 433,2 GB, lo que exige planificacion de almacenamiento y ancho de banda de descarga significativos.
- La adopcion actual es muy baja (38 descargas y 1 like en el momento de la ficha), lo que implica escaso soporte comunitario y poca evidencia de campo.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniMax-M3.1-Flash-W8A8-hygon-FlagOS
- Evaluacion de la linea base NVIDIA en FlagEval: https://flageval.baai.ac.cn/#/eval/detail?id=4093
- AnythingLLM: https://anythingllm.com/
- Imagen Docker de despliegue: `harbor.baai.ac.cn/flagrelease-public/minimax-m3.1-flash-hygon001-flagtree-flaggems_vllm-dcp:202610201418`
- Descarga de pesos via ModelScope: `modelscope download --model FlagRelease/MiniMax-M3.1-Flash-W8A8-hygon-FlagOS`
