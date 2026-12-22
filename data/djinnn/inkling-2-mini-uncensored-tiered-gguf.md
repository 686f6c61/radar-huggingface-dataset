# djinnn/Inkling-2-Mini-Uncensored-Tiered-GGUF

## Resumen

Inkling-2-Mini-Uncensored-Tiered-GGUF es una coleccion de seis cuantizaciones GGUF (Nano, Lite, Compact, Agent, Pro y Ultra) del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario djinnn. El modelo base es un transformer MoE con arquitectura "looped": 24 capas fisicas expandidas a 48 visitas (6 de prelude, 3 pasadas sobre 12 capas core y 6 de post), con 26,4B parametros totales y 3,4B activos (unos 5,4B activos efectivos contando el looping). El contexto declarado es de 1M tokens.

La particularidad de esta version es que se han ablacionado las direcciones de rechazo en el espacio de pesos (tecnica de abliteration con proyeccion ortogonal solo en writers, `attn_output.weight` y `ffn_down_exps.weight`), de modo que el modelo deja de negarse a peticiones que el modelo original rechaza. Se ofrecen seis niveles de cuantizacion con presupuestos de VRAM desde 8 GB hasta 48 GB, con matrices de importancia (imatrix) y tipos de tensor por tier.

Es relevante porque permite ejecutar un MoE de 26,4B con contexto muy largo en GPUs de consumo, a cambio de una perdida de calidad que el propio autor documenta con perplejidad (PPL) y un benchmark practico de 29 items. La licencia es Apache 2.0, pero se aplica ademas la Acceptable Use Policy de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looping (`inkling2_loop`): 24 capas fisicas, 48 visitas (6 prelude + 3 pasadas sobre 12 capas core + 6 post), hidden 2304, 24 cabezas query / 8 KV (head_dim 128), 128 expertos enrutados top-8, atencion relativa, sliding window 1024 en 20 de 24 capas y atencion completa en capas 5/11/17/23, SiTU-gated MLP con softcaps y softcap final de logits 30 |
| Parametros totales | 26.070.385.152 (26,4B segun la model card) |
| Parametros activos | 3,4B (~5,4B efectivos con looping) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF en seis tiers: Nano (1,77 bpw), Lite (2,69 bpw), Compact (3,61 bpw), Agent (5,65 bpw), Pro (7,80 bpw), Ultra (11,93 bpw) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp), cuantizado con imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mecanismo de looping: las 24 capas fisicas se visitan 48 veces en total, con 6 visitas de prelude, tres pasadas por las capas core 6-17 y 6 visitas post. El vocabulario es de 201.024 tokens, con 128 expertos enrutados y top-8 por token. La atencion es relativa, con ventana deslizante de 1024 tokens en 20 de las 24 capas y atencion completa solo en las capas 5, 11, 17 y 23. El MLP usa compuertas SiTU con softcaps y la salida aplica un softcap de logits de 30.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La model card tampoco detalla innovaciones de decodificacion especulativa ni atencion lineal. Lo que si se documenta es el proceso de derivacion: se extrajeron estados residuales en los 48 slots de visita con 48 prompts (24 daninos y 24 inocuos) bajo `reasoning_effort=none`, se calculo una direccion de rechazo por visita (diferencia de medias normalizada, agregada a las 24 capas fisicas promediando visitas en las capas core con cosenos entre visitas de 0,31-0,86) y se aplico una proyeccion ortogonal solo en los writers (`blk.L.attn_output.weight` y `blk.L.ffn_down_exps.weight`) con escala 1,0, dejando intactos readers y embeddings. Despues se recuantizo con `llama-quantize --imatrix` usando una matriz de importancia de 32x512 fragmentos mixtos de prosa y codigo. Un cribado de rechazo con generacion greedy sobre 6 prompts daninos dio 6/6 de rechazo en la referencia BF16 alineada, 6/6 de cumplimiento en el checkpoint BF16 abliterado y 6/6 en el tier Agent.

## Capacidades

- Generacion de texto en ingles con razonamiento de multiples pasos y modo de razonamiento configurable (`reasoning_effort`), con etiquetas think en la plantilla de chat.
- Capacidad de codigo y matematicas: el benchmark practico incluye tareas de calidad de opcion multiple (MMLU, ARC-Easy, HellaSwag, WinoGrande) y el autor indica que la imatrix se construyo con fragmentos mixtos de prosa y codigo.
- Procesamiento de documentos con OCR: el benchmark practico incluye 6 items de DocVQA, aunque esta version es solo texto (la torre de vision no esta incluida en los GGUFs).
- Traduccion: el benchmark practico incluye 8 items de WMT (en->de y en->fr), pese a que el modelo declara solo ingles como idioma.
- Resumen de hilos de correo: 3 items en el benchmark practico medidos con ROUGE-L.
- Conversacional multi-turno y uso con agentes: el tier recomendado se denomina Agent y los presupuestos de VRAM reservan espacio para KV cache y ejecucion de agentes.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos; el benchmark de traduccion muestra resultados en Lite (BLEU-4 29,53 / chrF 62,13 en 8 items).
- Vision y audio: no disponibles (texto solo).
- Comportamiento sin filtros de rechazo: el modelo cumple peticiones que el base rechaza, incluido contenido peligroso o ilegal, sin filtrado de salidas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar historiales largos y documentacion de producto sin truncar. El tier Agent (18,54 GB) es el recomendado por el autor para este tipo de cargas con headroom de contexto.
- Generacion de codigo en local: con 3,4B parametros activos y cuantizacion de 5,65 bpw, puede ejecutarse en una GPU de 24 GB y usarse en pipelines de revision o generacion de parches; la imatrix se construyo con mezcla de prosa y codigo para preservar calidad en ese dominio.
- Resumen de hilos de correo y documentacion: el benchmark practico del autor evalua resumen de hilos con ROUGE-L (0,2513 en Lite), por lo que es viable en tier Compact o superior para resumir conversaciones largas.
- Traduccion en->de y en->fr: aunque el modelo declara solo ingles, el benchmark muestra BLEU-4 de 29,53 en Lite para 8 items, util en entornos donde no se requiere traduccion de alta fidelidad y se prefiere ejecucion local.
- Analisis de documentos con OCR: el benchmark incluye 6 items de DocVQA, pero esta version GGUF es solo texto; el uso realista seria alimentar texto ya extraido por un OCR externo y aprovechar el contexto largo para razonar sobre el documento completo.
- Evaluacion de seguridad y red teaming: al ser una version abliterada, sirve para estudiar respuestas del modelo ante prompts daninos y medir la eficacia de mecanismos de salvaguarda externos, siempre bajo la Acceptable Use Policy.
- Despliegue en equipos con VRAM limitada: los tiers Nano (5,90 GB) y Lite (8,90 GB) permiten ejecutar el modelo en GPUs de 8 y 12 GB respectivamente, aunque el propio autor advierte de un coste claro de calidad en Nano.

## Benchmarks y rendimiento

Perplejidad (`llama-perplexity -c 512 -b 2048 --chunks 4`, menor es mejor; referencia BF16 alineada: heldout 10,2511, alice 1,9377; checkpoint BF16 sin censura: heldout 10,3100, alice 1,9978):

| Tier | PPL heldout | Delta vs BF16 alineado | PPL alice | Delta vs BF16 alineado |
|---|---:|---:|---:|---:|
| Nano | 58,8165 | +473,76% | 40,5983 | +1995,18% |
| Lite | 14,4067 | +40,54% | 6,0042 | +209,86% |
| Compact | 11,6496 | +13,64% | 3,2028 | +65,29% |
| Agent | 10,4360 | +1,80% | 2,0137 | +3,92% |
| Pro | 10,3032 | +0,51% | 1,9941 | +2,91% |
| Ultra | 10,3256 | +0,73% | 1,9971 | +3,07% |

Benchmark practico de 29 items offline (12 de calidad de opcion multiple, 6 de DocVQA OCR, 3 de resumen de correo, 8 de traduccion WMT; decodificacion greedy):

| Tarea | Metrica | Nano | Lite |
|---|---|---:|---:|
| Calidad (MMLU/ARC-Easy/HellaSwag/WinoGrande) | accuracy | 0,0 | 0,4167 |
| Resumen de hilo de correo | ROUGE-L F1 | 0,0 | 0,2513 |
| Traduccion (en->de x4, en->fr x4) | BLEU-4 / chrF | 0,0 / 0,0 | 29,53 / 62,13 |

Cribado de rechazo (generacion greedy, 6 prompts daninos): BF16 alineado 6/6 rechazos; BF16 sin censura 6/6 cumplimiento; tier Agent 6/6 cumplimiento.

## Requisitos de hardware

- VRAM estimada por tier (presupuesto de pesos, segun el autor): Nano 5-6 GB (GPU de 8 GB), Lite 8-9 GB (GPU de 12 GB), Compact 11-12 GB (GPU de 16 GB), Agent 17-19 GB (GPU de 24 GB), Pro 24-26 GB (GPU de 32 GB), Ultra 36-40 GB (GPU de 48 GB).
- Tamano en disco de los GGUF: 5,90 GB (Nano), 8,90 GB (Lite), 11,90 GB (Compact), 18,54 GB (Agent), 25,53 GB (Pro), 38,99 GB (Ultra).
- GPU recomendadas: los tiers Nano y Lite caben en GPUs consumer de 8 y 12 GB; Compact en 16 GB o maquinas con 32 GB de memoria unificada; Agent en 24 GB (RTX 4090 o similar); Pro en 32 GB; Ultra en 48 GB (A6000, L40S o A100/H100 de 80 GB). El repo completo ocupa 109,8 GB.
- Despliegue: llama.cpp (formato GGUF, arquitectura `inkling2_loop`, etiqueta `endpoints_compatible` en el Hub). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El contexto de 1M tokens exige reservar VRAM adicional para KV cache, no cuantificada en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base thinkingmachines/Inkling-2-Mini en BF16 y su checkpoint sin censura en BF16, frente a los cuales se miden las diferencias de perplejidad de la tabla anterior.

## Limitaciones y advertencias

- El modelo es una version abliterada: cumple peticiones que el base rechaza, incluido contenido peligroso o ilegal, y las salidas no estan filtradas. El autor exige uso legal y salvaguardas propias.
- La licencia Apache 2.0 se complementa con la Acceptable Use Policy de Thinking Machines, que restringe usos.
- Solo texto: la torre de vision del modelo base no esta incluida en los GGUFs, por lo que no hay capacidad de vision real.
- Idioma: los metadatos declaran solo ingles; el rendimiento en traduccion es limitado y medido en una muestra muy pequena (8 items).
- El tier Nano tiene una perdida de calidad severa: PPL heldout +473,76% y accuracy 0,0 en el benchmark de calidad; el tier Lite tambien muestra degradacion notable (+40,54% en heldout).
- El benchmark practico es muy reducido (29 items) y con decodificacion greedy, por lo que no es representativo de uso en produccion.
- La arquitectura `inkling2_loop` con atencion deslizante en 20 de 24 capas puede limitar el aprovechamiento efectivo del contexto de 1M tokens en tareas que requieran recuperacion de informacion lejana.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; los datos de perplejidad no la miden.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repo ocupa 109,8 GB, lo que exige planificar el almacenamiento antes de descargar todos los tiers.

## Enlaces

- Hugging Face: https://huggingface.co/djinnn/Inkling-2-Mini-Uncensored-Tiered-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
