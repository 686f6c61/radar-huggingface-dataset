# InterpreticAI/GALA-6-NVFP4

## Resumen

GALA-6-NVFP4 es una variante de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada por Thinking Machines Lab y reimplementada por INTERPRETIC AI. Su aportación principal es la compresion del KV cache de atencion completa: pasa de 18 KiB a 2,75 KiB por token (factor 6,55x) mediante un esquema de atencion latente (`pure_mla_512`) cuantizado a INT4, inspirado en el trabajo GALA sobre compresion de KV cache. Los pesos de los expertos conservan el formato original NVFP4 / MXFP8 y no han sido recuantizados.

El modelo mantiene la arquitectura MoE del original, acepta entrada de imagen y texto, soporta una ventana de contexto de 1.048.576 tokens y se distribuye con el modelo borrador DSpark para decodificacion especulativa. Esta pensado para despliegues en GPU de consumo: en una RTX 5090 de 32 GB se sirve directamente con este repositorio, y existe una variante W4A16-GPTQ para GPUs de 24 GB como la RTX 3090.

La relevancia actual reside en que permite sostener contextos de millones de tokens en hardware no enterprise, un escenario historicamente limitado por el coste de memoria del KV cache. El precio es una ligera perdida de precision en algunas tareas, documentada por el propio autor en su evaluacion. La licencia es Apache 2.0, sujeta a la politica de uso aceptable de Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion latente comprimida (`pure_mla_512` + INT4) |
| Parametros totales | no disponible (el recuento del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 / MXFP8 en pesos de expertos; KV cache INT4; variante W4A16-GPTQ para 24 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (19,68 GB el modelo principal; 0,64 GB el borrador DSpark) |

## Arquitectura y entrenamiento

GALA-6 parte de Inkling 2 Mini, un modelo MoE multimodal con codificador de vision y pesos de expertos en NVFP4 / MXFP8. La modificacion de INTERPRETIC AI afecta exclusivamente al layout del KV cache: cada visita de atencion completa almacena un latente de 512 dimensiones (1.024 para dos visitas) cuantizado a INT4, lo que reduce el coste por token de 18 KiB a 2,75 KiB. El checkpoint incluye el modelo de lenguaje, el codificador de vision y los pesos de atencion comprimida en un unico safetensors, mas un segundo archivo con el modelo borrador DSpark para decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor indica explicitamente que los pesos de los expertos no fueron recuantizados: la compresion se aplica solo al KV cache, lo que preserva el comportamiento del modelo base y explica que las diferencias en benchmarks sean moderadas.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Contexto extremadamente largo: hasta 1.048.576 tokens, con soporte de compresion de KV cache para sostenerlo en memoria.
- Codigo y matematicas: evaluado en GSM8K con un 96,29% tras la compresion.
- Razonamiento cientifico: evaluado en GPQA Main (56,92%).
- Comprension de documentos e imagenes: evaluado en MMMU Pro (65,49%) y PerceptionBench (42,07%).
- Tareas de contexto largo: evaluado en LongBench v2 y GraphWalks BFS.
- Decodificacion especulativa mediante el modelo borrador DSpark incluido en el repositorio.
- Servido con API compatible con OpenAI a traves de los parches de vLLM de INTERPRETIC AI.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas transversales entre modulos sin recuperacion externa, apoyandose en el KV cache comprimido para mantener el coste de memoria asumible.
- Revision de documentacion legal o contractual: la ventana de contexto permite procesar contratos y expedientes completos en una sola pasada, y la evaluacion en LongBench v2 (54,67% global, 50,93% en el subconjunto largo de 408K tokens de media) respalda el uso en tareas de comprension de documentos largos.
- Procesamiento de imagenes y texto combinados: al ser un modelo image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto con instrucciones textuales, con el codificador de vision incluido en el checkpoint.
- Asistente de investigacion sobre corpus cientificos: el rendimiento en GPQA Main (56,92%) y MMMU Pro (65,49%) lo hace util para preguntas tecnicas con soporte de figuras y tablas.
- Despliegue en estacion de trabajo con GPU de consumo: la variante W4A16-GPTQ cabe en una RTX 3090 de 24 GB y permite mantener 2,38M tokens en el pool de KV, lo que habilita prototipos de contexto largo sin infraestructura enterprise.
- Razonamiento matematico y resolucion de problemas: el 96,29% en GSM8K lo hace adecuado para tutoria automatizada o verificacion de calculos en pipelines internos.
- Servicio con API compatible con OpenAI: el repositorio incluye un script de despliegue con Docker que expone el modelo como `gala-6` en el puerto 8000, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando los mismos pesos antes y despues de la compresion del KV cache (temperatura 1.0, top_p 0.95, DSpark activo, limite de salida de 8.192 tokens; 16.384 en GPQA).

| Benchmark | N | Antes de compresion | GALA-6 |
|---|---:|---:|---:|
| GSM8K | 1.319 | 96,44% | 96,29% |
| MMLU (muestra de 500) | 500 | 78,40% | 78,20% |
| MMMU Pro (estandar, 10 opciones) | 1.730 | 65,72% | 65,49% |
| GPQA Main | 448 | 61,38% | 56,92% |
| PerceptionBench | 3.000 | 46,43% | 42,07% |
| GraphWalks BFS (F1) | 450 | 53,36% | 50,94% |
| LongBench v2 | 503 | 59,44% | 54,67% |
| LongBench v2, subconjunto largo (408K tokens de media) | 108 | 48,15% | 50,93% |

El autor senala que parte de la diferencia se debe a respuestas que alcanzan el limite de salida: el 21,5% en el modelo sin comprimir y el 24,8% en GALA-6. En los 5.302 items donde ambos modelos terminaron, la media sobre los seis conjuntos completos (todas las filas salvo MMLU y el subconjunto largo) fue de 82,24% antes y 81,35% con GALA-6.

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 19,68 GB en safetensors y el borrador DSpark 0,64 GB; a esto hay que sumar el pool de KV cache, que con el layout comprimido consume 2,75 KiB por token.
- GPU recomendadas: RTX 5090 (32 GB) con la imagen `vllm/vllm-openai:v0.35.0` para este repositorio; RTX 3090 (24 GB) con la build HyperInkling SM86 y la variante GALA-6-W4A16-GPTQ.
- Cabe en GPU de consumo: si, en RTX 5090 y RTX 3090 segun la tabla del autor. En una RTX 3090 de 24 GB el pool de KV admite 2,38M tokens con la variante GPTQ.
- Opciones de despliegue: exclusivamente vLLM con los parches de INTERPRETIC AI (repositorio `gala-6-vllm`). El autor indica que vLLM estandar, HyperInkling, llama.cpp y MLX no pueden cargar este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV cache por token | Licencia | Notas |
|---|---|---|---|---|---|
| GALA-6-NVFP4 | no disponible | 1.048.576 | 2,75 KiB | Apache 2.0 | Requiere parches de vLLM de INTERPRETIC AI |
| Inkling 2 Mini (FP8 KV) | no disponible | no disponible | 18 KiB | Apache 2.0 | Modelo base; mismo rendimiento sin comprimir |
| GALA-6-W4A16-GPTQ | no disponible | no disponible | no disponible | Apache 2.0 | Variante para GPUs de 24 GB |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision tras la compresion: las caidas mas acusadas son GPQA Main (-4,46 puntos), LongBench v2 (-4,77), PerceptionBench (-4,36) y GraphWalks BFS (-2,42).
- Parte de la diferencia en benchmarks se debe a respuestas truncadas por el limite de salida, no a errores de razonamiento; conviene ampliar el limite en produccion si las tareas generan respuestas largas.
- Dependencia de parches propietarios de vLLM: el checkpoint no carga en vLLM estandar, llama.cpp ni MLX, lo que limita la portabilidad y complica las actualizaciones de infraestructura.
- Idiomas soportados no documentados: no hay garantia de calidad fuera de los idiomas cubiertos por el modelo base.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; se aplican los del modelo base Inkling 2 Mini.
- Licencia Apache 2.0 sujeta a la politica de uso aceptable de Thinking Machines Lab, que puede restringir determinados usos comerciales.
- El recuento de parametros del repositorio esta sin verificar; no deben inferirse tamanos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/GALA-6-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante W4A16-GPTQ: https://huggingface.co/InterpreticAI/GALA-6-W4A16-GPTQ
- Repositorio de vLLM con parches: https://github.com/INTERPRETIC/gala-6-vllm
- Paper GALA: https://arxiv.org/abs/2612.10105
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Sitio de INTERPRETIC AI: https://interpretic.ai
