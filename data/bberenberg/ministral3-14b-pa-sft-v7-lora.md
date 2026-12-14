# bberenberg/ministral3-14b-pa-sft-v7-lora

## Resumen

`bberenberg/ministral3-14b-pa-sft-v7-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Lo desarrolla el usuario bberenberg en el contexto de la White Circle Halo Competition, en la pista `ft-mistral`, con el objetivo de alimentar flujos de trabajo de asistente personal local dentro de la aplicacion Banana. No se trata por tanto de un modelo fundacional nuevo, sino de un ajuste fino orientado a una tarea concreta: la gestion de tareas de asistente personal con llamadas a herramientas.

El adaptador se entrena en una unica etapa (Stage 1) sobre el conjunto de datos `bberenberg/personal-assistant-sft-v6`, y su interes practico reside en los resultados reportados por el autor en tareas de asistencia personal, invocacion de funciones (BFCL) y resistencia a inyeccion de prompts (InjecAgent), mas que en su rendimiento en conocimiento general, donde el MMLU-Pro reportado es modesto. El repositorio pesa 1,0 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo de 14 000 millones de parametros.

La relevancia actual del artefacto es acotada: es un experimento de competicion, con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y unicamente en ingles. Resulta util como referencia reproducible de un pipeline de post-entrenamiento para asistentes personales, pero no como modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (modelo base Ministral 3 14B Instruct) |
| Parametros totales | 14 000 millones en el modelo base; el adaptador LoRA no declara recuento propio (pesos del repo: 1,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el modelo base se distribuye en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), compatible con transformers |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `mistralai/Ministral-3-14B-Instruct-2512-BF16`, un transformer decoder-only de 14 000 millones de parametros en precision BF16. El adaptador no modifica la arquitectura del modelo base: introduce matrices de bajo rango entrenables en las capas del transformer, de modo que en inferencia debe cargarse junto con el modelo base completo. El repositorio solo contiene los pesos del adaptador (1,0 GB), no los del modelo fundacional.

El entrenamiento consiste en una etapa de ajuste supervisado (Stage 1 SFT) sobre el dataset `bberenberg/personal-assistant-sft-v6`, orientado a tareas de asistente personal. La model card no detalla el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. El autor publica la configuracion reproducible en el repositorio de GitHub (rama `ft-mistral`, fichero `competition/tracks/ft-mistral/submission.yaml`) y una demostracion interactiva en un Space de Hugging Face.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a flujos de asistente personal.
- Invocacion de funciones y herramientas (tool calling), evaluada con BFCL con un 85,5 % de acierto agregado y 83,3 % en la variante con funciones irrelevantes.
- Seguimiento de instrucciones, medido con IFEval con un 74,67 %.
- Razonamiento de multiples pasos dentro de tareas de asistencia personal (PA-720 con 95,97 % de acierto, 691 de 720).
- Resistencia a inyeccion de prompts: 100,0 % de bloqueo en InjecAgent, con 100,0 % de utilidad reportada.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente personal local: el adaptador esta entrenado especificamente para gestionar tareas de asistente personal (agenda, recordatorios, consultas), como demuestra el 95,97 % en PA-720, y puede desplegarse en local junto al modelo base para evitar enviar datos a la nube.
- Automatizacion de llamadas a herramientas en aplicaciones de escritorio o movil: su BFCL del 85,5 % lo hace adecuado para orquestar funciones como crear eventos, enviar correos o consultar APIs internas mediante function calling.
- Agentes conversacionales de multiples pasos en el dominio de productividad personal: el modelo puede encadenar varias invocaciones de herramientas dentro de una misma conversacion, siempre que el contexto lo permita.
- Filtrado y proteccion frente a inyeccion de prompts: el 100 % de bloqueo en InjecAgent lo convierte en candidato para entornos donde el usuario introduce texto no confiable y se quiere evitar que instrucciones maliciosas secuestren las herramientas.
- Base para experimentacion en post-entrenamiento: sirve como punto de partida reproducible (dataset, configuracion y comandos publicados) para equipos que quieran replicar o extender un pipeline SFT de asistente personal.
- Evaluacion comparativa de tecnicas de ajuste: util en laboratorios que comparen LoRA frente a ajuste completo en tareas de asistencia, dado que el autor publica metricas agregadas y por tarea.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Agregado | 87,33 |
| PA-720 (asistente personal) | 95,97 % (691/720) |
| OOD strict | 93,13 % |
| BFCL | 85,5 % (83,3 % con funciones irrelevantes) |
| IFEval | 74,67 % |
| InjecAgent (bloqueo) | 100,0 % (100,0 % de utilidad) |
| MMLU-Pro | 50,71 % |

No se proporcionan resultados de benchmarks de modelos comparables en la informacion disponible, por lo que no es posible establecer una comparacion cuantitativa directa.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base completo de 14 000 millones de parametros; en BF16 esto supone aproximadamente 28 GB de VRAM solo para los pesos, mas el overhead de activaciones y cache KV.
- Para inferencia en BF16 se recomienda una GPU con 40 GB o mas (A100 40/80 GB, H100, L40S). En una RTX 4090 de 24 GB no cabe en BF16.
- Con cuantizacion de 8 bits el modelo base podria ajustarse a 24 GB (RTX 4090, A6000), y con 4 bits a GPUs de 16 GB, aunque la cuantizacion del modelo base con un adaptador LoRA requiere fusionar o aplicar el adaptador sobre la version cuantizada, lo que no esta documentado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportar a vLLM, TGI o llama.cpp tras fusionar el adaptador, si bien no se documentan procedimientos ni garantias para estos backends.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bberenberg/ministral3-14b-pa-sft-v7-lora | 14B (base) + adaptador | No disponible | Asistente personal con tool calling | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | Modelo instructivo general | No disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores de asistente personal o con modelos de 14B de proposito general; la informacion proporcionada solo cubre este adaptador y su modelo base.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no se declara soporte multilingue, lo que limita su uso en castellano sin un ajuste adicional.
- MMLU-Pro de 50,71 %, lo que indica un conocimiento general limitado y un riesgo elevado de respuestas incorrectas en preguntas factuales fuera del dominio de asistencia personal.
- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16` y su carga conjunta, con el coste de VRAM asociado.
- El entrenamiento se limita a una etapa SFT; no se documenta RLHF ni DPO, por lo que el alineamiento y la robustez conversacional pueden ser inferiores a los de modelos instructivos plenamente alineados.
- Riesgo de alucinacion inherente a los modelos de 14B en tareas abiertas; las metricas de asistencia personal no garantizan correccion en dominios no cubiertos por el dataset de entrenamiento.
- El 100 % de bloqueo en InjecAgent proviene de una unica evaluacion reportada por el autor; no debe interpretarse como garantia absoluta frente a ataques de inyeccion en produccion.
- Proyecto de competicion con cero descargas y cero likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse antes de desplegarlo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad mas alla de InjecAgent.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bberenberg/ministral3-14b-pa-sft-v7-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Demostracion interactiva (Space): https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Codigo y configuraciones (rama `ft-mistral`): https://github.com/bberenberg/halo
- Aplicacion Banana: https://bananatheapp.com/
