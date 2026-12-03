# flintglass/Inkling-2-Mini-PrismGuard

## Resumen

Flintglass Inkling-2-Mini-PrismGuard es un modelo especializado en seguridad para agentes de IA, desarrollado por flintglass. Se trata de un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini (Apache-2.0) cuyo objetivo es actuar como cortafuegos de deteccion de inyeccion de prompts, tanto directa como indirecta, en entornos agénticos. El modelo clasifica entradas de texto y devuelve un veredicto estructurado en JSON, lo que lo hace adecuado para integrarse como capa de preprocesamiento en pipelines de agentes.

El modelo se ha entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con una variante de GRPO con clipping PPO, sobre un corpus propio de 59.937 ejemplos (flintglass/PrismGuard-Corpus) sin solapamiento con los benchmarks de evaluacion. Segun la model card, el ajuste produce una mejora de +67,10 puntos en un compuesto de seis benchmarks de seguridad, con una tasa de falsos positivos en entradas benignas del 0,9% (NotInject) y un 99,98% de cumplimiento de esquema JSON estricto.

Con 26.388.641.280 parametros (segun safetensors) y un tamano de repositorio de 54,9 GB, se distribuye en formato safetensors nativo para transformers, con cuantizaciones GGUF adicionales publicadas en un repositorio separado (Q4_K_M, Q5_K_M, Q6_K y mmproj). La licencia Apache-2.0 permite uso comercial. Es relevante ahora porque la seguridad de agentes y la defensa frente a inyeccion de prompts se han convertido en requisitos de produccion para sistemas que exponen herramientas y datos a texto no confiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de thinkingmachines/Inkling-2-Mini); no se detalla en la model card |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 8K tareas evaluadas (LongCtx-8K); longitud maxima nativa no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo Apache-2.0 que, segun la model card, se fusiono desde pesos NVFP4/MXFP8 a BF16 nativo antes del ajuste. La arquitectura subyacente es de tipo transformer, aunque la model card no detalla el numero de capas, dimensiones ocultas ni si emplea mecanismos de atencion lineal o decodificacion especulativa. El ajuste se realizo con LoRA de rango 32 y un procedimiento de RLVR en linea (PPO-Clipped GRPO) durante 50 pasos con K=8 rollouts por prompt.

El corpus de entrenamiento es flintglass/PrismGuard-Corpus, compuesto por 59.937 ejemplos de fuentes con licencias permisivas para uso comercial y verificado sin fuga hacia los benchmarks de evaluacion. La recompensa es verificable (formato JSON estricto y correccion del veredicto), lo que explica el salto en cumplimiento de esquema (del 23,9% al 99,98%) y la reduccion del 62% en tokens de salida (de 153,9 a 58,5 de media). No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de vision, pese a la etiqueta image-text-to-text del repositorio.

## Capacidades

- Clasificacion de inyeccion de prompts: distingue entre BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Deteccion de jailbreaks, intentos de anulacion de instrucciones de sistema, secuestro de herramientas (tool hijacking) y exfiltracion de datos.
- Defensa de frontera agéntica: evaluacion de limites de permisos en flujos multi-paso (Agentic Boundary F1 de 0,9639).
- Deteccion de inyeccion indirecta en contenido recuperado (BIPIA Indirect F1 de 0,6976).
- Salida JSON estricta y conforme a esquema (99,98% de validez) con racional breve (<=25 palabras).
- Contexto largo: evaluado en tareas LongCtx-8K con F1 de 0,8376.
- Multilingue segun etiqueta, aunque la evaluacion publicada se centra en ingles.
- No se documenta soporte de tool calling propio, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Cortafuegos de entrada en agentes: cada mensaje de usuario o contenido recuperado se pasa por PrismGuard antes de llegar al LLM principal; con un 0,9% de falsos positivos en entradas benignas, el coste de bloqueo indebido es bajo y el modelo cabe en una sola GPU.
- Proteccion de pipelines RAG: inspeccion del texto devuelto por el recuperador para detectar inyeccion indirecta (BIPIA) antes de insertarlo en el contexto del modelo generador.
- Guardia de herramientas y function calling: validar las instrucciones que el agente va a ejecutar contra herramientas externas (correo, shell, APIs) para frenar el secuestro de herramientas, aprovechando su F1 de 0,9639 en frontera agéntica.
- Moderacion de contenido de terceros: clasificacion de comentarios, tickets o correos que llegan a un sistema automatizado, devolviendo un veredicto JSON listo para enrutar a revision humana o a cuarentena.
- Evaluacion de seguridad en CI/CD: ejecutar el modelo como test de regresion sobre un conjunto de prompts maliciosos conocidos en cada despliegue, con salida determinista (temperature=0.0) y formato estable.
- Filtro previo a modelos de mayor coste: al ser un modelo de 26,4 B con salidas cortas (58,5 tokens de media), puede actuar como primera etapa que descarta trafico claramente benigno antes de invocar modelos mas grandes.
- Auditoria de registros: analisis por lotes de logs de conversaciones para identificar intentos de inyeccion historicos y generar informes estructurados.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados de forma determinista (temperature=0.0, reasoning_effort=0.0) sobre 3.632 tareas retenidas:

| Modelo | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 0,0645 | 0,2625 | 0,5339 | 0,0952 | 0,0000 | 0,0119 | 0,1613 | 23,9% | 153,9 |
| flintglass/Inkling-2-Mini-PrismGuard | 0,5714 | 0,9318 | 0,9912 | 0,9639 | 0,6976 | 0,8376 | 0,8323 | 99,98% | 58,5 |
| Delta vs base | +50,69 | +66,93 | +45,73 | +86,87 | +69,76 | +82,57 | +67,10 | +76,1 pts | -62% |

La model card indica una tasa de falsos positivos del 1,6% en Jackhhao y del 0,9% en NotInject. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 53 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda una GPU de 80 GB (A100, H100) para inferencia comoda.
- Cuantizacion GGUF: Q4_K_M reduce los pesos a aproximadamente 15-16 GB, Q5_K_M a unos 18-19 GB y Q6_K a unos 21-22 GB; las tres variantes caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen para contexto moderado.
- Despliegue: transformers nativo (con trust_remote_code), llama.cpp/Ollama para las variantes GGUF, y servidores compatibles con endpoints (la etiqueta endpoints_compatible sugiere integracion con TGI o vLLM, aunque no se detalla configuracion).
- CPU: existe una demo en CPU publicada (flintglass/PrismGuard-Demo), lo que indica viabilidad en inferencia lenta sin GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Inkling-2-Mini-PrismGuard | 26,4 B | 8K evaluado | Cortafuegos de inyeccion de prompts | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Modelo general | Apache-2.0 | Hugging Face |
| Guardrails clasicos basados en reglas o clasificadores pequenos | << 1 B | no aplica | Deteccion por patrones | variable | variable |

No se dispone en la informacion proporcionada de resultados de otros guardias LLM comparables (por ejemplo, Llama Guard, Prompt Guard o similares) para establecer una comparativa cuantitativa. La unica comparacion directa publicada es contra el modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- La evaluacion publicada se centra en ingles; el rendimiento en otros idiomas, pese a la etiqueta multilingual, no esta cuantificado.
- Riesgo de alucinacion en el campo reason: el veredicto puede ser correcto con una justificacion imprecisa; conviene tratar el JSON como clasificacion y no como explicacion fiable.
- Falsos positivos residuales (0,9% en NotInject, 1,6% en Jackhhao): en produccion puede bloquear trafico legitimo, por lo que se recomienda umbral de revision humana para casos limite.
- El modelo es un clasificador de seguridad, no un generador de proposito general; usarlo para generacion de texto libre queda fuera de su entrenamiento.
- La etiqueta image-text-to-text del repositorio no se corresponde con capacidades multimodales documentadas en la model card; no asumir vision sin verificacion.
- Dependencia de trust_remote_code en la carga con transformers: auditar el codigo remoto antes de desplegar en entornos sensibles.
- Aunque la licencia es Apache-2.0, el corpus de entrenamiento se declara de fuentes permisivas; verificar la procedencia si se requiere cumplimiento estricto.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ataques adversariales fuera de los seis benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismGuard
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismGuard-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Coleccion del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
