# cx-cmu/AgentRoboCritic-Qwen3.8-27B

## Resumen

AgentRoboCritic-Qwen3.8-27B es un modelo multimodal especializado en la evaluacion de acciones de robotica. Desarrollado por cx-cmu (Carnegie Mellon University), parte del modelo base Qwen3.8-27B y se ha ajustado mediante LoRA supervisado para una tarea muy concreta: determinar si una accion de robot ejecutada ha cumplido la intencion local declarada por el agente. El modelo lee la tarea, la intencion, el comando ejecutado y las observaciones de camara alrededor de la accion, y devuelve un juicio estructurado en JSON.

La relevancia de este modelo radica en que aborda un problema practico de los sistemas roboticos basados en agentes: la verificacion automatica del exito de una accion y la identificacion del modo de fallo cuando esta no se cumple. Frente al Qwen3.8-27B sin ajustar (48,75 % de precision global), el ajuste fino eleva la precision global al 67,25 % y la precision de modo de fallo del 29,55 % al 76,52 %, acercandose a las anotaciones historicas de GPT-6 Astra (71,25 % global).

El checkpoint tiene 27.781.427.952 parametros (aproximadamente 27,8 mil millones), se distribuye en formato safetensors con un tamano de repositorio de 55,6 GB y se carga directamente en Transformers mediante la clase `Qwen3_5ForConditionalGeneration`. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), clase Qwen3_5, ajuste LoRA sobre Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, construido sobre Qwen3.8-27B, que procesa entradas de imagen y texto y genera texto. El ajuste se realizo mediante LoRA supervisado con rango 32 y alpha 32, durante dos epocas, con un tamano de lote global de 32 y una tasa de aprendizaje maxima de 5 × 10⁻⁵ con decaimiento coseno. Los pesos publicados fusionan el adaptador final en el modelo base, por lo que el checkpoint es directamente cargable sin necesidad de cargar el adaptador por separado.

El conjunto de entrenamiento consta de 12.844 acciones de robot etiquetadas por GPT-6 Astra, distribuidas en 12 benchmarks de manipulacion, mas 1.548 acciones de validacion. La tarea de entrenamiento es la evaluacion de acciones: dado el contexto de la tarea, la intencion declarada, el comando ejecutado y las imagenes de observacion en orden temporal con su vista de camara, el modelo debe emitir cuatro campos JSON (`intent_success`, `failure_mechanism`, `m1_subcategory`, `failure_reason`). No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Evaluacion de exito de acciones de robot: determina si una accion ejecutada cumplio la intencion local declarada por el agente.
- Clasificacion de modos de fallo: cuando la accion falla, identifica la categoria del fallo y, en el caso de fallos de agarre (M1), el subtipo concreto.
- Explicacion basada en evidencia visual: genera un `failure_reason` que describe la evidencia visible en las observaciones.
- Procesamiento multimodal: interpreta imagenes de camara junto con contexto textual (tarea, intencion, comando).
- Razonamiento multi-paso sobre secuencias de observaciones ordenadas temporalmente.
- Salida estructurada en JSON con cuatro campos definidos, adecuada para integracion en pipelines automatizados.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de vision, audio o modo thinking: solo vision confirmada; el resto no disponible.

## Casos de uso

- Verificacion automatica de acciones en bucles de control robotico: tras cada accion ejecutada por un agente, el critico evalua si se alcanzo la intencion local y, en caso contrario, devuelve el modo de fallo, permitiendo al agente replanificar sin supervision humana.
- Deteccion de fallos de agarre en manipulacion: el campo `m1_subcategory` permite identificar subtipos concretos de fallo de agarre, util para ajustar politicas de grasping o disparar recuperaciones especificas.
- Anotacion y auditoria de datasets de robotica: el modelo puede pre-etiquetar acciones con juicios de exito y modo de fallo, reduciendo el coste de anotacion humana en la construccion de nuevos conjuntos de datos.
- Monitorizacion de flotas de robots en produccion: integrado en un servicio de inferencia, evalua continuamente las acciones registradas con sus imagenes y alerta cuando la tasa de fallos supera umbrales, facilitando el mantenimiento predictivo.
- Investigacion en agentes roboticos: sirve como componente de evaluacion para comparar politicas o agentes de control directo, ya que proporciona una metrica objetiva y reproducible de exito de accion.
- Generacion de explicaciones para operadores humanos: el `failure_reason` describe la evidencia visual del fallo, lo que permite a un operador entender rapidamente por que una accion no funciono sin revisar manualmente las grabaciones.
- Evaluacion de modelos frontier en control de robots: el benchmark asociado (AgentRoboCritic-Bench) y el critico permiten medir la capacidad de agentes de frontera en tareas de control directo.

## Benchmarks y rendimiento

Evaluacion sobre 400 acciones etiquetadas por humanos de episodios reservados. La precision de resultado usa las 400 acciones; la precision de modo de fallo usa las 264 etiquetadas como fallos por humanos; la precision global acredita un juicio de exito correcto o un juicio de fallo con el modo correcto.

| Critico | Precision resultado (%) | Precision modo de fallo (%) | Precision global (%) |
|---|---:|---:|---:|
| GPT-6 Astra (anotaciones historicas) | 79,25 | 80,68 | 71,25 |
| Qwen3.8-27B (zero-shot) | 52,75 | 29,55 | 48,75 |
| AgentRoboCritic-Qwen3.8-27B | 76,50 | 76,52 | 67,25 |

El ajuste fino elevo la precision global de 195/400 a 269/400. El kappa de Cohen frente a las etiquetas humanas subio de 0,219 a 0,432 para resultado y de 0,113 a 0,517 para modo de fallo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 55,6 GB, por lo que en bfloat16 se requiere aproximadamente 56 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 80 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- Cabe en GPU de consumo: no en bfloat16; seria necesario cuantizar a 8 o 4 bits (no se publican versiones cuantizadas en la informacion disponible), lo que podria permitir su despliegue en GPUs de 24-48 GB con perdida de precision no evaluada.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration` y `device_map="auto"`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La evaluacion usa temperatura 0 y un limite de salida de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision global en la tarea (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentRoboCritic-Qwen3.8-27B | 27,8 B | no disponible | 67,25 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (zero-shot) | 27,8 B | no disponible | 48,75 | Apache 2.0 | Hugging Face |
| GPT-6 Astra (anotaciones historicas) | no disponible | no disponible | 71,25 | propietaria | no disponible publicamente |

No se dispone de informacion sobre otros criticos de robotica comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (evaluacion de acciones de robot) y no debe usarse como modelo de proposito general; su rendimiento fuera de ese dominio no esta evaluado.
- La precision global (67,25 %) queda por debajo de las anotaciones historicas de GPT-6 Astra (71,25 %), por lo que no sustituye completamente a la supervision humana en entornos criticos.
- Las etiquetas de entrenamiento proceden de GPT-6 Astra, lo que puede introducir sesgos del anotador en los juicios del modelo.
- Riesgo de alucinacion en el campo `failure_reason`: las explicaciones visuales generadas pueden no corresponder a la evidencia real; se recomienda validacion en produccion.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Longitud de contexto no disponible; la evaluacion usa un limite de salida de 8.192 tokens, pero la ventana de entrada no se especifica.
- La licencia Apache 2.0 permite uso comercial, pero al modificar los pesos del modelo base se deben respetar las condiciones de Qwen3.8-27B.
- El modelo tiene muy pocas descargas y likes en el momento de la ficha (1 descarga, 0 likes), lo que indica poca validacion por parte de la comunidad.
- Requiere hardware de gama alta (aproximadamente 56 GB solo para pesos en bfloat16) para inferencia sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/cx-cmu/AgentRoboCritic-Qwen3.8-27B
- Paper (arXiv): https://arxiv.org/abs/2611.26613
- Pagina del proyecto: https://adu2021.github.io/blog/AgentRoboCritic/
- Codigo de evaluacion (GitHub): https://github.com/cxcscmu/AgentRoboCritic
- Revision del harness de evaluacion: https://github.com/cxcscmu/AgentRoboCritic/tree/d2f2708cabdc8cf9dcddc3a31c856b025d9d68b7
- Dataset de entrenamiento y validacion: https://huggingface.co/datasets/cx-cmu/AgentRoboCritic-Dataset
- Benchmark: https://huggingface.co/datasets/cx-cmu/AgentRoboCritic-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Licencia: https://huggingface.co/cx-cmu/AgentRoboCritic-Qwen3.8-27B/blob/main/LICENSE
- System message de referencia (action_system.txt): https://huggingface.co/cx-cmu/AgentRoboCritic-Qwen3.8-27B/blob/main/action_system.txt
