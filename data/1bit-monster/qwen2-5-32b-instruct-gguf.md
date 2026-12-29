# 1bit-MONSTER/Qwen2.5-32B-Instruct-GGUF

## Resumen

`1bit-MONSTER/Qwen2.5-32B-Instruct-GGUF` es un re-hosting del repositorio oficial de Qwen `Qwen/Qwen2.5-32B-Instruct-GGUF`, en concreto de la cuantización Q4_K_M publicada por Qwen en cinco shards. El autor, 1bit-MONSTER, no ha recuantizado ni convertido los pesos: replica los bytes originales fijados en la revisión `a15e3cc10f8bbb2c0af6f8f1f34a32e3b060c09d` y añade mediciones de rendimiento sobre hardware AMD Strix Halo con su propio motor de inferencia (1bit engine).

El modelo subyacente es Qwen2.5-32B-Instruct, un transformer denso de 32.763.876.352 parámetros de Qwen, ajustado para instrucciones y conversación. Su relevancia aquí es práctica: permite ejecutar un modelo de 32B en formato GGUF (19,9 GB en el repositorio) en GPUs de consumo o en plataformas integradas como el Ryzen AI MAX+ 395, muestran cifras medidas de prompt processing y generación.

La ficha cubre la variante re-alojada Q4_K_M; muchos datos técnicos del modelo base (longitud de contexto nativa, idiomas oficiales, benchmarks) no están documentados en la información disponible de esta página y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (heredada de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repositorio, en 5 shards) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen2.5-32b-instruct-q4_k_m-0000{1..5}-of-00005.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-32B-Instruct: un transformer denso decoder-only de aproximadamente 32,76 mil millones de parámetros. Esta ficha no aporta detalles del proceso de entrenamiento del modelo base (número de tokens, composición del dataset, fases de SFT/RLHF/DPO) más allá de lo indicado en la model card de origen, por lo que dichos datos no están disponibles en la información proporcionada.

La innovación relevante de este repositorio no está en el modelo sino en el empaquetado y la medición: 1bit-MONSTER re-hostea los GGUF Q4_K_M oficiales de Qwen sin modificar y publica cifras de rendimiento para su motor (1bit engine) sobre Strix Halo. Concretamente reporta pp512 de 269 tok/s y tg128 de 9,9 tok/s medidos en septiembre de 2026 con backend Vulkan, backend que posteriormente fue eliminado del motor; el propio autor indica que las cifras sobre la ruta HRX GPU están pendientes de volver a medirse.

## Capacidades

- Modelo de instrucciones/conversacional (el repositorio declara la pipeline "conversational" y está vinculado a `Qwen2.5-32B-Instruct`).
- Compatible con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Formato GGUF pensado para llama.cpp y motores compatibles; el autor indica que basta apuntar al primer shard y llama.cpp localiza los restantes.
- Instrucciones de uso provistas para el motor 1bit (`1bit serve ... --device hrx`).
- No se documentan en esta página capacidades específicas de tool calling, agentes, visión, audio ni modo de razonamiento extendido; dependen del modelo base y no están verificadas aquí.

## Casos de uso

- Ejecución local en hardware de consumo: cargar los 5 shards Q4_K_M (19,9 GB) en una GPU con VRAM suficiente o en sistemas con memoria unificada como Strix Halo para tener un modelo instructivo de 32B sin conexión a servicios externos.
- Despliegue en el 1bit engine: usar la ruta HRX GPU documentada por el autor para servir el modelo con un único comando apuntando al shard 00001.
- Integración en pipelines llama.cpp: al ser GGUF estándar, encaja en herramientas basadas en llama.cpp/llama-server para servir una API compatible con OpenAI.
- Asistentes conversacionales de propósito general: el modelo es instructivo y multirrol, adecuado para diálogo y tareas de redacción con prompts en uno o varios turnos.
- Prototipado de agentes y automatización: con la salvedad de que la página no documenta tool calling, el modelo base permite usar plantillas de función en llama.cpp si el motor lo soporta.
- Evaluación comparativa de motores de inferencia: el repositorio incluye métricas pp512 y tg128 sobre Strix Halo para medir el rendimiento de distintos backends (Vulkan frente a HRX GPU).
- Reproducibilidad y auditoría: al fijar bytes idénticos a los del repositorio oficial de Qwen en una revisión concreta, permite verificar la integridad de la cuantización Q4_K_M sin depender del repositorio original.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| pp512 | 269 tok/s | Strix Halo, backend Vulkan, medido 2026-09 |
| tg128 | 9,9 tok/s | Strix Halo, backend Vulkan, medido 2026-09 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte además que las mediciones Vulkan corresponden a un backend ya eliminado y que las cifras en la ruta HRX GPU están pendientes de re-medición.

## Requisitos de hardware

- Tamaño en disco: 19,9 GB en el repositorio, repartidos en 5 shards Q4_K_M.
- VRAM estimada: aproximadamente 20 GB de memoria de GPU para cargar todos los shards, más overhead por el contexto (la longitud de contexto no está documentada).
- GPU de datacenter: A100, H100, L40S y similares, con 40-80 GB, ejecutan el modelo sin problemas, incluso con contexto largo.
- GPU de consumo: RTX 3090/4090 (24 GB) entran con margen ajustado; tarjetas de 16 GB no pueden cargar los 19,9 GB en GPU.
- Plataformas integradas: Ryzen AI MAX+ 395 (Radeon 8060S con memoria unificada) es el entorno documentado por el autor; el motor 1bit lo ejecuta por la ruta HRX GPU.
- Opciones de despliegue: llama.cpp (recomendado por el autor), 1bit engine, y motores compatibles con GGUF como Ollama o llama-server; vLLM y TGI no están contemplados en esta página por ser GGUF.
- Rendimiento aproximado documentado: 269 tok/s de procesado de prompt y 9,9 tok/s de generación en Strix Halo con Vulkan (medido en 2026-09).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct (oficial) | 32,76B | No disponible | Safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct-GGUF (origen) | 32,76B | No disponible | GGUF (Q4_K_M, 5 shards) | Apache 2.0 | Hugging Face |
| 1bit-MONSTER/Qwen2.5-32B-Instruct-GGUF (esta ficha) | 32,76B | No disponible | GGUF (Q4_K_M, 5 shards) | Apache 2.0 | Hugging Face |
| Llama 3.3 70B Instruct | 70B | No disponible | GGUF / Safetensors | Llama 3.3 Community License | Hugging Face |

La diferencia entre esta variante y el repositorio oficial de Qwen es exclusivamente el autor del re-hosting, las mediciones de rendimiento sobre Strix Halo y la documentación del 1bit engine; el contenido cuantizado es el mismo. La comparativa de calidad frente a otros modelos de 70B no está documentada en esta ficha.

## Limitaciones y advertencias

- Es un re-hosting: la calidad, los sesgos y el comportamiento del modelo son los de Qwen2.5-32B-Instruct; esta página no añade evaluaciones propias.
- No se documentan idiomas soportados ni longitud de contexto en esta ficha; el usuario debe consultar el repositorio base de Qwen para esos datos.
- Las cifras de rendimiento publicadas (269 tok/s pp512, 9,9 tok/s tg128) son de un backend Vulkan ya retirado y sobre un sistema concreto (Strix Halo); no son extrapolables a otros hardware ni representan el estado actual del motor HRX.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con las obligaciones habituales de atribución y marcado de cambios.
- Riesgo de alucinación propio de un modelo de 32B cuantizado a Q4_K_M; la cuantización puede degradar ligeramente la precisión frente a los pesos en fp16/bf16.
- El repositorio declara compatibilidad con endpoints y conversación, pero no hay información verificable sobre soporte de herramientas, agentes o modo de razonamiento en esta página.
- El único shard debe referenciarse como primer archivo (`...-00001-of-00005.gguf`); apuntar a un shard intermedio puede impedir la carga completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-32B-Instruct-GGUF
- Modelo base en el Hub: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct-GGUF
- Repositorio del 1bit engine: https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio: https://huggingface.co/1bit-MONSTER#start-here
