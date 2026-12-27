# FlagRelease/Qwen3.8-Flash-Next-BF16-zhenwu-FlagOS

## Resumen
Qwen3.8-Flash-Next-BF16-zhenwu-FlagOS es una distribucion adaptada del modelo multimodal MoE Qwen3.8-Flash-Next, publicado originalmente por Alibaba el 26 de agosto de 2026 y adaptado por la comunidad FlagOS para chips PPU-ZW810E de Zhenwu (Pingtouge). El repositorio incluye pesos en BF16, scripts de inferencia preconfigurados y una imagen Docker que integra el stack FlagOS (FlagTree, FlagGems, plugin-FL y vLLM) para habilitar despliegue en cuestion de minutos sin recompilar kernels.

El modelo tiene 179.999.981.459 parametros totales segun los metadatos del Hub (180.000 millones aproximadamente), aunque el numero de parametros activos no figura en la informacion disponible. Su relevancia radica en dos factores: por un lado, es una verwork de un modelo multimodal de generacion textual y vision con resultados reportados en Mmbench_en (92.2) y MmStar (72.83); por otro, demuestra la portabilidad de un modelo de 180B BF16, con un repositorio de 360 GB, sobre ocho aceleradores PPU mediante tensor-parallel de 8.

La ficha describe la variante FlagOS/Zhenwu, no el modelo original de Alibaba. Las diferencias entre ambas versiones se aprecian en la tabla de evaluacion del autor, donde la variante Zhenwu obtiene valores cercanos a la linea base NVIDIA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer; detalles de rutado y atencion no disponibles) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el script de despliegue usa `--max-model-len 100000` |
| Tipos de cuantizacion | BF16 (unicas versiones publicadas en el primer lote; no se anuncia GGUF ni FP8) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 360.0 GB |
| Hardware de referencia | PPU-ZW810E 96 GB (8 a 15 placas, TP8) |
| Framework de inferencia | vLLM 0.24.0 con plugin-FL sobre FlagOS |

## Arquitectura y entrenamiento
Qwen3.8-Flash-Next es un modelo MoE multimodal: procesa texto e imagenes, como evidencian los ejemplos de invocacion con `image_url` en la model card y las metricas de vision Mmbench_en y MmStar. La informacion disponible no detalla el numero de expertos, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento original. Tampoco se documenta si hubo fase de RLHF, DPO u otro ajuste posterior; los datos de tokens de entrenamiento son no disponibles.

La innovacion destacable de esta publicacion no esta en el modelo base sino en la capa de sistema: FlagOS unifica modelo, sistema y chip mediante FlagTree (compilador unificado), FlagGems (libreria universal de operadores), FlagCX (comunicacion) y FlagScale, con un plugin de vLLM para ejecutar kernels portables sobre aceleradores de distintos fabricantes. La adaptacion se realizo el mismo dia del lanzamiento (Day-0) en ocho chips: T-Head (Pingtouge), NVIDIA, Moore Threads, Ascend, MetaX, Kunlunxin, Hygon e Iluvatar CoreX. La consistencia se validó comparando el stack FlagOS con el stack nativo de NVIDIA en benchmarks publicos de FlagEval.

## Capacidades
- Generacion de texto en chino e ingles.
- Comprension de imagenes y respuesta multimodal (entrada de texto e imagen en la API de chat completions).
- Razonamiento y conocimiento general, evidenciado por GPQA_Diamond (89.9) y MuSR (78.04) en la variante Zhenwu.
- Vision y comprension de escenas, con Mmbench_en (92.2) y MmStar (72.83).
- Servicio compatible con la API OpenAI de chat completions, con parametros como `temperature` y `max_tokens`.
- Soporte de decodificacion acelerada mediante CUDA Graphs configurados en el script de despliegue (modo FULL_AND_PIECEWISE con 21 tamanos de captura).
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en infraestructura domestica china: el repositorio permite ejecutar el modelo de 180B sobre PPU-ZW810E sin portar kernel a kernel, mediante la imagen Docker de FlagOS y tensor-parallel de 8, reduciendo el coste de entrada a infraestructura no NVIDIA.
- Descripcion y analisis de imagenes en producción: el endpoint `/v1/chat/completions` acepta imagenes codificadas en base64 dentro de `image_url`, lo que permite clasificar, describir o extraer informacion de documentos escaneados y capturas en chino o ingles.
- Asistentes conversacionales en chino: el modelo responde tanto a consultas simples como el ejemplo de la capital de China como a peticiones mas largas, lo que lo hace apto para chat multi-turno en aplicaciones orientadas al mercado chino.
- Evaluacion de razonabilidad de sistemas con herramientas de UI: la guia de AnythingLLM incluida permite montar una interfaz de chat y probar prompts rapidamente sobre el servidor vLLM local, util para prototipado interno o demos.
- Migracion de cargas existentes: las metricas de FlagEval comparan la variante FlagOS con la nativa NVIDIA, lo que facilita evaluar si una prueba de concepto en NVIDIA puede trasladarse a PPU sin reentrenar e incluso con rendimiento ligeramente superior en Mmbench_en (92.2 frente a 91.6).
- Evaluacion comparativa de modelos MoE multimodales: al estar bajo Apache 2.0 y con pesos safetensors publicos, el modelo puede integrarse como candidato en pipelines de analisis de calidad y evaluacion comparativa de modelos propios, al que se le anaden datos de GPQA_Diamond y MuSR reportados por el autor.

## Benchmarks y rendimiento
Datos publicados en la model card. La columna de la variante FlagOS corresponde a la version Zhenwu; la columna de NVIDIA corresponde a la linea base oficial referenciada en FlagEval. Los campos vacios no figuran en la model card.

| Metrica | Qwen3.8-Flash-Next-Nvidia-Origin | Qwen3.8-Flash-Next-Zhenwu-FlagOS |
|---|---:|---:|
| Mmbench_en | 91.6 | 92.2 |
| MmStar | 73.67 | 72.83 |
| GPQA_Diamond | no disponible | 89.9 |
| MuSR | no disponible | 78.04 |

Tabla de evaluacion de la model card:
- Mmbench_en 91.6 frente a 92.2: mejora de 0.6 puntos en la variante FlagOS.
- MmStar 73.67 frente a 72.83: ligera bajada de 0.84 puntos.
- No se ofrecen resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la informacion disponible.

## Requisitos de hardware
- Hardware de referencia del autor: PPU-ZW810E de 96 GB, entre 8 y 15 tarjetas, con tensor-parallel de 8. La configuracion del contenedor expone `CUDA_VISIBLE_DEVICES=8,9,10,11,12,13,14,15`.
- VRAM estimada: los pesos BF16 de 180B ocupan aproximadamente 360 GB, de modo que el modelo requiere al menos 8 aceleradores de 96 GB (768 GB agregados) en la configuracion probada. No se documenta una estimacion para cuantizaciones de 8 bits o 4 bits.
- GPUs recomendadas en la practica: PPU-ZW810E en el entorno FlagOS; para el stack NVIDIA no se publica una receta equivalente en el repositorio.
- Consumer GPU: el modelo no cabe en una GPU de consumo por su tamano, salvo que se cuantizara a 4 bits (opcion no publicada).
- Opciones de despliegue: vLLM 0.24.0 con plugin-FL; la model card emplea `--trust-remote-code`, `--tensor-parallel-size 8`, `--max-model-len 100000`, `--gpu-memory-utilization 0.85` y decodificacion con CUDA Graphs. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Otros requisitos del entorno probado: Docker 28.1.0, Alibaba Cloud Linux 3, driver 2.1.1-rbd225061717, FlagTree 0.6.1+ppu3.6, FlagGems 0.0.post1.dev3333 y plugin-FL 0.2.0, con `--shm-size=32g` y almacenamiento para 360 GB de pesos.

## Comparativa con modelos similares
| Aspecto | Qwen3.8-Flash-Next-Zhenwu-FlagOS | Qwen3.8-Flash-Next-Nvidia-Origin | Otros MoE de 180B multilingues |
|---|---|---|---|
| Parametros totales | 179.999.981.459 | no disponible (mismo modelo base) | no disponible |
| Contexto | 100000 en script de despliegue | no disponible | no disponible |
| Mmbench_en | 92.2 | 91.6 | no disponible |
| MmStar | 72.83 | 73.67 | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) | no disponible |
| Formato de pesos | safetensors BF16 | safetensors BF16 | no disponible |
| Hardware objetivo | 8 PPU-ZW810E | GPUs NVIDIA | no disponible |

La comparativa de models similares no es posible con rigor: la informacion solo permite comparar la variante FlagOS con la nativa NVIDIA del mismo modelo, cuyas cifras se muestran. No se han identificado modelos alternativos de tamaño o tarea comparables en los datos disponibles.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en los datos disponibles; los benchmarks publicados no incluyen metricas de fidelidad.
- Cobertura linguistica restringida: solo chino e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones copyleft (se recomienda verificar la LICENCIA en el repositorio porque la informacion disponible la declara Apache 2.0).
- Baja adopcion observada: 49 descargas y 0 likes en el momento de la consulta; no hay señales externas de validacion comunitaria.
- Parametros activos no publicados: impide calcular con precision la memoria de inferencia y comparar la eficiencia del MoE.
- Dependencia de hardware especifico: la receta solo se valida sobre PPU-ZW810E con el stack FlagOS; el uso en otras GPUs requiere el modelo original o portar el plugin de vLLM.
- Gran huella: 360 GB de pesos y, con `--max-model-len 100000`, memoria KV que puede requerir mas de los 8 aceleradores usados en la prueba.
- Versiones de software muy concretas (FlagTree 0.6.1+ppu3.6, FlagGems pre-release): la reproducibilidad depende de la imagen Docker `20261211`, no de paquetes estables.
- Modelo de fecha futura (creado en agosto de 2026 y actualizado en diciembre de 2026): verificad la vigencia de driver, plugin y kernel antes de comprometer un entorno de produccion.
- Los resultados GPQA_Diamond y MuSR solo aparecen para la variante Zhenwu, sin contraparte NVIDIA; no permite evaluar opiniones de perdida en esas pruebas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-Flash-Next-BF16-zhenwu-FlagOS
- Linea base NVIDIA en FlagEval (referenciada en la model card): https://flageval.baai.ac.cn/#/eval/detail?id=3928
- AnythingLLM (cliente de chat sugerido en la guia): https://anythingllm.com/
- FlagOS / FlagRelease (documentacion del stack): no disponible un enlace directo en la informacion
- Modelo original Qwen3.8-Flash-Next en ModelScope: no disponible un enlace directo en la informacion
- Resultado de busqueda web adicional: https://dsccommunity.org/ (DSC Community; no relacionado con el modelo, aparecido en la busqueda)
