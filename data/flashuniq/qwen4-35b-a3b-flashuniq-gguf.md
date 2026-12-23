# FlashUniQ/Qwen4-35B-A3B-FlashUniQ-GGUF

## Resumen

Qwen4-35B-A3B-FlashUniQ-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B publicada por el usuario FlashUniQ, derivada de la versión cuantizada `unsloth/Qwen4-35B-A3B-GGUF` (concretamente del fichero `UD-Q4_K_XL` de 36,24 GB en dos shards). Emplea el esquema propietario FlashUniQ, basado en un codebook 2D universal de 1 KB (`VQ2D_K256 + H₁₆`, 4,25 bits por peso) y una cabeza LM con búsqueda MIPS exacta en dos etapas, lo que reduce el tamaño a 31,18 GB (-14,0 %) sin datos de calibración ni matriz de importancia.

El modelo base es un híbrido Gated-DeltaNet con MoE disperso de 35B-A3B (vocabulario de 248k y MTP integrado). La relevancia de esta ficha radica en que demuestra una conversión rápida (~40 s en CPU) con precisión prácticamente idéntica al original en la suite de cuatro benchmarks de Unsloth, y una mejora de velocidad de decodificación del +28,4 % en Apple M5 Pro gracias al MTP integrado.

No obstante, su uso está fuertemente restringido: requiere un runtime Metal parcheado de FlashUniQ, por lo que `llama.cpp` estándar no puede leer el formato `VQ2D_K256`. Está orientado a Apple Silicon con memoria unificada y no es un GGUF estándar portable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated-DeltaNet + MoE disperso (qwen4exp), con MTP integrado |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiqueta comercial 35B-A3B |
| Parametros activos | Etiqueta A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | Verificado hasta 128k con `--kv-unified`; benchmarks a 2k-8k en stream único y 15k-30k en batch |
| Tipos de cuantizacion | FlashUniQ VQ2D_K256 + H₁₆ (4,25 bpw); routers F16; `hc_*` en Q8_0; LM Head Q6_K con MIPS exacto en dos etapas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards, 31,18 GB totales) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated-DeltaNet (una variante de atención lineal con estado recurrente) con bloques MoE dispersos, bajo el identificador interno `qwen4exp`. El vocabulario es de 248k tokens y el modelo incorpora Multi-Token Prediction (MTP) integrado, lo que permite decodificación especulativa nativa y explica parte del incremento de velocidad observado. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es el esquema de cuantización FlashUniQ: un codebook 2D universal de 1 KB (`VQ2D_K256 + H₁₆`) que cuantiza a 4,25 bits por peso sin necesidad de dataset de calibración ni imatrix. Se fusionan los tensores `ffn_gate_up_exps`, se mantienen los routers en F16 y ciertos tensores `hc_*` en Q8_0, y la cabeza LM se cuantiza a Q6_K con una búsqueda MIPS exacta en dos etapas invariante a escala. El resultado es un fichero de 31,18 GB frente a los 36,24 GB del `UD-Q4_K_XL` original.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: el modelo base obtiene 82,7 % en MMLU-Pro y 94,7 % en GSM8K en la suite de evaluación reportada.
- Generación y comprensión de código: 84,0 % en CRUXEval-O.
- Decodificación especulativa nativa mediante MTP integrado, con +28,4 % de velocidad en stream único.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo cabe en 64 GB de memoria unificada (31,18 GB de pesos más KV-cache) y ofrece 71,71 tok/s en stream único, adecuado para chat interactivo con contexto de hasta 128k tokens.
- Razonamiento matemático y resolución de problemas: con 94,7 % en GSM8K y 94,7 % en MATH-500 en modo greedy, es viable para asistencia en ejercicios y verificación de cálculos en local.
- Evaluación y generación de código: el 84,0 % en CRUXEval-O permite usarlo para revisión de fragmentos de código y generación asistida en entornos sin conexión a la nube.
- Experimentación con cuantización extrema: sirve como referencia práctica para investigadores que quieran reproducir el pipeline FlashUniQ (~40 s de conversión en CPU sin calibración) sobre otros modelos GGUF.
- Despliegue en estaciones de trabajo con memoria unificada: al no requerir GPU dedicada, encaja en flujos de trabajo de desarrollo en Mac Studio o MacBook Pro con 64 GB o más.
- Benchmarking de decodificación especulativa: el MTP integrado lo hace útil para medir ganancias de throughput en comparación con cuantizaciones GGUF estándar del mismo modelo base.
- Procesamiento de documentos largos: la ventana verificada de 128k tokens permite resumir o consultar documentos extensos en local, siempre que el runtime Metal parcheado esté disponible.

## Benchmarks y rendimiento

Datos reportados por el autor en Apple M5 Pro (64 GB de memoria unificada, Metal):

| Modelo | Tamano | Decodificacion single-stream (N=90, AC) | Aceleracion |
|---|---:|---:|---:|
| UD-Q4_K_XL (origen) | 36,24 GB | 55,86 tok/s | Base |
| FlashUniQ + MTP | 31,18 GB | 71,71 tok/s | +28,4 % |

| Modelo | MMLU-Pro | GSM8K | MATH-500 | CRUXEval-O | Overall (300 Q) | Delta |
|---|---:|---:|---:|---:|---:|---:|
| UD-Q4_K_XL | 82,7 % | 93,3 % | 96,0 % | 84,0 % | 89,00 % (267/300) | Base |
| FlashUniQ | 82,7 % | 94,7 % | 94,7 % | 84,0 % | 89,00 % (267/300) | +0,00 pp |

## Requisitos de hardware

- VRAM/memoria: 31,18 GB de pesos en dos shards; se recomienda al menos 64 GB de memoria unificada para contexto amplio y KV-cache.
- GPU recomendadas: Apple M5 Pro (hardware de referencia del autor); no hay datos para GPU NVIDIA/AMD.
- Compatibilidad consumer: no se ha verificado en GPUs de consumo NVIDIA; en Apple Silicon requiere el backend Metal parcheado.
- Despliegue: exclusivamente mediante el runtime FlashUniQ (repositorio `mohdyaser/FlashUniQ`) sobre `llama.cpp` parcheado; `llama-server` con el shard `00001-of-00002`; `llama.cpp` estándar no lee el formato `VQ2D_K256`.
- Latencia/throughput: 71,71 tok/s en stream único (N=90, AC) en M5 Pro; contexto verificado hasta 128k con `--kv-unified`, con variación del speedup relativo según crece el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashUniQ Qwen4-35B-A3B | 56,4B totales (etiqueta 35B-A3B) | Hasta 128k verificado | 89,00 % overall (4 benchmarks) | Apache-2.0 | GGUF FlashUniQ, solo Metal |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | Mismo base | Igual | 89,00 % overall | Apache-2.0 | GGUF estándar, portable |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, etc.) | Mismo base | Igual | No disponible | Apache-2.0 | GGUF estándar |

## Limitaciones y advertencias

- Requiere el runtime Metal parcheado de FlashUniQ; `llama.cpp` estándar no es compatible con el formato `VQ2D_K256`, lo que limita su portabilidad a otros backends.
- Solo se ha verificado en Apple Silicon (M5 Pro); no hay datos de rendimiento en GPU NVIDIA, AMD ni CPU.
- El modelo base es una variante experimental (`qwen4exp`) con vocabulario de 248k y MTP integrado; puede presentar comportamientos distintos a Qwen estándar.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos y comportamiento multilingüe no documentados.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime parcheado puede afectar a la reproducibilidad en producción.
- Los benchmarks reportados son del autor (300 preguntas, modo greedy) y no han sido verificados de forma independiente.
- El rendimiento relativo decae a medida que crece el contexto por el ancho de banda de atención del KV-cache.
