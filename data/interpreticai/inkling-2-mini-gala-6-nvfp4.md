# InterpreticAI/Inkling-2-Mini-GALA-6-NVFP4

## Resumen

Inkling-2-Mini-GALA-6-NVFP4 es una edicion de contexto largo del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab y reimplementado por INTERPRETIC AI. La modificacion principal es una compresion del cache KV de atencion completa: pasa de 18 KiB a 2,75 KiB por token (una reduccion de 6,55x) mediante un esquema de atencion latente global amortizada combinado con cuantizacion INT4. Los pesos del modelo base (expertos en NVFP4 y MXFP8) no se han recuantizado.

El modelo conserva la arquitectura MoE del original, con 26.466.241.064 parametros totales y una ventana de contexto de 1.048.576 tokens. El checkpoint incluye el codificador de vision, el modelo de lenguaje y un draft model DSpark para decodificacion especulativa, lo que lo hace adecuado para cargas de trabajo multimodales de contexto muy largo en hardware de gama alta.

La relevancia de esta variante radica en que hace viable mantener pools de KV mucho mayores en la misma GPU: segun la model card, en una RTX 3090 de 24 GB con los builds W4A16-GPTQ se pasa de 0,40M a 2,38M tokens en el pool. No obstante, el checkpoint requiere un parche de runtime de vLLM propio de INTERPRETIC AI que aun no se ha publicado, por lo que no es cargable en vLLM estandar, llama.cpp ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion latente comprimida (GALA-6, `pure_mla_512` + INT4); incluye codificador de vision y draft model DSpark |
| Parametros totales | 26.466.241.064 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 en pesos de expertos (originales, sin recuantizar); KV cache en INT4; variante adicional W4A16-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la politica de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors, 19,68 GB; mtp.safetensors, 0,64 GB) |
| Tamano del repo | 20,3 GB |
| Cache KV por token (atencion completa) | 2,75 KiB (frente a 18 KiB del original) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini, un transformer de mezcla de expertos (MoE) multimodal con capacidad de entrada de imagen y texto. Sobre esa base, INTERPRETIC AI aplica un esquema de atencion latente global amortizada (GALA) que sustituye el almacenamiento del cache KV de atencion completa por un latente de 512 dimensiones (1.024 para dos visitas), cuantizado a INT4. El resultado es una reduccion del cache de 18 KiB a 2,75 KiB por token. Los pesos de los expertos mantienen el formato NVFP4/MXFP8 del checkpoint original y no han sido recuantizados en esta publicacion.

El checkpoint incorpora ademas un draft model DSpark (`mtp.safetensors`, 0,64 GB) para decodificacion especulativa, que la model card indica activado durante la evaluacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos no aparecen en la informacion proporcionada. La innovacion tecnica destacable es, por tanto, la compresion del cache KV y no un reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con codificador de vision incluido en el checkpoint.
- Razonamiento de multiples pasos y tareas de agente, segun el pipeline declarado y los benchmarks de tipo LongBench y GraphWalks.
- Decodificacion especulativa mediante el draft model DSpark.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, lo que reduce la perdida de contexto entre fragmentos.
- Revision de repositorios de codigo: la ventana larga permite cargar un repositorio mediano completo y hacer preguntas transversales sobre dependencias, patrones y posibles errores.
- Procesamiento de imagenes con contexto textual largo: al ser un modelo imagen-texto, admite flujos donde se combinan capturas, diagramas o documentos escaneados con historiales extensos de texto.
- Investigacion sobre compresion de cache KV: la publicacion de GALA-6 sirve como referencia reproducible para estudiar el impacto de la cuantizacion INT4 del latente en tareas de razonamiento y percepcion.
- Evaluacion comparativa de contexto largo: util para equipos que necesitan medir degradacion en LongBench v2 o GraphWalks con y sin compresion de cache.
- Despliegue en GPUs de 24 GB: la variante W4A16-GPTQ asociada permite mantener pools de KV de hasta 2,38M tokens en una RTX 3090, lo que habilita servir sesiones concurrentes de contexto largo en hardware de gama consumer alta.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre H200, con `temperature=1.0`, `top_p=0.95`, DSpark activado y limite de salida de 8.192 tokens (16.384 en GPQA):

| Benchmark | N | Antes de compresion | GALA-6 |
|---|---:|---:|---:|
| GSM8K | 1.319 | 96,44% | 96,29% |
| MMLU (muestra de 500) | 500 | 78,40% | 78,20% |
| MMMU Pro (estandar, 10 opciones) | 1.730 | 65,72% | 65,49% |
| GPQA Main | 448 | 61,38% | 56,92% |
| PerceptionBench | 3.000 | 46,43% | 42,07% |
| GraphWalks BFS (F1) | 450 | 53,36% | 50,94% |
| LongBench v2 | 503 | 59,44% | 54,67% |
| LongBench v2, subconjunto largo (media 408K tokens) | 108 | 48,15% | 50,93% |

Segun la model card, parte de la diferencia se debe a respuestas que alcanzan el limite de salida: el 21,5% en el modelo sin comprimir y el 24,8% en GALA-6. En los 5.302 elementos en los que ambos modelos terminaron, la media sobre los seis conjuntos completos (todas las filas salvo MMLU y el subconjunto largo) fue de 82,24% antes de la compresion y 81,35% con GALA-6.

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 19,68 GB en safetensors y el draft model 0,64 GB; el repo completo son 20,3 GB. A eso hay que sumar el pool de KV, que con GALA-6 es de 2,75 KiB por token en atencion completa.
- GPU recomendadas: H200 para la evaluacion oficial; A100 y H100 como alternativas de centro de datos por capacidad de memoria.
- GPU consumer: la variante W4A16-GPTQ esta pensada para GPUs de 24 GB, como la RTX 3090, donde la model card cifra el pool de KV en 2,38M tokens.
- Opciones de despliegue: requiere el parche de runtime de vLLM de INTERPRETIC AI, aun no publicado. vLLM estandar, HyperInkling, llama.cpp y MLX no pueden cargar este layout.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GALA-6-NVFP4 | 26,47B | 1.048.576 | 2,75 KiB | Apache 2.0 | Requiere parche de vLLM no publicado |
| Inkling 2 Mini (FP8 KV) | 26,47B (base) | 1.048.576 | 18 KiB | Apache 2.0 | Disponible en thinkingmachines/Inkling-2-Mini |
| Inkling-2-Mini-GALA-6-W4A16-GPTQ | 26,47B (base) | 1.048.576 | 2,75 KiB | Apache 2.0 | Publicado por InterpreticAI para GPUs de 24 GB |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El checkpoint no es cargable en vLLM estandar, llama.cpp, MLX ni HyperInkling: necesita un parche de runtime propio de INTERPRETIC AI que aun no se ha publicado, lo que bloquea su uso en produccion hoy.
- La compresion del cache KV introduce degradacion medible: GPQA Main cae de 61,38% a 56,92%, PerceptionBench de 46,43% a 42,07% y LongBench v2 de 59,44% a 54,67%.
- El limite de salida de 8.192 tokens afecta a una proporcion relevante de respuestas (24,8% en GALA-6), lo que distorsiona parte de las comparaciones.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico de esta variante.
- La licencia es Apache 2.0, pero el uso queda sujeto a la politica de uso aceptable de Thinking Machines Lab, que conviene revisar antes de un despliegue comercial.
- El modelo base es de diciembre de 2026 y la variante se publico el mismo mes; el ecosistema de herramientas en torno al layout GALA-6 es practicamente inexistente.
- No hay datos publicados de throughput ni latencia, por lo que no puede estimarse el coste operativo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GALA-6-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante W4A16-GPTQ: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GALA-6-W4A16-GPTQ
- Paper GALA: https://arxiv.org/abs/2612.10105
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Sitio de INTERPRETIC AI: https://interpretic.ai
