# minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-100_steps-transformers

## Resumen

lfm25-350m-nemotron-schema-grpo-merged es un ajuste fino del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario minhnguyent546, orientado especificamente a la generacion de JSON que valide contra un JSON Schema proporcionado en el prompt. El modelo parte de la familia LFM2 de Liquid AI, una arquitectura disenada para eficiencia en dispositivos de borde, y se ha entrenado mediante GRPO (Group Relative Policy Optimization) usando la libreria TRL sobre el dataset nvidia/Nemotron-RL-instruction_following-structured_outputs.

El problema que resuelve es concreto: forzar a un modelo pequeno (354 millones de parametros) a producir salidas estructuradas y validas segun un esquema formal, algo critico en pipelines de extraccion de datos, generacion de APIs y automatizacion de formularios. El ajuste se realizo con un subconjunto de 537 filas tras filtrado, con aumentacion basada en indices (bloques de codigo, tareas de array de nivel superior) y sin aleatoriedad.

Es relevante ahora porque demuestra que un modelo de menos de 400 millones de parametros puede alcanzar tasas de formato JSON cercanas al 95 % en los prompts de entrenamiento mediante RL, lo que lo hace candidato a despliegues locales con requisitos de hardware minimos. No obstante, se trata de un experimento de ajuste con evaluacion limitada a metricas de entrenamiento, sin benchmarks publicos de validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.7 GB |
| Modelo base | LiquidAI/LFM2.5-350M |
| Metodo de ajuste | GRPO con TRL, adaptador LoRA fusionado en los pesos |
| Dataset de entrenamiento | nvidia/Nemotron-RL-instruction_following-structured_outputs (CC BY 4.0), split train[:1000], 537 filas usadas |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM2.5-350M, un transformer de la familia LFM2 de Liquid AI orientada a inferencia eficiente en CPU y dispositivos de borde. Sobre esa base se aplico un ajuste fino con GRPO mediante TRL, cuyo objetivo es optimizar una recompensa compuesta que premia el formato JSON valido, el numero correcto de campos y la conformidad con el esquema. El adaptador LoRA resultante se fusiono en los pesos finales, de modo que el repositorio contiene un modelo denso listo para cargar con transformers.

El entrenamiento uso 537 filas tras filtrar prompts de mas de 6.000 caracteres y descartar esquemas con `$ref` o que no fueran JSON Schema Draft 7 validos. La aumentacion fue determinista y basada en indices: el 40 % de las filas recibio una instruccion para devolver la salida en un bloque de codigo, el 20 % se convirtio en tarea de array de nivel superior con 2-4 objetos, y el 40 % quedo sin cambios. Las metricas de entrenamiento muestran una recompensa media que paso de 1,99 en los primeros 10 pasos a 2,87 en los ultimos 10, con la tasa de formato JSON subiendo de 0,586 a 0,952 y la conformidad con el esquema de 0,52 a 0,745. La divergencia KL final fue de 0,03 y la longitud media de salida se mantuvo estable en torno a 333 tokens.

## Capacidades

- Generacion de JSON valido contra un JSON Schema proporcionado en el prompt, incluyendo esquemas Draft 7 sin `$ref`.
- Salida en bloque de codigo delimitado cuando se solicita explicitamente.
- Generacion de arrays de nivel superior con un numero controlado de objetos (2-4 en las tareas de aumentacion).
- Generacion de texto general heredada del modelo base LFM2.5-350M.
- Soporte de conversacion multi-turno segun el formato del modelo base (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados: dado un texto libre y un JSON Schema de destino, el modelo produce un objeto JSON que cumple el esquema, util para poblar bases de datos o pipelines ETL con validacion automatica.
- Generacion de payloads de API: en integraciones donde el cliente debe enviar cuerpos JSON conformes a un contrato OpenAPI, el modelo puede construir la peticion a partir de una descripcion en lenguaje natural y el esquema del endpoint.
- Rellenado de formularios automatizado: a partir de un esquema de formulario y datos de entrada, el modelo genera el objeto completo listo para envio, reduciendo logica de validacion en el backend.
- Prototipado rapido de agentes con salida estructurada: al garantizar JSON parseable, se puede integrar como paso de planificacion o de extraccion dentro de un pipeline mayor sin necesidad de parsers tolerantes a fallos.
- Despliegue en dispositivos de borde: con 354 millones de parametros y un repositorio de 0,7 GB, es viable ejecutarlo en CPU o GPUs de gama baja para tareas de estructuracion en local, sin dependencia de la nube.
- Generacion de datos sinteticos estructurados: puede producir lotes de objetos JSON conformes a un esquema para pruebas, fixtures o aumento de datasets, controlando el numero de objetos por array.
- Normalizacion de respuestas de LLM: como post-procesador, convierte texto libre en JSON valido segun un esquema, actuando como capa de structured output en arquitecturas con modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas son las de entrenamiento con GRPO sobre los propios prompts de entrenamiento (muestreo no greedy), que no constituyen una evaluacion en held-out:

| Metrica | Primeros 10 pasos | Ultimos 10 pasos |
|---|---|---|
| Reward | 1,9949 | 2,8724 |
| Reward std | 1,0717 | 0,7284 |
| JSON format | 0,5856 | 0,9519 |
| Field count | 0,7385 | 0,8632 |
| Schema | 0,52 | 0,7445 |
| Zero-std frac | 0,1 | 0,325 |
| KL | 0,0012 | 0,03 |
| Mean length | 332,516 | 333,728 |
| Clipped | 0,0188 | 0,0062 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,4 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para pesos, holgadamente dentro de cualquier GPU consumer.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,35-0,4 GB para pesos; en 4 bits, alrededor de 0,2 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria de referencia), vLLM y TGI para serving; llama.cpp y Ollama requeririan conversion a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-nemotron-schema-grpo-merged | 354 M | no disponible | JSON Schema via GRPO | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350 M | no disponible | Texto general | lfm1.0 | Hugging Face |
| Modelos de structured output de mayor tamano (p. ej. variantes de 1-3 B) | no disponible | no disponible | JSON/function calling | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la especializacion en JSON conforme a esquema a costa de un ajuste sobre solo 537 filas, lo que puede degradar capacidades generales no evaluadas.

## Limitaciones y advertencias

- Evaluacion limitada: las metricas reportadas son de entrenamiento (rollouts GRPO sobre los mismos prompts), no de un conjunto held-out; el rendimiento real en produccion puede ser inferior.
- Conformidad con esquema del 74,45 % en los ultimos pasos: aproximadamente una de cada cuatro salidas puede no validar contra el esquema, por lo que se requiere validacion en el backend.
- Entrenado sobre solo 537 filas tras filtrado, lo que limita la diversidad de esquemas y dominios cubiertos.
- Esquemas con `$ref` fueron descartados en el entrenamiento; el modelo puede fallar con esquemas que usen referencias.
- Aumentacion determinista con sesgo hacia bloques de codigo (40 %) y arrays de 2-4 objetos (20 %), lo que puede inducir esos formatos incluso cuando no se solicitan.
- Riesgo de alucinacion y de campos inventados cuando el prompt no contiene informacion suficiente para rellenar el esquema.
- Licencia lfm1.0: es necesario revisar los terminos de la licencia LFM antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Contexto maximo no documentado en la informacion disponible; los prompts de entrenamiento se limitaron a 6.000 caracteres.
- Modelo de 354 M de parametros: capacidades de razonamiento y conocimiento factual limitadas en comparacion con modelos de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-100_steps-transformers
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following-structured_outputs
- Licencia LFM: incluida en el repositorio como LICENSE (license_link: LICENSE)
- TRL (libreria de entrenamiento): no se proporciona enlace en la informacion disponible
- Paper o blog del ajuste: no disponible
