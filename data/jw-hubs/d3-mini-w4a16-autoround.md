# JW-Hubs/d3-mini-W4A16-AutoRound

## Resumen

JW-Hubs/d3-mini-W4A16-AutoRound es una version cuantizada a 4 bits (W4A16) del modelo multimodal d3-mini, desarrollado por el equipo de vLLM Semantic Router como parte de Decision 3.0. El modelo base es un foundation decision model de aproximadamente 1.540 millones de parametros (1,54 B) que evalua entradas multimodales (texto, JSON, imagenes y fragmentos de video) contra preguntas de decision de tipo Choice, Yes/No y Score, devolviendo probabilidades directas en un unico forward pass sin generar tokens.

La relevancia de esta variante radica en la cuantizacion: se ha aplicado Intel AutoRound con una configuracion de produccion (1200 iteraciones, 512 muestras de calibracion, grupo de tamano 32, simetrica) manteniendo el codificador visual sin cuantizar para preservar la fidelidad en tareas de grounding visual y video. El resultado es una reduccion del peso del backbone de lenguaje de aproximadamente 3 a 3,5 veces respecto a BF16, lo que habilita despliegue en aceleradores de borde, GPUs de estacion de trabajo con poca VRAM o hardware embebido.

El modelo esta pensado para enrutamiento semantico y clasificacion zero-shot en pipelines de agentes: en lugar de generar texto, produce decisiones estructuradas con probabilidad asociada, lo que lo hace adecuado como componente de decision de baja latencia dentro de arquitecturas de routing (vLLM Semantic Router). La licencia es Apache-2.0 y los pesos se distribuyen en safetensors con codigo personalizado (custom_code) que requiere trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje qwen3_5 con atencion lineal, torre de vision y soporte de video); modelo de decision con salida de probabilidades |
| Parametros totales | 1.541.787.136 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la calibracion uso seqlen de 4096, no implica contexto maximo) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), grupo 32, simetrica, AutoRound; vision encoder en FP16/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 4,0 GB) |

## Arquitectura y entrenamiento

El modelo base d3-mini es un decision model multimodal construido sobre un backbone de lenguaje de la familia qwen3_5 (tag qwen3_5) con atencion lineal, complementado por una torre de vision que procesa imagenes y fotogramas de video. Su particularidad es que no genera tokens: realiza un unico forward pass y emite directamente probabilidades para preguntas de decision estructuradas (Choice, Yes/No, Score) mediante una API `system_one`. Esto lo diferencia de los LLM generativos convencionales y lo orienta a tareas de clasificacion zero-shot y enrutamiento.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento con Intel AutoRound. La configuracion de calibracion emplea 1200 iteraciones, 512 muestras, batch de 4, seqlen de 4096 y `enable_torch_compile=True`. La decision tecnica clave es `quant_nontext_module=False`, que mantiene la torre de vision en FP16/BF16 para evitar deriva visual; el autor afirma cero degradacion en benchmarks de QA visual (CV-Bench, Perception Test) gracias a ello. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Evaluacion de decisiones estructuradas en un unico forward pass, sin generacion de tokens, con salida de probabilidades.
- Preguntas de tipo Choice (seleccion entre criterios), Yes/No (noul) y Score (puntuacion ordinal).
- Procesamiento de texto y JSON como estado de entrada.
- Procesamiento de imagenes (rutas, URLs, objetos PIL o cadenas base64) mediante torre de vision sin cuantizar.
- Procesamiento de fragmentos de video (tag video).
- Clasificacion zero-shot guiada por instrucciones y criterios definidos en la consulta.
- Enrutamiento semantico para pipelines de agentes (integracion con vLLM Semantic Router).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible como capacidad del modelo (su funcion es decidir, no invocar herramientas).
- Modo thinking: no disponible.

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: el modelo recibe el texto del caso y devuelve la probabilidad de que corresponda a devoluciones, facturacion o soporte tecnico, permitiendo derivar automaticamente cada solicitud al equipo adecuado en un solo paso.
- Verificacion documental multimodal: dada una imagen de recibo o albaran junto con la reclamacion del cliente, responde preguntas Yes/No como si el recibo lista el producto, combinando vision y texto sin generar explicaciones.
- Triaje de urgencia: usando preguntas de tipo Score con criterios ordinales (rutina, pronto, hoy), asigna una puntuacion de urgencia a cada entrada para priorizar colas de soporte.
- Moderacion y clasificacion de contenido: evalua texto o imagenes contra criterios de politica y devuelve probabilidades de cumplimiento, adecuado por su baja latencia al no generar tokens.
- Routing en arquitecturas de agentes: actua como componente de decision previo al LLM generativo, seleccionando la herramienta, el modelo o la ruta de ejecucion segun la entrada, integrado en vLLM Semantic Router.
- Analisis de video para clasificacion de eventos: procesa fragmentos de video y responde preguntas de decision sobre su contenido, util en monitorizacion o verificacion de incidencias.
- Despliegue en borde: gracias a la cuantizacion W4A16 y la reduccion de VRAM de 3 a 3,5 veces, puede ejecutarse en aceleradores de baja memoria o GPUs de estacion de trabajo para clasificacion local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma cero degradacion en CV-Bench y Perception Test respecto al modelo base, pero no se proporcionan cifras numericas que permitan verificarlo.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,0 GB, lo que sugiere un footprint de inferencia en torno a 4-5 GB con overhead; el backbone de lenguaje en W4A16 reduce el peso aproximadamente 3-3,5 veces frente a BF16.
- GPUs recomendadas: no disponible de forma explicita; por tamano, cabe en GPUs consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) y en estaciones de trabajo (RTX A4000, A5000).
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers (version 5.17.0 segun la model card) con `trust_remote_code=True` y `device_map="auto"`; se menciona flash-linear-attention para acelerar la atencion lineal. Compatibilidad con vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponible; el diseno de forward pass unico sin generacion de tokens implica latencia inferior a la de un LLM generativo equivalente, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| JW-Hubs/d3-mini-W4A16-AutoRound | 1,54 B | no disponible | W4A16 AutoRound | Apache-2.0 | Decision model multimodal, vision sin cuantizar |
| vllm-sr/d3-mini (base) | 1,54 B | no disponible | BF16 | Apache-2.0 | Modelo original sin cuantizar |
| Alternativas de clasificacion zero-shot de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos directamente comparables de la misma categoria (decision models multimodales de ~1,5 B) en la documentacion facilitada.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto libre ni respuestas conversacionales; solo probabilidades sobre preguntas estructuradas.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo antes de desplegar en produccion.
- Dependencia de una version concreta de transformers (5.17.0 segun la model card); incompatibilidades con versiones anteriores pueden romper la carga.
- Riesgo de calibracion: aunque el autor reporta cero degradacion visual, la cuantizacion W4A16 puede introducir perdida en tareas de lenguaje no evaluadas en la model card.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Longitud de contexto maxima no documentada; la calibracion a 4096 no equivale al limite operativo.
- Sesgos y riesgo de alucinacion: no documentados por el autor; al emitir probabilidades, un umbral mal calibrado puede producir decisiones erroneas con alta confianza.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base y respetar las condiciones del codigo personalizado.
- Popularidad muy baja (40 descargas, 0 likes) y creado en diciembre de 2026: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JW-Hubs/d3-mini-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- vLLM Semantic Router: no disponible como enlace directo en la informacion proporcionada
