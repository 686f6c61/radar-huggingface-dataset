# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B-AnyuLabsEdition1.0, un ajuste fino bilingue (ingles y chino) realizado por AnyuLabs sobre el modelo base Qwen/Qwen4-35B-A3B. Esta variante esta empaquetada especificamente para el stack MLX de Apple, de modo que puede ejecutarse sobre GPU integradas de Apple (familias Metal 9 y 10) con memoria unificada. El modelo conserva la arquitectura MoE del original, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento de decodificacion alto en hardware de consumo.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un ajuste fino propio sobre un modelo Qwen de cuarta generacion, una cuantizacion selectiva por sensibilidad (MLX-KLC) que preserva en 8 bits las capas criticas y rebaja a 4 bits los expertos enrutados, y un objetivo declarado de funcionar en Macs con 48 GB o mas de memoria unificada. El autor reporta que la version cuantizada iguala a la version Q8_0 en su suite de evaluacion determinista de 30 items y supera al BF16 oficial, aunque estos datos provienen unicamente de la model card y no han sido verificados de forma independiente.

El contexto maximo no se especifica en la informacion disponible. El modelo se distribuye bajo licencia Apache 2.0 sin restricciones adicionales para uso comercial, y esta pensado exclusivamente para generacion de texto en MLX; la entrada multimodal (vision) requiere acudir al modelo BF16 o a la version GGUF con mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas de atencion, enrutamiento y capas de frontera preservadas en 8 bits; expertos MoE y PLE en 4 bits |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) aproximadamente, segun denominacion A3B |
| Longitud de contexto | no disponible (la model card menciona pruebas a 18K de contexto, sin declarar el maximo) |
| Tipos de cuantizacion | MLX 4 bits con esquema KLC por niveles de sensibilidad (5,07 bpw efectivos); existen variantes MLX-3bit, MLX-2bit-24GB, GGUF y NVFP4 en la misma familia |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (para mlx-lm); el modelo base ofrece BF16 y GGUF |
| Tamano en disco | 32,83 GiB |
| Memoria unificada pico | 35,17 GiB a 18,3K de contexto; 35,43 GiB a 256 tokens |
| Hardware objetivo | Apple GPU Family 9 / 10 (Metal / MLX), 48 GB+ de memoria unificada recomendada |
| Libreria | mlx-lm (requiere version con soporte de arquitectura qwen4_moe) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La cuantizacion aplicada por AnyuLabs, denominada MLX-KLC (sensitivity-tiered), no es uniforme: mantiene en 8 bits las capas de control del nucleo, atencion, enrutamiento y frontera, mientras que los expertos enrutados y las capas PLE se rebajan a 4 bits. El resultado son 5,07 bits por peso efectivos y un peso en disco de 32,83 GiB. Esta estrategia busca preservar la precision en las partes mas sensibles del modelo y ahorrar memoria en las partes mas redundantes.

El ajuste fino posterior (post-training) lo realizo AnyuLabs sobre el modelo base Qwen/Qwen4-35B-A3B, con un enfoque bilingue ingles-chino. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. El modelo soporta un modo de razonamiento (thinking) y un modo no-thinking, con parametros de muestreo recomendados distintos para cada uno.

## Capacidades

- Generacion de texto en ingles y chino, con enfasis declarado en codigo, matematicas, recuperacion de informacion en contexto largo y salida estructurada JSON.
- Modo de razonamiento (thinking) activable mediante el argumento de plantilla de chat `enable_thinking`, con parametros de muestreo propios (temp=1.0, top_p=0.95, top_k=20).
- Generacion de codigo: la suite determinista del autor incluye 10 items de codigo, de los que supera 9.
- Razonamiento matematico: 7 de 8 items en la suite del autor.
- Recuperacion en contexto largo: 6 de 6 en pruebas de retrieval a 18K de contexto.
- Salida JSON estructurada: 5 de 6 items en la suite del autor.
- Capacidades multilingues limitadas a ingles y chino; no se declaran otros idiomas.
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- No incluye vision en esta variante MLX; para entrada multimodal hay que usar el BF16 o el GGUF con mmproj.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede generar y explicar codigo en un portatil o sobremesa Apple con 48 GB de memoria unificada, sin depender de la nube, gracias a su cuantizacion de 4 bits y a su tamano de 32,83 GiB en disco.
- Prototipado de aplicaciones con la API de OpenAI: `mlx_lm.server` expone un endpoint compatible, lo que permite sustituir un backend remoto por este modelo local durante el desarrollo sin cambiar el codigo del cliente.
- Procesamiento de documentos largos en chino e ingles: con pruebas de retrieval a 18K de contexto y buen rendimiento en esa ventana, es adecuado para resumir o extraer informacion de informes bilingues.
- Generacion de JSON estructurado para pipelines de datos: su rendimiento en salida JSON (5/6 en la suite del autor) lo hace util para tareas de extraccion y formateo donde se requiere una estructura predecible.
- Razonamiento matematico asistido: el modo thinking, con sus parametros de muestreo recomendados, permite abordar problemas de varios pasos en entornos educativos o de analisis.
- Evaluacion e investigacion de cuantizacion: al existir variantes MLX-3bit, MLX-2bit-24GB, GGUF y NVFP4 del mismo modelo, sirve para comparar el impacto de distintas estrategias de cuantizacion sobre la calidad en tareas deterministas.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: con 35,17 GiB de memoria pico a 18,3K de contexto, cabe en Macs de 48 GB o mas y evita costes de GPU dedicada.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la suite determinista de 30 items publicada por el autor en la model card. No se han verificado de forma independiente y no se ofrecen resultados de MMLU, HumanEval o GSM8K.

| Metrica | Resultado |
|---|---|
| Suite determinista (30 items) | 27/30 (90,0 %) |
| Codigo | 9/10 |
| Matematicas | 7/8 |
| Retrieval a 18K | 6/6 |
| JSON | 5/6 |
| Decodificacion | 58,28 tok/s |
| Prefill | 460,87 tok/s |
| Comparacion con Q8_0 | Igual (27/30) |
| Comparacion con BF16 oficial | Superior (25/30) |

## Requisitos de hardware

- Memoria unificada: 35,17 GiB pico a 18,3K de contexto y 35,43 GiB a 256 tokens; se recomienda un equipo con 48 GB o mas.
- GPU: Apple GPU Family 9 / 10 (Metal / MLX). No esta pensado para GPU NVIDIA o AMD.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB de VRAM) en esta variante MLX; para ese hardware habria que usar la variante GGUF o NVFP4 de la familia, cuyo encaje exacto no esta documentado.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`), requiriendo una version con soporte de la arquitectura `qwen4_moe`.
- Rendimiento declarado por el autor: 58,28 tok/s de decodificacion y 460,87 tok/s de prefill en su entorno de prueba (hardware no especificado).
- Alternativas de menor huella en la misma familia: MLX-3bit y MLX-2bit-24GB, esta ultima orientada a equipos de 24 GB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | 35B totales, 3B activos | no disponible | Apache 2.0 | MLX 4 bits, Apple |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35B totales, 3B activos | no disponible | Apache 2.0 | BF16, multimodal con vision |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF, CPU/GPU variadas |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | 35B totales, 3B activos | no disponible | Apache 2.0 | NVFP4, GPU NVIDIA |

La comparacion con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declaran capacidades en castellano ni en otros idiomas.
- La longitud maxima de contexto no esta documentada; las pruebas a 18K no garantizan un maximo mayor.
- Esta variante no incluye vision; para entrada multimodal hay que usar el BF16 o el GGUF con mmproj.
- Los benchmarks son una suite propia de 30 items del autor, no verificada de forma independiente, y no sustituyen a evaluaciones estandar como MMLU o HumanEval.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin trabajo adicional.
- Depende de una version de `mlx-lm` con soporte de `qwen4_moe`; versiones anteriores no cargaran el modelo.
- Requiere hardware Apple con 48 GB o mas de memoria unificada para el contexto probado; en equipos menores habria que recurrir a las variantes de 3 o 2 bits.
- La licencia Apache 2.0 no impone restricciones comerciales adicionales, pero el uso en produccion debe validar por separado la calidad y la seguridad del ajuste fino de AnyuLabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Modelo base BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Variante NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Variante MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Variante MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
