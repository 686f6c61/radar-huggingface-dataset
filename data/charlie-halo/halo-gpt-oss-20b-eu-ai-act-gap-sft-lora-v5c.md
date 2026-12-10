# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c es un adaptador LoRA (PEFT) entrenado por el usuario charlie-halo sobre el modelo base openai/gpt-oss-20b. Su proposito es especializar al modelo en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): el modelo lee la documentacion de un sistema de IA, razona sobre la regulacion en su canal de analisis y devuelve un informe JSON estricto con un estado para cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

El adaptador sigue la etapa SFT del metodo Deliberative Alignment (paper arXiv 2412.16339): aprender a razonar sobre las reglas antes de responder. Se trata de una submission a la White Circle Halo Competition (track `ft-gpt-oss`), con checkpoint-300 seleccionado por su task score en el split de evaluacion.

La relevancia practica es doble: por un lado demuestra un caso de uso vertical de cumplimiento normativo con un modelo de 20B parametros (hereda la arquitectura MoE de gpt-oss-20b); por otro, documenta de forma muy transparente la evolucion de runs (v1 a v7) y las metricas de cada uno, incluyendo la caida de rendimiento en MMLU respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre openai/gpt-oss-20b (transformer MoE) |
| Parametros totales | No disponible para el adaptador; el modelo base gpt-oss-20b es de 20B (segun su nombre y model card del autor) |
| Parametros activos | No disponible (el modelo base es MoE; la model card no detalla el reparto de expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el repo ocupa 152 GB) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft); modelo base en BF16 exportado por el autor |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gpt-oss-20b, un modelo de mezcla de expertos (MoE) de la familia gpt-oss de OpenAI. El entrenamiento es un SFT con LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion y los expertos, con el router tambien entrenado mediante `bias_update`. La tasa de aprendizaje fue de 5e-5 y el job de SFT se ejecuto en HF Jobs `6b14f590` sobre 2x H200 con la imagen estandar Halo 1.3.0. El checkpoint elegido es el 300, seleccionado por task score en el split de evaluacion; la menor eval loss (0.625) se alcanzo en el checkpoint 240.

Los datos de entrenamiento son el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag `v1.0.0`), orientado a casos de evaluacion de brechas del EU AI Act. La innovacion metodologica es la aplicacion de Deliberative Alignment en fase SFT: el modelo aprende a razonar sobre el articulado de la regulacion en su canal de analisis antes de emitir el informe JSON, lo que reduce la "falsa garantia" (declarar `met` un requisito que en realidad es un gap) del 35,4% del modelo base al 12,0%.

## Capacidades

- Generacion de texto y razonamiento juridico-normativo sobre el Reglamento (UE) 2024/1689.
- Evaluacion de sistemas de IA de alto riesgo bajo el articulo 6 y de los requisitos aplicables.
- Emision de informes JSON estrictos con estados por requisito: `met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`.
- Razonamiento deliberativo en canal de analisis antes de la respuesta final (etiquetas think).
- Clasificacion multiple-choice (evaluado en MMLU).
- Capacidades generales heredadas del modelo base gpt-oss-20b (no cuantificadas de forma especifica en esta ficha).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Auditoria interna de cumplimiento del EU AI Act: el modelo recibe la documentacion de un sistema de IA y devuelve un informe de brechas por requisito, util para equipos de compliance que necesitan un primer filtro antes de la revision humana.
- Triaje de sistemas de alto riesgo: clasificar si un sistema cae bajo el articulo 6 y que obligaciones le aplican, con razonamiento explicito en el canal de analisis que facilita la revision por auditores.
- Generacion de checklists de cumplimiento: a partir de la descripcion de un sistema, producir la lista de requisitos aplicables y su estado, integrable en herramientas de gestion documental.
- Pre-evaluacion de proveedores: evaluar la documentacion de terceros (modelos, APIs, sistemas desplegados) antes de la contratacion, con salida JSON estructurada para su procesamiento automatico.
- Formacion y soporte a equipos legales: usar el razonamiento deliberativo del modelo como material de estudio sobre como se aplica el articulado a casos concretos.
- Investigacion en alignment juridico: servir como baseline reproducible para estudiar Deliberative Alignment aplicado a dominios normativos, dado que el autor publica la evolucion completa de runs y metricas.
- Integracion en pipelines de revision documental: el formato JSON estricto y la alta tasa de informes validos (99,7%) permiten encadenar el modelo con validadores y sistemas de gestion de casos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Medida | gpt-oss-20b base | v5 Charlie |
|---|---|---|
| Task score, test split (media de 3 semillas) | 0,411 | 0,887 |
| Task score, eval split | No ejecutado | 0,875 |
| Informes validos | 74,5% | 99,7% |
| Falsa garantia (gap real declarado `met`) | 0,354 | 0,120 |
| Macro-F1 sobre estados | No disponible | 0,882 |
| MMLU validacion | 0,896 | 0,847 |
| MMLU test (14.042 preguntas) | 0,840 | 0,794 |
| AIReg-Bench kappa (parse leniente, 120 items) | 0,744 | 0,761 |

El test split de gap cases contiene 102 casos, con 3 semillas por lado, mismo servidor y ajustes (vLLM 0.32.0 sobre 1x H200). El autor reporta tambien la evolucion de runs v1 a v7; por ejemplo, v6 Alpha alcanza 0,891 en test pero cae a 0,670 en MMLU test, mientras que v5 Charlie mantiene mejor equilibrio entre tarea y conocimiento general.

## Requisitos de hardware

- El adaptador LoRA en si es ligero (safetensors), pero requiere cargar el modelo base gpt-oss-20b para inferencia.
- El repo ocupa 152 GB, lo que sugiere pesos del modelo base en BF16 incluidos o empaquetados; conviene verificar antes de descargar.
- El autor ejecuto la evaluacion con vLLM 0.32.0 sobre 1x H200; el entrenamiento uso 2x H200.
- VRAM estimada: no disponible de forma explicita; para un modelo de 20B en BF16 se necesita del orden de 40 GB o mas, y menos con cuantizacion (no se documentan cuantizaciones especificas).
- GPU recomendadas segun la evidencia del autor: H200 (entrenamiento y evaluacion). Para consumer GPU no hay datos publicados.
- Opciones de despliegue: vLLM (usado por el autor); compatibilidad con llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score EU AI Act (test) | MMLU test | Licencia |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | 20B (base) + LoRA | No disponible | 0,887 | 0,794 | Apache 2.0 |
| gpt-oss-20b base | 20B | No disponible | 0,411 | 0,840 | Apache 2.0 (segun model card del autor) |
| halo-...-v6 Alpha (mismo autor) | 20B (base) + LoRA | No disponible | 0,891 | 0,670 | Apache 2.0 |
| halo-...-v4 (mismo autor) | 20B (base) + LoRA | No disponible | 0,855 | 0,760 | Apache 2.0 |

No se dispone de comparativas con modelos de otros autores especializados en EU AI Act en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para evaluacion de brechas del EU AI Act; su rendimiento en tareas generales puede degradarse respecto al base (MMLU test baja de 0,840 a 0,794).
- Solo ingles: la model card declara unicamente el idioma `en`, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Riesgo de alucinacion juridica: aunque la falsa garantia baja al 12,0%, sigue existiendo; los informes deben revisarse por profesionales antes de cualquier decision de cumplimiento.
- Resultados no verificados: todas las metricas son declaradas por el autor (`verified: false` en el model-index) y no han sido replicadas de forma independiente.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que complica estimar el tamano maximo de documentacion procesable.
- Naturaleza de adaptador: requiere cargar el modelo base gpt-oss-20b; el repo de 152 GB puede implicar requisitos de almacenamiento y descarga considerables.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien las condiciones del modelo base.
- Contexto de competicion: es una submission a un concurso, no un producto validado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Export BF16 del base por el autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup / demo: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Run v4: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Run v6 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
