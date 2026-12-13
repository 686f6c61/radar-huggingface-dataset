# Jlfn/Qwen4-35B-A3B-FP8-GGUF

## Resumen

Qwen4-35B-A3B-FP8-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario Jlfn para su uso con llama.cpp. Se trata de una conversión a Q8_0 del checkpoint FP8 original, orientada a preservar la ventana de contexto nativa de 1.048.576 tokens y a incorporar un drafter de decodificación especulativa denominado RadixArk DFlash2. El paquete incluye además el proyector de visión, cabezas MTP de referencia y los scripts de benchmark empleados por el autor.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los safetensors del checkpoint base, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

La relevancia de esta publicación es fundamentalmente de ingeniería: documenta con detalle el rendimiento de la decodificación especulativa DFlash2 sobre hardware DGX Spark GB10, incluyendo tasas de aceptación, throughput por contexto y resultados de HumanEval+. Es una referencia útil para quien quiera exprimir un MoE grande en llama.cpp con contexto de un millón de tokens, aunque el modelo en sí proviene de Qwen y esta ficha se centra en el artefacto GGUF publicado por Jlfn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hyper-connection streams; nomenclatura Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (safetensors del checkpoint base); el nombre indica 35B |
| Parametros activos | 3B (según nomenclatura "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo) |
| Tipos de cuantizacion | Q8_0 (target y drafter), Q4_K (cabezas MTP), BF16 (selectores y drafter alternativo), FP8 (checkpoint base) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El checkpoint base es un transformer de mezcla de expertos de la familia Qwen4, con un diseño que el autor denomina "hyper-connection streams": múltiples flujos de representación que se combinan en la entrada de la atención. La model card menciona que el drafter DFlash2 fue entrenado sobre `attn_mix.cur`, la entrada a la atención capturada en cinco capas del target, lo que sugiere un esquema de decodificación especulativa con verificación multi-capa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica destacable de esta publicación no está en el modelo base sino en la integración de DFlash2 con llama.cpp. El autor documenta una mejora sustancial al alimentar al drafter con el tap `attn_mix` en lugar de la media de los flujos de hyper-connection: la aceptación a `n_max` 5 sube del 59,3 % al 75,8 % y la decodificación pasa de 68,2 a 84,1 tok/s. Además, introduce un corte por probabilidad acumulada (`Q4_DFLASH_P_CUM_MIN=0.30`) que detiene el bloque de draft cuando la confianza cae por debajo de ese umbral, manteniendo profundidad 7 en código y acortando prosa a tres o cuatro drafts. La build del 12 de diciembre añade una ruta de atención vectorial QSA q8_0 con lista KV dispersa compactada en verificación, caché de grafos CUDA por anchura, gather PLE en host con caché de filas y prefetch mmap por lotes.

## Capacidades

- Generación de texto conversacional y de prosa larga, con ventana de hasta 1.048.576 tokens.
- Generación de código, con resultados medidos en HumanEval y HumanEval+ (ver sección de benchmarks).
- Capacidades de visión, gracias al proyector `mmproj-F16.gguf` incluido en el repositorio.
- Decodificación especulativa nativa mediante el drafter DFlash2 Q8, con tasas de aceptación documentadas del 83,1 % en código corto.
- Soporte de modo "thinking" mediante etiquetas think, según la referencia a muestreo "non-thinking" en la model card.
- Multilingüismo limitado a inglés y chino según los metadatos del modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Generación de código en producción con contexto largo: el modelo mantiene 71,5 tok/s a 113K tokens de contexto en tareas de código, lo que permite trabajar sobre repositorios completos o grandes volúmenes de documentación técnica sin truncar.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto, se pueden procesar libros completos, expedientes o bases de código monolíticas en una sola pasada; el prefill a 1M rinde 764,68 tok/s con 1309 s hasta el primer token.
- Asistente conversacional multi-turno: la ventana de un millón de tokens permite mantener historiales muy largos sin resumir, adecuado para atención al cliente especializada o soporte técnico prolongado.
- Procesamiento de imágenes con descripción textual: el proyector de visión incluido permite tareas de image-to-text, como descripción de capturas, extracción de información de diagramas o accesibilidad.
- Evaluación y benchmarking de infraestructura de inferencia: el repositorio incluye scripts, CSVs y SVGs de los barridos de contexto, útil para reproducir mediciones en hardware propio y comparar builds de llama.cpp.
- Investigación sobre decodificación especulativa: el drafter DFlash2, el parche de conversión y el launcher permiten estudiar el impacto del tap `attn_mix` y del corte por probabilidad acumulada en la aceptación y el throughput.
- Despliegue en entornos con GPU de memoria unificada: las mediciones en DGX Spark GB10 (81,9 GB de pesos Q8_0) sirven de referencia para estaciones de trabajo con memoria compartida CPU-GPU.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y se midieron en una DGX Spark GB10 con Qwen4-35B-A3B FP8 Q8_0, contexto de 1M y K/V en q8_0.

HumanEval+ (evalplus), 164 problemas, n=1, muestreo no-thinking oficial (temperatura 0,7, top_p 0,8, top_k 20, min_p 0, presence_penalty 1,5, 512 tokens). Medido en la build anterior del motor:

| Configuracion | HumanEval | HumanEval+ | Segundos/problema |
|---|---:|---:|---:|
| DFlash2 Q8, cutoff 0,30 | 89,6 % | 86,0 % | 4,69 |
| Sin especulación | 89,6 % | 84,8 % | 11,20 |

Barrido de contexto en tarea de código, 400 tokens greedy, build actual:

| Configuracion | 1,8k | 7,1k | 28k | 113k |
|---|---:|---:|---:|---:|
| DFlash2 Q8, build actual | 101,2 tok/s | 89,1 tok/s | 86,8 tok/s | 71,5 tok/s |

Prosa (Promessi Sposi), 128 tokens greedy, build actual:

| Configuracion | 2,1k | 8,6k | 34,8k |
|---|---|---|---|
| DFlash2 Q8, build actual (gen/prefill) | 31,28 / 1976 tok/s | 29,53 / 2175 tok/s | 30,13 / 1848 tok/s |

Sonda de código corto (temperatura 0, un stream, tres repeticiones):

| Configuracion | Decode tok/s | Aceptación |
|---|---:|---:|
| DFlash2 Q8, build actual | 93,3 a 93,9 | 83,1 % |
| Baseline solo target | 93,46 | no disponible |

Contexto de 1M: prefill 764,68 tok/s, time to first token 1309,14 s, decode 19,88 tok/s.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo Q8_0 del target pesa 81,9 GB (1054 tensores), más el proyector de visión y el drafter. Se necesita al menos ~85-90 GB de memoria disponible para cargar todo el conjunto.
- GPU recomendadas: DGX Spark GB10 (memoria unificada, hardware de referencia del autor), NVIDIA H100 80 GB (justo para el target), H200 o A100 80 GB con offload parcial.
- No cabe en GPU de consumo con 24 GB (RTX 4090) ni 48 GB (RTX 6000 Ada) sin offload agresivo a CPU, lo que degradaría severamente el throughput.
- Opciones de despliegue: llama.cpp compilado desde el PR #2 del repositorio del autor (rama `qwen4-dflash2-upstream`, basada en upstream main 8ea3a8cca). No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Throughput medido: 93,3-93,9 tok/s en código corto, 71,5 tok/s a 113K de contexto en código, 30,13 tok/s en prosa a 34,8K, 19,88 tok/s en decode a 1M de contexto.
- El test `test-backend-ops` pasa 112 casos q8_0 FLASH_ATTN_EXT con NMSE máximo de 6,24e-9 y error absoluto máximo de 8,14e-6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,4B totales | 1.048.576 | Apache 2.0 | safetensors (FP8) | Checkpoint original de Qwen; requiere infraestructura propia |
| Jlfn/Qwen4-35B-A3B-FP8-GGUF (este) | 56,4B totales | 1.048.576 | Apache 2.0 | GGUF Q8_0 | Incluye drafter DFlash2, proyector de visión y benchmarks |
| Otros MoE de la familia Qwen (p. ej. Qwen3-MoE) | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks de terceros ni de comparativas directas con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia entre el nombre "35B" y los 56,4B parámetros reales del safetensors: verificar el recuento antes de dimensionar hardware.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad.
- Los benchmarks de HumanEval+ se midieron en una build anterior del motor; la build actual no se ha reevaluado en HumanEval, aunque el autor espera precisión equivalente dentro del ruido de muestreo.
- El motor requiere compilar llama.cpp desde un PR no fusionado (PR #2 del repositorio del autor); no es una build estable de upstream y puede romper con actualizaciones.
- El time to first token a 1M de contexto es de 1309 s, lo que hace impracticable el uso interactivo con contextos máximos.
- El decode a 1M cae a 19,88 tok/s, muy por debajo del rendimiento en contextos cortos.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base Qwen.
- El repositorio tiene 0 likes y 1163 descargas en el momento de la consulta; es un artefacto de ingeniería de un autor individual, no una publicación oficial de Qwen.
- Las cabezas MTP se incluyen solo como referencia y el autor las considera retiradas por ser más lentas en las cargas que importan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- PR de llama.cpp con la build DFlash2: https://github.com/JLFN/llama.cpp/pull/2
- Rama de la build anterior: https://github.com/JLFN/llama.cpp/tree/qwen4-spark-dflash2
- Gráfico de barrido de contexto DFlash2: https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF/resolve/main/speed-bench/qwen4_fp8_dflash2_q8_spark_ts.png
- Gráfico comparativo de prosa (Promessi): https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF/resolve/main/speed-bench/promessi_compare.png
