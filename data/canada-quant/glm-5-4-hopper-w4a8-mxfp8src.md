# canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src

## Resumen

GLM-5.4-Hopper-W4A8-MXFP8Src es una cuantizacion de precision reducida del modelo multimodal zai-org/GLM-5.4, un MoE con arquitectura LoopLM de 754B parametros, que comprime el checkpoint mediante MXFP4 en los expertos enrutados (W4A8) y FP8 en bloques de 128 en atencion, indexador y MLP denso. La publica canada-quant (Canada Quant Labs Inc.), un laboratorio especializado en cuantizacion para GPUs Hopper, y su proposito es que un modelo de casi 755B parametros quepa y funcione con solvencia en un nodo de 8x H100 80 GB o 8x H200 141 GB.

El modelo hereda de GLM-5.4 las capacidades multimodales (entrada de imagen y texto), el razonamiento multi-nivel con niveles low, high y max, el decodificador especulativo MTP y una ventana de contexto que alcanza el millon de tokens con DCP=8. La cuantizacion reduce el peso del repo a 384,2 GiB, con unos 51,37 GiB por GPU en 8x H100 y 52,08 GiB por GPU en 8x H200, lo que deja margen para cache KV adicional.

Su relevancia actual es practica: permite desplegar un modelo de clase frontier con vLLM en infraestructura existente sin perder de forma apreciable la calidad del checkpoint FP8 original en tareas de razonamiento, codigo y contexto largo, segun las mediciones publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopLM: transformer MoE con reciclado de capas (loop_cycles=2), encoder de vision y modulo MTP; 78 capas fisicas y 106 ranuras efectivas de LoopLM |
| Parametros totales | 754B (segun el autor; el alcance del recuento no esta verificado en Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens con DCP=8 + MTP-3; 229K con TP=8 en 8x H100 80 GB |
| Tipos de cuantizacion | W4A8 MXFP4 E2M1 (group_size=32) en expertos enrutados; Block-128 FP8 E4M3 (W8A8) en atencion, indexador y MLP denso; BF16 en normas, embeddings, lm_head, gates de router y encoder de vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), con kernel personalizado HummingGroupedExperts y FlashInferFp8DeepGEMMDynamicBlockScaledKernel en vLLM |

## Arquitectura y entrenamiento

La arquitectura es LoopLM: un MoE de tipo transformer en el que un subconjunto de capas se recorre dos veces (loop_cycles=2), de modo que las 78 capas fisicas dan lugar a 106 ranuras efectivas. Cuenta con 76 capas MoE (75 en el tronco mas la capa MTP 78), mas un encoder de vision de 24 bloques con su merger, y un modulo MTP de prediccion multi-token que sirve como decodificador especulativo. Ademas incorpora atencion con ventana deslizante (SWA) con dos bancos y un indexador DSA.

La cuantizacion realizada por el autor aplica Min-MSE MXFP4 con escala UE8M0 y group_size=32 a las 58.368 proyecciones de expertos enrutados (W4A8), con una similitud coseno media de 0,993070 y minima de 0,991947; y FP8 E4M3 en bloques de 128 a 676 proyecciones de atencion, indexador, MLP denso (L0-L2) y expertos compartidos, con coseno medio de 0,999663. Los 892 tensores restantes (normas, embeddings, lm_head, gates de router, gates de loop y encoder de vision) se conservan en BF16. Esta version se derivó del release oficial MXFP8, por lo que existe doble cuantizacion en los expertos enrutados comparado con la variante construida desde BF16.

No se proporcionan datos sobre el entrenamiento original de GLM-5.4 (tokens, composicion del corpus, uso de RLHF o DPO) mas alla de las referencias a la model card del modelo base.

## Capacidades

- Generacion de texto con razonamiento multi-nivel seleccionable (low, high, max) y salida extensa de hasta 131.072 tokens por respuesta.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) con encoder de vision de 24 bloques en BF16.
- Razonamiento matematico y resolucion de problemas: AIME 2025 con 96,67% en modo max (29/30) y GSM8K 98-99%.
- Generacion de codigo: HumanEval hasta 99,39% en modo high.
- Tool calling y parallel tool calling con salida JSON estricta: 10/10 en pruebas de llamada paralela de herramientas y JSON estricto.
- Razonamiento multi-paso y modo iterativo gracias a la arquitectura LoopLM con gates de ciclo de region.
- Decodificacion especulativa MTP (MTP-3) con la capa 78 cuantizada tambien en W4A8.
- Ventana de contexto larga real: supera una prueba NIAH de 1.012.125 tokens en 8x H100 y 8x H200.
- No se documenta soporte de audio ni de tool calling asincrono.

## Casos de uso

- Razonamiento matematico y verificacion simbolica en produccion: el modelo obtiene 96,67% en AIME 2025 y 99% en GSM8K en modo max, con capacidades de salida de hasta 131K tokens, lo que permite resolver derivaciones largas y autoverificaciones encadenadas.
- Revisión y generacion de codigo a gran escala: con 99,39% en HumanEval en modo high y estabilidad de bucle en salidas largas (8/8 paradas limpias en el test de 131K), es adecuado para asistencia de programacion en repositorios grandes donde se requiere contexto de cientos de miles de tokens.
- Analisis de documentos extensos con NIAH de 1M: al pasar la prueba de 1.012.125 tokens en H100 y H200, sirve para extraer informacion relevante en contratos, expedientes o repositorios completos en una sola pasada, con 288,6 s de prefill y 119,3 tokens/s de decodificacion en H100.
- Atendion al clientela empresarial con contexto prolongado: la ventana de 1M y el nivel de esfuerzo configurable permiten mantener historiales de meses de interaccion; conviene limitar esfuerzo a low o high para reducir latencia (125,8 a 135,2 tokens/s por flujo en H100/H200).
- Agentes con llamadas paralelas a herramientas: supera las pruebas de parallel tool calling y JSON estricto (10/10), por lo que puede integrarse en orquestadores que requieran emitir multiples llamadas estructuradas por turno.
- Procesamiento multimodal de documentos e imagenes en flujos de intake: el encoder de vision en BF16 permite extraer informacion de capturas, facturas o formularios escaneados y razonar sobre ellos dentro del mismo contexto textual.
- Evaluacion de modelos e investigacion comparativa: al publicar el autor todos los benchmarks con tres niveles de esfuerzo y reproducir las condiciones de cuantizacion, sirve como referencia para estudiar la perdida de calidad por doble cuantizacion frente a la variante BF16-sourced.
- Despliegue de batch de alta concurrencia en infraestructura Hopper: con 8x H200 alcanza 1.115 tokens/s a C=128 y en 8x H100 1.052 tokens/s, adecuado para servicios internos de generacion masiva.

## Benchmarks y rendimiento

Resultados publicados por el autor con `max_output_tokens = 131.072` y comparados contra la referencia GLM-5.4-FP8 (705 GiB):

| Benchmark | Esfuerzo | GLM-5.4-FP8 (referencia) | W4A8-MXFP8Src (384 GiB) |
|---|---|---|---|
| GSM8K (n=100) | low / high / max | 99,00% / 98,00% / 98,00% | 99,00% / 98,00% / 98,00% |
| HumanEval (n=164) | low / high / max | 94,51% / 98,17% / 98,78% | 95,12% / 99,39% / 98,78% |
| MMLU-Pro (n=100) | low / high / max | 86,00% / 88,00% / 85,00% | 81,00% / 86,00% / 85,00% |
| AIME 2025 (n=30) | low / high / max | 63,33% / 83,33% / 93,33% | 73,33% / 90,00% / 96,67% |

Pruebas de rendimiento y estabilidad declaradas:

| Prueba | Resultado en W4A8-MXFP8Src |
|---|---|
| Throughput decodificacion C=1 | 135,2 tokens/s en H200; 125,8 tokens/s en H100 |
| Throughput batch C=128 | 1.115 tokens/s en H200; 1.052 tokens/s en H100 |
| NIAH 1M tokens (8x H100, DCP=8) | Aprobado; 288,6 s de prefill, 119,3 tokens/s de decodificacion |
| NIAH 1M tokens (8x H200) | Aprobado; 195,7 tokens/s de decodificacion |
| Estabilidad de bucle en salida larga (131K) | 8/8 paradas limpias, 0 fugas |
| Tool calling paralelo y JSON estricto | 10/10 y 10/10 |
| Sondas SWA de doble banco (ciclo 0/1) | 8/8 PASS en H100 y H200 |

## Requisitos de hardware

- VRAM: aproximadamente 51,37 GiB por GPU en 8x H100 80 GB y 52,08 GiB por GPU en 8x H200 141 GB para los pesos cuantizados; el total del repo es de 384,2 GiB en disco.
- Configuracion recomendada: un nodo de 8x H100 80 GB o 8x H200 141 GB, con SM90a y los kernels HummingGroupedExperts y DeepGEMM de la imagen vLLM `vllm/vllm-openai:glm54`.
- Cabeza en GPU consumer: no, el modelo requiere 8 GPUs Hopper; no existe variante documentada para RTX 4090 ni para GPUs de menos memoria.
- Opciones de despliegue: vLLM con la imagen indicada, en modo TP=8 o TP=8 + DCP=8 (este ultimo necesario para alcanzar 1M de contexto en 8x H100).
- Latencia y throughput: 135,2 tokens/s (H200) y 125,8 tokens/s (H100) por flujo a C=1; 1.115 tokens/s (H200) y 1.052 tokens/s (H100) a C=128; prefill de 288,6 s para 1M tokens en 8x H100.
- Diferencia con la variante BF16-sourced: esta ultima logra 147,9 tokens/s en H200 a C=1 frente a los 135,2 de esta, a cambio de un tamaño mayor (388,4 GiB).

## Comparativa con modelos similares

| Modelo | Precision de origen | Expertos MTP | Tamano | H100 8x | H200 8x | Calidad destacada |
|---|---|---|---|---|---|---|
| GLM-5.4-Hopper-W4A8 | BF16, sin doble cuantizacion | Block-128 FP8 | 388,4 GiB | 1M con DCP=8 + MTP-3 / 229K con TP=8 | 1M nativo + MTP-3 | 96,7% AIME25 max; 1.052 tok/s H100 a C=128 |
| GLM-5.4-Hopper-W4A8-MXFP8Src (este) | MXFP8 | MXFP4 (group_size=32) | 384,2 GiB | 1M con DCP=8 + MTP-3 / 229K con TP=8 | 1M nativo + MTP-3 | 96,7% AIME25 max; 125,8 tok/s H100 a C=1 |
| GLM-5.4-W4A16-GPTQ-MTP | BF16, GPTQ en dos pasadas | BF16 completo | 418,7 GiB | 1M con DCP=8 + MTP-3 BF16 / 172K con TP=8 | 1M nativo + MTP-3 BF16 | 100% AIME25 max; 99,4% HumanEval; 135,2 tok/s H100 a C=1 |
| GLM-5.4-FP8 | FP8 | no disponible | 705 GiB | no disponible | no disponible | Referencia de calidad usada en las tablas del autor |

## Limitaciones y advertencias

- La cuantizacion parte del release MXFP8, de modo que los expertos enrutados sufren doble cuantizacion; el autor recomienda la variante BF16-sourced si se necesita maxima precision en tareas multimodales.
- Ligera perdida de calidad medida frente a la referencia FP8: hasta 5 puntos en MMLU-Pro con esfuerzo low (81% frente a 86%) y 2 puntos con high (86% frente a 88%). En AIME 2025 y HumanEval no solo no hay perdida, sino ligeras mejoras atribuidas por el autor a la cuantizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los tests de bucle y parada son propios del autor y no sustituyen una evaluacion externa.
- Restriccion de hardware estricta: los kernels estan especializados para SM90a (H100 y H200) y para la imagen vLLM `vllm/vllm-openai:glm54`; no hay soporte documentado para otras GPUs ni runtimes como llama.cpp u Ollama.
- Idiomas soportados no documentados; no hay corroboracion sobre calidad multilingue del modelo base.
- El alcance del recuento de parametros figura sin verificar en Hugging Face; los 754B son una cifra declarada por el autor.
- El contexto de 1M requiere DCP=8 y una configuracion especifica; sin ella, en 8x H100 80 GB con TP=8 queda limitado a 229K tokens.
- Los benchmarks tienen tamanos de muestra reducidos (n=30 en AIME, n=100 en GSM8K y MMLU-Pro), por lo que la varianza estadistica es alta.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base zai-org/GLM-5.4 y de la imagen vLLM empleada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Variante BF16-sourced: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8
- Variante GPTQ W4A16: https://huggingface.co/canada-quant/GLM-5.4-W4A16-GPTQ-MTP
- Autor: https://cql.ca
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
