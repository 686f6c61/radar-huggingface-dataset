# JW-Hubs/d3-edge-W4A16-AutoRound

## Resumen

JW-Hubs/d3-edge-W4A16-AutoRound es una version cuantizada a 4 bits (W4A16) del modelo multimodal de decision vllm-sr/d3-edge, desarrollada por JW-Hubs mediante Intel AutoRound. El modelo base es un foundation model de decision de Decision 3.0 (vLLM Semantic Router) que evalua entradas de texto, JSON, imagenes y clips de video contra preguntas de decision (Choice, Yes/No y Score) y devuelve probabilidades directas en un unico pase forward, sin generar tokens.

La relevancia de esta version reside en la reduccion de huella de memoria: el backbone de lenguaje cuantizado ocupa aproximadamente 3-3,5 veces menos VRAM que en BF16, lo que permite desplegarlo en aceleradores de borde, GPUs de estacion de trabajo discretas o hardware embebido. El tower de vision se mantiene deliberadamente sin cuantizar (FP16/BF16) para preservar la fidelidad en tareas de grounding visual y de video.

Con 393.535.680 parametros totales segun safetensors (la model card cita 0,59B para el modelo base), un repositorio de 0,9 GB y licencia Apache-2.0, se posiciona como una pieza de infraestructura para enrutamiento semantico y clasificacion zero-shot, no como un generador de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) con tower de vision sin cuantizar y backbone de lenguaje cuantizado W4A16 |
| Parametros totales | 393.535.680 (segun safetensors); la model card cita 0,59B para el modelo base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima usada en calibracion); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | W4A16: pesos 4 bits, activaciones 16 bits, group size 32, simetrica; vision encoder en FP16/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base d3-edge es un modelo de decision multimodal construido sobre la arquitectura qwen3_5, con un tower de vision que procesa imagenes y video. Su particularidad es que no genera texto: expone una API system_one que recibe un estado (texto, JSON, imagenes, clips de video) y un conjunto de preguntas tipadas (choice, noul para Yes/No, score) con criterios, y devuelve probabilidades directas en un unico pase forward. La model card menciona soporte opcional de flash-linear-attention para acelerar la atencion lineal.

La cuantizacion se realizo con Intel AutoRound en configuracion de produccion: 1200 iteraciones, 512 muestras de calibracion, batch size 4, seqlen 4096, cuantizacion simetrica con group size 32, y quant_nontext_module establecido en False para mantener el encoder visual en FP16/BF16 y evitar deriva visual. Se activo torch.compile durante la calibracion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion zero-shot y enrutamiento semantico mediante preguntas de tipo choice, noul (si/no) y score, con salida de probabilidades directas.
- Procesamiento multimodal: texto, JSON, imagenes (rutas, URLs, PIL o base64) y clips de video.
- Grounding visual y de video preservado por el tower de vision sin cuantizar.
- Toma de decisiones multi-pregunta en una sola llamada (varias preguntas evaluadas simultaneamente sobre el mismo estado).
- Integracion con vLLM Semantic Router como decision model de enrutamiento.
- API system_one con soporte de trust_remote_code en transformers.
- No dispone de generacion de texto libre, tool calling ni razonamiento multi-paso generativo: su salida son probabilidades, no tokens.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta entrante en equipos (returns, billing, technical) mediante preguntas choice, aprovechando la salida probabilistica para umbrales de confianza y derivacion a humano.
- Verificacion documental en atencion al cliente: comprobar si una imagen de recibo contiene un producto concreto (pregunta noul) antes de autorizar una devolucion, con el tower de vision en precision completa.
- Triaje de urgencia: asignar un score (Routine, Soon, Today) a solicitudes para priorizar colas de trabajo en sistemas de ticketing.
- Moderacion y clasificacion de contenido visual: evaluar imagenes o clips de video contra criterios definidos sin generar texto, lo que reduce latencia y coste por inferencia.
- Despliegue en borde: ejecutar el modelo en aceleradores de baja memoria o GPUs de estacion de trabajo gracias a la reduccion de 3-3,5 veces en la huella del backbone de lenguaje.
- Enrutamiento semantico en pipelines LLM: usar el modelo como primera etapa que decide a que modelo o herramienta derivar una peticion dentro de una arquitectura de router.
- Extraccion de decisiones estructuradas en JSON: evaluar estados en formato JSON contra preguntas de negocio para automatizar validaciones en backends.

## Benchmarks y rendimiento

La model card afirma cero degradacion en benchmarks de QA visual (CV-Bench, Perception Test) respecto al modelo base, atribuido al tower de vision sin cuantizar. No se publican cifras numericas de estos benchmarks ni resultados de MMLU, HumanEval, GSM8K u otros en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,9 GB; con pesos W4A16 y vision encoder en FP16/BF16, la huella de pesos ronda 1 GB, mas overhead de activaciones y cache. La model card indica una reduccion de 3-3,5 veces en el backbone de lenguaje frente a BF16.
- GPU recomendadas: aceleradores de borde, GPUs de estacion de trabajo discretas y hardware embebido segun la model card; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (version 5.17.0 indicada) con trust_remote_code y device_map auto; auto-round para el flujo de cuantizacion; flash-linear-attention opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| JW-Hubs/d3-edge-W4A16-AutoRound | 393.535.680 (safetensors) | 4096 en calibracion | W4A16, vision FP16/BF16 | Apache-2.0 | Version cuantizada del decision model |
| vllm-sr/d3-edge (base) | 0,59B (model card) | no disponible | BF16 | Apache-2.0 | Modelo original sin cuantizar |
| Alternativas de clasificacion zero-shot | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades sobre preguntas predefinidas; no sirve para tareas generativas.
- Requiere trust_remote_code y una version concreta de transformers (5.17.0), lo que puede generar incompatibilidades en entornos con versiones distintas.
- La cuantizacion W4A16 puede introducir perdida de precision en el backbone de lenguaje; la model card solo garantiza preservacion en QA visual, no en tareas de texto.
- La longitud de contexto maxima real del modelo base no esta documentada; los 4096 tokens corresponden a la calibracion, no necesariamente al limite de inferencia.
- Riesgo de alucinacion en el sentido de calibracion de probabilidades: las salidas son puntuaciones que deben validarse con umbrales en produccion.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el rendimiento multilingue no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base vllm-sr/d3-edge.
- El modelo tiene 37 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/JW-Hubs/d3-edge-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
