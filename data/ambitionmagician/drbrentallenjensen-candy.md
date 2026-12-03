# ambitionmagician/drbrentallenjensen-candy

## Resumen

drbrentallenjensen-candy es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen2.5-1.5B-Instruct, publicado por el autor ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" atribuida a Brent Allen Jensen. El modelo esta especializado en reposteria historica y elaboracion tradicional de caramelos: responde sobre etapas de almibar, temperaturas de trabajo, cristalizacion, estirado y moldeado usando el vocabulario propio de los confiteros de epoca, a partir de textos de dominio publico (principalmente Project Gutenberg).

Se distribuye exclusivamente en formato GGUF (repo de 1,0 GB) y esta pensado para ejecucion local ligera mediante Ollama o llama.cpp. Con 1.543.714.304 parametros, es un modelo pequeno orientado a un nicho muy concreto y no a proposito general.

La relevancia es acotada: sirve como ejemplo de especializacion por dominio sobre un modelo base pequeno y como recurso para aficionados o investigadores interesados en recetarios historicos de confiteria. La model card reporta una mejora medida en un examen cerrado de 50 preguntas (F1 de 0,126 a 0,243 y 37 victorias frente a 9 derrotas en comparacion directa con su modelo base), aunque estos datos no son verificables de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct); ajuste LoRA (q/v, r8, alpha 16, router congelado) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (el modelo base Qwen2.5-1.5B-Instruct no es MoE; la model card menciona "Granite 3.1 1B class (MoE)", dato en conflicto con el modelo base declarado) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos GGUF; no se detallan los niveles Q4, Q5, Q8, etc.) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros, y se ajusta mediante LoRA sobre las proyecciones de atencion q y v con rango 8 y alpha 16, manteniendo congelado el router. La model card describe el modelo base como "Granite 3.1 1B class (MoE)", lo que contradice el campo base_model del repositorio (Qwen2.5-1.5B-Instruct) y el recuento real de parametros; conviene tratar esa afirmacion con cautela.

El entrenamiento utiliza exclusivamente textos de confiteria de dominio publico, en su mayoria procedentes de Project Gutenberg, y la model card indica que se reservo el ultimo 15 % de cada libro de origen antes de empezar el entrenamiento para construir un examen sellado de 50 preguntas. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles sobre tecnicas tradicionales de confiteria.
- Respuesta sobre etapas de almibar con su nomenclatura historica, temperaturas de coccion, cristalizacion, estirado y moldeado.
- Recuperacion de vocabulario y terminologia de recetarios periodicos.
- Uso de recetas historicas de dominio publico como base de conocimiento.
- Conversacion multi-turno basica (capacidad heredada del modelo instruct de origen).
- No se documentan capacidades de tool calling, function calling, razonamiento agente, vision ni audio.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Consulta de recetas historicas de caramelos: el modelo puede explicar el procedimiento de una receta de epoca y aclarar terminos como las etapas de almibar por su nombre tradicional, lo que resulta util para divulgacion historica y recreacion.
- Recreacion de confiteria tradicional: un aficionado puede pedir la traduccion de una receta antigua a pasos y temperaturas de trabajo comprensibles, apoyandose en el vocabulario del corpus de entrenamiento.
- Documentacion y catalogacion de archivos: ayuda a normalizar y describir recetarios de dominio publico, sugiriendo equivalentes entre la terminologia antigua y la moderna.
- Material didactico para talleres de reposteria historica: genera descripciones de procesos (cristalizacion, estirado, moldeado) para guiones de clase o fichas de taller.
- Prototipado de asistentes de nicho: sirve como ejemplo de especializacion LoRA de bajo coste sobre un modelo de 1,5B, desplegable en local con Ollama para experimentar con dominios muy acotados.
- Investigacion sobre ajuste fino de dominio: util como caso de estudio de evaluacion con examen sellado y comparacion frente al modelo base, replicable en otros corpus de dominio publico.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Modelo ajustado |
|---|---|---|
| F1 en examen sellado (50 preguntas) | 0,126 | 0,243 |
| Comparacion directa (victorias/derrotas/empates) | 9 victorias | 37 victorias, 9 derrotas, 4 empates |

Estos resultados proceden unicamente de la model card del autor y no se han verificado de forma independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantizacion de 4 bits y en torno a 3 GB en FP16, segun el tamano de 1,5B parametros; el nivel de cuantizacion exacto del repo no se detalla.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4060, GTX 1660, entre otras).
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp y otros runtimes compatibles con GGUF; los endpoints estandar de Hugging Face tambien lo admiten segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-candy | 1,54B | no disponible | Confiteria historica | apache-2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible | Proposito general | apache-2.0 | safetensors, GGUF |
| drbrentallenjensen-chocolate | no disponible | no disponible | Chocolate (misma linea Deep Archives) | no disponible | no disponible |
| drbrentallenjensen-old-recipes | no disponible | no disponible | Recetas antiguas (misma linea) | no disponible | no disponible |

La comparativa con modelos de proposito general de tamano similar (por ejemplo, Llama 3.2 1B Instruct o Gemma 2 2B) no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo alto de alucinacion fuera del dominio de confiteria historica: al ser un ajuste de nicho sobre un modelo de 1,5B, su conocimiento general es limitado.
- La model card contiene una contradiccion sobre la arquitectura del modelo base ("Granite 3.1 1B class (MoE)" frente a Qwen2.5-1.5B-Instruct); conviene verificar el comportamiento real antes de usarlo en produccion.
- Los resultados de evaluacion son autodeclarados por el autor y no han sido replicados de forma independiente.
- No se documentan mitigaciones de sesgos; los textos historicos de dominio publico pueden contener terminologia y perspectivas de epoca desactualizadas.
- La licencia apache-2.0 permite uso comercial, pero el contenido generado debe revisarse por posibles inexactitudes en recetas y temperaturas, que pueden ser peligrosas en contextos de manipulacion de azucar caliente.
- No hay informacion sobre cuantizaciones disponibles, contexto maximo efectivo ni soporte de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-candy
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Project Gutenberg (fuente de los textos de dominio publico): https://www.gutenberg.org
- Repositorio de Ollama: https://ollama.com
