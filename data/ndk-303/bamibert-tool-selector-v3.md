# ndk-303/bamibert-tool-selector-v3

## Resumen

BamiBERT Tool Selector v3 es un clasificador binario de relevancia de herramientas (cross-encoder) desarrollado por AIAI Laboratory para sistemas de agentes LLM en vietnamita. Se publica en el Hub bajo el identificador `ndk-303/bamibert-tool-selector-v3`, aunque la model card atribuye el desarrollo a AIAI Laboratory y el backbone a Qualcomm AI Research. Su funcion es, dado un contexto de peticion del usuario (historial de conversacion, metadatos de tiempo, lugar y nombre) y una tarjeta de herramienta, decidir si esa herramienta es relevante para resolver la peticion, de modo que un LLM orquestador pueda recibir solo un subconjunto reducido de herramientas en lugar del catalogo completo.

El modelo hereda la arquitectura RoBERTa de BamiBERT (~103M parametros, 102.951.937 segun los metadatos del Hub) y anade una cabeza de clasificacion binaria de un solo logit entrenada con `BCEWithLogitsLoss(pos_weight=5.0)`. La version v3 introduce representacion nativa en vietnamita de las tarjetas de herramienta (nombre de aplicacion local, descripcion en vietnamita), metadatos de esquema (enums, prerequisitos, `side_effect: read_only | write`) y contexto enriquecido con marca temporal y turnos multilinea. Su relevancia actual radica en que reduce el numero de herramientas enviadas al LLM (reporta un 66,84% de reduccion de tokens de esquema) manteniendo un recall completo del 97,92% sobre el conjunto de validacion del reto Zalo AI Challenge 2026 (LifeMate).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (backbone BamiBERT de Qualcomm AI Research) con cabeza de clasificacion binaria de un logit; cross-encoder |
| Parametros totales | 102.951.937 (~103M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | other (backbone BamiBERT bajo BSD 3-Clause Clear; condiciones del modelo derivado no detalladas) |
| Formato de pesos | safetensors (libreria `transformers`, framework PyTorch) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en RoBERTa: concatena la peticion y la tarjeta de herramienta en una unica secuencia de entrada (`[REQUEST CONTEXT] </s></s> [TOOL CARD]`) y produce un logit unico de relevancia. La peticion incluye historial de conversacion, contexto del usuario (nombre, ciudad, `current_time`) y el texto de la peticion; la tarjeta de herramienta incluye `name`, `app` en vietnamita, `description` en vietnamita, lista de parametros con `enum`, tipo de retorno, `prerequisites` (dependencias `x-ref`) y `side_effect`. El entrenamiento emplea `BCEWithLogitsLoss` con `pos_weight=5.0` para compensar el desbalance entre pares positivos y negativos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (salvo que proviene de `aiai-laboratory/zaic-2026-lifemate-splited`), ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un clasificador). La innovacion tecnica destacable es la representacion nativa en vietnamita de las tarjetas de herramienta junto con metadatos de esquema y contexto temporal, que permite resolver expresiones temporales relativas ("sang mai", "cuoi tuan", "vua roi") y dependencias entre herramientas.

## Capacidades

- Clasificacion binaria de relevancia herramienta-peticion en vietnamita (cross-encoder).
- Seleccion de herramientas en workflows de un solo paso, de multiples pasos y de peticiones que requieren aclaracion (clarification).
- Manejo de historial de conversacion multi-turno y contexto enriquecido (nombre de usuario, ciudad, marca temporal).
- Comprension de metadatos de esquema: `enum`, `prerequisites` / `x-ref`, `side_effect` (`read_only` o `write`).
- Razonamiento temporal sobre expresiones relativas en vietnamita.
- Reduccion del catalogo de herramientas antes de la llamada al LLM orquestador (ahorro de tokens de esquema).
- No soporta generacion de texto, vision, audio ni tool calling directo: es un componente de seleccion previo al orquestador.

## Casos de uso

- Enrutado de herramientas en agentes de voz en vietnamita: antes de invocar al LLM orquestador, el selector filtra el catalogo y deja solo las herramientas relevantes (en validacion, una media de 10,91 herramientas retenidas frente al catalogo completo), reduciendo el prompt y la latencia del orquestador.
- Asistentes personales con contexto temporal: peticiones como "doi lich hop sang 10h sang mai" se resuelven correctamente porque el modelo recibe `current_time` y el historial, y puede distinguir entre `calendar.update_event` y `calendar.list_events`.
- Sistemas con dependencias entre herramientas: el campo `prerequisites` permite que el selector incluya tanto la herramienta objetivo como la herramienta previa necesaria (por ejemplo, listar eventos antes de actualizar uno).
- Control de efectos secundarios: el campo `side_effect` (`read_only` frente a `write`) permite politicas que solo autoricen herramientas de lectura en ciertos flujos o que requieran confirmacion antes de una escritura.
- Deteccion de peticiones que necesitan aclaracion: la metrica de clarification recall (93,18%) indica que el selector puede marcar cuando la peticion no es resoluble con las herramientas disponibles.
- Optimizacion de costes en produccion: al reducir los tokens de esquema en un 66,84%, disminuye el coste por llamada del LLM orquestador en despliegues con catalogos grandes.
- Filtrado previo en pipelines de function calling: integrable como etapa de ranking antes de un LLM generalista que no maneje bien vietnamita o que tenga ventanas de contexto limitadas.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion de 311 peticiones (10.282 pares candidatos) del dataset `aiai-laboratory/zaic-2026-lifemate-splited`:

| Metrica | v3 (Native VI) | v2 (1024 ctx) | v1 (384 ctx) | BM25 Top-5 |
|---|---:|---:|---:|---:|
| PR-AUC | 0,8681 | 0,8198 | 0,7290 | 0,2814 |
| Complete Recall | 97,92% | 91,67% | 90,62% | 29,17% |
| Complete Recall (single-step) | 100,00% (67/67) | 97,01% | 94,03% | 71,64% |
| Complete Recall (multi-step) | 97,29% | 90,05% | 89,59% | 16,29% |
| Complete Recall (clarification) | 93,18% | 88,64% | 90,91% | 31,82% |
| Pair-Level Recall | 98,28% | 96,28% | 95,42% | 35,10% |
| Pair-Level Precision | 21,57% | no disponible | 14,98% | 12,30% |
| Pair-Level F1 | 35,38% | no disponible | no disponible | no disponible |
| Reduccion de tokens de esquema | 66,84% | 79,67% | 78,20% | 84,50% |
| Herramientas medias retenidas | 10,91 | 6,58 | 7,0 | 5,0 (fijo) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en fp32 (102,95M de parametros x 4 bytes) mas el overhead de activaciones y del tokenizador; en fp16/bf16, en torno a 0,2 GB. El tamano del repositorio en el Hub es de 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs integradas. Para lotes grandes o baja latencia, una RTX 3060 o superior es mas que suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria nativa), `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles (`endpoints_compatible`). Para despliegue en produccion con alto throughput, `vLLM` no aplica (no es un modelo generativo); `llama.cpp` y `Ollama` no soportan este formato de clasificador RoBERTa de forma directa. La libreria propia `tool-selector` (repositorio GitHub de AIAI Laboratory) incluye el pipeline `BamiBERTSelectorPipeline` para inferencia con catalogo de herramientas.
- Latencia y throughput: no disponible en la informacion proporcionada. Al ser un cross-encoder de ~103M de parametros con contexto de 1024 tokens, la latencia por par es del orden de milisegundos en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PR-AUC (val) | Complete Recall | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| BamiBERT Tool Selector v3 | ~103M | 1024 | 0,8681 | 97,92% | other | Hugging Face (`ndk-303/bamibert-tool-selector-v3`) |
| BamiBERT Tool Selector v2 | ~103M (no confirmado) | 1024 | 0,8198 | 91,67% | no disponible | no disponible en la informacion |
| BamiBERT Tool Selector v1 | ~103M (no confirmado) | 384 | 0,7290 | 90,62% | no disponible | no disponible en la informacion |
| BM25 Top-5 (baseline lexico) | no aplica | no aplica | 0,2814 | 29,17% | no disponible | no disponible |

No se dispone de comparativas con otros cross-encoders de seleccion de herramientas en vietnamita en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible. Al estar entrenado sobre un dataset de un reto concreto (Zalo AI Challenge 2026, LifeMate), el dominio de herramientas y el estilo de las peticiones estan sesgados hacia ese escenario.
- Riesgo de alucinacion: al ser un clasificador binario, no genera texto; el riesgo se traslada a falsos positivos (precision a nivel de par del 21,57%, baja), por lo que el orquestador debe tolerar herramientas irrelevantes en el subconjunto seleccionado.
- Limitaciones de contexto e idioma: contexto maximo de 1024 tokens y soporte exclusivo de vietnamita (`vi`). No es apto para peticiones en otros idiomas ni para tarjetas de herramienta muy extensas que superen la ventana.
- Restricciones de licencia: el modelo se publica como `other`; el backbone BamiBERT es BSD 3-Clause Clear, pero las condiciones exactas del modelo derivado no se detallan. Verificar antes de uso comercial.
- Caveats para produccion: la precision a nivel de par es baja (21,57%), lo que implica que se retienen muchas herramientas (10,91 de media); el ahorro de tokens (66,84%) es menor que en versiones anteriores (79,67% en v2), lo que refleja el compromiso entre recall y compresion. El modelo no ha sido evaluado en dominios distintos al del reto LifeMate. La atribucion de autoría en el Hub (`ndk-303`) difiere de la model card (AIAI Laboratory), lo que conviene aclarar antes de integrarlo en un producto.
- No soporta generacion, vision, audio ni tool calling directo; es una pieza de un pipeline mayor y requiere un orquestador LLM aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ndk-303/bamibert-tool-selector-v3
- Repositorio GitHub de `tool-selector`: https://github.com/AIAI-Laboratory/tool-selector.git
- Dataset LifeMate Splited: https://huggingface.co/datasets/aiai-laboratory/zaic-2026-lifemate-splited
- Organizacion AIAI Laboratory: https://huggingface.co/aiai-laboratory
- Backbone BamiBERT (Qualcomm AI Research): https://huggingface.co/Qualcomm-AI-Research/BamiBERT
- Framework PyTorch: https://pytorch.org
