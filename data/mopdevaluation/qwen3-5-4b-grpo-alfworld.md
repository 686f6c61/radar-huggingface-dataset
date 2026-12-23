# mopdEvaluation/Qwen3.5-4B-GRPO-ALFWorld

## Resumen

Qwen3.5-4B-GRPO-ALFWorld es un modelo especializado de 4.000 millones de parametros derivado de Qwen/Qwen3.5-4B mediante ajuste fino con Group Relative Policy Optimization (GRPO). Lo desarrolla el grupo mopdEvaluation como parte de MOPD-Bench, un banco de evaluacion centrado en destilacion on-policy multi-profesor para consolidar capacidades practicas en un unico estudiante.

El modelo actua como profesor especializado en ALFWorld, un entorno de juegos de texto encarnados (embodied text games) que exige razonamiento multi-turno de hasta 50 turnos. Se entreno sobre 3.553 partidas de ALFWorld y se evalua sobre 140 partidas valid_seen repartidas en 6 categorias de subtarea. Su relevancia radica en que forma parte de un conjunto de 18 profesores GRPO (3 escalas por 6 dominios) que sirven para destilar conocimiento especializado hacia un estudiante Qwen3.5-4B unico.

El checkpoint se distribuye en formato Safetensors estandar de Hugging Face, con licencia Apache 2.0, y puede cargarse directamente con transformers o vLLM. Su proposito principal no es el uso generalista, sino servir como pieza de investigacion en pipelines de destilacion y como referencia de agente especializado en tareas encarnadas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4B (segun nombre del modelo; recuento de parametros sin verificar en la ficha de HF) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el dominio ALFWorld opera hasta 50 turnos por episodio) |
| Tipos de cuantizacion | no disponible (checkpoint en Safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion) |
| Idiomas soportados | no disponible (la ficha de HF no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de entrenamiento | GRPO (Group Relative Policy Optimization) |
| Dominio objetivo | ALFWorld (juegos de texto encarnados, hasta 50 turnos) |
| Dataset de entrenamiento | ALFWorld, 3.553 partidas |
| Benchmark in-domain | ALFWorld, 140 partidas valid_seen en 6 categorias |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino con GRPO, un algoritmo de optimizacion por politica que utiliza recompensas de grupo para guiar el aprendizaje por refuerzo sin necesidad de un modelo critico separado. El entrenamiento se realiza especificamente sobre el dominio ALFWorld, con 3.553 partidas de juegos de texto encarnados que requieren planificacion y ejecucion de acciones a lo largo de hasta 50 turnos.

La innovacion tecnica principal no reside en la arquitectura base, sino en el papel del checkpoint dentro de MOPD-Bench: se trata de un profesor congelado especializado en ALFWorld que se emplea para consolidar, mediante destilacion on-policy multi-profesor, las capacidades de 6 profesores de dominio distintos en un unico estudiante Qwen3.5-4B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de las 3.553 partidas de ALFWorld, ni sobre el uso de RLHF o DPO adicionales.

## Capacidades

- Razonamiento multi-turno en entornos de texto encarnados: gestiona episodios de hasta 50 turnos con acciones y observaciones sucesivas.
- Planificacion de subtareas en ALFWorld: el benchmark in-domain cubre 6 categorias de subtarea (por ejemplo, localizar y manipular objetos en habitaciones simuladas).
- Generacion de texto conversacional y de instrucciones, heredada del modelo base Qwen3.5-4B.
- Soporte de agentes y razonamiento multi-paso, orientado especificamente a tareas encarnadas de texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la informacion; el modelo esta orientado a acciones de entorno mas que a APIs externas.
- Capacidades de vision o audio: la ficha de HF incluye el tag image-text-to-text, pero la model card no describe capacidades multimodales especificas de este checkpoint.

## Casos de uso

- Investigacion en destilacion multi-profesor: el checkpoint sirve como profesor congelado en pipelines de MOPD-Bench para consolidar capacidades de dominio en un estudiante Qwen3.5-4B unico, permitiendo reproducir los experimentos del paper arXiv:2612.36522.
- Evaluacion de agentes en entornos encarnados de texto: se puede ejecutar sobre las 140 partidas valid_seen de ALFWorld para medir la tasa de exito del agente en 6 categorias de subtarea y comparar con otros profesores o estudiantes.
- Desarrollo de agentes para simulacion domestica: el modelo aprende a interpretar observaciones textuales de habitaciones y objetos, y a emitir acciones (ir, coger, usar, etc.) en secuencias largas, lo que lo hace adecuado para prototipos de asistentes en entornos simulados.
- Generacion de datos de entrenamiento para destilacion: al ser un profesor especializado, puede generar trayectorias de alta calidad en ALFWorld que luego se usan para entrenar modelos mas pequenos o estudiantes generalistas.
- Baseline en benchmarks de agentes: sirve como referencia de rendimiento para comparar metodos de RL o de destilacion en tareas de juegos de texto encarnados.
- Estudio de consolidacion de capacidades: permite analizar como un profesor de dominio unico contribuye, junto a otros 5 profesores (math, code, instruction following, WebShop, SearchQA), a un estudiante que debe retener multiples habilidades sin olvido catastrofico.
- Experimentos de RL con GRPO: el checkpoint y su receta sirven de punto de partida para reproducir ajustes GRPO en otros dominios de agentes de texto.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que el modelo se evalua sobre ALFWorld (140 partidas valid_seen en 6 categorias) mediante el script `eval_gpu.sh` del repositorio MOPD-Bench, pero no incluye cifras de tasa de exito ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Como referencia general para un modelo de 4B en Safetensors (fp16/bf16), se suele requerir del orden de 8-10 GB de VRAM, pero este dato no esta confirmado en la ficha.
- GPU recomendadas: no disponibles en la informacion. El script de evaluacion del repositorio MOPD-Bench usa `GPU_ID=0,1,2,3,4,5,6,7`, lo que sugiere despliegue multi-GPU para evaluacion, aunque no se especifica el modelo de GPU.
- Cabe en GPU consumer: no confirmado en la informacion; por tamano de parametros (4B) es plausible en GPUs consumer de gama alta, pero no hay dato oficial.
- Opciones de despliegue: transformers y vLLM, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-ALFWorld | 4B | ALFWorld (agente encarnado, hasta 50 turnos) | no disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-ALFWorld | 2B | ALFWorld | no disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-ALFWorld | 9B | ALFWorld | no disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-4B (base) | 4B | Generalista | no disponible | Apache 2.0 | Hugging Face (Qwen) |

La comparativa mas directa es con los otros dos profesores ALFWorld de la misma suite (2B y 9B) y con el modelo base Qwen3.5-4B sin ajuste GRPO. No se dispone de datos de rendimiento numerico para establecer diferencias cuantitativas entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado exclusivamente para ALFWorld; su rendimiento en tareas generales puede degradarse respecto al modelo base Qwen3.5-4B.
- Riesgo de alucinacion en entornos fuera de dominio: al ser un profesor de dominio, puede generar acciones o razonamientos inconsistentes cuando se le presenta un entorno distinto a ALFWorld.
- Sin datos de benchmarks publicados: no hay cifras oficiales de tasa de exito en la ficha, por lo que no se puede verificar su rendimiento real sin ejecutar la evaluacion.
- Idiomas no especificados: la ficha de HF no lista idiomas soportados; no se garantiza cobertura multilingue.
- Contexto no especificado: no se indica la longitud de contexto del modelo; el limite de 50 turnos es del entorno ALFWorld, no del contexto del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-4B y hereda sus condiciones; conviene revisar la licencia del modelo base.
- Uso en produccion: el checkpoint esta pensado como artefacto de investigacion y profesor de destilacion, no como modelo de produccion generalista; su uso en produccion requeriria validacion adicional.
- Recuento de parametros sin verificar: la ficha de HF advierte que el recuento de parametros no esta verificado, por lo que el tamano de 4B se basa en el nombre del modelo y no en una medicion oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
