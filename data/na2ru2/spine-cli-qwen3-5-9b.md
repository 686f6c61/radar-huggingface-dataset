# NA2RU2/spine-cli-qwen3.5-9b

## Resumen

Spine CLI Qwen3.5-9B es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-9B, publicado por el usuario NA2RU2, especializado en convertir peticiones en coreano en comandos de una sola linea para la herramienta de linea de comandos Spine CLI. El modelo cubre ocho generadores y 29 acciones adicionales, incluyendo configuracion de proyectos, desarrollo, herramientas de contrato de ejecucion y flujos de Spine Cloud. Su proposito es actuar como capa de traduccion entre lenguaje natural y la sintaxis exacta de la CLI, evitando salidas obsoletas como los comandos `g route` y `g slice`.

El checkpoint esta distribuido en formato BF16 safetensors, cuenta con 9.653.104.368 parametros reales y se publica bajo licencia Apache 2.0. El entrenamiento se realizo sobre 10.710 ejemplos de comandos en coreano repartidos en 37 acciones, compartiendo el mismo conjunto de datos entre las variantes de 9B y 2B. La model card indica que el modelo debe usarse con el modo de razonamiento desactivado (thinking deshabilitado) y que la salida esperada es unicamente la linea de comando, sin explicaciones ni bloques de codigo.

Es relevante ahora porque demuestra un patron de especializacion muy concreto: adaptar un modelo de 9B a una tarea de dominio estrecho (generacion de comandos CLI) con metricas de exactitud medibles y sin necesidad de un modelo mayor. La evaluacion reportada por el autor sobre 411 peticiones independientes alcanza un 93,3% de comandos exactos en generacion y un 94,6% en el resto de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), ajustada mediante LoRA sobre el modelo base Qwen/Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors (checkpoint principal); GGUF Q8_0 disponible en repositorio separado |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF Q8_0 en repositorio adicional |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5 cuya clase de inferencia es `Qwen3_5ForConditionalGeneration`, lo que sugiere capacidades multimodales de entrada (image-text-to-text segun los tags del repositorio). Sobre esa base se aplico un ajuste fino supervisado mediante LoRA, segun los tags del modelo. El checkpoint publicado es el resultado expandido (pesos fusionados) en BF16 safetensors, con un tamano de repositorio de 38,9 GB.

El conjunto de entrenamiento consta de 10.710 ejemplos de comandos en coreano repartidos en 37 acciones, compartido entre las ejecuciones de 9B y 2B. El dataset publico `NA2RU2/spine-cli-sft-ko` contiene los ejemplos originales de generacion. El JSONL combinado de entrenamiento tiene SHA-256 `f1fb1932f4805deeb8a3f4e4d51f8ece14f43311c41ed7a43f8eabd4cb12ecdc`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La revision del checkpoint fuente es `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

## Capacidades

- Generacion de comandos Spine CLI a partir de peticiones en lenguaje natural en coreano, con salida de una sola linea sin explicaciones.
- Cobertura de ocho generadores y 29 acciones adicionales, incluyendo configuracion de proyectos, desarrollo, herramientas de contrato de ejecucion y flujos de Spine Cloud.
- Seleccion de flags y valores correctos dentro de cada comando.
- Evitacion de comandos obsoletos: la evaluacion reporta cero salidas de `g route` y `g slice` deprecados.
- Uso con modo de razonamiento desactivado (thinking deshabilitado) segun las instrucciones del autor.
- Capacidad multimodal de entrada heredada del modelo base (tag image-text-to-text), aunque la tarea entrenada es exclusivamente de generacion de comandos.
- Soporte de plantilla de chat mediante `apply_chat_template` con `enable_thinking=False`.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo traduce una peticion en coreano como "levanta el servidor de desarrollo con eventos JSONL" en el comando exacto `spine dev --events jsonl`, integrándose en un plugin de shell o en una CLI interactiva.
- Automatizacion de configuracion de proyectos: dado un requerimiento de inicializacion, el modelo emite el comando de setup adecuado entre las 37 acciones entrenadas, reduciendo errores de sintaxis en pipelines de arranque.
- Generacion de comandos en pipelines de CI/CD: al recibir una descripcion de tarea en coreano, produce la linea de comando que se ejecuta en un paso del pipeline, con flags y valores validados por la evaluacion (95,0% de acierto en flags de generacion).
- Migracion de comandos obsoletos: el modelo evita activamente las salidas deprecadas (`g route`, `g slice`), lo que lo hace util para guiar a equipos que actualizan sus flujos a la sintaxis vigente de Spine CLI.
- Soporte a flujos de Spine Cloud: las peticiones relacionadas con despliegue o gestion en la nube se mapean a las acciones correspondientes, segun la cobertura declarada de workflows de Spine Cloud.
- Formacion y documentacion interna: al generar comandos exactos a partir de descripciones en coreano, sirve para producir ejemplos verificables en guias y manuales de la herramienta.
- Interfaz de lenguaje natural para herramientas internas: el patron (SFT de un modelo de 9B sobre un dominio estrecho con metricas de exactitud) es replicable para otras CLIs de la organizacion.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy sobre DGX Spark, con 300 peticiones independientes de generacion y 111 peticiones de otras acciones de CLI.

| Metrica | Resultado |
|---|---:|
| Rol de generacion | 297/300 (99,0%) |
| Flags y valores de generacion | 285/300 (95,0%) |
| Comando exacto de generacion | 280/300 (93,3%) |
| Seleccion de otros comandos | 108/111 (97,3%) |
| Flags y valores de otras acciones | 107/111 (96,4%) |
| Comando exacto de otras acciones | 105/111 (94,6%) |
| Salidas deprecadas `g route` | 0 |
| Salidas deprecadas `g slice` | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos (9.653.104.368 parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para contexto corto.
- VRAM estimada con GGUF Q8_0: aproximadamente 10 GB para pesos, mas overhead; viable en GPUs consumer de 12-16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 4080/4070 Ti Super o superiores para Q8_0.
- Cabe en GPU consumer: si, en RTX 4090 con BF16 y en GPUs de 12-16 GB con la cuantizacion Q8_0.
- Opciones de despliegue: transformers (segun el ejemplo de la model card con `device_map="auto"`), llama.cpp u Ollama para el GGUF Q8_0; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion se realizo en DGX Spark con decodificacion greedy y `max_new_tokens=160`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spine CLI Qwen3.5-9B | 9,65 B | no disponible | Comandos Spine CLI en coreano | Apache 2.0 | Hugging Face (75 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Proposito general multimodal | no disponible en la informacion | Hugging Face |
| Spine CLI Qwen3.5-2B (variante del autor) | ~2 B | no disponible | Misma tarea, mismo dataset de 10.710 ejemplos | Apache 2.0 (presumiblemente) | Hugging Face (referenciada en la model card) |

La comparativa con modelos de proposito general no es directa: este checkpoint esta entrenado para una unica tarea de dominio y no se han publicado resultados en benchmarks estandar que permitan compararlo con otros modelos de 9B en capacidades generales.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para generar comandos Spine CLI en coreano; su uso fuera de ese dominio no esta validado y probablemente degrade su calidad.
- Solo soporta coreano como idioma declarado; peticiones en castellano u otros idiomas no estan cubiertas por el entrenamiento.
- Debe usarse con el modo de razonamiento desactivado; activar thinking puede alterar el formato de salida esperado (una sola linea de comando).
- Riesgo de alucinacion de flags o subcomandos no existentes, aunque la evaluacion reporta un 95,0% de acierto en flags y valores de generacion.
- La evaluacion es interna del autor (411 peticiones), no un benchmark independiente; los porcentajes pueden no generalizar a peticiones fuera de la distribucion del dataset.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la atribucion del modelo base Qwen.
- El repositorio tiene un tamano de 38,9 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- No se dispone de informacion sobre sesgos del modelo base ni sobre la composicion completa del dataset de entrenamiento.
- La fecha de creacion del repositorio (2026-11-23) y la referencia al modelo base Qwen3.5-9B deben verificarse contra las fuentes oficiales, ya que no se dispone de documentacion adicional en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NA2RU2/spine-cli-qwen3.5-9b
- Version GGUF Q8_0: https://huggingface.co/NA2RU2/spine-cli-qwen3.5-9b-GGUF
- Codigo fuente de Spine CLI: https://github.com/NARUBROWN/spine-cli
- Dataset de SFT: https://huggingface.co/datasets/NA2RU2/spine-cli-sft-ko
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Release anterior del checkpoint: https://huggingface.co/NA2RU2/spine-cli-qwen3.5-9b/tree/a10da807c6744366166275d653bf6eed1292ab75
- Resultados por accion: evaluation.md (referenciado en la model card del repositorio)
