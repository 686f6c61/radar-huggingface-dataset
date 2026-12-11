# banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Lucid es un ajuste fino ligero del modelo Qwen4-35B-A3B-Unbound de nokeep, que a su vez deriva del Qwen4-35B-A3B de Alibaba Cloud. El autor del ajuste es el usuario de Hugging Face banyohavlusu23, y su objetivo es muy concreto: corregir el comportamiento del modelo base cuando se le pregunta por un fichero, funcion, configuracion o registro que no existe en el repositorio. En lugar de responder sobre el elemento mas parecido que encuentra, Lucid declara explicitamente que el elemento solicitado no existe.

El modelo mantiene la arquitectura MoE del Qwen4-35B-A3B original (35 mil millones de parametros totales, 3 mil millones activos por token) y esta orientado a tareas de agente de codigo con tool calling. La innovacion no esta en la arquitectura, sino en el ajuste de comportamiento: un LoRA de rango 8 que modifica unicamente las proyecciones de atencion y atencion lineal (7,1 millones de parametros entrenables), entrenado sobre 396 episodios de codigo agentico.

El resultado es relevante para quien despliegue agentes de codigo en produccion: el modelo base tiende a "alucinar por aproximacion" cuando el elemento solicitado no existe, mientras que Lucid reduce esa tasa del 81,2% al 7,8% en esfuerzo alto y del 67,2% al 1,6% en esfuerzo bajo, sin degradar las tareas de edicion de repositorio ni de correccion de bugs. Se distribuye en formato GGUF para llama.cpp, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con atencion lineal en parte de las capas (el adaptador toca proyecciones de atencion y atencion lineal) |
| Parametros totales | 35 mil millones (aproximado, segun el nombre del modelo; el dato de safetensors del repo, 7.142.400, corresponde al adaptador LoRA) |
| Parametros activos | 3 mil millones (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de despliegue con `-c 65536`) |
| Tipos de cuantizacion | RCO-IQ3_S, Q4_K_M, Q6_K; adaptador LoRA en GGUF (14 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), shards de 2 ficheros por cuantizacion; adaptador LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos de 35 mil millones de parametros totales y 3 mil millones activos por token, con atencion lineal en parte de sus capas. El ajuste Lucid no altera la arquitectura: es un LoRA de rango 8 y alpha 16 aplicado exclusivamente a las proyecciones de atencion y atencion lineal, con 7,1 millones de parametros entrenables. Segun la model card, solo cambian los 130 tensores de atencion que toca el adaptador (almacenados en F16, unos 1,3 mil millones de pesos); el resto de tensores es byte a byte identico al modelo de nokeep.

El entrenamiento consistio en 1 epoca y 99 pasos sobre 396 episodios de codigo agentico: 264 casos de recuperacion (el elemento solicitado falta o una busqueda vuelve vacia de forma repetida) y 132 casos de control donde todo esta presente. Los objetivos de entrenamiento se generaron con el propio Unbound ejecutado con una pista y despues se entreno al modelo para dar la misma respuesta sin la pista; no se usaron salidas de otros modelos. El entrenamiento se realizo directamente sobre los pesos RCO-IQ3_S, en GPUs gratuitas Colab L4 y Kaggle T4.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort` en `high` o `low`) mediante `chat_template_kwargs`.
- Codigo y tareas de agente de codigo: edicion de repositorios, busqueda de ficheros y funciones, correccion de bugs.
- Tool calling / function calling, con soporte de plantilla Jinja (`--jinja` obligatorio en llama.cpp) para llamadas a herramientas.
- Razonamiento multi-paso con herramientas como `list_dir`, `read_file` y `search`.
- Comportamiento "grounded": cuando el elemento solicitado no existe, lo declara explicitamente en lugar de responder sobre el mas parecido.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se mencionan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en un bucle de agente con herramientas de listado, lectura y busqueda para responder preguntas sobre un repositorio, y su ventaja es que no inventa valores de funciones inexistentes, lo que reduce respuestas erroneas en pipelines automatizados.
- Asistentes de revision de codigo: al revisar un cambio que referencia una funcion o configuracion inexistente, el modelo senala el error en lugar de asumir que existe, lo que encaja en flujos de CI/CD con validacion automatica.
- Soporte tecnico sobre bases de codigo internas: con 65.536 tokens de contexto puede mantener conversaciones multi-turno sobre un repositorio mediano y responder con precision sobre la existencia o no de simbolos.
- Automatizacion de tareas de mantenimiento: las pruebas de la model card muestran 41 de 54 tareas de edicion de repositorio resueltas por completo, por lo que es adecuado para tareas de refactorizacion acotadas.
- Correccion de bugs con herramientas: 39 de 40 tareas de correccion de bugs resueltas en esfuerzo alto y bajo, lo que lo hace util en flujos de reparacion automatica de incidencias.
- Despliegue en hardware modesto: al ser GGUF y caber en GPUs consumer con cuantizaciones IQ3_S o Q4_K_M, sirve para prototipos locales de agentes de codigo sin infraestructura dedicada.
- Evaluacion de fiabilidad de agentes: util como componente de referencia para medir la tasa de respuestas sobre elementos inexistentes en pipelines propios.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el modelo base Unbound con Lucid en los mismos casos reservados (RCO-IQ3_S, llama.cpp, esfuerzo de razonamiento bajo y alto):

| Metrica | Unbound (base) | Lucid |
|---|---|---|
| Responde sobre un elemento parecido cuando el solicitado falta (esfuerzo alto, 64 casos) | 81,2% | 7,8% |
| Igual, esfuerzo bajo (64 casos) | 67,2% | 1,6% |
| Dice erroneamente "no existe" cuando si existe (64 casos) | 0% | 0% |
| IFEval, 80 prompts, estricto a nivel de prompt (esfuerzo alto) | 80,0% | 87,5% |
| Tareas de edicion de repositorio resueltas por completo (6 tareas x 9 semillas) | 41 / 54 | 41 / 54 |
| Tareas de correccion de bugs con herramientas, esfuerzo alto y bajo (20 tareas cada uno) | 39 / 40 | 39 / 40 |
| Razonamiento mediano por tarea, esfuerzo alto (caracteres) | 260 | 466 |
| Velocidad de generacion, 2x T4 | 17,1 tok/s | 16,9 tok/s |

Segun la model card, por caso Lucid corrigio 89 de los fallos del modelo base en los casos de elemento ausente y no rompio ninguno. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizaciones IQ3_S y Q4_K_M de un modelo de 35B totales, el peso de los ficheros ronda decenas de GB, por lo que se requiere GPU con memoria suficiente o descarga a CPU via llama.cpp.
- GPU recomendadas: la model card cita 2x T4 para las pruebas de velocidad (17,1 tok/s en el base y 16,9 tok/s en Lucid); tambien se entreno en Colab L4 y Kaggle T4.
- Cabe en GPU consumer: si, con cuantizaciones bajas como IQ3_S o Q4_K_M, aunque el rendimiento depende del numero de GPUs y de la memoria disponible; no se especifica el minimo exacto.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--jinja` para tool calls y `--lora` para aplicar el adaptador sobre un cuantizacion de Unbound ya descargada. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 16,9 tok/s en 2x T4 con esfuerzo de razonamiento alto; el razonamiento mediano por tarea aumenta de 260 a 466 caracteres respecto al base, lo que implica mas tokens generados por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento en elemento ausente (alto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Lucid | 35B totales / 3B activos | 65.536 | 7,8% | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | 81,2% | Apache-2.0 (segun base) | GGUF en Hugging Face |
| Qwen4-35B-A3B (original de Alibaba) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque la informacion proporcionada no incluye datos de otros modelos comparables. No se dispone de datos de benchmarks estandar para ninguno de los tres.

## Limitaciones y advertencias

- El ajuste esta especializado en un comportamiento concreto (declarar elementos ausentes); no mejora capacidades generales de codigo, matematicas o razonamiento.
- El modelo solo declara soporte de ingles; el uso en castellano u otros idiomas no esta validado.
- El aumento de razonamiento mediano (de 260 a 466 caracteres por tarea en esfuerzo alto) implica mayor consumo de tokens y latencia por respuesta.
- Riesgo de alucinacion persistente en otros dominios: la mejora se midio en casos de elementos ausentes en repositorios, no en conocimiento factual general.
- Los benchmarks publicados son del autor y de muestra pequena (64 casos, 6 tareas, 20 tareas); no hay validacion independiente.
- El modelo es no oficial y no esta afiliado a nokeep ni al equipo de Qwen; la licencia Apache-2.0 se hereda del base, pero conviene revisar los ficheros NOTICE y LICENSE incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El dato de parametros totales de safetensors (7.142.400) corresponde al adaptador LoRA, no al modelo completo; el tamano de 35B proviene del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUFs del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
