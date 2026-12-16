# Jlfn/Qwen4-35B-A3B-FP8-GGUF

## Resumen

Qwen4-35B-A3B-FP8-GGUF es una conversión a formato GGUF (cuantización Q8_0) del modelo Qwen/Qwen4-35B-A3B-FP8, realizada por el usuario Jlfn. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto y código con una ventana de contexto nativa de 1.048.576 tokens. La conversión está pensada para su uso con llama.cpp y añade decodificación especulativa mediante un drafter DFlash2 de RadixArk.

La relevancia de esta ficha reside en que documenta un despliegue medido sobre hardware DGX Spark GB10 (sm_121), con cifras concretas de throughput, aceptación de borradores y precisión en HumanEval. El repositorio pesa 88,3 GB y el archivo de pesos publicado ocupa 81.857.033.088 bytes con 1.054 tensores.

El modelo base está publicado bajo licencia Apache 2.0, soporta inglés y chino, y se distribuye en formato GGUF compatible con llama.cpp y con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con atención de contexto largo; detalles internos de capas no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | 3B (según el nombre del modelo, A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | Q8_0 (pesos), q8_0 para K/V cache; drafter DFlash2 en Q8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1.054 tensores, 81.857.033.088 bytes, sha256 7785387c60636a285283e504b9c77b34326295e4b3f1401130dc48d31fea5c06) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. La ventana de contexto nativa alcanza 1.048.576 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta conversión es la integración de un drafter DFlash2 de RadixArk para decodificación especulativa. Según la model card, DFlash2 alimenta al drafter con el flujo `attn_mix` capturado en cinco capas del modelo objetivo, en lugar de la media de los flujos de hyper-connection, y detiene un bloque de borrador cuando su probabilidad acumulada cae por debajo de un umbral configurable. La configuración medida usa `n_max` 7, `p_min` 0,5 y corte acumulado de 0,30. El motor utilizado es un fork de llama.cpp (PR #2, rama `qwen4-dflash2-upstream`, commit `f3174e6b55d80c25d9b57c43ee4d082d56ad3b60`) compilado para sm_121, con la ruta fusionada de row-list de K/V desactivada mediante `LLAMA_KV_ROWS_DISABLE=1`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación de código: la model card reporta HumanEval de 89,63 % y HumanEval+ de 84,76 % con el head original.
- Razonamiento de contexto largo: soporta prompts de hasta 991.329 tokens medidos, con prefill de 809,7 tok/s.
- Decodificación especulativa con drafter DFlash2, con tasas de aceptación de hasta 90,52 % en tareas de código.
- Modo thinking desactivable (las mediciones se hicieron con thinking off).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo alcanza 95,81 tok/s en decodificación de código corto con 83,06 % de aceptación de borrador, lo que lo hace adecuado para asistentes de código integrados en IDE o pipelines de CI/CD que requieran baja latencia.
- Análisis de repositorios completos: con 1M de contexto nativo y 83,43 tok/s de generación a 112K tokens de contexto, puede procesar archivos fuente extensos o múltiples ficheros de un proyecto en una sola pasada.
- Continuación de texto largo: en la prueba con Promessi Sposi mantiene 30-35 tok/s a contextos de 34.834 tokens, útil para generación de documentación técnica extensa o resúmenes de libros completos.
- Procesamiento de documentos de gran tamaño: el prefill de 809,7 tok/s a 991K tokens permite ingerir corpus muy grandes, aunque el time to first token de 1.225 s limita su uso a tareas por lotes.
- Evaluación de modelos y benchmarking: el repositorio incluye CSVs con `ctx_tokens` exactos y resultados de evalplus, lo que facilita reproducir mediciones y comparar configuraciones de head.
- Despliegue en hardware de gama alta con llama.cpp: al ser GGUF Q8_0 con soporte de decodificación especulativa, se integra en servidores con llama.cpp y permite servir tres slots unificados con 1M de contexto.
- Traducción y generación multilingüe inglés-chino: la model card verifica respuestas limpias en alemán y japonés con ambos heads, aunque los idiomas oficialmente declarados son en y zh.

## Benchmarks y rendimiento

Precisión (HumanEval, evalplus oficial, temperatura 0,7, top_p 0,8, top_k 20, presence penalty 1,5, 512 tokens, una muestra por problema, thinking off):

| Benchmark | Resultado | Muestras |
|---|---:|---:|
| HumanEval | 89,63 % | 147/164 |
| HumanEval+ | 84,76 % | 139/164 |

Rendimiento en DGX Spark GB10 (Q8_0, q8_0 K/V, 1M contexto, tres slots, DFlash2 Q8, n_max 7, p_min 0,5, cutoff 0,30, 128 tokens greedy, temperatura 0):

| Carga de trabajo | Decode | Aceptación | Aceptados por paso |
|---|---:|---:|---:|
| Código corto (merge_intervals) | 95,81 tok/s | 83,06 % | 5,12 |
| Prosa corta | 40,71 tok/s | 56,12 % | 1,75 |
| Promessi 34,8K | 27,59 tok/s | 37,74 % | 1,19 |
| Código 400 tokens | 98,45 tok/s | 82,6 % | 5,48 |
| Prosa 400 tokens | 41,65 tok/s | 61,1 % | 1,76 |

Context sweep en código (archivo fuente de llama.cpp repetido, 128 tokens greedy):

| Contexto (tokens) | Prefill | Generación | Aceptación |
|---:|---:|---:|---:|
| 1.875 | 1.887,16 tok/s | 102,40 tok/s | 90,52 % |
| 7.067 | 1.853,44 tok/s | 84,39 tok/s | 86,55 % |
| 27.781 | 1.877,20 tok/s | 71,47 tok/s | 80,17 % |
| 112.096 | 1.757,55 tok/s | 83,43 tok/s | 85,71 % |

Context sweep en prosa (Promessi Sposi):

| Contexto (tokens) | Prefill | Generación | Aceptación |
|---:|---:|---:|---:|
| 2.073 | 2.016,35 tok/s | 32,64 tok/s | 54,17 % |
| 8.449 | 2.181,00 tok/s | 35,42 tok/s | 54,67 % |
| 34.834 | 2.046,33 tok/s | 30,98 tok/s | 52,54 % |

A 991.329 tokens de contexto: prefill de 809,7 tok/s, TTFT de 1.224,7 s, decodificación de 15,78 tok/s con 25,0 % de aceptación.

Comparativa del head original frente al head corregido del 13 de diciembre (medido en el mismo motor):

| Medición | Head publicado | Head corregido |
|---|---:|---:|
| Código corto decode / aceptación | 95,81 tok/s / 83,06 % | 100,25 tok/s / 85,12 % |
| Prosa corta decode / aceptación | 40,71 tok/s / 56,12 % | 44,94 tok/s / 57,43 % |
| Código 400 tokens | 98,45 tok/s / 82,6 % | 81,26 tok/s / 81,5 % |
| Prosa 400 tokens | 41,65 tok/s / 61,1 % | 43,49 tok/s / 64,8 % |
| HumanEval | 89,63 % (147/164) | 87,20 % (143/164) |
| HumanEval+ | 84,76 % (139/164) | 82,93 % (136/164) |
| Prefill 1M / TTFT | 809,7 tok/s / 1.224,7 s | 751,4 tok/s / 1.319,8 s |

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 81,86 GB en Q8_0; a eso hay que sumar la KV cache. Con 1M de contexto y q8_0 en K/V, el requisito total supera ampliamente los 100 GB.
- GPU medidas: DGX Spark GB10 (sm_121). No se reportan mediciones en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: 81,86 GB de pesos Q8_0 exceden la VRAM de cualquier RTX (máximo 24 GB en RTX 4090). Requiere hardware de clase servidor o memoria unificada de gran capacidad.
- Despliegue: llama.cpp (fork con PR #2, rama `qwen4-dflash2-upstream`, commit `f3174e6b5`), compilado para sm_121. Compatible con endpoints de Hugging Face.
- Throughput medido: 95,81-102,40 tok/s en código corto; 30,98-41,65 tok/s en prosa; 15,78 tok/s a 991K tokens de contexto.
- TTFT: 1.224,7 s para un prompt de 991.329 tokens; prefill de 1.757-2.181 tok/s en contextos de hasta 112K tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card solo compara el head original con el head corregido del 13 de diciembre dentro del mismo modelo, cuyos resultados se incluyen en la sección de benchmarks.

## Limitaciones y advertencias

- El archivo publicado usa el head original de Qwen4 (sha256 `a29b3d574cd7253a4c0dee370b69f27ce6cfbed69bc537c6680423ed0e4d54e3`); el head corregido multilingüe del 13 de diciembre no está incluido en el repositorio.
- A contextos de ~1M tokens, el TTFT supera los 20 minutos (1.224,7 s), lo que hace inviable el uso interactivo en ese régimen.
- La tasa de aceptación del drafter cae a 25 % a 991K tokens, reduciendo la decodificación a 15,78 tok/s.
- La aceptación del drafter depende del texto; la curva de rendimiento no es monótona con la longitud de contexto.
- Idiomas oficialmente soportados: inglés y chino. Aunque la model card verifica respuestas limpias en alemán y japonés, no son idiomas declarados y no hay garantía de calidad.
- Las mediciones se realizaron con thinking off; no se reportan resultados con thinking activado.
- Los benchmarks de rendimiento son específicos de DGX Spark GB10 con un fork concreto de llama.cpp; no son extrapolables a otras GPUs sin medición.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio no incluye información sobre sesgos, alucinación ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor llama.cpp (PR #2): https://github.com/JLFN/llama.cpp/pull/2
- Gráfica de context sweep: https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF/resolve/main/speed-bench/fp8_ctx.png
- Gráfica de prosa Promessi: https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF/resolve/main/speed-bench/fp8_promessi.png
