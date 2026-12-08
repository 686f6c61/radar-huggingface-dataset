# flintglass/PrismCite-9B

## Resumen

PrismCite-9B es un modelo de lenguaje denso de 9.410 millones de parametros desarrollado por Flintglass Labs, obtenido mediante fine-tuning supervisado de Qwen/Qwen3.5-9B. Su proposito es especializarse en generacion aumentada por recuperacion (RAG) multi-documento con citacion verificable, deteccion de conflictos entre fuentes y abstención controlada cuando la evidencia recuperada es insuficiente. Resuelve un problema concreto en pipelines RAG de produccion: los modelos generalistas tienden a responder aunque el contexto no lo respalde, citan fuentes inexistentes y no detectan contradicciones entre documentos.

El modelo se ha ajustado exclusivamente sobre el corpus sintetico PrismCite-Hard-Corpus (3.600 escenarios en 13 dominios para el split de entrenamiento), generado y verificado a ciegas por modelos de pesos abiertos con licencia Apache-2.0. La evaluacion publicada compara el modelo con su base identica bajo decodificacion greedy y sin modo de razonamiento, reportando una mejora de 34,56 puntos en la metrica compuesta sobre el conjunto hard_test de 600 escenarios en 5 dominios disjuntos.

Es relevante ahora porque la mayoria de los benchmarks RAG publicos no miden de forma aislada la abstención ni la deteccion de conflictos, y porque el modelo se distribuye con licencia Apache-2.0 y cuantizaciones GGUF, lo que facilita su despliegue en entornos con requisitos estrictos de procedencia de datos. Su limitacion principal es que solo declara soporte de ingles y que su evaluacion se ha realizado sobre datos sinteticos del mismo pipeline que el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5; detalles de atencion no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M, Q5_K_M y Q8_0 en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en flintglass/PrismCite-9B-GGUF |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de entrenamiento | flintglass/PrismCite-Hard-Corpus (split train, 3.600 escenarios, 13 dominios) |
| Tamano del repositorio | 19,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de 9.410 millones de parametros. Flintglass no detalla en la model card modificaciones estructurales: el trabajo consiste en un fine-tuning supervisado sobre el checkpoint base, con los pesos fusionados en BF16 para la evaluacion. No se documenta el numero exacto de tokens de entrenamiento, la composicion detallada del dataset mas alla del recuento de escenarios, ni si se aplicaron etapas de RLHF o DPO.

El entrenamiento se realizo integramente sobre PrismCite-Hard-Corpus, un corpus sintetico Apache-2.0 sin datos de terceros, generado y verificado a ciegas por google/gemma-4-31b-it y openai/gpt-oss-120b. El split de entrenamiento cubre 13 dominios y el conjunto de evaluacion hard_test cubre 5 dominios disjuntos sin solapamiento de texto. La evaluacion se ejecuto con decodificacion greedy (do_sample=False), modo de razonamiento desactivado (enable_thinking=False), prompt identico y max_new_tokens=768, tanto para el base como para el modelo ajustado. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a respuestas fundamentadas en contexto recuperado, con citas a los documentos de entrada.
- Citacion estructurada: produce referencias a las fuentes con un F1 de citacion del 99,08% en el conjunto hard_test.
- Deteccion de conflictos entre documentos: identifica contradicciones entre fuentes recuperadas (F1 de conflicto del 97,78%).
- Abstención: declina responder cuando la evidencia es insuficiente (precision de abstención del 99,53%).
- Reduccion de citas fantasma: 2,50% de citas a fuentes inexistentes frente al 13,17% del base.
- Salida en JSON valido: 100% de validez en el conjunto de evaluacion, lo que facilita el parseo en pipelines.
- RAG multi-documento: gestiona varias fuentes simultaneas en el contexto de entrada.
- Eficiencia de salida: 135,5 tokens de media frente a 190,7 del base (reduccion del 29%).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito; la evaluacion se realizo con el modo de pensamiento desactivado.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistentes de documentacion tecnica con trazabilidad: el modelo responde citando los fragmentos recuperados y se abstiene si el manual no cubre la pregunta, lo que reduce respuestas inventadas en soporte a desarrolladores.
- Verificacion de compliance y normativa interna: dado un conjunto de politicas recuperadas, detecta contradicciones entre versiones de documentos y senala el conflicto en lugar de elegir una arbitrariamente.
- Busqueda juridica o contractual asistida: con varios fragmentos de contratos en contexto, genera resumenes con referencia exacta a clausulas y marca discrepancias entre borradores.
- Auditoria de bases de conocimiento: procesa pares de articulos recuperados para identificar afirmaciones incompatibles y alimentar colas de revision humana.
- Pipelines RAG con salida estructurada: al producir JSON valido en el 100% de los casos evaluados, se integra directamente en sistemas que consumen la respuesta mediante parseo programatico.
- Atencion al cliente sobre base documental: responde solo cuando la evidencia recuperada es suficiente (99,53% de precision de abstención) y escala a un humano en caso contrario, con menor coste por la reduccion del 29% en tokens generados.
- Generacion de informes con bibliografia: compone respuestas multi-fuente con citas verificables para revision editorial o publicacion interna.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre PrismCite-Hard-Corpus/hard_test (n = 600, 5 dominios disjuntos). El base y el modelo ajustado se evaluaron con ajustes identicos (greedy, sin modo de razonamiento, max_new_tokens=768). Las baselines de referencia via OpenRouter se ejecutaron con temperature=0.0.

| Modelo | Modo | Compuesta | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | JSON valido | Tokens medios |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | Local greedy | 63,91% | 89,75% | 79,05% | 0,00% | 13,17% | 91,83% | 99,33% | 190,7 |
| flintglass/PrismCite-9B | Local greedy | 98,47% | 99,08% | 99,53% | 97,78% | 2,50% | 99,83% | 100,0% | 135,5 |
| Delta vs base identico | — | +34,56 pts | +9,33 pts | +20,48 pts | +97,78 pts | -10,67 pts | +8,00 pts | +0,67 pts | -55,2 (-29%) |
| openai/gpt-oss-120b | API, temp 0.0 | 73,55% | 95,91% | 96,21% | 4,26% | 2,17% | No disponible | No disponible | No disponible |
| openai/gpt-oss-20b | API, temp 0.0 | 72,79% | 95,18% | 94,31% | 4,35% | 2,67% | No disponible | No disponible | No disponible |
| qwen/qwen3.8-27b | API, temp 0.0 | 70,70% | 95,10% | 91,94% | 4,26% | 8,50% | No disponible | No disponible | No disponible |
| qwen/qwen3.6-35b-a3b | API, temp 0.0 | 69,22% | 90,88% | 94,69% | 0,00% | 8,67% | No disponible | No disponible | No disponible |

Advertencia del autor: hard_test no solapa dominios ni texto con train, pero procede del mismo pipeline sintetico, por lo que las cifras miden generalizacion a dominios sinteticos no vistos, no a corpus RAG redactados por humanos.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 19 GB solo para pesos, mas cache KV y overhead; en la practica se recomienda 24 GB o mas.
- GGUF Q8_0: en torno a 10 GB de pesos; Q5_K_M alrededor de 6,5-7 GB; Q4_K_M alrededor de 5,5-6 GB (estimaciones a partir del recuento de parametros, no publicadas por el autor).
- GPU profesionales: A100 40/80 GB, H100, L40S o A10G para BF16 con concurrencia.
- GPU de consumo: RTX 4090 (24 GB) ejecuta BF16 con margen ajustado; RTX 3090, 4080 y 4070 Ti Super pueden usar Q8_0 o Q5_K_M; tarjetas de 8 GB requieren Q4_K_M.
- Opciones de despliegue: vLLM o TGI para safetensors en servidor; llama.cpp u Ollama con los GGUF para entornos locales o de baja concurrencia.
- Latencia y throughput: no disponibles; el autor solo reporta la longitud media de salida (135,5 tokens frente a 190,7 del base), lo que reduce el coste por peticion aproximadamente un 29%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compuesta (hard_test) | Conflict F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| flintglass/PrismCite-9B | 9,41B densos | No disponible | 98,47% | 97,78% | Apache-2.0 | HF (safetensors y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9,41B densos | No disponible | 63,91% | 0,00% | Apache-2.0 | HF |
| openai/gpt-oss-120b | 120B (MoE) | No disponible | 73,55% | 4,26% | No disponible en la informacion | API OpenRouter |
| openai/gpt-oss-20b | 20B (MoE) | No disponible | 72,79% | 4,35% | No disponible en la informacion | API OpenRouter |
| qwen/qwen3.8-27b | 27B | No disponible | 70,70% | 4,26% | No disponible en la informacion | API OpenRouter |

La comparativa debe interpretarse con cautela: PrismCite-9B esta ajustado sobre el mismo corpus sintetico que el conjunto de evaluacion, mientras que las baselines son modelos generalistas sin ajuste especifico para la tarea. La ventaja en Conflict F1 refleja principalmente la especializacion del fine-tuning, no una superioridad general del modelo.

## Limitaciones y advertencias

- Evaluacion sobre datos sinteticos: hard_test procede del mismo pipeline de generacion que train; no hay resultados sobre corpus RAG redactados por humanos ni sobre dominios reales.
- Solo ingles: la model card declara unicamente el idioma en; el rendimiento en castellano u otros idiomas no esta evaluado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con contextos muy largos sin pruebas propias.
- Sesgos: el corpus sintetico puede heredar sesgos de los modelos generadores (gemma-4-31b-it y gpt-oss-120b); no se publica analisis de sesgo.
- Alucinacion: aunque la tasa de citas fantasma es del 2,50%, no es cero; en produccion conviene validar las citas contra los documentos recuperados.
- Sin soporte documentado de tool calling ni de agentes multi-paso; el modo de razonamiento se desactivo en la evaluacion, por lo que su comportamiento con thinking activado no esta medido.
- Licencia Apache-2.0 permisiva para uso comercial, pero la procedencia de los datos de entrenamiento depende de la cadena de licencias de los modelos generadores, que el autor declara compatible con Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.
- Las cifras de VRAM para GGUF son estimaciones a partir del recuento de parametros, no publicadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCite-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCite-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog o demo: no disponible en la informacion proporcionada.
