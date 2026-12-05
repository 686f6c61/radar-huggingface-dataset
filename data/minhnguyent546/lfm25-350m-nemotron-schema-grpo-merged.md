# minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged

## Resumen

`lfm25-350m-nemotron-schema-grpo-merged` es un ajuste fino del modelo base LiquidAI/LFM2.5-350M (354.483.968 parametros reales segun safetensors), desarrollado por el usuario minhnguyent546. El objetivo concreto del ajuste es que el modelo genere JSON que valide contra un esquema JSON Schema proporcionado en el prompt. Para ello se aplico GRPO (Group Relative Policy Optimization) mediante la libreria TRL sobre el dataset nvidia/Nemotron-RL-instruction_following-structured_outputs, y el adaptador LoRA resultante se fusiono en los pesos finales.

El modelo se posiciona como una solucion ligera (350M) para generacion de salida estructurada, una tarea donde los modelos pequenos suelen fallar por falta de adherencia al esquema. La relevancia actual reside en que la generacion de JSON valido es un cuello de botella en pipelines de agentes, tool calling y extraccion de datos, y un modelo de este tamano puede desplegarse en CPU o GPU de consumo con latencia baja.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI, transformer; detalles de atencion/SSM no disponibles en la informacion) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un modelo de la familia LFM2 de LiquidAI. La model card no detalla la arquitectura interna (tipo de atencion, capas, mecanismo hibrido), por lo que ese dato se marca como no disponible. El ajuste se realizo con GRPO mediante TRL, con el adaptador LoRA fusionado en los pesos finales, de modo que el repositorio contiene un modelo denso listo para inferencia estandar con transformers.

El entrenamiento uso el split `train[:1000]` del dataset nvidia/Nemotron-RL-instruction_following-structured_outputs (CC BY 4.0), con 1000 filas cargadas y 537 utilizadas tras el filtrado. El preprocesado tomo el prompt de `responses_create_params.input`, descarto prompts de mas de 6.000 caracteres y filas cuyo esquema usara `$ref` o no fuera un JSON Schema Draft 7 valido. Se aplico una aumentacion determinista basada en indice: en el 40% de las filas se anadio una instruccion para devolver la salida en bloque de codigo, en el 20% se convirtio la tarea en un array de nivel superior con 2-4 objetos y el 40% restante quedo sin cambios. La recompensa combina formato JSON, recuento de campos y validacion contra el esquema.

## Capacidades

- Generacion de texto y salida estructurada: produce JSON que valida contra un JSON Schema dado en el prompt.
- Adherencia a esquemas: entrenado especificamente para respetar campos, tipos y estructura del esquema.
- Soporte de bloque de codigo: puede devolver el JSON en un bloque de codigo cercado cuando se le instruye.
- Tareas de array de nivel superior: capaz de generar arrays con un numero acotado de objetos (2-4) segun el entrenamiento.
- Tool calling / function calling: no se documenta explicitamente, aunque la salida JSON estructurada es compatible con pipelines que lo requieran.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Extraccion de datos estructurados: dado un texto libre y un JSON Schema de destino, el modelo genera el objeto JSON correspondiente, util para poblar bases de datos o APIs a partir de documentos no estructurados.
- Tool calling en agentes: generar los argumentos de una funcion en formato JSON validado por esquema, integrándose en frameworks de agentes que exigen salida parseable.
- Validacion de formularios y APIs: producir payloads que cumplan el contrato de una API REST o GraphQL, reduciendo errores de parseo en produccion.
- Generacion de fixtures y datos de prueba: crear arrays de objetos JSON (2-4 elementos) que respeten un esquema, para tests automatizados o seeds de bases de datos.
- Enriquecimiento de logs y telemetria: transformar registros semiestructurados en JSON conforme a un esquema comun para su ingestion en sistemas de observabilidad.
- Despliegue en el borde o en CPU: al tener 350M de parametros, puede ejecutarse en entornos con recursos limitados donde un modelo mayor no cabe, manteniendo la generacion de JSON valido.
- Preprocesado en pipelines RAG: normalizar la salida de un recuperador o de un LLM mayor a un esquema fijo antes de pasarla a la siguiente etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de recompensa durante el entrenamiento GRPO (sobre prompts de entrenamiento, no evaluacion held-out):

| Metrica | Primeros 10 pasos | Ultimos 10 pasos |
|---|---|---|
| Reward | 1,9949 | 2,8724 |
| Reward std | 1,0717 | 0,7284 |
| JSON format | 0,5856 | 0,9519 |
| Field count | 0,7385 | 0,8632 |
| Schema | 0,52 | 0,7445 |
| Zero-std frac | 0,1 | 0,325 |
| KL | 0,0012 | 0,03 |
| Mean length | 332,516 | 333,728 |
| Clipped | 0,0188 | 0,0062 |

Estos valores reflejan la evolucion del reward durante el entrenamiento, no una evaluacion independiente; la tasa de validacion de esquema final (0,7445) indica que aproximadamente tres de cada cuatro rollouts cumplian el esquema en los ultimos pasos registrados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354M de parametros, en fp16 requiere aproximadamente 0,7 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el peso se reduce a ~0,35 GB y ~0,18 GB respectivamente (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU con llama.cpp/Ollama si se convierte a GGUF (no publicado en el repo).
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI si se sirve en GPU; llama.cpp/Ollama requeriria conversion a GGUF, no incluida.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-nemotron-schema-grpo-merged | 354M | no disponible | JSON Schema via GRPO | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | texto general | lfm1.0 | Hugging Face |
| Modelos especializados en JSON de 1-3B (p. ej. familias Hermes/Nous) | 1-3B | variable | structured output | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada; la comparativa se limita a tamano, enfoque y licencia.

## Limitaciones y advertencias

- Entrenado sobre solo 537 filas efectivas: el ajuste es acotado y puede no generalizar a esquemas muy complejos o dominios alejados del dataset Nemotron.
- Esquemas con `$ref` fueron descartados en el filtrado; el modelo puede fallar ante esquemas que usen referencias.
- La tasa de validacion de esquema en los ultimos pasos registrados es de 0,7445, por lo que una parte de las generaciones puede no validar; conviene validar la salida en produccion.
- No se documentan sesgos conocidos ni composicion del dataset base; el riesgo de alucinacion en campos no presentes en el prompt existe.
- Idiomas soportados no disponibles; el entrenamiento se realizo sobre prompts en ingles del dataset Nemotron, por lo que el rendimiento en castellano es incierto.
- Licencia lfm1.0: es una licencia propia de LiquidAI con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- No hay pesos GGUF publicados, lo que limita el despliegue en CPU/llama.cpp sin conversion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following-structured_outputs
- Licencia lfm1.0: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged/blob/main/LICENSE
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
