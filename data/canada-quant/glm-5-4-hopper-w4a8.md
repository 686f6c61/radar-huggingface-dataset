# canada-quant/GLM-5.4-Hopper-W4A8

## Resumen

GLM-5.4-Hopper-W4A8 es una cuantizacion de precision mixta del modelo multimodal GLM-5.4 de Z.ai (zai-org), publicada por Canada Quant Labs Inc. (CQL). Se trata de un modelo MoE de tipo LoopLM con arquitectura multimodal (image-text-to-text) de 391.597.995.010 parametros totales segun metadatos del Hub, con 78 capas fisicas expandidas a 106 slots de ejecucion efectivos mediante un nucleo en bucle ejecutado dos veces (`loop_cycles=2`), mas una capa MTP fisica (NextN) en la capa 78 y un codificador de vision de 24 capas.

La relevancia de esta variante reside en su objetivo de despliegue en hardware Hopper: cuantiza el tronco MoE de 75 capas a MXFP4 E2M1 con grupo de 32 (W4A8) y mantiene atencion, MLP compartido y capa MTP en FP8 E4M3 con bloques de 128, reduciendo el peso del repositorio a 417,1 GB (388,4 GiB segun la model card) frente a los 705 GiB de la version FP8 de referencia. Segun el autor, esto permite ejecutar el modelo en 8x H100 80GB y contexto nativo de 1.048.576 tokens con MTP-3 y CUDA graphs en 8x H200 141GB, con una regresion de calidad minima frente al modelo FP8.

La cuantizacion se realizo directamente desde los pesos BF16 de zai-org/GLM-5.4-BF16, sin doble cuantizacion, preservando en BF16 las invariantes arquitectonicas del bucle, routers, normalizaciones, embeddings, `lm_head`, proyecciones del indexador DSA y el codificador de vision completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopLM multimodal MoE con 78 capas fisicas y 106 slots de ejecucion efectivos (26 prelude + nucleo en bucle de 28 capas ejecutado dos veces + 24 coda), MLA Dual-Bank + atencion dispersa DSA Top-2048, atencion de ventana deslizante de 128 tokens en el ciclo 1, capa MTP fisica 78 y codificador de vision de 24 capas |
| Parametros totales | 391.597.995.010 (metadatos del Hub); la model card describe el modelo base como MoE multimodal de 754B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) nativo; 229K en modo rapido sobre 8x H100 80GB y >1M en modo sharded |
| Tipos de cuantizacion | W4A8 MXFP4 E2M1 (grupo 32) en 75 capas MoE del tronco; Block-128 FP8 E4M3 en atencion, indexador, MLP denso, expertos compartidos y capa MTP 78; BF16 sin cuantizar en 892 tensores (bucle, routers, normas, embeddings, `lm_head`, indexador y vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato compressed-tensors, libreria vllm) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 es un MoE multimodal de tipo LoopLM: 78 capas fisicas que se expanden a 106 slots de ejecucion efectivos, con un preludio de 26 capas, un nucleo en bucle de 28 capas ejecutado dos veces (`loop_cycles=2`) y una coda de 24 capas. Incorpora atencion MLA Dual-Bank combinada con atencion dispersa DSA Top-2048, atencion de ventana deslizante de 128 tokens en el primer ciclo, una capa MTP (NextN) fisica en la posicion 78 y un codificador de vision de 24 capas con merger. Los detalles de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion de esta variante, realizada por Canada Quant Labs, aplica Min-MSE con busqueda de escalas UE8M0 para MXFP4 E2M1 (`group_size=32`) sobre las 75 capas MoE del tronco (57.600 proyecciones de expertos enrutados, coseno medio 0,993771, minimo 0,992604, sin valores no finitos). Los 676 tensores de atencion, indexador (`wq_b`/`wk`), MLP denso (capas 0-2) y expertos compartidos, junto con los 768 tensores de expertos enrutados de la capa MTP 78 (1.444 tensores en total, coseno medio 0,999650), se cuantizan a FP8 E4M3 con bloques de 128. El despacho de kernels en SM90a se realiza mediante compressed-tensors en precision mixta: `HummingGroupedExperts` (w=float4e2m1, a=float8_e4m3fn) para las 75 capas MoE, `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` para 510 lineales del tronco y 8 de MTP, `FlashInferExperts` FP8 para la capa MoE de MTP, y 218 lineales del tronco mas 5 de MTP en BF16 sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto), con pipeline `image-text-to-text`.
- Modos de esfuerzo de razonamiento nativos de GLM-5.4: `low`, `high` y `max`.
- Generacion de codigo, con resultados medidos en HumanEval de hasta 98,78% en esfuerzo `high`.
- Razonamiento matematico, con GSM8K medido entre 97% y 98% en los tres niveles de esfuerzo.
- Conocimiento general y razonamiento avanzado, con MMLU-Pro medido entre 84% y 88%.
- Contexto largo nativo de 1.048.576 tokens, con MTP-3 y CUDA graphs completos en 8x H200 141GB.
- Decodificacion especulativa mediante capa MTP (NextN) fisica, cuantizada a FP8 en esta variante.
- Capacidad de bucle arquitectonico (`loop_cycles=2`) que reutiliza el nucleo de 28 capas para aumentar la profundidad efectiva sin anadir parametros.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (la model card no lo detalla de forma explicita).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el pipeline `image-text-to-text` y el contexto nativo de 1M tokens permiten gestionar conversaciones multi-turno que incluyan capturas, documentos escaneados o fotos de producto, manteniendo el historial completo sin truncamiento.
- Generacion de codigo en produccion: con HumanEval medido en 98,78% (esfuerzo `high`) y ejecucion FP8 nativa en SM90a, el modelo puede integrarse en pipelines de revision y generacion de codigo sobre infraestructura Hopper existente.
- Analisis de documentos extensos con soporte visual: informes financieros, contratos o expedientes de cientos de miles de tokens combinando texto e imagenes, aprovechando la ventana de 1M y la atencion dispersa DSA Top-2048.
- Razonamiento matematico y cientifico por niveles de esfuerzo: seleccionar `low` para consultas rapidas o `max` para problemas complejos (AIME 2025, GSM8K) segun presupuesto de latencia y coste.
- Despliegue de un modelo frontera en cluster Hopper propio: la cuantizacion W4A8 reduce la huella a 51,9 GiB/GPU en 8x H100 80GB con MTP-3 y CUDA graphs, lo que permite servir un modelo de 754B en un nodo de 8 GPU sin recurrir a FP8 de 705 GiB.
- Evaluacion comparativa de cuantizaciones: el autor publica una suite con tres variantes (W4A8, W4A8-MXFP8Src y W4A16-GPTQ-MTP) con metricas de calidad, throughput y huella, util para elegir el compromiso entre precision y velocidad en un mismo cluster.
- Servicio de inferencia de alto rendimiento con vLLM: el repositorio esta empaquetado para `vllm/vllm-openai:glm54` con kernels compilados para SM90a, lo que simplifica el despliegue como endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan esta variante (388 GiB, 8x H100 80GB) con la referencia GLM-5.4-FP8 (705 GiB, 8x H200, sglang, `max_output_tokens = 65.536`). Las ejecuciones cuantizadas usan `max_output_tokens = 131.072`.

| Benchmark | Esfuerzo | GLM-5.4-FP8 (705 GiB, H200) | GLM-5.4-Hopper-W4A8 (388 GiB, H100) | Stop % | Bucles repetidos |
|---|---|---|---|---|---|
| GSM8K (n=100) | low | 99,00% | 98,00% | 100,0% | 0 |
| GSM8K (n=100) | high | 98,00% | 98,00% | 100,0% | 0 |
| GSM8K (n=100) | max | 98,00% | 97,00% | 100,0% | 0 |
| HumanEval (n=164) | low | 94,51% (155/164) | 95,73% (157/164) | 100,0% | 0 |
| HumanEval (n=164) | high | 98,17% (161/164) | 98,78% (162/164) | 100,0% | 0 |
| HumanEval (n=164) | max | 98,78% (162/164) | 98,17% (161/164) | 100,0% | 0 |
| MMLU-Pro (n=100) | low | 86,00% | 84,00% | 100,0% | 0 |
| MMLU-Pro (n=100) | high | 88,00% | 88,00% | 100,0% | 0 |

La model card indica que los resultados de AIME 2025 y de vision (descrito como "Vision 3/3") estan mencionados pero no se incluyen en la tabla disponible; el autor senala que las evaluaciones en H200, la comparativa vLLM frente a FP8, la ablacion con MTP desactivado y la verificacion en SGLang estan pendientes de publicacion.

Datos de rendimiento y huella publicados en la tabla comparativa de la suite:

| Variante | Tamano (GiB) | 8x H100 80GB | 8x H200 141GB | Throughput destacado |
|---|---|---|---|---|
| GLM-5.4-Hopper-W4A8 | 388,4 | 229K rapido / >1M sharded | 1M nativo + MTP-3 | no disponible |
| GLM-5.4-Hopper-W4A8-MXFP8Src | 384,2 | 229K rapido / >1M sharded | 1M nativo + MTP-3 | 135,2 tok/s (C=1, H200) |
| GLM-5.4-W4A16-GPTQ-MTP | 418,7 | 172K rapido / ~860K sharded | 1M nativo + BF16 MTP-3 | 147,9 tok/s (C=1, H200) |

## Requisitos de hardware

- VRAM estimada para inferencia: 51,9 GiB/GPU en 8x H100 80GB con MTP-3 y CUDA graphs; 49,8 GiB/GPU en modo sharded con contexto >1M; 52,6 GiB/GPU en 8x H200 141GB con 65,6 GiB/GPU de cache KV.
- GPU recomendadas: 8x H100 80GB SXM5 (SM90a) y 8x H200 141GB SXM5. Los kernels estan compilados para SM90a (DeepGEMM y FlashInfer FP8), por lo que otras arquitecturas no estan soportadas por este repositorio.
- No cabe en GPU de consumo: el peso del repositorio es de 417,1 GB y requiere un nodo de 8 GPU Hopper.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:glm54` (libreria declarada en el Hub); el autor menciona verificacion adicional en SGLang pendiente de publicacion.
- Latencia y throughput: no disponibles para esta variante concreta; la variante hermano W4A8-MXFP8Src reporta 135,2 tok/s a concurrencia 1 en H200 y la W4A16-GPTQ-MTP reporta 147,9 tok/s a concurrencia 1 en H200.
- Contexto: 229K en modo rapido sobre 8x H100 80GB, >1M en modo sharded sobre 8x H100 y 1M nativo con MTP-3 sobre 8x H200.

## Comparativa con modelos similares

| Modelo | Precision | Tamano (GiB) | Contexto | Hardware | Throughput C=1 (H200) | Licencia |
|---|---|---|---|---|---|---|
| GLM-5.4-Hopper-W4A8 (este) | W4A8 MXFP4 + Block-128 FP8 | 388,4 | 229K rapido / >1M sharded en H100; 1M nativo en H200 | 8x H100 80GB, 8x H200 141GB | no disponible | MIT |
| GLM-5.4-Hopper-W4A8-MXFP8Src | W4A8 MXFP4 desde MXFP8, MTP en MXFP4 | 384,2 | Igual que el anterior | 8x H100 80GB, 8x H200 141GB | 135,2 tok/s | MIT |
| GLM-5.4-W4A16-GPTQ-MTP | GPTQ INT4 W4A16 + Block-128 FP8, MTP en BF16 | 418,7 | 172K rapido / ~860K sharded en H100; 1M nativo en H200 | 8x H100 80GB, 8x H200 141GB | 147,9 tok/s | MIT |
| GLM-5.4-FP8 (referencia) | FP8 | 705 | 65.536 tokens de salida maximo en la evaluacion | 8x H200 141GB (sglang) | no disponible | MIT |

La variante W4A8 es la recomendada por el autor como opcion por defecto por su combinacion de calidad, throughput por lote y vision 3/3; la MXFP8Src reduce el tamano a 384,2 GiB y ofrece el mayor throughput W4A8 a concurrencia 1; la W4A16-GPTQ-MTP es la mas rapida en flujo unico pero ocupa 418,7 GiB y reduce el contexto maximo en H100. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se publican tasas de alucinacion; el autor reporta 0 bucles repetidos y 100% de tasa de parada en los benchmarks medidos, pero solo sobre muestras de 100 a 164 elementos.
- Limitaciones de contexto: en 8x H100 80GB el contexto se limita a 229K en modo rapido y requiere sharding por capas para superar 1M; el contexto nativo de 1M solo se alcanza en 8x H200 141GB.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; debe verificarse ademas la licencia del modelo base zai-org/GLM-5.4.
- Dependencia de hardware: los kernels estan compilados para SM90a (H100/H200); no es desplegable en GPU de consumo ni en arquitecturas anteriores sin recompilacion o re-cuantizacion.
- Evaluaciones parciales: la model card advierte de que las ejecuciones de evaluacion siguen en curso; faltan resultados de AIME 2025, vision detallada, ablacion con MTP desactivado y verificacion en SGLang.
- Muestras pequenas: GSM8K y MMLU-Pro se evaluaron con n=100, lo que implica intervalos de confianza amplios en las diferencias de 1-2 puntos porcentuales frente a la referencia FP8.
- Repositorio reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Cuantizacion agresiva en el tronco MoE: el coseno medio de 0,993771 en las proyecciones de expertos enrutados indica una perdida de fidelidad medible frente a BF16, aunque el autor reporta ausencia de regresion significativa en los benchmarks medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base en BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Variante W4A8-MXFP8Src: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src
- Variante W4A16-GPTQ-MTP: https://huggingface.co/canada-quant/GLM-5.4-W4A16-GPTQ-MTP
- Canada Quant Labs: https://cql.ca
