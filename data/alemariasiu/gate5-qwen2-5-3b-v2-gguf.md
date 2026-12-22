# alemariasiu/gate5-qwen2.5-3b-v2-GGUF

## Resumen

Gate5 Qwen2.5 3B V2 GGUF es un ajuste fino multi-tarea de Qwen2.5-3B-Instruct, desarrollado por el usuario alemariasiu en el marco del proyecto academico Gate5 Travel Agent. El modelo convierte peticiones en lenguaje natural en representaciones estructuradas, clasifica intenciones del usuario, selecciona herramientas MCP y responde preguntas apoyandose en pasajes de viaje suministrados en el prompt. Su proposito es alimentar un agente local de planificacion de viajes.

La arquitectura subyacente es Qwen2 con 3,12 mil millones de parametros. El ajuste se realizo con QLoRA sobre 171 ejemplos supervisados repartidos en cinco tareas, con una longitud de secuencia de entrenamiento de 2048 tokens y un contexto de evaluacion recomendado de 4096 tokens. El resultado se fusiono con el modelo base y se cuantizo a GGUF Q4_K_M (1,93 GB) para inferencia local con llama.cpp.

Su relevancia actual radica en que demuestra un patron de especializacion muy economico (171 ejemplos, QLoRA, Unsloth/TRL) para convertir un modelo de 3B en un componente fiable de salida estructurada dentro de un pipeline de agentes, ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 3,12B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; 4096 tokens recomendados en evaluacion |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (licencia "other", enlazada a la de Qwen2.5-3B-Instruct) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de ajuste | QLoRA, fusionado con el base |
| Framework de entrenamiento | Unsloth y TRL |
| Ejemplos de entrenamiento | 171 |
| Tareas de entrenamiento | 5 |
| Plantilla de chat | Nativa de Qwen2.5 |
| Tamano del repo | 1,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3,12B de parametros. Sobre ese checkpoint se aplico QLoRA supervisado con Unsloth y TRL, con secuencias de 2048 tokens, y posteriormente se fusionaron los adaptadores con el modelo base antes de cuantizar a GGUF Q4_K_M. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales mas alla del SFT.

El dataset de SFT consta de tres ficheros JSONL (56, 70 y 45 ejemplos, total 171) con mensajes system/user/assistant. La distribucion por tarea es: extraccion de peticiones de viaje (44 ejemplos, 25,73%), extraccion de ediciones de itinerario (38, 22,22%), seleccion de herramientas MCP (38, 22,22%), QA aumentado por recuperacion (26, 15,20%) e clasificacion de intencion (25, 14,62%). La version V2 se entreno desde el checkpoint original de Qwen2.5-3B-Instruct, no continuando desde V1, lo que permite comparar ambas versiones contra la misma base.

## Capacidades

- Extraccion de peticiones de viaje en JSON con seis campos: `city`, `days`, `start_date`, `interests`, `pace` y `budget`.
- Extraccion de ediciones de itinerario en JSON con acciones `replace_activity`, `add_activity`, `remove_activity` y `change_pace`, incluyendo campos como `target_day`, `category`, `indoor`, `near_place` y `keep_pinned`.
- Seleccion de herramientas MCP entre un conjunto de descripciones y esquemas suministrados (`search_places`, `get_place_details`, `validate_day`, `search_travel_notes`), con salida `{"tool": null}` cuando no aplica ninguna.
- Clasificacion de intencion en cuatro clases: `new_trip`, `edit_trip`, `guide_question` y `out_of_scope`.
- QA aumentado por recuperacion: responde usando pasajes de viaje incluidos en el prompt y devuelve la cadena `INSUFFICIENT_LOCAL_CONTEXT` cuando la evidencia es insuficiente.
- Salida estructurada en JSON como formato dominante en cuatro de las cinco tareas.
- Conversacion multi-turno con plantilla nativa de Qwen2.5.
- Capacidad multilingue: limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni ejecucion de herramientas (el modelo solo selecciona, no ejecuta).

## Casos de uso

- Front-end de parseo de peticiones de viaje: el modelo recibe texto libre del usuario ("dos dias en Madrid con museos y parques a ritmo relajado") y devuelve un JSON con los seis campos del esquema, listo para alimentar el planificador del agente.
- Clasificador de intencion en un asistente conversacional: enrutar cada mensaje a `new_trip`, `edit_trip`, `guide_question` u `out_of_scope` antes de invocar el modulo correspondiente, evitando llamadas innecesarias a herramientas.
- Seleccion de herramienta en un agente MCP: dado un catalogo de herramientas con esquemas, el modelo elige cual invocar o devuelve `null`; el orquestador ejecuta la herramienta y valida los argumentos.
- Extraccion de ediciones sobre itinerarios existentes: traducir "anade un museo cubierto cerca del Pantheon el dia 1" a una accion `add_activity` con `indoor: true` y `near_place: "Pantheon"`, que la aplicacion aplica respetando actividades fijadas.
- QA sobre notas de viaje en un pipeline RAG: pasar los pasajes recuperados en el prompt y obtener una respuesta anclada a la evidencia, con la senal `INSUFFICIENT_LOCAL_CONTEXT` como indicador de baja cobertura para filtrar o reintentar la recuperacion.
- Prototipado academico de agentes locales: el modelo cabe en un portatil con GPU de consumo y permite iterar sobre el diseno del agente sin coste de API, util en docencia e investigacion.
- Evaluacion comparativa de ajustes finos: al compartir base con V1, sirve como referencia para medir el efecto de ampliar de 56 a 171 ejemplos y de 2 a 5 tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 1,93 GB; con overhead de contexto de 4096 tokens, la huella tipica ronda los 2,5-3,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650 4GB, RTX 3050 6GB, RTX 4060 8GB); tambien en CPU via llama.cpp con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo del repo), Ollama y LM Studio a partir del GGUF; vLLM y TGI no estan documentados para este repo, aunque podrian servir si se dispone de pesos en safetensors (no disponibles aqui).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gate5 Qwen2.5 3B V2 GGUF | 3,12B | 2048 entreno / 4096 evaluacion | SFT multi-tarea para agente de viajes | qwen-research | GGUF en HF |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32K nativo (segun Qwen) | Instrucciones generales | qwen-research | HF, safetensors y GGUF |
| Gate5 Qwen2.5 3B V1 GGUF | 3,12B | no disponible | SFT con 2 tareas y 56 ejemplos | qwen-research | GGUF en HF |
| Llama 3.2 3B Instruct | 3,2B | 128K | Instrucciones generales | Llama 3.2 Community | HF, GGUF y safetensors |

La comparativa relevante es frente al propio Qwen2.5-3B-Instruct: Gate5 V2 sacrifica generalidad para ganar fiabilidad en salidas JSON de cinco tareas concretas con solo 171 ejemplos. Frente a V1, amplia de 2 a 5 tareas y triplica el dataset, pero parte del mismo checkpoint base, por lo que la comparacion es directa. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Dataset muy pequeno (171 ejemplos): el modelo puede sobreajustar a los patrones y vocabulario del dominio de viajes y degradar su comportamiento fuera de las cinco tareas entrenadas.
- El modelo solo selecciona herramientas; no ejecuta herramientas, no resuelve identificadores de lugares ni valida argumentos, tareas que recaen en la aplicacion.
- La senal `INSUFFICIENT_LOCAL_CONTEXT` no esta garantizada: la model card advierte que sigue siendo necesario filtrar la recuperacion y aplicar comprobaciones de grounding a nivel de aplicacion.
- El modelo no aplica las ediciones de itinerario ni preserva actividades fijadas; solo extrae la peticion de edicion.
- Idioma: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Contexto efectivo: entrenado con 2048 tokens y recomendado para 4096; no debe asumirse el contexto nativo de 32K de Qwen2.5-3B-Instruct.
- Licencia qwen-research: restringe el uso comercial; el modelo esta declarado para investigacion academica y evaluacion. Verificar los terminos exactos en el enlace de licencia de Qwen2.5-3B-Instruct antes de cualquier despliegue.
- Riesgo de alucinacion en QA: a pesar del entrenamiento para citar evidencia, la propia model card indica que el comportamiento no es garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes Q5, Q6, Q8 ni FP16 en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alemariasiu/gate5-qwen2.5-3b-v2-GGUF
- Version V1: https://huggingface.co/alemariasiu/gate5-qwen2.5-3b-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
