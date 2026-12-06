# keptn/ornith-1.5-9b-iq8r

## Resumen

Ornith 1.5 9B IQ8R es una cuantizacion en int8 del modelo denso Ornith-1.5-9B, desarrollado por el equipo Ornith (ornith-ai) y publicado en Hugging Face por el usuario keptn. El modelo original es un transformer denso de 9 mil millones de parametros construido sobre Qwen3.5 (licencia Apache 2.0), afinado especificamente para tareas de codigo y flujos de trabajo con agentes, con capacidad de razonamiento extendido y entrada multimodal de texto e imagen. Esta version concreta no es un checkpoint entrenado, sino un artefacto de inferencia empaquetado para el motor radiance sobre GPUs AMD RDNA4.

La relevancia de esta ficha reside en su formato: un unico fichero de 10,71 GiB en cuantizacion IQ8R (int8 con rotacion Hadamard de 128 elementos), disenado para ejecutarse en una o dos tarjetas Radeon AI PRO R9700 con 32 GB de VRAM. Incluye decodificacion especulativa mediante la propia cabeza MTP del modelo (3 tokens de borrador) y una ventana de contexto de 262.144 tokens, lo que lo situa en el segmento de modelos de 9B con contexto largo y despliegue en hardware AMD consumer/prosumer.

El modelo base conserva las capacidades multimodales (texto e imagen) y el modo de razonamiento (thinking) activado por defecto. La ficha se centra en la version IQ8R, pero los datos de arquitectura y capacidades provienen del modelo base Ornith-1.5-9B, ya que la model card del artefacto cuantizado no los detalla por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 9B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (int8 con rotacion Hadamard de 128; escala u8 por cada 256 pesos bajo una escala bf16 por fila; activaciones int8; lm_head int8 con escala bf16 por cada 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del motor radiance); el modelo base se distribuye en safetensors |
| Tamano del fichero | 10,71 GiB |
| Entradas | Texto e imagen |
| Motor de inferencia | radiance 2.0.0 o superior |
| Hardware probado | 1 o 2 tarjetas Radeon AI PRO R9700 (32 GB) |
| Decodificacion especulativa | Cabeza MTP propia, 3 tokens de borrador |
| KV cache | i8 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 9B parametros construido sobre Qwen3.5, segun indica la seccion de creditos de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card del artefacto cuantizado no incluye estos detalles; solo confirma que el modelo esta "tuned for coding and agent work" y que incorpora razonamiento (thinking) y vision.

La innovacion tecnica destacable de esta version es el esquema de cuantizacion IQ8R: cada capa lineal del tronco y de la capa MTP se almacena en int8, rotada mediante una transformada de Hadamard de 128 elementos, con una escala u8 por cada 256 pesos bajo una escala bf16 por fila. Las activaciones tambien son int8, y el lm_head usa int8 con una escala bf16 por cada 128 pesos. Ademas, el artefacto aprovecha la cabeza MTP (multi-token prediction) del modelo para decodificacion especulativa con 3 tokens de borrador, lo que acelera la generacion sin necesidad de un modelo drafter separado. El motor radiance aplica esta cuantizacion mediante su receta `q38-27b-iq8r-rtn.recipe`.

## Capacidades

- Generacion de texto y razonamiento extendido mediante modo thinking (activado por defecto; se puede desactivar por peticion con `chat_template_kwargs.enable_thinking: false`).
- Generacion de codigo, con ajustes de muestreo especificos recomendados por el autor (temperatura 0.6 y sin penalizacion de presencia para codigo preciso).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Flujos de trabajo con agentes y razonamiento multi-paso, segun la orientacion del modelo base a "agent work".
- Decodificacion especulativa integrada mediante cabeza MTP (3 tokens de borrador), soportada por el motor radiance.
- Soporte de contexto largo de hasta 262.144 tokens, con KV cache en i8.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a programacion en produccion: el modelo esta afinado para codigo y permite ajustar temperatura a 0.6 y desactivar la penalizacion de presencia para generar codigo preciso; con 262k de contexto puede recibir ficheros completos o repositorios parciales en una sola peticion.
- Agentes autonomos multi-paso: la orientacion del modelo a "agent work" y su modo thinking permiten encadenar razonamiento y acciones; el contexto largo evita perder el hilo en tareas con muchas iteraciones.
- Analisis de documentos tecnicos con imagenes: al aceptar entradas de texto e imagen, puede procesar diagramas, capturas de pantalla o esquemas junto con texto explicativo en una misma conversacion.
- Despliegue en estaciones de trabajo AMD: al estar empaquetado para radiance 2.0.0 sobre RDNA4, encaja en entornos con una o dos Radeon AI PRO R9700 sin necesidad de GPUs NVIDIA, reduciendo el coste de hardware dedicado.
- Servicio de inferencia con throughput moderado: con 72,1 y 170,1 tokens por segundo en una tarjeta (segun la prueba del autor con dos prompts cortos) y `max-num-seqs: 8`, puede atender varias sesiones concurrentes en un solo nodo.
- Razonamiento sobre contextos extensos: con 1.218.704 tokens de contexto total en una tarjeta (4,6 sesiones completas de 262k) o 2.097.264 en dos tarjetas (8 sesiones completas), es adecuado para analisis de corpus largos, auditoria de codigo o resumen de documentacion extensa.
- Prototipado e investigacion con licencia permisiva: la licencia MIT del modelo base facilita su uso en experimentos y productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye una evaluacion de fidelidad respecto al original en bf16 sobre las 80 preguntas de MT-Bench (ambos turnos, 42.305 tokens de respuesta, thinking desactivado):

| Metrica | Este fichero (IQ8R) | keptn/ornith-1.5-9b-bf16 |
|---|---|---|
| KL media | 0,00067 | 0,00017 |
| KL percentil 99 | 0,0068 | 0,0017 |
| Token top identico | 99,2% | 99,6% |
| Ratio de perplejidad | x1,000 | x1,000 |

Rendimiento de velocidad (radiance 2.0.0, una tarjeta, KV i8, greedy, dos prompts cortos, 3 tokens MTP de borrador): 72,1 y 170,1 tokens por segundo. El autor advierte que la velocidad solo se comprobo con dos prompts cortos y que BetterBench no se ha ejecutado en radiance 2.0.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 10,71 GiB; con KV cache i8 a 262.144 tokens y 8 secuencias, radiance reporta 21,85 GiB de KV cache en una tarjeta y 18,53 GiB por tarjeta en dos.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) en configuracion de una o dos tarjetas; el autor indica que se probo en una y dos R9700. No se mencionan otras GPU.
- Cabe en consumer GPU: si, en GPUs AMD RDNA4 con 32 GB; no se dispone de datos para GPUs NVIDIA ni para modelos consumer de menor VRAM.
- Opciones de despliegue: exclusivamente el motor radiance 2.0.0 o superior (imagen Docker `stilldeadcode/radiance:2.0.0`), con configuracion YAML (`tp: 1` o `tp: 2` con `p2p: on`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propio de radiance.
- Latencia y throughput: 72,1 y 170,1 tokens por segundo en una tarjeta con 3 tokens MTP de borrador (medicion con dos prompts cortos, no representativa de cargas reales).
- Contexto maximo en memoria: una tarjeta soporta 1.218.704 tokens de contexto en total (4,6 sesiones completas); dos tarjetas, 2.097.264 (8 sesiones completas). radiance arranca y sirve cuando la cache alberga menos de 8 sesiones completas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar del modelo base Ornith-1.5-9B, por lo que la comparacion se limita a caracteristicas verificables frente a la version bf16 del mismo modelo y a la version FP8 anterior.

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Fidelidad (KL media MT-Bench) |
|---|---|---|---|---|---|---|
| keptn/ornith-1.5-9b-iq8r (esta ficha) | 9B denso | 262.144 | `.rad` IQ8R, 10,71 GiB | MIT | radiance 2.0.0, AMD RDNA4 | 0,00067 |
| keptn/ornith-1.5-9b-bf16 | 9B denso | 262.144 (segun modelo base) | safetensors bf16 | MIT | HF transformers | 0,00017 |
| keptn/ornith-1.5-9b-fp8 (v1.0, mismo repo) | 9B denso | 262.144 | `.rad` FP8 en bloques 128x128 | MIT | radiance 1.15.1 a 1.17.0 | no disponible |

No se han publicado comparaciones con modelos de otros fabricantes (por ejemplo, Qwen3.5 9B, Llama 3.x 8B o Gemma 2 9B) en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion de velocidad se realizo solo con dos prompts cortos; no hay datos de throughput en cargas reales ni de BetterBench en radiance 2.0.
- La configuracion de cuatro tarjetas no se ha probado en radiance 2.0.
- Las imagenes no se compararon con HF transformers en esta version, por lo que la fidelidad multimodal del cuantizado no esta verificada.
- Con el modo thinking activado, las tareas dificiles pueden requerir mas de 32k tokens de salida, lo que consume contexto y aumenta la latencia.
- El formato `.rad` es propietario del motor radiance; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad del artefacto.
- Solo se ha validado en GPUs AMD RDNA4 (Radeon AI PRO R9700); no hay datos de compatibilidad con otras arquitecturas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base se construyo sobre Qwen3.5 (Apache 2.0); conviene revisar el fichero LICENSE del repositorio original para confirmar obligaciones de atribucion.
- El modelo esta orientado a codigo y agentes; su rendimiento en tareas generales de texto no esta documentado en esta ficha.

## Enlaces

- Repositorio Hugging Face de esta version: https://huggingface.co/keptn/ornith-1.5-9b-iq8r
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Version bf16 de referencia: https://huggingface.co/keptn/ornith-1.5-9b-bf16
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
