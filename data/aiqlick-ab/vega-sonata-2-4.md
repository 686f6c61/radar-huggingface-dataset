# aiqlick-ab/vega-sonata-2.4

## Resumen

Vega Sonata 2.4 es un modelo de lenguaje de 9.400 millones de parametros (9,65B segun la model card) desarrollado por AIQLick, especializado en tareas de recursos humanos y reclutamiento en sueco e ingles. Parte de Qwen3.5-9B-Base mediante preentrenamiento continuado sobre texto de RRHH sueco e ingles y un pipeline de post-entrenamiento que culmina en dos rondas de aprendizaje por refuerzo con GRPO. El modelo razona antes de responder (modo thinking), utiliza herramientas y redacta llamadas a herramientas como propuestas que una persona debe aprobar, y esta disenado para integrarse como asistente dentro de software de RRHH.

La relevancia de esta version radica en su especializacion vertical: frente a modelos generalistas, Sonata 2.4 fue entrenado contra 74 herramientas de plataforma reales, con datos de anuncios de empleo, CVs, taxonomias, estatutos laborales suecos y actos de la UE sobre RRHH. Su licencia Apache-2.0 y su tamano (apto para una sola GPU de 80 GB en BF16) lo hacen desplegable en infraestructura moderada.

No obstante, el propio autor advierte de limitaciones de evaluacion importantes: dos tercios de los prompts de la segunda ronda GRPO pertenecen a un benchmark interno retirado como test, y los benchmarks publicos IFEval e IFBench no se ejecutaron en esta release. La mejora reportada en la tasa de exito de tareas de entrenamiento es de 61,6% a 68,9%, con un intervalo de confianza del 95% de +3,5 a +10,5 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion Gated DeltaNet y capas de atencion completa; torre de vision presente pero no entrenada en esta release |
| Parametros totales | 9.409.813.744 (9,65B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | prompts de hasta 40.960 tokens y respuestas de hasta 32.768 tokens en la segunda ronda GRPO; el ejemplo de vLLM sirve 32.768 |
| Tipos de cuantizacion | BF16 (pesos publicados); build AWQ de 4 bits en repo separado (vega-sonata-2.4-awq) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, shards), model.safetensors.index.json, tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B-Base, una arquitectura hibrida que combina capas de atencion Gated DeltaNet (atencion lineal) con capas de atencion completa, e incluye una torre de vision que en esta release no fue entrenada. El pipeline de entrenamiento consta de cuatro fases documentadas: (1) preentrenamiento continuado con LoRA de rango 256 (fusionado) sobre 930.992 documentos (2,49 mil millones de caracteres) de anuncios de empleo, CVs y taxonomias en sueco e ingles, mas estatutos laborales suecos y actos de la UE sobre RRHH; (2) post-entrenamiento con LoRA de rango 256 sobre unas 296.000 filas con razonamiento en cada fila, incluyendo dialogos de agente simulados contra esquemas de herramientas reales, conocimiento de RRHH, planes de entrevista, redaccion, ranking e instrucciones, usando datos publicos (NVIDIA Nemotron-Agentic-v1, CC BY 4.0; Toucan, Apache-2.0) y modelos profesores de pesos abiertos (Qwen3.8-27B, gpt-oss-120b); (3) una pasada adicional (Sonata 2.1) de 1.075 pasos sobre 87.325 filas (170M tokens) de instruction following con verificadores IFEvalG de open-instruct, con tipos de restriccion de test nunca usados; (4) Sonata 2.2, una pasada de 3.295 pasos sobre 354.133 filas curadas (agente contra 74 herramientas, planificacion, atencion al cliente, documentos).

La version 2.4 anade dos rondas de GRPO de 127 y 105 pasos de optimizador sobre tareas calificadas por programa o modelo juez. La model card incluye una correccion respecto a la etiqueta original v2.4.0 sobre la calibracion del juez g4c; los pesos no cambian y la tarjeta corregida esta en la etiqueta v2.4.0-cardfix. El modo de operacion es thinking first: el modelo razona antes de responder.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta (modo thinking), con presupuesto de pensamiento configurable en el servidor.
- Uso de herramientas (tool calling / function calling): entrenado contra 74 herramientas de plataforma, escribe llamadas como propuestas para aprobacion humana; el formato de llamada es el de Qwen3.5.
- Razonamiento multi-paso y comportamiento de agente en dialogos multi-turno con herramientas.
- Redaccion y revision de texto de RRHH: anuncios de empleo, planes de entrevista, feedback a candidatos, mensajes bajo restricciones de formato y longitud.
- Ranking de candidatos a partir de datos suministrados, con explicacion del orden.
- Respuesta basada en documentos proporcionados en el contexto (grounded QA).
- Seguimiento de instrucciones sobre formato y longitud (entrenado con datos con forma de IFEval e IFBench).
- Capacidades matematicas basicas incluidas en el post-entrenamiento.
- Multilinguee limitado a sueco e ingles.
- Vision: la torre existe en la arquitectura pero no fue entrenada para esta release, por lo que no debe asumirse capacidad visual.

## Casos de uso

- Asistente de conocimiento de RRHH: responde preguntas sobre estatutos laborales suecos y actos de la UE sobre RRHH usando documentos suministrados en el contexto, con hasta 32.768 tokens de ventana para incluir normativa y politicas internas.
- Redaccion de anuncios de empleo bajo restricciones: genera y reescribe ofertas cumpliendo requisitos de longitud, tono y formato, aprovechando el entrenamiento especifico en instruction following con verificadores IFEvalG.
- Planificacion de entrevistas: produce planes con preguntas concretas (por ejemplo, seis preguntas para un jefe de almacen) razonando antes de responder, como muestra el ejemplo de la model card.
- Feedback a candidatos: redacta y revisa comunicaciones sensibles con el candidato, tarea para la que fue entrenado con filas especificas de escritura de RRHH.
- Ranking explicado de candidatos: ordena candidatos a partir de datos estructurados suministrados y justifica el orden; util en paneles de seleccion donde la decision final la toma una persona.
- Agente dentro de software de RRHH con aprobacion humana: propone llamadas a las 74 herramientas de plataforma (por ejemplo, crear una vacante o agendar una entrevista) que un usuario debe aprobar antes de ejecutarse.
- Atencion al cliente interna de RRHH: gestiona conversaciones multi-turno sobre politicas de personal en sueco o ingles, con contexto largo para historiales extensos.
- Extraccion y respuesta sobre CVs y taxonomias: dado que el preentrenamiento continuado uso CVs y taxonomias, puede resumir y consultar estos documentos dentro de la ventana de contexto.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Tasa de exito en familias de tareas de entrenamiento (prompts nuevos) | 61,6% a 68,9% entre la primera y las ultimas tres generaciones de la segunda ronda GRPO | Aproximadamente +7 puntos tras corregir por dificultad; intervalo del 95% de +3,5 a +10,5 |
| Benchmark interno (primera ronda GRPO) | 22 de 50 partes de tarea claramente superiores, 2 claramente inferiores (ranking de candidatos, ~9 puntos), sin cambio claro en el indice HR de seis carriles | El ranking de candidatos no se volvio a medir |
| IFEval | no ejecutado en esta release | No usado para entrenamiento |
| IFBench | no ejecutado en esta release | No usado para entrenamiento |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que dos tercios de los prompts de la segunda ronda GRPO (2.105 de 3.150) pertenecen a un benchmark interno retirado como test para este modelo, por lo que ese benchmark no puede medirlo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB solo para pesos; con cache KV para 32.768 tokens de contexto y overhead de runtime, se recomienda una GPU de 40-80 GB para servicio comodo.
- Build AWQ de 4 bits disponible en repo separado (vega-sonata-2.4-awq), que reduce el peso de pesos a unos 5-6 GB y permite inferencia en GPUs consumer de 12-16 GB, con perdida de calidad no cuantificada en la informacion disponible.
- GPUs recomendadas: A100 80 GB y H100 (usadas en el entrenamiento: 8x A100 80 GB para Sonata 2.1 y 8x H100 para 2.2); para inferencia, una sola A100 80 GB o H100 es suficiente en BF16.
- GPU consumer: en BF16 no cabe comodamente en RTX 4090 (24 GB) con contexto largo; en AWQ 4 bits es viable en RTX 4090, RTX 3090 y similares con contexto reducido.
- Despliegue: transformers (ejemplo oficial con dtype bfloat16 y device_map auto) y vLLM 0.28 o superior (`vllm serve aiqlick-ab/vega-sonata-2.4 --max-model-len 32768`). No se documentan integraciones con llama.cpp, Ollama ni TGI en la informacion disponible.
- Parametros de muestreo recomendados por el autor: temperature 0.6, top_p 0.95, top_k 20.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Vega Sonata 2.4 | 9,4B | 32.768 en servicio (hasta 40.960 en entrenamiento) | Apache-2.0 | RRHH y reclutamiento, sueco e ingles, agente con herramientas | Hugging Face, transformers y vLLM |
| Qwen3.5-9B-Base (modelo base) | ~9B | no disponible en la informacion | Apache-2.0 | Base generalista multilingue | Hugging Face |
| Qwen3.8-27B (profesor citado) | ~27B | no disponible en la informacion | no disponible en la informacion | Generalista, usado como profesor | no disponible en la informacion |
| gpt-oss-120b (profesor citado) | ~120B | no disponible en la informacion | no disponible en la informacion | Generalista de pesos abiertos, usado como profesor | no disponible en la informacion |

No se dispone de comparativas de rendimiento con alternativas especializadas en RRHH en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion incompleta: IFEval e IFBench no se ejecutaron en esta release; el benchmark interno usado en la segunda ronda GRPO fue retirado como test, por lo que no puede medir el modelo.
- El modelo no fue probado para extraccion de datos de entrenamiento (training-data extraction).
- Los modos de fallo del modelo de partida listados en la model card no se volvieron a medir en esta version.
- Riesgo de alucinacion en respuestas de conocimiento de RRHH y en la explicacion de rankings; el modo thinking no elimina este riesgo.
- Identificadores: el modelo copia identificadores largos de resultados de herramientas y a veces se equivoca en alguno; hay que validarlos antes de usarlos.
- Ambito limitado a sueco e ingles; no soporta otros idiomas de forma fiable.
- Fuera de alcance segun el autor: decisiones automatizadas sobre personas, asesoramiento legal o medico, y chat publico sin supervision.
- Las llamadas a herramientas son propuestas que requieren aprobacion humana; no debe desplegarse con ejecucion automatica sin validacion.
- Licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Qwen3.5 (Apache-2.0) y hay una nota sobre modelos profesores en la seccion de datos de entrenamiento de la model card que conviene revisar.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre anuncios de empleo, CVs y normativa sueca, puede heredar sesgos de esos corpus.
- Requiere reservar presupuesto de pensamiento en el servidor; sin el, el modo thinking puede consumir tokens de forma descontrolada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Build AWQ de 4 bits: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset NVIDIA Nemotron-Agentic-v1 (CC BY 4.0): no disponible enlace directo en la informacion
- Dataset Toucan (Apache-2.0): no disponible enlace directo en la informacion
- Verificadores IFEvalG de open-instruct: no disponible enlace directo en la informacion
- vLLM 0.28 o superior: no disponible enlace directo en la informacion
