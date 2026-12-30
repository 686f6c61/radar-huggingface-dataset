# Claudekingkang/aura-offline-movie-studio

## Resumen

AURA ZeroAlloc-CG es un motor de inferencia y un paquete de scripts publicado por el usuario Claudekingkang en Hugging Face (repositorio `Claudekingkang/aura-offline-movie-studio`) que permite ejecutar modelos de difusion de gran tamano en `bfloat16` sin cuantizar sobre GPU de consumo. El propio repositorio no contiene pesos: incluye el codigo del motor (`zeroalloc_cg.py`), un CLI de renderizado (`local_zeroalloc_render.py`), metricas de telemetria y soporte para modelos de terceros como Wan 2.2 I2V-A14B (27B MoE), Wan 2.2 14.3B, Z-Image-Turbo 6B, FLUX.1-dev 12B y LTX-2.5 22B.

La propuesta tecnica es reducir la huella de memoria en GPU mediante una combinacion de gestor de memoria contiguo en anillo de dos ranuras, paginacion directa desde NVMe por bloques, fusion de LoRA en vuelo en `float32` y un mecanismo de salida temprana basado en el bloque 0 y una expansion de Taylor de segundo orden (Newton-Gregory). Los datos publicados por el autor reportan picos de 5,02 a 6,48 GB de VRAM para modelos que en `bfloat16` ocupan decenas de GB.

Es relevante ahora porque propone una alternativa sin cuantizacion de 4 bits a la hora de desplegar modelos de generacion de video y difusion de difusion transformer (DiT). Toda la evidencia disponible es autonomo-reportada en la model card; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para modelos de difusion transformer (DiT); no es un modelo con pesos propios. Incluye gestor de anillo en GPU, paginador desde NVMe y salida temprana por Taylor de 2.º orden |
| Parametros totales | No disponible (no es un modelo con pesos; los modelos soportados van de 6B a 27B MoE) |
| Parametros activos | No disponible (Wan 2.2 I2V-A14B es un MoE de 27B segun la model card; no se detalla el numero de activos) |
| Longitud de contexto | No disponible (no aplica: es un pipeline de imagen a video, no un modelo de lenguaje) |
| Tipos de cuantizacion | Sin cuantizacion por diseno: pesos en `bfloat16` completos; atencion en `float16` MemEfficient SDPA en GPUs con `sm < 8.0`; fusion de LoRA rank-64 en `float32` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el codigo del motor; los pesos subyacentes pertenecen a sus autores originales (Wan-AI, lightx2v, Tongyi-MAI, hexgrad), tambien Apache-2.0 segun el autor |
| Formato de pesos | No incluidos en el repo; el motor lee `.safetensors` y genera bloques `.bin` alineados a 256 bytes en SSD |

## Arquitectura y entrenamiento

El repositorio no es un modelo entrenado, sino un motor de ejecucion. Su diseno se describe en cuatro componentes: un anillo de dos ranuras contiguas preasignadas en GPU alineadas a 256 bytes con reenlace de parametros mediante vistas sin copia (sin `cudaMalloc`/`cudaFree` continuos); un paginador de bloques desde NVMe que transmite un bloque cada vez desde `.safetensors`, fusiona las 400 capas LoRA rank-64 de LightX2V por experto en `float32` y empaqueta bloques `.bin` en SSD liberando los manejadores de `mmap` por bloque; un mecanismo de salida temprana que ejecuta el bloque 0 como sensor y omite la transmision de los bloques 1..N-1 cuando la trayectoria de denoising es suave (el autor indica que se omiten 2 de 9 pasos en Z-Image-Turbo); y un shim de SDPA para GPUs Turing (`sm < 8.0`) que mantiene pesos, normalizaciones, FFN y residuales en `bfloat16` mientras despacha la atencion en `float16`.

No se publican datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, porque el artefacto no entrena modelos: solo ejecuta pesos ajenos. Las innovaciones declaradas son de memoria e inferencia (Zero-Allocation, Bigger-Than-RAM NVMe Direct-Shard Pager, Scout-Block con Taylor de 2.º orden, Turing SDPA Shim).

## Capacidades

- Generacion de video a partir de imagen (pipeline `image-to-video`) mediante modelos de difusion transformer soportados.
- Ejecucion de pesos en `bfloat16` sin cuantizacion de 4 bits sobre GPU de 6 a 12 GB, segun las cifras del autor.
- Paginacion de bloques desde NVMe cuando el modelo supera la RAM del sistema.
- Fusion en vuelo de adaptadores LoRA (rank-64, 400 capas por experto en el caso Wan 2.2 I2V-A14B).
- Salida temprana opcional en el bucle de denoising para reducir pasos y trafico PCIe.
- Compatibilidad declarada con Wan 2.2 I2V-A14B (27B MoE), Wan 2.2 14.3B, Z-Image-Turbo 6B, FLUX.1-dev 12B y LTX-2.5 22B.
- CLI con aislamiento de procesos en cuatro fases para Windows 11 y Linux (`local_zeroalloc_render.py`).
- No dispone de capacidades de lenguaje, tool calling, agentes, vision por texto ni audio: el pipeline es exclusivamente de generacion visual.

## Casos de uso

- Renderizado de imagen a video en estacion de trabajo con GPU de 6-12 GB: el motor permite cargar Wan 2.2 I2V-A14B en `bfloat16` con un pico declarado de 5,14 GB de VRAM, evitando la cuantizacion Q4_K_M que el autor situa 4,29 GB por encima en su medicion.
- Prototipado de pipelines de video con difusion transformer en equipos sin GPU de 80 GB: el paginador NVMe permite trabajar con modelos de 26 a 52 GB en `bfloat16` con un consumo de RAM de 3,18 a 3,92 GB segun las metricas publicadas.
- Comparacion de calidad `bfloat16` frente a cuantizacion de 4 bits: el repositorio incluye `s01_bf16_vs_q4_contact.png` y una metrica de parpadeo (`flicker_ratio 1.94` frente a `2.20`) para evaluar diferencias visuales.
- Generacion de retratos y fotogramas fijos con Z-Image-Turbo 6B: el ejemplo publicado usa resolucion `576x1024` con 4,54 GB de VRAM en la fase de denoising.
- Experimentacion con LoRA propios: la fusion en vuelo de 400 capas rank-64 permite aplicar adaptadores sin almacenar variantes del modelo completo.
- Automatizacion de renderizado por lotes en local: el CLI aislado en procesos facilita ejecutar trabajos encadenados y liberar memoria entre fases.
- Investigacion sobre politicas de salida temprana en denoising: el bloque sensor y la expansion de Taylor de segundo orden son componentes reutilizables para estudiar ahorro de pasos y trafico PCIe.

## Benchmarks y rendimiento

No hay benchmarks academicos (MMLU, HumanEval, GSM8K, FVD, CLIP-score) en la informacion disponible. El autor publica unicamente telemetria de memoria y una metrica de parpadeo propia:

| Prueba | Modelo (bfloat16 sin cuantizar) | VRAM pico | RAM anfitrion | Resultado declarado |
|---|---|---|---|---|
| Prueba 3 | Wan 2.2 I2V-A14B (52,36 GB, 27B MoE + 800 LoRA) | 5,14 GB SMI (4,59 GB torch) | 3,18 GB RSS en denoising (10,55 GB empaquetado) | -90,2 % VRAM; -4,29 GB frente a Q4_K_M; `flicker_ratio 1.94` frente a `2.20` (-11,8 %) |
| Prueba 2 | Wan 2.2 14.3B (26,18 GB) | 5,02 GB SMI (4,79 GB torch) | 3,92 GB `VmHWM` | Anteriormente fallaba con 51 GB de RAM |
| Prueba 1 | Z-Image-Turbo 6,15B (`576x1024`) | 4,54 GB en denoising (6,48 GB con VAE) | 20,39 GB en carga | Antes 13,34 GB con OOM; 2 de 9 pasos omitidos (19,54 GB de PCIe ahorrados) |

Estos datos son autonomo-reportados por el autor y no han sido reproducidos de forma independiente segun la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,02-5,14 GB de pico SMI para Wan 2.2 14.3B y A14B con el motor ZeroAlloc-CG; 4,54 GB en denoising y 6,48 GB incluyendo el VAE para Z-Image-Turbo 6B en `576x1024`.
- RAM anfitrion: 3,18 GB de RSS durante denoising en la prueba de A14B y 20,39 GB durante la carga de Z-Image-Turbo; el empaquetado de bloques en SSD alcanza 10,55 GB de pico.
- Almacenamiento: SSD NVMe, necesario para la paginacion por bloques alineados a 256 bytes; los modelos de 26-52 GB no caben en RAM convencional en la configuracion descrita.
- GPU probadas: Tesla T4 (Turing, `sm < 8.0`), segun las pruebas del autor; no hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: el autor afirma compatibilidad con GPUs de 6-12 GB, pero no detalla modelos concretos.
- Despliegue: motor propio (`zeroalloc_cg.py` y `local_zeroalloc_render.py`) sobre PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se cuantifica un ahorro de trafico PCIe de 19,54 GB en Z-Image-Turbo y la omision de 2 de 9 pasos en el mismo modelo.

## Comparativa con modelos similares

No hay modelos comparables en sentido estricto: el artefacto es un motor de inferencia, no un modelo. Como referencia, se comparan los modelos que ejecuta frente a su ejecucion cuantizada en 4 bits, segun los datos del propio autor:

| Aspecto | AURA ZeroAlloc-CG (bfloat16) | Ejecucion Q4_K_M (4 bits) | Alternativa cuantizada de menor tamano |
|---|---|---|---|
| Precision de pesos | `bfloat16` completo | 4 bits (Q4_K_M) | No disponible |
| VRAM pico en Wan 2.2 I2V-A14B | 5,14 GB | 9,43 GB (4,29 GB mas, segun el autor) | No disponible |
| Calidad subjetiva | `flicker_ratio 1.94` | `flicker_ratio 2.20` | No disponible |
| Licencia | Apache-2.0 (motor) | Segun el runtime y los pesos | No disponible |
| Requisito de almacenamiento | SSD NVMe con bloques `.bin` | No disponible | No disponible |

## Limitaciones y advertencias

- Evidencia autonomo-reportada: no hay benchmarks independientes ni evaluaciones de calidad (FVD, CLIP-score, consistencia temporal medida con herramientas estandar) en la informacion disponible.
- Repositorio con 0 descargas y 0 likes y 0,0 GB de tamano: no incluye los pesos y su validacion externa es nula en el momento de la consulta.
- Dependencia de SSD NVMe: el rendimiento depende del ancho de banda de almacenamiento; los modelos de 26-52 GB no se cargan en RAM convencional segun la configuracion descrita.
- Salida temprana heuristica: omitir bloques en funcion de la trayectoria de denoising puede degradar la calidad en escenas complejas; no se documentan criterios de error ni evaluaciones exhaustivas.
- Shim de atencion en `float16` para Turing: mezcla de precisiones en la atencion que puede afectar a la fidelidad numerica frente a un kernel `bfloat16` nativo.
- Licencia: el codigo es Apache-2.0, pero los pesos subyacentes pertenecen a terceros (Wan-AI, lightx2v, Tongyi-MAI, hexgrad) y sus condiciones de uso comercial deben verificarse en sus repositorios originales.
- No se documentan sesgos, idiomas soportados ni restricciones de contenido del pipeline; la generacion de video puede generar contenido no fiel a la imagen de entrada y no hay controles descritos.
- Ausencia de datos de latencia y throughput: no se puede estimar el coste de produccion con la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Claudekingkang/aura-offline-movie-studio
- Codigo fuente y estudio de escritorio: https://github.com/mrpresidentking/offline-movie-studio
- Pesos subyacentes mencionados por el autor: Wan-AI (modelos Wan 2.2), LightX2V (adaptadores LoRA), Tongyi-MAI y hexgrad; no se proporcionan URL directas en la informacion disponible.
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
