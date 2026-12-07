# ISEEKYAN/Inkling-2-Mini-CED-LoRA

## Resumen

Inkling-2-Mini-CED es un adaptador LoRA publicado por el usuario ISEEKYAN sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE de 26.400 millones de parametros totales y aproximadamente 3.000 millones activos, con atencion Multi-Head Latent Attention (MLA) y capas globales sin embeddings posicionales (NoPE). El adaptador no reentrena el modelo base: aplica unos 45 millones de tokens de autodestilacion LoRA pura-KL en dos fases para comprimir de forma arquitectonica la cache KV y acelerar el prefill en contextos largos, manteniendo congelados los pesos originales.

El problema que aborda es el muro de memoria de la cache KV en contextos de hasta 1 millon de tokens: en el modelo base, esa cache ocupa 9,00 GiB en NVFP4 y 32,00 GiB en BF16, lo que impide ejecutar contextos largos en GPUs de 16 GB. La propuesta combina cuatro etapas (NoPE-MLA absorbida, Looped-CED, cache KV por niveles frio/caliente y cold KV compacta) para reducir esa cache hasta 2,25 GiB en NVFP4 a 1M de tokens, es decir, entre 2,67x y 4,00x menos que el base y hasta 14,2x menos que en BF16, con una ganancia adicional de velocidad de prefill en frio de 1,36x a 1,52x entre 32K y 256K tokens.

Es relevante ahora porque demuestra que es posible comprimir la cache KV de forma puramente arquitectonica (sin trucos de cuantizacion agresiva a 2 bits) mediante LoRA de bajo coste, y porque mantiene paridad funcional en tareas cortas y en RULER hasta 1M, ademas de conservar el soporte nativo de decodificacion especulativa DFlash 2. El repositorio ocupa 1,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y capas globales NoPE; 24 capas fisicas desplegadas en 48 visitas logicas mediante bucle de 3 pasadas (L6..L17); adaptador LoRA con pipeline NoPE-MLA + Looped-CED + cache KV por niveles |
| Parametros totales | 26.400 millones (modelo base); adaptador LoRA de aproximadamente 45 millones de tokens de entrenamiento y +46 MiB de pesos adicionales en el checkpoint |
| Parametros activos | Aproximadamente 3.000 millones (MoE del modelo base) |
| Longitud de contexto | Hasta 1.000.000 de tokens (RULER al 100% hasta 1M segun la model card) |
| Tipos de cuantizacion | NVFP4 (referencia de la model card), BF16, EXL3 3,3 bpw; FP8 para la cache KV caliente |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26.400 millones de parametros totales y unos 3.000 millones activos, organizado en 24 capas fisicas que se recorren como 48 visitas logicas gracias a un bucle intermedio de tres pasadas sobre L6..L17. Las capas globales usan NoPE (sin embeddings posicionales) con MLA, lo que permite absorber matrices sin cache `k_rope`. El adaptador introduce cuatro modificaciones encadenadas sobre pesos congelados: (1) absorcion NoPE-MLA que reduce la anchura KV de 2048d a 1536d mediante SVD conjunta por cabeza, con retencion de varianza del 99,14%-99,55% y paso de GQA 3:1 a MQA 24:1; (2) Looped-CED que recorta el bucle de 3 a 2 pasadas en el prefijo frio, descartando `c_11`/`c_17` y reduciendo las fuentes KV compartidas de 8 a 4, con ahorro del 27,1% en FLOPs de MoE, 25,0% en SWA local y 37,5% en atencion global cuadratica; (3) cache KV por niveles con zona caliente exacta de 2048 tokens y prefijo frio comprimido; y (4) cold KV compacta de 4x1536 a 4x1024, conmutada en tiempo de ejecucion mediante la variable `VLLM_INKLING_COLD_DIM`.

El entrenamiento del adaptador consiste en unos 45 millones de tokens de autodestilacion LoRA pura-KL (`ce_weight = 0`) en dos fases desacopladas: la fase A (23 millones) pule la MLA caliente de 8 fuentes y los LoRA de pass/MoE, y la fase B (22 millones) congela al 100% la fase A y entrena solo los adaptadores del prefijo frio sobre CoT on-policy de 10K-124K tokens (ICL many-shot, libros, QA multi-documento) y repositorios/multihop de 64K. No hay preentrenamiento adicional ni trucos de cuantizacion a 2 bits. Las visitas 0..4 permanecen bit-exactas y congeladas para conservar la decodificacion especulativa DFlash 2 (2,64x mas rapida en decodificacion larga).

## Capacidades

- Generacion de texto y razonamiento de cadena larga (CoT) con contexto de hasta 1M de tokens.
- Procesamiento de contextos extensos con cache KV comprimida: RULER al 100% hasta 1M tokens segun la model card.
- Razonamiento multi-paso y tareas de QA multi-documento (evaluado en LongBench-v2).
- Decodificacion especulativa nativa DFlash 2, con 2,64x de aceleracion en decodificacion larga.
- Capacidades heredadas del modelo base `thinkingmachines/Inkling-2-Mini` (no detalladas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: el modelo puede ingerir repositorios de hasta 64K tokens (segun la composicion del dataset de la fase B) y responder preguntas de arquitectura o multi-hop sobre el codigo, aprovechando la cache KV comprimida para mantener el contexto completo en memoria.
- QA sobre libros y documentacion extensa: con 1M de tokens de contexto y RULER al 100%, es adecuado para consultas sobre corpus de libros completos o manuales tecnicos sin troceado.
- Evaluacion many-shot in-context learning: el entrenamiento incluye ICL many-shot, por lo que el modelo puede resolver tareas nuevas con decenas o cientos de ejemplos en el prompt dentro de la ventana extendida.
- Despliegue en GPUs de consumo de 16 GB: con la cold KV compacta en NVFP4 (2,25 GiB a 1M) y pesos EXL3 de 3,3 bpw (aproximadamente 11,4 GiB), cabe en una RTX 5080 para experimentacion con contextos largos.
- Servidores de inferencia con vLLM: la conmutacion en tiempo de ejecucion entre `VLLM_INKLING_COLD_DIM=1536` y `1024` permite ajustar el equilibrio entre calidad y memoria por despliegue sin cambiar de checkpoint.
- Aceleracion de pipelines de prefill en produccion: la mejora de TTFT de 1,36x a 1,52x entre 32K y 256K reduce la latencia de primera respuesta en aplicaciones que reciben prompts largos (por ejemplo, resumenes de reuniones o auditorias de documentos).
- Razonamiento multi-documento con CoT: la fase B entrena sobre CoT on-policy de 10K-124K, adecuado para tareas de sintesis que requieren encadenar evidencia de varias fuentes.

## Benchmarks y rendimiento

| Benchmark | Base | CED 1536 | CED 1024 |
|---|---|---|---|
| 668 tareas cortas (micro ponderada) | 85,10% | 85,74% | no disponible |
| LongBench-v2 Full-503 | 55,07% | 54,08% | 52,49% |
| LongBench-v2 Long (100K-128K) | 38,9% | 42,6% | 38,9% (empate con base) |
| LongBench-v2 Short | no disponible | no disponible | 65,0% |
| RULER hasta 1M | no disponible | 100% | 100% |
| Cold-HEFix | no disponible | no disponible | 94% |

| Metrica de eficiencia | Base NVFP4 | CED 1536 NVFP4 | CED 1024 NVFP4 |
|---|---|---|---|
| Cache KV a 1M | 9,00 GiB | 3,38 GiB (2,67x) | 2,25 GiB (4,00x) |
| Cache KV a 1M en BF16 | 32,00 GiB | 9,5x menor | 14,2x menor |
| Aceleracion de prefill en frio (TTFT) | 1,00x | 1,36x (32K) - 1,52x (256K) | no disponible |
| Decodificacion larga (DFlash 2) | 1,00x | 2,64x | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en EXL3 3,3 bpw de aproximadamente 11,4 GiB (12,3 GB) mas cache KV de 2,25-3,38 GiB en NVFP4 a 1M de tokens segun la variante.
- GPU recomendadas: RTX 5080 de 16 GB validada por el autor; GPUs de 24 GB o mas (RTX 4090, A100, H100) para mayor margen en contextos largos o BF16.
- Cabe en GPU de consumo: si, en RTX 5080 de 16 GB con cuantizacion EXL3 y cold KV compacta; en 1M de tokens NVFP4 encaja de forma nativa segun la model card.
- Opciones de despliegue: vLLM (con la variable `VLLM_INKLING_COLD_DIM`), ExLlamaV3 (EXL3) y el runtime `xzzqqq/flint-5080`; llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: TTFT de prefill en frio entre 1,36x y 1,52x mas rapido que el base de 32K a 256K, aproximandose a 1,60x hasta 1M; decodificacion larga 2,64x mas rapida con DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV a 1M | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-CED (este) | 26,4B totales / ~3B activos | 1M | 2,25-3,38 GiB NVFP4 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B totales / ~3B activos | 1M | 9,00 GiB NVFP4 / 32,00 GiB BF16 | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no ha sido preentrenado desde cero: depende completamente del modelo base `thinkingmachines/Inkling-2-Mini` y hereda sus sesgos y limitaciones, no detallados en la informacion disponible.
- La compresion de la cache KV introduce perdida de calidad medible: LongBench-v2 Full-503 baja de 55,07% a 54,08% (1536) y 52,49% (1024), y la variante 1024 solo empata con el base en la franja Long (38,9%).
- El prefijo frio descarta `c_11`/`c_17` y la pasada 3, por lo que la fidelidad depende de la ventana caliente de 2048 tokens; prompts con informacion critica muy al inicio y preguntas de recuperacion exacta pueden degradarse.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias habituales de modelos generativos en contextos largos.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue sin evaluacion adicional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por separado; su licencia no figura en la informacion proporcionada.
- El despliegue requiere versiones especificas de vLLM con soporte para `VLLM_INKLING_COLD_DIM` y del runtime EXL3/flint-5080; no se documentan rutas alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ISEEKYAN/Inkling-2-Mini-CED-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime flint-5080: https://github.com/xzzqqq/flint-5080
- Paper MLA (arXiv:2405.04434): https://arxiv.org/abs/2405.04434
- Paper arXiv:2405.05254: https://arxiv.org/abs/2405.05254
- Paper arXiv:2404.06654: https://arxiv.org/abs/2404.06654
- Paper arXiv:2412.15204: https://arxiv.org/abs/2412.15204
