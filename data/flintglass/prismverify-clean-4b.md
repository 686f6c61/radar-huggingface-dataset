# flintglass/PrismVerify-Clean-4B

## Resumen

PrismVerify-Clean-4B es un modelo especializado en deteccion de alucinaciones y verificacion de groundedness para pipelines de generacion aumentada por recuperacion (RAG), desarrollado por Flintglass Labs. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-4B, con 4.205.751.296 parametros, entrenado mediante LoRA de rango 64 sobre todas las capas lineales y fusionado posteriormente en BF16 limpio. Su proposito es actuar como verificador: dado un contexto recuperado y una afirmacion generada, determinar si la afirmacion es fiel, contradictoria o no respaldada por el contexto.

El modelo resuelve un problema concreto en produccion: la verificacion automatica de respuestas generadas por LLM en entornos donde la exactitud factual es critica, con enfasis particular en QA financiera con verificacion numerica (aproximadamente el 40% del corpus de entrenamiento corresponde a preguntas financieras numericas). Su enfoque "reason-first" fuerza al modelo a emitir un paso de comprobacion aritmetica y factual antes del veredicto final, lo que reduce el consumo de tokens y mejora la precision frente al modelo base.

La relevancia actual radica en que ofrece resultados cercanos a modelos de 27-120B en tareas de verificacion, con solo 4B de parametros y licencia Apache-2.0, lo que lo hace desplegable en entornos de borde (edge) y con requisitos de hardware muy modestos. El entrenamiento se realizo exclusivamente sobre un corpus 100% sintetico y Apache-2.0, sin usar RAGTruth, Yelp, MS MARCO ni HaluEval/OpenDialKG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5_text), fine-tune LoRA r=64 all-linear fusionado en BF16 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0 (repo separado); BF16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5. Sobre el se aplico un fine-tune mediante LoRA de rango 64 sobre todas las capas lineales, posteriormente fusionado en pesos BF16 limpios. El entrenamiento utilizo exclusivamente el split `train` del corpus `flintglass/PrismVerify-Clean-Corpus`: 4.000 pares contrafactuales (8.000 afirmaciones), de los cuales aproximadamente el 40% corresponden a `financial_numerical_qa`. El corpus es 100% sintetico y Apache-2.0, sin texto de terceros.

La seleccion del checkpoint se realizo estrictamente sobre el split de validacion (n=800, 400 pares), eligiendo la epoca 2 (pairwise de validacion 96,25%). La innovacion tecnica principal es el prompt "reason-first" en formato JSON: el modelo debe emitir un campo `check` con la comprobacion aritmetica y factual (maximo 60 palabras) antes del veredicto (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`) y el booleano `hallucinated`. Este diseno reduce el consumo medio de tokens de 96,3 a 48,9 (una reduccion del 49,2%) manteniendo un 100% de JSON valido. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Verificacion de groundedness: clasifica una afirmacion respecto a un contexto en tres clases (FAITHFUL, CONTRADICTION, UNSUPPORTED).
- Deteccion de alucinaciones: emite un booleano `hallucinated` junto al veredicto.
- Verificacion numerica y aritmetica: comprobacion paso a paso de cifras y calculos, con especializacion en QA financiera.
- Razonamiento "reason-first": genera un paso de comprobacion explicito antes del veredicto.
- Salida JSON estructurada: 100% de JSON valido en la evaluacion con decodificacion greedy.
- Generacion de texto conversacional (pipeline text-generation).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Verificacion en pipelines RAG: tras recuperar documentos y generar una respuesta, el modelo comprueba cada afirmacion contra el contexto recuperado y marca las no respaldadas antes de mostrarselas al usuario. Adecuado por su alta precision pairwise (97,00%) y baja tasa de falsos positivos (0,80%).
- QA financiera automatizada: valida cifras, calculos y datos numericos en respuestas sobre informes o estados financieros, gracias a su especializacion en `financial_numerical_qa` (95,69% pairwise en FinQA).
- Moderacion de contenido generado: actua como filtro de salida en sistemas de atencion al cliente para detectar afirmaciones contradictorias con la base de conocimiento.
- Despliegue en borde (edge): con 4B parametros y cuantizaciones GGUF Q4_K_M, puede ejecutarse en hardware de consumo o dispositivos con recursos limitados, sirviendo como verificador local de bajo coste.
- Auditoria de resumenes y respuestas largas: comprobacion sistematica de fidelidad de resumenes generados respecto al documento fuente en flujos de procesamiento documental.
- Control de calidad en generacion asistida: integracion en pipelines de CI/CD o evaluacion automatica para puntuar la fidelidad de salidas de otros LLM antes de su publicacion.
- Verificacion de citas y referencias: comprobar que las afirmaciones atribuidas a una fuente estan efectivamente respaldadas por el texto citado.

## Benchmarks y rendimiento

Resultados verificados sobre `PrismVerify-Clean` (n=1000 afirmaciones / 500 pares contrafactuales), con decodificacion greedy identica (`temperature=0.0`, `max_tokens=384`, `enable_thinking=False`):

| Modelo | Pairwise Acc ↑ | Halluc F1 ↑ | FPR ↓ | 3-Class Acc ↑ | FinQA Pairwise ↑ | FinQA FPR ↓ | Valid JSON ↑ | Avg Tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base, reason-first) | 92,00% | 95,88% | 1,00% | 93,80% | 90,43% | 1,91% | 100,00% | 96,3 |
| flintglass/PrismVerify-Clean-4B | 97,00% | 98,49% | 0,80% | 98,20% | 95,69% | 1,44% | 100,00% | 48,9 |
| Delta vs base identico | +5,00 pts | +2,61 pts | -0,20 pts | +4,40 pts | +5,26 pts | -0,47 pts | 0,00 pts | -47,4 (-49,2%) |

Referencias sin ajuste (baselines guardados `854f43f3` + `dc7f6cdd`, API de OpenRouter, n=1000):

| Modelo | Pairwise Acc ↑ | Halluc F1 ↑ | FPR ↓ | 3-Class Acc ↑ | FinQA Pairwise ↑ | FinQA FPR ↓ |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-120B (Ver) (ref OpenRouter) | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% | 0,96% |
| Qwen3.6-35B-A3B (ref OpenRouter) | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% | 2,39% |
| Gemma-4-31B-IT (Gen) (ref OpenRouter) | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% | 1,44% |
| Qwen3.8-27B (ref OpenRouter) | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% | 1,91% |
| DeepSeek-V3.2 (ref OpenRouter) | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% | 0,96% |

Nota: Gemma-4-31B-IT genero el corpus y GPT-OSS-120B lo verifico de forma ciega.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos, mas overhead de activaciones y KV cache (en torno a 10-12 GB en total segun longitud de contexto).
- VRAM estimada con GGUF Q8_0: aproximadamente 4,5-5 GB.
- VRAM estimada con GGUF Q5_K_M: aproximadamente 3-3,5 GB.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para BF16 en produccion; RTX 4090, RTX 3090 o RTX 4080 para BF16 en estaciones de trabajo.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF Q4_K_M o Q5_K_M en GPUs de 6-8 GB (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16; transformers como opcion de referencia.
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pairwise Acc (verif.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-Clean-4B | 4,2B | no disponible | 97,00% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 92,00% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 97,20% | no disponible | OpenRouter (referencia) |
| Qwen3.8-27B | 27B | no disponible | 96,40% | no disponible | OpenRouter (referencia) |
| Gemma-4-31B-IT | 31B | no disponible | 97,00% | no disponible | OpenRouter (referencia) |
| DeepSeek-V3.2 | no disponible | no disponible | 88,20% | no disponible | OpenRouter (referencia) |

PrismVerify-Clean-4B iguala o supera en precision pairwise a modelos de 27-35B en esta tarea especifica, con una fraccion del coste computacional y licencia Apache-2.0 totalmente permisiva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre un corpus 100% sintetico puede presentar sesgos derivados del generador sintetico (Gemma-4-31B-IT) y del verificador ciego (GPT-OSS-120B).
- Riesgo de alucinacion: aunque su funcion es detectar alucinaciones, el propio modelo puede producir falsos negativos (afirmaciones no respaldadas clasificadas como fieles); la FPR de 0,80% y la precision pairwise del 97,00% implican un margen de error residual.
- Limitaciones de contexto: la longitud de contexto no se documenta en la informacion disponible; conviene validarla antes de usarla con contextos largos.
- Limitaciones de idioma: solo soporta ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones, pero el modelo base Qwen3.5-4B tambien es Apache-2.0, por lo que no hay conflicto de licencias.
- Caveat de evaluacion: el conjunto de test comparte la misma pipeline de generacion sintetica que train/validation (aunque con dominios disjuntos), por lo que los resultados pueden no transferir exactamente a datos reales.
- El modelo esta disenado como verificador, no como generador general; su uso fuera del prompt JSON recomendado puede degradar el rendimiento.
- Sin descargas ni likes en el momento de la ficha (0 descargas, 0 likes), lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-Clean-4B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
