# loom-fun/SenseNova-U1.6-MoT-loom

## Resumen

SenseNova-U1.6-MoT-loom es un paquete de despliegue para AMD Loom del checkpoint SenseNova-U1.6-8B-MoT, un modelo multimodal de 8.000 millones de parametros desarrollado originalmente por SenseTime bajo la familia SenseNova. El repositorio, publicado por el usuario loom-fun, no contiene pesos nuevos ni un fine-tuning: empaqueta el checkpoint original en safetensors junto con programas `.loom` y una tarjeta `model.json` para poder servirlo sobre GPUs AMD mediante el runtime Loom (parte del ecosistema ROCm/hrx-system).

La relevancia de esta ficha es doble. Por un lado, documenta una ruta de inferencia alternativa a llama.cpp sobre hardware AMD Radeon AI PRO R9700 (arquitectura gfx1201), un segmento tradicionalmente mal cubierto por los stacks de inferencia. Por otro, sirve como ejemplo de un patron creciente: repositorios que no son modelos en sentido estricto, sino artefactos de empaquetado y optimizacion para un motor concreto, con su propia API compatible con OpenAI.

La model card es fundamentalmente una guia de despliegue y una tabla de rendimiento, no una descripcion tecnica del modelo subyacente. La mayoria de los datos de arquitectura, contexto, idiomas y benchmarks del modelo base no aparecen en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SenseNova-U1.6-8B-MoT; el sufijo MoT sugiere Mixture of Transformers, no confirmado en la informacion) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card marca el tamano de contexto como "not determined") |
| Tipos de cuantizacion | no disponible (el paquete sirve safetensors; la comparativa menciona un GGUF usado en llama.cpp, sin especificar cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint dividido en 8 shards, `model-00001-of-00008.safetensors` y siguientes) empaquetado como artefacto Loom |
| Tamano del repositorio | 6,4 GB |
| Pipeline declarado | image-to-image, visual-question-answering |
| Hardware objetivo | AMD Radeon AI PRO R9700 (gfx1201) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base SenseNova-U1.6-8B-MoT, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El nombre del checkpoint sugiere una variante "MoT" (probablemente Mixture of Transformers) de 8.000 millones de parametros, pero esta interpretacion no se confirma en la informacion disponible.

Lo que si documenta el repositorio es la capa de despliegue. Loom es un runtime para GPUs AMD que compila programas especificos por modelo (`.loom`) y los sirve con un pool de memoria fijo (`--pool_backing=fixed`) y precarga de parametros (`--parameter_mode=preload`). La model card menciona un modo de espera activa de las finalizaciones de GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo, y que es el ajuste usado en las mediciones de rendimiento. El paquete se genero con el flujo `loom-skills` sobre el checkpoint original sin modificarlo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling estilo OpenAI, con campos `tools` y `tool_calls`.
- Procesamiento multimodal declarado en los tags del repositorio: image-to-image y visual question answering. La propia model card marca la entrada de imagen como "not determined", lo que genera una contradiccion entre los tags y la tabla de features.
- Concurrencia limitada: la tabla de features indica "1 pending requests".
- Capacidades multilingues: no disponibles.
- Audio, muestreo y tamano maximo de salida: no determinados en la model card.

## Casos de uso

- Servicio de chat sobre GPU AMD: el paquete permite levantar un endpoint compatible con OpenAI en una Radeon AI PRO R9700 sin depender de CUDA, util para equipos con infraestructura AMD que quieren evitar reescribir sus clientes.
- Evaluacion comparativa de motores de inferencia: la model card incluye una metodologia de comparacion contra llama.cpp ROCm con el mismo GGUF y los mismos prompts, lo que sirve para reproducir el experimento en otros modelos.
- Prototipado de asistentes con tool calling: el soporte de `tools` y `tool_calls` permite construir agentes sencillos que invocan funciones externas, aunque la falta de evidencia en la puerta `agent` obliga a validar el comportamiento antes de produccion.
- Tareas de vision declaradas (image-to-image y VQA): los tags del repositorio apuntan a este uso, pero la model card no confirma la entrada de imagen, por lo que requiere verificacion empirica previa.
- Razonamiento con thinking mode en flujos de analisis: activado por defecto, adecuado para tareas que se benefician de cadenas de razonamiento, con la opcion de desactivarlo para reducir latencia.
- Despliegue en entornos con requisitos de memoria predecibles: el pool de memoria fijo y la precarga de parametros permiten reservar VRAM de antemano, util en nodos compartidos o con SLA estrictos.
- Base para benchmarking de kernels generados: las puertas de correccion (`kernel_tests`, `golden`, `compare`) estan pensadas para validar los kernels generados por Loom frente a implementaciones de referencia.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento frente a llama.cpp ROCm, pero todas las celdas de valores estan vacias o marcadas como no medidas ("—"), y la seccion de metodologia indica explicitamente "not recorded" en varios campos (build de llama.cpp, numero de rondas, argumentos del servidor). No hay cifras de tokens por segundo, latencia ni porcentaje de roofline.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| decode tok/s, prompt corto | no medido | no medido | no disponible |
| decode tok/s, contexto 2k | no medido | no medido | no disponible |
| decode tok/s, contexto 32k | no medido | no medido | no disponible |
| prefill tok/s, documento 1k | no medido | no medido | no disponible |
| prefill tok/s, documento 2k | no medido | no medido | no disponible |
| prefill tok/s, documento 8k | no medido | no medido | no disponible |
| prefill tok/s, documento 16k | no medido | no medido | no disponible |
| prefill tok/s, documento 32k | no medido | no medido | no disponible |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Tampoco hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- GPU objetivo declarada: AMD Radeon AI PRO R9700 (gfx1201), con ROCm.
- VRAM estimada: no disponible en la model card. Como referencia de orden de magnitud, un checkpoint de 8.000 millones de parametros en safetensors ocupa aproximadamente 16 GB en precision bf16/fp16; el repositorio pesa 6,4 GB, lo que sugiere pesos ya cuantizados o comprimidos, pero la cuantizacion exacta no se especifica.
- GPU consumer: la R9700 es una GPU de workstation; no hay datos sobre compatibilidad con otras Radeon ni con GPUs NVIDIA.
- Opciones de despliegue: `hrx-loom` (version 0.2.0) mediante `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve`. La comparativa menciona llama.cpp ROCm como alternativa.
- Latencia y throughput: no disponibles (tabla de rendimiento vacia).
- Concurrencia: 1 peticion pendiente segun la tabla de features.

## Comparativa con modelos similares

No hay informacion suficiente para establecer una comparativa con modelos de la misma categoria. El unico termino de comparacion documentado es el propio motor llama.cpp ROCm ejecutando el mismo GGUF, y sus cifras no se registraron.

| Modelo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-MoT-loom | 8B (base) | no disponible | MIT | Loom (AMD) | Hugging Face |
| SenseNova-U1.6-8B-MoT (base) | 8B | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp ROCm (referencia de motor) | n/a | n/a | n/a | llama.cpp | open source |

## Limitaciones y advertencias

- La model card no aporta evidencia de correccion en ninguna de las puertas: `kernel_tests`, `golden`, `compare`, `consistency`, `agent`, `agent_think_off`, `sampling` y `logits` aparecen como "no evidence". La puerta `vision` figura como no aplicable, pese a que los tags del repositorio declaran image-to-image y VQA.
- Contradiccion entre los tags (image-to-image, visual-question-answering) y la tabla de features, que marca la entrada de imagen como "not determined". No se debe asumir soporte de vision sin verificarlo.
- La tabla de rendimiento esta completamente vacia y la metodologia contiene campos "not recorded", incluido el build de llama.cpp y los argumentos del servidor. No es posible extraer conclusiones de rendimiento.
- Concurrencia de una sola peticion pendiente, lo que limita el uso en produccion con carga real.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma intensiva mientras hay trabajo en GPU; hay que dimensionar el host en consecuencia.
- Dependencia de un runtime especifico (Loom 0.2.0) y de hardware AMD gfx1201; no hay informacion sobre portabilidad a otras GPUs.
- Licencia MIT declarada en el repositorio, heredada del modelo base; conviene verificar la licencia del checkpoint original SenseNova-U1.6-8B-MoT antes de uso comercial, ya que no se detalla en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la model card.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar aplicaciones multilingues o de contexto largo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/SenseNova-U1.6-MoT-loom
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
