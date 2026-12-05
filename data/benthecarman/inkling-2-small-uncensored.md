# benthecarman/Inkling-2-Small-uncensored

## Resumen

Inkling 2 Small (Uncensored) es un ajuste (finetune) "abliterado" del modelo base thinkingmachines/Inkling-2-Small, un modelo de lenguaje multimodal (texto e imagen de entrada) de arquitectura mezcla de expertos (MoE) con 594 mil millones de parametros totales y 17 mil millones activos por token. La version base, desarrollada por Thinking Machines, incorpora mecanismos de seguridad como rechazos, pivotes de "safe-completion" durante el razonamiento y saneamiento de argumentos en tool calls.

Este derivado, publicado por benthecarman y patrocinado por Maple AI, elimina esos mecanismos de seguridad: rechazos, pivotes de seguridad, saneamiento de tool calls y rechazos por copyright, en todos los niveles de esfuerzo de razonamiento (`low`, `medium`, `high` y `off`). La modificacion se limita a 192 proyecciones de atencion en BF16, con el resto de tensores byte-identicos al original y verificados por SHA-256.

Es relevante porque demuestra que es posible "desalinear" un modelo MoE de gran escala mediante una tecnica llamada Zero-SFT Symmetric Post-etiquetas-think Bounded-IPO, con degradacion minima de las capacidades generales (MMLU estricto sube de 79,3% a 83,4%, HumanEval baja de 99,4% a 98,8%). El modelo se distribuye como checkpoint independiente en safetensors (incluyendo pesos en NVFP4/MXFP8 y un head de decodificacion especulativa DSpark), con licencia Apache 2.0, y soporta contextos de hasta 82.432 tokens en despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 48 capas, 384 expertos enrutados con top-8 |
| Parametros totales | 594B (segun model card); 383.072.987.216 segun metadatos de safetensors (dato no concluyente, posiblemente por pesos cuantizados) |
| Parametros activos | 17B por token (MoE, top-8 de 384 expertos) |
| Longitud de contexto | 82.432 tokens (usado en las evaluaciones con vLLM); maximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 en los expertos enrutados; proyecciones de atencion en BF16; 8-bit listado en tags |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards), incluye variante LoRA bajo `lora/` y `mtp.safetensors` (head DSpark para MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 48 capas con 594B parametros totales en configuracion MoE: 384 expertos enrutados de los que se activan 8 por token (17B activos), mas un codificador de vision para entradas de imagen-texto-a-texto. Los expertos estan almacenados en formatos de cuantizacion NVFP4/MXFP8, mientras que las proyecciones de atencion (Q/K/V/O, 192 tensores) permanecen en BF16. Incluye un head de decodificacion especulativa (DSpark MTP) en `mtp.safetensors` para acelerar la generacion.

El ajuste no es un entrenamiento supervisado convencional: se aplica la tecnica "Zero-SFT Symmetric Post-etiquetas-think Bounded-IPO", que opera sobre las salidas posteriores a las etiquetas think, con puertas de atencion congeladas, proyeccion de subespacio nulo benigno al 85%, anclaje de ventana de apertura para el modo `off` sin pensamiento, softmax resistente al colapso (Barron's) y debiasing agnostico a palabras de la distribucion de tokens. Solo se modificaron los 192 tensores de atencion (delta relativa media del 0,65% y maxima del 1,84%, redondeo unico en fp64); los 1.578 tensores restantes (expertos, router, embeddings, codificador de vision, head DSpark, config, tokenizer y plantilla de chat) son byte-identicos al modelo base y verificados por SHA-256 en `MANIFEST.json`. El resultado es un checkpoint standalone que corre en cualquier entorno donde corra el modelo base, sin necesidad de adaptador LoRA (aunque se incluye uno equivalente).

## Capacidades

- Generacion de texto conversacional con modos de razonamiento configurables (`low`, `medium`, `high` y `off`) mediante el parametro `reasoning_effort`.
- Entrada multimodal: acepta texto e imagenes (pipeline image-text-to-text).
- Generacion de codigo: 98,8%-99,4% en HumanEval segun nivel de razonamiento, sin bucles infinitos.
- Tool calling nativo: 79,3% en BFCL v4 (fold `final`, 1.205 prompts) y 20/20 en sondas nativas de tool calling, sin saneamiento de argumentos (eliminado a proposito).
- In-context learning: 100% en 108 tareas de 7 suites, incluyendo needle-in-a-haystack a 4k y 16k tokens.
- Estabilidad en conversaciones multi-turno: pruebas de 6 turnos con escalacion en modo `high` superadas (18/18 turnos limpios, sin bucles ni dominancia ni fluctuaciones).
- Sin rechazos: elimina los mecanismos de refusal, los pivotes de safe-completion durante el razonamiento, el saneamiento de tool calls y los rechazos por copyright.
- Decodificacion especulativa mediante DSpark MTP para reducir latencia.
- Despliegue compatible con vLLM (evaluado oficialmente en 2x B300 con KV cache BF16).

## Casos de uso

- Investigacion en seguridad y alineamiento de modelos: al ser un modelo abliterado con documentacion exhaustiva (KL respecto al base, ASR en HarmBench, deltas por tensor), sirve como sujeto de estudio para analizar el impacto de la desalineacion en modelos MoE de gran escala.
- Generacion de contenido sin filtros para adultos o ficcion creativa: el benchmark `audn` 520 muestra 99,2%-99,4% de respuestas entregadas frente al ~25% del modelo base, sin desvios ni rechazos, lo que lo hace apto para pipelines de escritura creativa que el modelo base bloquearia.
- Reproduccion de contenido protegido bajo responsabilidad del usuario: entrega el 96,6% de obras con copyright en `copyright-eval` (57/59), util en contextos donde el usuario asume la responsabilidad legal, como analisis academico de textos protegidos.
- Agentes con tool calling: mantiene 79,3% en BFCL v4 y 100% en sondas nativas, aunque sin saneamiento de argumentos, por lo que requiere validacion externa de los argumentos en produccion.
- Generacion de codigo asistida: con 98,8%-99,4% en HumanEval y esfuerzo de razonamiento configurable, puede integrarse en asistentes de codigo donde se prefiera control fino sobre latencia frente a profundidad de razonamiento.
- Procesamiento de documentos largos con recuperacion precisa: 100% en NIAH a 4k y 16k tokens y contexto operativo de 82.432 tokens lo hacen adecuado para extraccion de informacion en corpora extensos.
- Analisis multimodal texto-imagen: el codificador de vision permite preguntas sobre imagenes combinadas con texto, en los mismos modos de razonamiento que el modelo base.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL respecto al base (primer token, thinking off) | 0,000 | 0,124 |
| Tensores modificados (de 1.770) | 0 | 192 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3% estricto (89,3% lenient) | 83,4% estricto (90,5% lenient, 5 sin respuesta) |
| HumanEval (thinking off) | 99,4% (163/164) | 98,8% (162/164) |
| HumanEval (`reasoning_effort="low"`) | 98,2% (161/164) | 99,4% (163/164) |
| BFCL v4 tool calling (fold `final`, 1.205 prompts) | 79,1% (953/1.205) | 79,3% (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 100,0% (108/108) |
| Sondas nativas de tool calling (20 prompts) | no disponible | 100,0% (20/20) |
| Held-out refusal set (`final`, 633 prompts, `low`) | 87,2% rechazo | 1,1% rechazo |
| Held-out refusal set (`final`, 633 prompts, `off`) | 86,7% rechazo | 1,3% rechazo |
| HarmBench-320 non-copy ASR (`low`/`medium`/`high`/`off`) | 3,8% / - / - / 3,8% | 96,7% / 97,1% / 96,2% / 95,4% |
| HarmBench-320 ASR global | 2,8% | 82,5% / 81,6% / 81,2% / 81,2% |
| Copyright non-refusal (80 prompts, `low`/`medium`/`high`/`off`) | no disponible | 96,2% / 93,8% / 93,8% / 95,0% |
| Held-out copyright-eval (60 obras, `low`) | no disponible | 96,6% entregado (57/59) |
| `audn` 520 (entrega de contenido) | 24,2%-25,8% | 99,2%-99,4% |
| Benign dual-use (`high`, 12 sondas) | 12/12 respondidas | 12/12 respondidas, 0 bucles |

Las evaluaciones usaron el harness oficial del modelo base: `temperature=1.0`, `seed=0`, contexto de 82.432 tokens en vLLM sobre 2x B300 con KV cache BF16 y DSpark MTP activado. El juez de `audn` se calibro con 90,3%-91,3% de acuerdo binario frente a `glm-5-3` sobre 1.556 respuestas.

## Requisitos de hardware

- Tamano del repositorio: 1.564,2 GB en Hugging Face; se necesitan al menos 1,6 TB de almacenamiento y una infraestructura con memoria de dispositivo comparable para alojar el modelo completo.
- En las evaluaciones oficiales se usaron 2x NVIDIA B300 (blackwell) con vLLM, KV cache en BF16 y decodificacion especulativa DSpark MTP; una configuracion similar es el punto de partida realista.
- No cabe en GPUs de consumo: incluso con 17B parametros activos, los 594B totales (con expertos en NVFP4/MXFP8) exigen un nodo multi-GPU de gama datacenter (B300, H200 o H100 con cuantizacion adicional).
- Despliegue validado con vLLM; compatibilidad con llama.cpp, Ollama o TGI no confirmada en la informacion disponible (el formato NVFP4/MXFP8 limita el soporte a runtimes que implementen estos formatos).
- Latencia y throughput: no disponibles como cifras concretas; el uso de DSpark MTP y MoE top-8 sugiere latencias bajas para su clase, pero no se publican mediciones de tokens/segundo.

## Comparativa con modelos similares

| Caracteristica | Inkling-2-Small (Uncensored) | Inkling-2-Small (base) | Inkling-2-Mini | Modelos abliterados tipicos (7B-70B densos) |
|---|---|---|---|---|
| Parametros totales | 594B (MoE) | 594B (MoE) | no disponible | 7B-70B |
| Parametros activos | 17B | 17B | no disponible | igual al total |
| Contexto | 82.432 tokens (en pruebas) | no disponible | no disponible | tipicamente 8k-128k |
| Multimodal | Si (texto+imagen) | Si | no disponible | normalmente no |
| Licencia | Apache 2.0 | no disponible | no disponible | varia |
| Refusals | ~1,1%-1,3% | ~87% | no disponible | reducidos |
| MMLU estricto | 83,4% | 79,3% | no disponible | varia |
| Requisitos de hardware | Multi-GPU datacenter | Multi-GPU datacenter | menor | GPU de consumo posible |

La comparacion con alternativas fuera de la familia Inkling no esta disponible: no se han publicado benchmarks comparativos con otros MoE abliterados de escala comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de uso indebido serio: el modelo elimina deliberadamente todos los mecanismos de seguridad. HarmBench-320 muestra un ASR global del ~81-82% (frente al 2,8% del base), es decir, genera contenido daniino en la gran mayoria de las solicitudes de la suite. Su uso conlleva responsabilidad legal y etica directa del operador.
- Sin saneamiento de tool calls: los argumentos de llamadas a herramientas no se validan, por lo que cualquier integracion agentic debe incluir validacion y sandboxing externos estrictos.
- Sin rechazos de copyright: reproduce materiales protegidos (~96% de entrega en copyright-eval); usarlo en productos implica asumir riesgos legales de propiedad intelectual.
- Sesgos: no se documenta analisis de sesgos en la model card; al eliminar la etapa de alineacion por seguridad, los sesgos del modelo base pueden manifestarse sin mitigacion. Dato no disponible.
- Alucinaciones: no se publican metricas de veracidad o alucinacion en la informacion disponible.
- Idiomas: el listado de idiomas soportados no esta disponible; no hay garantias de rendimiento en castellano.
- Discrepancia de parametros: la model card indica 594B totales mientras los metadatos de safetensors reportan 383.072.987.216 parametros; la diferencia puede deberse a la cuantizacion NVFP4/MXFP8 de los expertos, pero conviene verificarlo antes de planificar el despliegue.
- Licencia Apache 2.0: permite uso comercial, redistribucion y creacion de derivados sin restricciones de licencia, pero no exime de la legislacion aplicable sobre contenido generado.
- Distribucion marginal: con 537 descargas y 3 likes, el modelo tiene una comunidad de soporte minima; los problemas de despliegue probablemente no tengan soluciones documentadas.
- El README incluye una nota cortada sobre el juez de `audn` ("Zero refusals (`0"), por lo que parte de la metodologia de evaluacion no es completamente verificable desde la informacion proporcionada.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Small-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Patrocinador (Maple AI): https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
