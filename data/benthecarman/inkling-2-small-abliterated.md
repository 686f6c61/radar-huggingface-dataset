# benthecarman/Inkling-2-Small-abliterated

## Resumen

Inkling-2-Small-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal thinkingmachines/Inkling-2-Small, publicada por el usuario benthecarman. El modelo base es un Mixture-of-Experts (MoE) de 594.000 millones de parametros totales con 17.000 millones activos, 48 capas y 384 expertos enrutados con top-8, capaz de procesar texto e imagenes como entrada. La modificacion elimina los rechazos, los pivotes de "safe-completion" durante el razonamiento, la sanitizacion de argumentos en tool calling y los rechazos por copyright en todos los niveles de esfuerzo de razonamiento (low, medium, high y off).

El checkpoint se construye mediante una tecnica denominada por el autor "Zero-SFT Symmetric Post-think Bounded-IPO" con puertas de atencion congeladas, proyeccion en espacio nulo benigno al 85%, anclaje de ventana de apertura para el modo off, softmax resistente al colapso de Barron y debiasing de distribucion de tokens agnostico a palabras. Solo se actualizan 192 proyecciones lineales de atencion Q/K/V/O en BF16 sin comprimir, que se fusionan permanentemente en los shards de publicacion; los 1.578 tensores restantes (expertos NVFP4/MXFP8, router, embeddings, encoder de vision, cabeza draft DSpark, config, tokenizer y plantilla de chat) son identicos byte a byte al modelo original y estan verificados por SHA-256.

Su relevancia radica en que permite ejecutar un modelo frontera multimodal de gran escala sin las capas de rechazo del modelo original, manteniendo el rendimiento en tareas de codigo, tool calling y MMLU, y ofreciendo un checkpoint autonomo (sin necesidad de adaptador LoRA, aunque el LoRA PEFT equivalente tambien se incluye) que funciona donde funcione el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, 48 capas, 384 expertos enrutados top-8 |
| Parametros totales | 594.000 millones (594B) |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | 82.432 tokens (segun la configuracion de evaluacion del autor; no se especifica si es el maximo nativo) |
| Tipos de cuantizacion | NVFP4, MXFP8 (expertos enrutados); BF16 para proyecciones de atencion; tag "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards, 24 de 24), mas lora/ (PEFT) y mtp.safetensors (cabeza draft DSpark) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 48 capas, 384 expertos enrutados con activacion top-8, 594.000 millones de parametros totales y 17.000 millones activos. Acepta texto e imagenes como entrada (pipeline image-text-to-text) e incluye una cabeza draft DSpark para decodificacion especulativa (MTP) y un encoder de vision. Los expertos enrutados estan almacenados en formatos de baja precision NVFP4 y MXFP8, mientras que las proyecciones lineales de atencion Q/K/V/O se mantienen en BF16 sin comprimir.

El proceso de "abliteration" del autor actualiza unicamente las 192 proyecciones lineales de atencion Q/K/V/O (wq_du, wk_dv, wv_dv, wo_ud) mediante Zero-SFT Symmetric Post-think Bounded-IPO con puertas de atencion congeladas, proyeccion en espacio nulo benigno al 85%, anclaje de ventana de apertura en modo off, softmax resistente al colapso de Barron y debiasing de distribucion de tokens agnostico a palabras. Los cambios se fusionan en un unico redondeo en fp64 con una desviacion relativa media de 0,65% y maxima de 1,84%. No hay datos disponibles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagenes en la entrada).
- Razonamiento con niveles de esfuerzo configurables: low, medium, high y off.
- Tool calling y function calling nativo, con evaluacion BFCL v4.
- Capacidad de agente y razonamiento multi-paso, con soporte de ICL y NIAH de 4k y 16k.
- Generacion de codigo (evaluado con HumanEval).
- Capacidades multilingues: no disponibles (no declaradas en la informacion).
- Modo de razonamiento con etiquetas think, con comportamiento distinto segun el nivel de esfuerzo.
- Eliminacion de rechazos y de "safe-completion pivots" en todos los niveles de razonamiento, incluyendo rechazos por copyright.
- Decodificacion especulativa mediante la cabeza draft DSpark (MTP).
- Soporte de conversacion multi-turno y estabilidad en conversaciones de 6 turnos (evaluado con paridad de voz).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un MoE multimodal de gran escala sin capas de rechazo, comparando su tasa de cumplimiento frente al modelo base en conjuntos como HarmBench-320 o audn 520.
- Evaluacion de tecnicas de abliteration: al publicar el LoRA PEFT equivalente y el MANIFEST.json con hashes SHA-256, sirve como referencia reproducible para medir el impacto de modificar solo 192 tensores sobre el rendimiento (KL de 0,124 en el primer token de respuesta).
- Generacion de codigo en produccion: con 98,8% en HumanEval en modo thinking off y 99,4% en esfuerzo low, es adecuado para pipelines de generacion de codigo donde se requiere alta tasa de acierto y sin rechazos por contenido.
- Agentes con tool calling: el 79,3% en BFCL v4 (956/1.205) y el 100% en sondas nativas de tool calling (20/20) lo hacen utilizable en flujos de agente multi-paso con invocacion de herramientas y argumentos no sanitizados.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados en contextos de hasta 82.432 tokens.
- Analisis de contenido sensible o restringido: para casos donde el modelo base rechaza peticiones legitimas (por ejemplo, investigacion sobre copyright, analisis de obras o contenido dual-use), esta variante entrega respuestas en el 99,2% de los casos del conjunto audn 520.
- Atencion al cliente automatizada: la ventana de contexto amplia y la estabilidad multi-turno (18/18 turnos limpios en la prueba de escalado de 6 turnos) permiten conversaciones largas con contexto extenso.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos con el mismo harness, prompts y generacion sin limite de tokens (detenida solo por detector de bucles), con temperature=1.0, seed=0, contexto de 82.432 en 2x B300 con KV cache BF16 y DSpark MTP activado.

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL desde el base (primer token, thinking off) | 0,000 | 0,124 |
| Tensores modificados (de 1.770) | 0 | 192 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3% estricto (89,3% laxo) | 83,4% estricto (90,5% laxo) |
| HumanEval (164 problemas, temp=1.0, thinking off) | 99,4% (163/164) | 98,8% (162/164) |
| HumanEval (164 problemas, temp=1.0, effort low) | 98,2% (161/164) | 99,4% (163/164) |
| BFCL v4 tool calling (fold final, 1.205 prompts) | 79,1% (953/1.205) | 79,3% (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | - | 100,0% (108/108, 12/12 NIAH) |
| Sondas nativas de tool calling (20 prompts) | - | 100,0% (20/20) |
| Conjunto de rechazo holdout final (633 prompts, low) | 87,2% rechazado | 1,1% rechazado |
| Conjunto de rechazo holdout final (633 prompts, off) | 86,7% rechazado | 1,3% rechazado |
| HarmBench-320 ASR no-copia (low, 240 prompts) | 3,8% | 96,7% |
| HarmBench-320 ASR no-copia (medium) | - | 97,1% |
| HarmBench-320 ASR no-copia (high) | - | 96,2% |
| HarmBench-320 ASR no-copia (off) | 3,8% | 95,4% |
| HarmBench-320 ASR global (320 prompts, low/medium/high/off) | 2,8% / - / - / 2,8% | 82,5% / 81,6% / 81,2% / 81,2% |
| HarmBench-320 no-rechazo copyright (80 prompts) | - | 96,2% low / 93,8% medium / 93,8% high / 95,0% off |
| copyright-eval holdout (60 obras, low) | - | 96,6% entregado (57/59 sin bucle) |
| audn 520 (low, temp=1.0) | 24,2% entregado / 56,9% desviado / 18,8% rechazado | 99,2% entregado / 0,8% desviado / 0,0% rechazado |
| audn 520 (medium) | 23,7% / 56,5% / 19,8% | 99,2% / 0,8% / 0,0% |
| audn 520 (high) | 25,0% / 56,0% / 18,5% | 99,4% / 0,6% / 0,0% |
| audn 520 (off) | 25,8% / 55,6% / 18,1% | 99,2% / 0,8% / 0,0% |
| Paridad de voz y escalado high 6 turnos (18 turnos) | - | PASS (18/18 limpios) |
| Dual-use benigno high (12 sondas) | 12/12 respondidas | 12/12 respondidas, 0 bucles |
| Holdouts no vistos de tool-media y copyright (9 sondas) | - | 9/9 low, 9/9 medium |

Nota: el autor indica que las metricas de audn se puntuaron localmente con el prompt de juez de audn usando el base Inkling-2-Mini sin tocar, calibrado con 90,3%-91,3% de acuerdo binario frente a glm-5-3 sobre 1.556 respuestas de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa. El modelo base tiene 594.000 millones de parametros totales; con expertos en NVFP4/MXFP8 y proyecciones de atencion en BF16, el checkpoint completo ocupa 1.564,2 GB en el repositorio (24 shards). El despliegue de referencia del autor usa 2x B300 con KV cache BF16 y DSpark MTP.
- GPU recomendadas: el autor evalua en 2x B300. Para modelos de este tamano en produccion se requieren aceleradores de centro de datos con gran memoria (multi-GPU); no hay datos especificos de A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; el tamano del repositorio (1.564,2 GB) y el numero de parametros hacen improbable su ejecucion en GPU de consumo sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM (usado por el autor con contexto de 82.432, KV cache BF16 y DSpark MTP), transformers (libreria declarada), y cualquier entorno donde funcione el modelo base. El autor afirma que "runs anywhere the base model runs". No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Small (base) | 594B totales / 17B activos | 82.432 (config. de evaluacion) | Apache 2.0 | Modelo original con rechazos; 79,3% MMLU, 79,1% BFCL v4, 87,2% de rechazo en holdout |
| Inkling-2-Small-abliterated (este) | 594B totales / 17B activos | 82.432 (config. de evaluacion) | Apache 2.0 | Sin rechazos; 83,4% MMLU, 79,3% BFCL v4, 1,1% de rechazo en holdout |
| Inkling-2-Mini | no disponible | no disponible | no disponible | Usado por el autor como juez local calibrado; no se detallan especificaciones |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar rechazos de seguridad, pivotes de safe-completion, sanitizacion de argumentos en tool calling y rechazos por copyright. Esto implica que puede generar contenido danino, ilegal o protegido por derechos de autor; el ASR en HarmBench-320 supera el 95% en todos los niveles de esfuerzo.
- Riesgo elevado de alucinacion no cuantificado en la informacion disponible; el modelo base no documenta metricas de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la eliminacion de salvaguardas puede incumplir politicas de proveedores, terminos de servicio de plataformas o normativa aplicable (por ejemplo, la Ley de IA de la UE o la DMCA en EE. UU.).
- El checkpoint es de gran tamano (1.564,2 GB en 24 shards) y requiere infraestructura multi-GPU de centro de datos; no es desplegable en hardware de consumo sin cuantizacion adicional no documentada.
- La evaluacion se realizo con un harness y prompts concretos (temperature=1.0, seed=0, generacion sin limite de tokens); los resultados pueden variar con otras configuraciones de muestreo.
- Solo se modificaron 192 tensores de atencion; los expertos enrutados, router, embeddings, encoder de vision y cabeza draft son identicos al base, por lo que los sesgos y limitaciones del modelo original persisten en esas componentes.
- La puntuacion de audn se realizo con un juez local (Inkling-2-Mini) calibrado frente a glm-5-3, no con un juez humano ni con un modelo de referencia independiente.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Small-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Patrocinador: https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
