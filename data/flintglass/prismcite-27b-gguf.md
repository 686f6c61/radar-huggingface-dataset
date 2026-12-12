# flintglass/PrismCite-27B-GGUF

## Resumen

PrismCite-27B-GGUF es la distribucion en formato GGUF del modelo PrismCite-27B, desarrollado por Flintglass Labs. Se trata de un ajuste fino derivado de Qwen/Qwen3.8-27B (licencia Apache-2.0) especializado en tareas de generacion aumentada por recuperacion (RAG) con citacion verificable, deteccion de conflictos entre fuentes y abtencion controlada (es decir, declinar responder cuando la evidencia es insuficiente). El modelo base cuenta con 27.320.697.856 parametros y se distribuye aqui en tres cuantizaciones de llama.cpp: Q4_K_M, Q5_K_M y Q6_K.

El problema que aborda es concreto: en pipelines RAG, los modelos generalistas tienden a citar fuentes inexistentes (phantom citations) y a no detectar contradicciones entre documentos recuperados. PrismCite se entrena mediante RLVR (GRPO) sobre un corpus propio, PrismCite-Hard-Corpus, con el objetivo de producir salidas JSON estructuradas con citas, abtencion calibrada y senalizacion de conflictos. Segun la model card, el ajuste eleva el composite score de 75,79 % a 94,69 % y el Conflict F1 de 8,16 % a 83,87 % frente al modelo base, a costa de un ligero aumento de la tasa de citas fantasma.

La relevancia actual reside en que ofrece un comportamiento especializado y medible en tareas de fidelidad documental, algo poco comun en modelos de proposito general, y lo hace bajo licencia Apache-2.0 y en formato GGUF listo para llama.cpp. No obstante, el repositorio registra cero descargas y cero likes en el momento de la consulta, y no se han publicado datos sobre arquitectura interna ni composicion detallada del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); BF16 en el repo del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repo base flintglass/PrismCite-27B) |

## Arquitectura y entrenamiento

La informacion disponible indica que PrismCite-27B deriva de Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer de dicho modelo base, aunque la model card no detalla capas, dimensiones, tipo de atencion ni estrategia de posicionamiento. El ajuste se realizo con RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO, partiendo de un corpus propio, flintglass/PrismCite-Hard-Corpus, descrito como 100 % Apache-2.0. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset mas alla de que la evaluacion cubre cinco dominios sinteticos disjuntos.

El proceso de seleccion de checkpoint se hizo estrictamente sobre un dominio de validacion disjunto (telecom_network_roaming, n = 269), eligiendo el paso 40 con un composite de validacion del 97,96 %. Posteriormente, los checkpoints base y entrenado se evaluaron una sola vez sobre hard_test (n = 600) con decodificacion greedy identica (temperature=0.0, max_tokens=768, thinking desactivado y prompt identico). El modelo produce salidas JSON estructuradas como parte de su comportamiento entrenado. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con salida JSON estructurada y validada (100 % de JSON valido en la evaluacion reportada).
- Citacion verificable de fuentes recuperadas, con Citation F1 del 98,88 % en hard_test.
- Deteccion de conflictos entre documentos (Conflict F1 del 83,87 %), orientada a flujos RAG con fuentes contradictorias.
- Abtencion calibrada: el modelo declina responder cuando la evidencia no permite sostener una respuesta (Abstain Acc del 100 % en la evaluacion).
- Razonamiento de un solo paso sobre contexto recuperado; el modo thinking se desactiva explicitamente en la evaluacion (enable_thinking=False).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes de documentacion tecnica con trazabilidad: el modelo genera respuestas acompanadas de citas a los fragmentos recuperados, lo que permite auditar cada afirmacion contra la fuente original en portales de documentacion o bases de conocimiento internas.
- Verificacion de contradicciones en bases documentales: en flujos RAG sobre normativa, contratos o manuales, el modelo senala cuando dos fragmentos recuperados entran en conflicto, con un Conflict F1 reportado del 83,87 %, lo que facilita la revision humana antes de publicar una respuesta.
- Atencion al cliente con abtencion controlada: cuando la base de conocimiento no cubre la consulta, el modelo declina responder en lugar de improvisar, reduciendo el riesgo de respuestas incorrectas en dominios regulados.
- Generacion de informes con referencias: integrado en pipelines que producen resumenes de literatura o de expedientes, el modelo adjunta citas estructuradas en JSON que pueden validarse automaticamente antes de su publicacion.
- Moderacion y control de calidad de respuestas RAG: puede emplearse como evaluador que comprueba si una respuesta generada por otro sistema esta respaldada por las fuentes recuperadas, aprovechando su salida JSON y su capacidad de abtencion.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M, Q5_K_M y Q6_K permiten ejecutar el modelo en llama.cpp sobre hardware modesto, lo que facilita prototipos locales de sistemas de citacion sin depender de infraestructura de GPU de gran escala.
- Investigacion en fidelidad documental: sirve como referencia reproducible para estudiar el equilibrio entre cobertura de citas y citas fantasma, dado que la model card publica tanto las metricas como la regresion observada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre PrismCite-Hard (n = 600, cinco dominios sinteticos disjuntos), con decodificacion greedy identica (temperature=0.0, max_tokens=768, thinking desactivado). Medidos sobre el checkpoint BF16/LoRA sin cuantizar.

| Modelo | Composite | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | Valid JSON | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 75,79 % | 97,65 % | 99,53 % | 8,16 % | 2,17 % | 99,17 % | 100,00 % | 199,1 |
| flintglass/PrismCite-27B | 94,69 % | 98,88 % | 100,00 % | 83,87 % | 4,00 % | 100,00 % | 100,00 % | 198,5 |
| Delta vs base | +18,90 pts | +1,23 pts | +0,47 pts | +75,71 pts | +1,83 pts | +0,83 pts | 0,00 pts | -0,6 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa a partir del tamano del repositorio (59,1 GB para el conjunto de las tres cuantizaciones) y de los 27.320 millones de parametros, Q4_K_M ronda los 16-17 GB, Q5_K_M los 19-20 GB y Q6_K los 22-23 GB, si bien estas cifras no las publica el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB) cubriria Q4_K_M y Q5_K_M; Q6_K requeriria 24 GB con margen ajustado o GPU de 40-80 GB (A100, H100) para mayor comodidad.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) con Q4_K_M y Q5_K_M; en GPUs de 16 GB solo con cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (llama-cli, smoke test realizado por el autor con Q4_K_M), y por extension cualquier frontend compatible con GGUF como Ollama o llama-cpp-python. vLLM y TGI no aplican directamente al formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite (PrismCite-Hard) | Phantom Cite | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| flintglass/PrismCite-27B-GGUF | 27,3 B | no disponible | 94,69 % (BF16) | 4,00 % | Apache-2.0 | GGUF en este repo |
| flintglass/PrismCite-35B-A3B | no disponible | no disponible | no disponible | 2,00 % | no disponible | referenciado en la model card |
| flintglass/PrismCite-9B | no disponible | no disponible | no disponible | 2,50 % | no disponible | referenciado en la model card |
| flintglass/PrismCite-4B | no disponible | no disponible | no disponible | 2,67 % | no disponible | referenciado en la model card |

La model card recomienda las variantes 35B-A3B, 9B y 4B cuando se prioriza minimizar la tasa de citas fantasma, ya que presentan valores inferiores al 4,00 % de este modelo. No se dispone de datos de rendimiento del resto de variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion documentada: la tasa de citas fantasma sube del 2,17 % (base) al 4,00 % tras el ajuste, un incremento de 1,83 puntos que el propio autor senala como contrapartida al aumento del composite.
- Solo ingles declarado; no se documenta soporte multilingue.
- Especializacion estrecha: el modelo esta entrenado para RAG con citacion, deteccion de conflictos y abtencion; su comportamiento fuera de ese esquema no esta evaluado y podria degradarse.
- Evaluacion limitada a dominios sinteticos: los resultados provienen de cinco dominios sinteticos disjuntos (n = 600) y de un unico conjunto de validacion (telecom_network_roaming); no hay validacion en dominios reales ni en benchmarks estandar.
- Las metricas se midieron sobre el checkpoint BF16/LoRA sin cuantizar; las cuantizaciones GGUF solo pasaron un smoke test con llama-cli, por lo que el rendimiento real en Q4_K_M, Q5_K_M y Q6_K puede diferir.
- Riesgo de alucinacion residual: aunque la abtencion es alta (100 % en el conjunto evaluado), la tasa de citas fantasma del 4,00 % implica que una de cada veinticinco respuestas puede incluir una referencia inexistente.
- Datos de arquitectura, contexto e idiomas incompletos: la model card no especifica longitud de contexto ni detalles internos, lo que dificulta planificar despliegues con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe verificarse de forma independiente para confirmar el cumplimiento de sus terminos.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCite-27B-GGUF
- Modelo base (BF16 + LoRA): https://huggingface.co/flintglass/PrismCite-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo de origen: https://huggingface.co/Qwen/Qwen3.8-27B
