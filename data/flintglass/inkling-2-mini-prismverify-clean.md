# flintglass/Inkling-2-Mini-PrismVerify-Clean

## Resumen

Inkling-2-Mini-PrismVerify-Clean es un ajuste fino del modelo thinkingmachines/Inkling-2-Mini (26.388.641.280 parametros segun los pesos en safetensors) desarrollado por Flintglass Labs. El modelo esta especializado en deteccion de alucinaciones y verificacion de fidelidad (faithfulness) en contextos de generacion aumentada por recuperacion (RAG). Se trata de un fine-tune RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO on-policy, entrenado exclusivamente sobre el corpus sintetico flintglass/PrismVerify-Clean-Corpus, sin datos de terceros como RAGTruth, Yelp, MS MARCO, HaluEval u OpenDialKG.

El modelo se presenta como sustituto limpio (100% Apache-2.0) de la version retirada v1 Inkling-2-Mini-PrismVerify. Su proposito es actuar como verificador: dado un par de fragmentos (contexto y afirmacion), determinar si la afirmacion es fiel al contexto o constituye una alucinacion. La arquitectura heredada del modelo base es de tipo Looped-MoE, con 26.4B parametros totales. El repositorio incluye pesos fusionados en BF16 y un adaptador LoRA independiente en el directorio lora/.

La relevancia actual del modelo radica en su enfoque de provenance completamente abierto (licencia Apache-2.0 tanto en pesos como en datos de entrenamiento) y en los resultados reportados por el autor, que muestran una mejora sustancial frente al modelo base en tareas de verificacion pairwise (98.60% frente a 42.00% del base en el conjunto de test). No obstante, estos resultados proceden de un conjunto de test sintetico generado por el mismo pipeline que los datos de entrenamiento, lo que limita su generalizacion a dominios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (hereda de thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.388.641.280 (26.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), LoRA (adaptador), GGUF Q4_K_M, Q6_K, Q8_0, mmproj (repositorio GGUF separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), LoRA, GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer de arquitectura Looped-MoE con 26.4B parametros totales. El ajuste fino se realizo mediante GRPO (Group Relative Policy Optimization) on-policy con RLVR, es decir, aprendizaje por refuerzo con recompensas verificables. El entrenamiento utilizo exclusivamente el corpus flintglass/PrismVerify-Clean-Corpus, compuesto por 4.000 pares contrafactuales (8.000 filas) repartidos en 14 dominios, con aproximadamente un 40% de preguntas financieras y numericas (FinQA). No se emplearon conjuntos de datos de terceros.

La seleccion del checkpoint se hizo estrictamente sobre el conjunto de validacion (400 pares, 800 filas), eligiendo el paso 40 con una precision pairwise de validacion del 98.25%. La evaluacion del modelo base y del modelo entrenado se realizo con decodificacion identica (temperature=0.0, max_tokens=512, reasoning_effort=0.0). El repositorio incluye tanto los pesos fusionados en BF16 como un adaptador LoRA independiente. El modelo base esta etiquetado como cuantizado en los metadatos (base_model:quantized), y los tags incluyen modelopt, lo que sugiere el uso de herramientas de optimizacion de NVIDIA en el pipeline.

## Capacidades

- Verificacion de fidelidad (faithfulness): determina si una afirmacion es consistente con un contexto dado.
- Deteccion de alucinaciones: clasifica pares contexto-afirmacion como fieles o alucinados.
- Clasificacion en tres clases: ademas de la verificacion pairwise, el modelo reporta resultados de clasificacion en tres categorias (3-Class Acc).
- Razonamiento numerico y financiero: el corpus de entrenamiento incluye un 40% de QA financiero/numerico, y el modelo reporta resultados especificos en FinQA.
- Generacion de texto y conversacion: el pipeline declarado es text-generation y el modelo tiene la etiqueta conversational.
- Capacidad de razonamiento con esfuerzo configurable: la evaluacion menciona el parametro reasoning_effort, lo que indica soporte de modo de razonamiento ajustable.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en).
- Capacidades de vision o audio: no disponible en la informacion proporcionada (aunque el repositorio GGUF incluye un archivo mmproj, lo que podria indicar soporte multimodal, pero no se confirma en la model card).

## Casos de uso

- Verificacion de respuestas RAG en produccion: el modelo recibe el contexto recuperado y la respuesta generada por otro LLM, y clasifica si la respuesta es fiel al contexto. Su entrenamiento especifico en pares contrafactuales lo hace adecuado como capa de control de calidad antes de mostrar la respuesta al usuario.
- Deteccion de alucinaciones en asistentes financieros: dado que un 40% del entrenamiento son preguntas financieras y numericas, el modelo puede verificar afirmaciones sobre cifras, ratios y datos contables frente a documentos fuente, reportando una tasa de falsos positivos del 1.91% en el subconjunto FinQA del test.
- Moderacion de contenido generado en pipelines de CI/CD: integrado como paso de validacion en un pipeline que genere documentacion o respuestas automaticas, el modelo puede marcar afirmaciones no sustentadas antes de su publicacion.
- Auditoria de resumenes automaticos: comparar un resumen generado con el documento original para detectar afirmaciones anadidas o distorsionadas, usando la clasificacion pairwise del modelo.
- Verificacion en atencion al cliente automatizada: comprobar que las respuestas del chatbot se ajustan a la base de conocimiento corporativa, reduciendo el riesgo de informacion incorrecta en conversaciones multi-turno.
- Evaluacion de calidad de datasets sinteticos: el modelo puede emplearse para filtrar pares contexto-respuesta generados sinteticamente, descartando aquellos que no sean fieles al contexto de origen.
- Control de factualidad en generacion de informes: verificar afirmaciones de un informe generado automaticamente contra las fuentes citadas, con un coste de tokens bajo (152.7 tokens de media en el test, un 65.1% menos que el modelo base).

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test PrismVerify-Clean (500 pares / 1.000 filas, 4 dominios disjuntos, 209 pares FinQA), con decodificacion greedy identica (temperature=0.0, max_tokens=512, reasoning_effort=0.0):

| Modelo | Pairwise Acc | Halluc. F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base, max=512) | 42.00% | 54.09% | 33.80% | 57.90% | 50.24% | 13.40% | 437.9 |
| flintglass/Inkling-2-Mini-PrismVerify-Clean (max=512) | 98.60% | 99.30% | 1.40% | 98.60% | 98.09% | 1.91% | 152.7 |
| Delta vs base | +56.60 pts | +45.21 pts | -32.40 pts | +40.70 pts | +47.85 pts | -11.49 pts | -285.2 (-65.1%) |

Baselines de referencia guardados por el autor (medidos con max_tokens=384, no directamente comparables con los anteriores):

| Modelo de referencia | Pairwise Acc | Halluc. F1 | FPR | 3-Class Acc | FinQA Pairwise |
|---|---:|---:|---:|---:|---:|
| openai/gpt-oss-120b | 98.40% | 99.20% | 1.20% | 98.90% | 98.56% |
| qwen/qwen3.6-35b-a3b | 97.20% | 98.60% | 1.40% | 98.30% | 95.69% |
| google/gemma-4-31b-it | 97.00% | 98.49% | 1.00% | 97.00% | 93.78% |
| qwen/qwen3.8-27b | 96.40% | 98.20% | 2.00% | 97.70% | 94.74% |
| deepseek/deepseek-v3.2 | 88.20% | 93.74% | 1.80% | 90.90% | 76.56% |

Advertencia: el conjunto de test comparte el mismo pipeline de generacion sintetica que los conjuntos de entrenamiento y validacion, por lo que los resultados no miden generalizacion a dominios reales. Los baselines de referencia se midieron con una longitud maxima de tokens distinta (384 frente a 512).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52.8 GB solo para pesos (26.4B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para margen operativo.
- VRAM estimada en GGUF Q8_0: aproximadamente 28 GB; en Q6_K: aproximadamente 21-22 GB; en Q4_K_M: aproximadamente 15-16 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 80GB o H100 para BF16; para cuantizaciones GGUF, RTX 4090 (24 GB) puede alojar Q4_K_M y Q6_K, y GPUs con 32 GB o mas para Q8_0.
- Cabe en GPU consumer: si, en formato GGUF cuantizado (Q4_K_M o Q6_K) en RTX 4090 o GPUs con 16-24 GB de VRAM.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF del repositorio flintglass/Inkling-2-Mini-PrismVerify-Clean-GGUF; vLLM o TGI para los pesos BF16 (no confirmado por el autor, pero compatible con el formato safetensors).
- Latencia y throughput: no disponible. El autor reporta un consumo medio de 152.7 tokens por par en el test, un 65.1% menos que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pairwise Acc (test sintetico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Inkling-2-Mini-PrismVerify-Clean | 26.4B | no disponible | 98.60% | Apache-2.0 | Hugging Face (pesos + GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B | no disponible | 42.00% | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (referencia) | 120B | no disponible | 98.40% (max=384) | no disponible | OpenRouter |
| qwen/qwen3.6-35b-a3b (referencia) | 35B (MoE, activos no disponibles) | no disponible | 97.20% (max=384) | no disponible | OpenRouter |

La comparativa con los baselines de referencia no es estrictamente equivalente: los modelos de referencia se midieron con max_tokens=384 y a traves de OpenRouter, mientras que el modelo evaluado se midio con max_tokens=512 en local. Ademas, el modelo esta especializado exclusivamente en verificacion, por lo que no es un sustituto generalista de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El entrenamiento se realizo sobre un corpus sintetico con un 40% de contenido financiero/numerico, lo que puede sesgar el comportamiento hacia ese tipo de afirmaciones.
- Riesgo de alucinacion: el modelo es un verificador, pero sus propias salidas pueden contener errores; la evaluacion se realizo sobre datos sinteticos, no sobre datos reales de produccion.
- Limitacion de contexto e idioma: solo soporta ingles (en); la longitud de contexto no esta documentada.
- Riesgo de sobreajuste al dominio sintetico: el conjunto de test comparte el pipeline de generacion con train y val, por lo que las metricas reportadas (98.60% pairwise) probablemente sobreestiman el rendimiento en dominios reales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) tambien debe ser Apache-2.0 para que la cadena de licencias sea valida; el autor lo declara asi.
- Caveat para produccion: el modelo se presenta como sustituto de una version v1 retirada; conviene verificar la provenance del corpus PrismVerify-Clean-Corpus antes de desplegarlo en entornos regulados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify-Clean
- GGUF del modelo: https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify-Clean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
