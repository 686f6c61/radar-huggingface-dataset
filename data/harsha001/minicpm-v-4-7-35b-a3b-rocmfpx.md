# Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFPX es una cuantizacion comunitaria del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario Harsha001 en formato GGUF con los tipos de peso de baja precision propios del fork ROCmFPX (ROCmFP2/4/6/8 y ROCmI4), orientado a GPUs AMD y, en particular, al APU Strix Halo (Ryzen AI Max, gfx1151). El modelo base es un vision-language model de arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del identificador; el fork ROCmFPX anade tipos de cuantizacion de muy bajo bit para Vulkan y HIP/ROCm.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible ejecutar un MoE de 35B con 3B activos en hardware AMD de consumo con memoria unificada (Strix Halo), con ficheros de 18 GB a 34 GB; por otro, documenta de forma inusualmente rigurosa la perdida de calidad de cada receta de cuantizacion frente al BF16, mediante perplejidad y KL divergence sobre WikiText-2.

El repositorio esta **archivado**: los ficheros de pesos se eliminaron el 31 de diciembre de 2026 y ya no se pueden descargar. La pagina permanece como documentacion. Las cifras de descargas son contradictorias entre la ficha de Hugging Face (4.071) y la model card (5.647 en el momento de la retirada). El autor redirige a una publicacion posterior, MiniCPM-o-5_5-ROCmFPX-Unified-GGUF, que anade vision, audio y sintesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; modelo base multimodal vision-language; el config lista una capa MTP sin pesos en el checkpoint |
| Parametros totales | 35B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX: Q8_0_ROCMFPX_AGENT, Q4_0_ROCMFP4_STRIX, Q2_0_ROCMFPX, Q6_0_ROCMFPX, Q3_0_ROCMFPX, ROCmI4 (W4A4 experimental); tipos propietarios del fork, no compatibles con llama.cpp estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cargable en el fork ROCmFPX de llama.cpp) |
| Tamano del repositorio | 174,2 GB (incluye ficheros retirados y multiples recetas) |
| Tamanos de fichero | 34 GB (Q8), 27 GB (Q6), 22 GB (Q4 balanceado), 18-19 GB (Q4 rapido/coherente/Strix), 11 GB (Q2) |
| Modelo base | openbmb/MiniCPM-V-4.7-35B-A3B |
| Referencia BF16 | 65 GB, perplejidad 6,1663 en WikiText-2 |
| Estado | Archivado; pesos eliminados el 31 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un vision-language model de tipo MoE con 35B parametros totales y 3B activos. Esta publicacion no contiene entrenamiento propio: es una cuantizacion post-entrenamiento del checkpoint BF16 de openbmb via el script convert_hf_to_gguf.py de llama.cpp con la opcion --no-mtp, que descarta la cabeza MTP (multi-token prediction) porque el config declara una capa MTP pero el checkpoint no incluye sus pesos.

El proceso de cuantizacion consta de tres pasos documentados: conversion a BF16 con --no-mtp, calculo de una importance matrix a partir del modelo BF16 con 300 fragmentos de 512 tokens del conjunto de entrenamiento de WikiText-103, y cuantizacion con llama-quantize --imatrix del fork ROCmFPX (commit fb08d7c), una ejecucion por tipo. Las mediciones de perplejidad y KL divergence se hicieron en backend de CPU (-dev none --no-op-offload), porque los kernels CUDA del fork para estos tipos no son correctos en NVIDIA; en GPU AMD el orden de las operaciones es distinto y algunos caminos cuantizan tambien las activaciones, de modo que los resultados pueden ser ligeramente peores. El fork incorpora recetas especificas ("AGENT", "COHERENT", "STRIX") que protegen tensores relevantes para llamadas a herramientas, JSON y codigo, o que priorizan velocidad en gfx1151.

## Capacidades

- Generacion de texto en la version cuantizada: los ficheros ROCmFPX **no incluyen el proyector de vision**, por lo que no admiten entrada de imagen pese a que el modelo base es multimodal. Para imagen hay que usar llama.cpp upstream con cuantizaciones estandar.
- Enrutamiento a herramientas y function calling reforzado en las variantes con sufijo AGENT (Q8_0_ROCMFPX_AGENT) y en las recetas COHERENT (proteccion de tensores de JSON y codigo).
- Razonamiento multi-paso y uso como agente, con la salvedad de que la verificacion se limita a metricas de cuantizacion, no a evaluaciones de tarea.
- Generacion de codigo y JSON: las recetas de cuantizacion se disenaron explicitamente para preservar estos tensores.
- Multilingue: no disponible; la model card no documenta idiomas del modelo base.
- Vision, audio y sintesis de voz: no disponibles en esta publicacion (el autor los indica como caracteristicas de la publicacion posterior MiniCPM-o 5.5).
- Ejecucion en hardware AMD con memoria unificada (Strix Halo, gfx1151) mediante backend HIP/ROCm o Vulkan.

## Casos de uso

- Despliegue local de un MoE de 35B en un APU Strix Halo con 128 GB de memoria unificada: con el fichero Q4_0_ROCMFP4_STRIX (18 GB) se puede cargar el modelo completo en un mini-PC o portatil con Ryzen AI Max, sin GPU discreta, asumiendo que se compila el fork ROCmFPX.
- Agente de codigo en local: la receta Q8_0_ROCMFPX_AGENT (34 GB, 96,16% de coincidencia en el token top-1 con BF16) es la mas cercana al modelo original y esta orientada a enrutamiento de tool calls, adecuada para un asistente que edita ficheros o ejecuta comandos en un entorno de desarrollo personal.
- Generacion de JSON estructurado en pipelines offline: con un fichero de 18-19 GB de 4 bits se puede servir un endpoint de extraccion de datos o clasificacion por lotes en hardware AMD de gama media, aceptando la perdida de calidad documentada (89-90% de coincidencia top-1).
- Prototipado de investigacion sobre cuantizacion de MoE: las tablas publicadas (perplejidad, KLD y coincidencia top-1 para 10 recetas) permiten estudiar el compromiso entre tasa de bits (de 2,50 bpw en Q2 a 8 bits en Q8) y fidelidad al BF16 sin entrenar nada.
- Evaluacion de hardware AMD: servir como banco de pruebas de kernels HIP/ROCm y de shaders Vulkan del fork, comparando la matematica de los kernels con las mediciones de referencia en CPU.
- Base para tareas de texto de razonamiento o redaccion sin requisitos de vision: si el entorno no necesita imagen, se evita cargar el proyector de vision y se gana memoria disponible.
- No es un caso de uso valido el procesamiento de imagenes en esta publicacion: el fork carece de proyector de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica mediciones de calidad de cuantizacion sobre WikiText-2 (40 fragmentos de 512 tokens) frente al BF16 de referencia (perplejidad 6,1663). KLD es la divergencia KL media por token; "same top" es la frecuencia con que la cuantizacion elige el mismo siguiente token que el BF16.

| Fichero | Tamano | PPL | KLD | Same top | Estado |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX_AGENT | 34 GB | 6,1528 | 0,0087 | 96,16% | Disponible |
| Q6_K_ROCMFPX_AGENT_LEAN | 27 GB | 6,1383 | 0,0128 | 95,34% | Retirado |
| Q4_0_ROCMFP4 | 22 GB | 6,2530 | 0,0344 | 92,54% | Retirado |
| Q4_0_ROCMFP4_COHERENT | 19 GB | 6,3375 | 0,0597 | 89,81% | Retirado |
| Q4_0_ROCMFP4_FAST | 18 GB | 6,3100 | 0,0691 | 89,33% | Retirado |
| Q4_0_ROCMFP4_STRIX | 18 GB | 6,3571 | 0,0689 | 89,03% | Disponible |
| Q4_0_ROCMI4 | 18 GB | 6,1835 | 0,0654 | 89,78% | Retirado |
| Q2_0_ROCMFPX | 11 GB | 8,3989 | 0,5395 | 72,42% | Retirado |

Recetas medidas pero no publicadas (descartadas por ser iguales o peores que otra del mismo tamano): Q8_0_ROCMFPX (34 GB, PPL 6,1937, KLD 0,0118), Q6_0_ROCMFPX_AGENT (31 GB, PPL 6,1770, KLD 0,0131), Q6_0_ROCMFPX (27 GB, PPL 6,1709, KLD 0,0135), Q6_0_ROCMFPX_LEAN (27 GB, PPL 6,1572, KLD 0,0136), Q3_0_ROCMFPX_AGENT (24 GB, PPL 6,2214, KLD 0,0616), Q3_0_ROCMFPX (18 GB, PPL 6,2561, KLD 0,0982), Q4_0_ROCMFP4_EVEN (19 GB, PPL 6,3424, KLD 0,0603), Q4_0_ROCMFP4_LEAN (19 GB, PPL 6,3467, KLD 0,0602), Q4_0_ROCMFP4_FAST_COHERENT (18 GB, PPL 6,3145, KLD 0,0694) y Q4_0_ROCMFP4_STRIX_LEAN (18 GB, PPL 6,3554, KLD 0,0686). Q4_0_ROCMFP4_FAST_EVEN era identico byte a byte a Q4_0_ROCMFP4_FAST y nunca se publico.

Nota: estas cifras describen los pesos almacenados y se midieron en CPU. En GPU AMD los kernels reordenan las operaciones y algunas rutas cuantizan activaciones, por lo que los valores pueden degradarse ligeramente. Los resultados de llama-perplexity reportados en hardware AMD no se usan como referencia en la model card.

## Requisitos de hardware

- VRAM/memoria estimada: 11 GB con Q2 (calidad claramente degradada, KLD 0,5395), 18-19 GB con las variantes de 4 bits, 27 GB con el 6 bits, 34 GB con Q8 y 65 GB con el BF16 de referencia. La cuantizacion Q4 de 18 GB es la que deja mas margen para el contexto y el resto de procesos.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max, gfx1151) con memoria unificada, para el que existe la receta Q4_0_ROCMFP4_STRIX. El fork usa backend HIP/ROCm o Vulkan; los kernels CUDA no son correctos en NVIDIA segun el autor.
- En GPU de consumo: cabe en un Strix Halo de 64 GB o 128 GB con los ficheros de 4 bits; en una GPU discreta de 24 GB (p. ej. RTX 4090) solo caben los ficheros de 18 GB, y no hay soporte CUDA correcto para estos tipos, por lo que no es una ruta recomendada.
- Backends y herramientas: solo el fork ROCmFPX de llama.cpp (commit fb08d7c). llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos. La ruta ROCmI4 W4A4 requiere compilar con un flag opt-in y solo funciona con HIP/ROCm (no hay shaders Vulkan).
- Latencia y throughput: no disponibles para este modelo. La model card cita como referencia al margen unos 21 tokens por segundo en un Strix Halo de 128 GB para otro modelo distinto (DeepSeek-V4.1-Flash-1214), medido por la comunidad; no es una medida de este modelo.
- Vision: no se puede usar en GPU AMD con estos ficheros porque el fork no implementa el proyector de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFPX (esta publicacion) | 35B totales / 3B activos | no disponible | GGUF ROCmFPX (solo fork AMD) | Apache 2.0 | Archivado, pesos eliminados |
| openbmb/MiniCPM-V-4.7-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Disponible |
| MiniCPM-o-5_5-ROCmFPX-Unified-GGUF (sucesor segun el autor) | no disponible | no disponible | GGUF ROCmFPX | no disponible | Disponible; anade vision, audio y voz |
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF (mencionado en la ficha) | no disponible | no disponible | GGUF | no disponible | Disponible; ~21 tok/s en Strix Halo de 128 GB |

La comparativa de rendimiento en tareas no es posible con los datos publicados: la ficha solo aporta metricas de fidelidad de cuantizacion frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- Repositorio archivado: los pesos se eliminaron el 31 de diciembre de 2026 y no se pueden descargar. La ficha no es utilizable como fuente de despliegue mas alla de la documentacion.
- Solo texto: no hay proyector de vision en el fork, así que se pierde la capacidad multimodal del modelo base. Para imagen hay que recurrir a llama.cpp upstream con cuantizaciones estandar.
- Compatibilidad restringida: los tipos ROCmFPX solo cargan en el fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama fallan al interpretarlos.
- Kernels CUDA incorrectos en NVIDIA para estos tipos; el fabricante del fork no los recomienda en esa plataforma.
- Discrepancias numericas en la propia model card: el fichero Q8 tiene perplejidad mayor que el BF16 (6,1528 frente a 6,1663) y el Q6 retirado tiene perplejidad menor que el BF16 (6,1383), lo que sugiere que la metrica de referencia no permite ordenar recetas de forma fiable en todos los casos.
- La cuantizacion de 2 bits (Q2_0_ROCMFPX, 2,50 bpw) degrada claramente la calidad: PPL 8,3989 y KLD 0,5395, con solo 72,42% de coincidencia top-1. No es apta para enrutamiento de herramientas ni JSON.
- En GPU AMD los resultados pueden ser peores que las cifras publicadas, que se midieron en CPU; la ruta ROCmI4 W4A4 cuantiza ademas activaciones y es experimental.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; debe asumirse el comportamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero hereda las obligaciones del modelo base openbmb y la obligacion de indicar cambios; no se declaran restricciones adicionales en esta publicacion.
- Idiomas y longitud de contexto: no disponibles; no se puede verificar su comportamiento en castellano ni la ventana maxima real.
- Nombre del fichero de 6 bits: aunque la model card indica que se renombro para que Hugging Face lo listara como 6 bits, sus pesos son ROCmFPX Q6_0_ROCMFPX y no un Q6_K estandar.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Sucesor recomendado por el autor: https://huggingface.co/Harsha001/MiniCPM-o-5_5-ROCmFPX-Unified-GGUF
- Publicacion mencionada para Strix Halo de 128 GB: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
