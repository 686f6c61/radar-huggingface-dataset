# ibm-granite/granite-switch-4.1-30b

## Resumen

Granite Switch 4.1 30B es un modelo de lenguaje conversacional desarrollado por IBM (familia ibm-granite) que envuelve al modelo base Granite 4.1 30B (30.000 millones de parametros, 128K de contexto) junto con un conjunto de adaptadores especializados y un modelo de reconocimiento automatico del habla integrado. La idea central es que el usuario ejecuta un unico modelo y, segun la tarea, invoca uno de los siete adaptadores disponibles (decision, seguridad, y cinco asistentes de RAG) sin cargar modelos separados.

La revision 4.1.2, publicada el 17 de diciembre de 2026, anade el kit completo de RAG: answerability, query clarification, query rewrite, citations y hallucination detection, ademas de un nuevo adaptador de decision que mejora notablemente el Decision Index (66,1 frente a 51,3 en el 30B anterior). Tambien incorpora el modelo de voz Granite Speech 5.0 TurboCTC dentro del checkpoint, con soporte para siete idiomas.

Es relevante porque propone una arquitectura de "modelo con interruptores": un unico despliegue en vLLM o Transformers sirve tanto para chat general como para subtareas especializadas de seguridad y recuperacion aumentada, reduciendo la huella de infraestructura frente a mantener varios modelos dedicados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Granite 4.1 30B) con adaptadores aLoRA/LoRA conmutables y modelo de voz integrado |
| Parametros totales | 30.000 millones (base); adaptadores y modelo de voz adicionales no cuantificados en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K en el modelo base; el ejemplo de despliegue en una GPU de 80 GB limita a 32.768 tokens con `--max-model-len` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Entrada de voz en 7 idiomas: ingles, frances, aleman, espanol, portugues, italiano y japones; idiomas de texto no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 186,5 GB |

## Arquitectura y entrenamiento

Granite Switch 4.1 30B se construye sobre Granite 4.1 30B, un transformer de 30.000 millones de parametros con 128K de ventana de contexto. Sobre esa base se anaden siete adaptadores conmutables: `decision`, `guardian-core`, `answerability`, `query_clarification`, `query_rewrite`, `citations` y `hallucination_detection`. Los cinco primeros son aLoRA (adaptadores que se activan solo para su propia respuesta, reutilizando el trabajo previo de la conversacion y respondiendo mas rapido) y los dos ultimos son LoRA clasicos, activos durante todo el prompt.

El modulo de voz es Granite Speech 5.0 TurboCTC, un modelo speech-to-text de 470 millones de parametros que transcribe el audio a texto antes de que el modelo lo procese; en la revision 4.1.2 viene incluido en el checkpoint, por lo que no requiere descargas adicionales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirrnero en formato chat compatible con la API de OpenAI.
- Conmutacion de adaptadores por peticion mediante `chat_template_kwargs` con el campo `adapter_name`, sin escribir tokens especiales.
- Decision con opciones etiquetadas y probabilidad por opcion, accesible tambien via el endpoint `/v1/systemone` de vLLM 0.32 sin construir prompts manualmente.
- Moderacion de seguridad (`guardian-core`): detecta dano, jailbreaks, blasfemias, violencia, contenido sexual, sesgo social y comportamiento no etico.
- Herramientas de RAG: evaluacion de si los documentos pueden responder la pregunta (`answerability`), deteccion de preguntas vagas y sugerencia de aclaracion (`query_clarification`), reescritura de preguntas de seguimiento a preguntas autonomas (`query_rewrite`), atribucion de citas por frase (`citations`) y deteccion de alucinaciones frase a frase (`hallucination_detection`).
- Entrada de audio con transcripcion automatica en siete idiomas.
- No se mencionan en la informacion disponible capacidades de vision, tool calling general ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, y el adaptador `guardian-core` filtra peticiones maliciosas o contenido sensible antes de responder al usuario.
- Clasificacion y enrutado de tickets: con el adaptador `decision` o el endpoint `/v1/systemone`, se envian preguntas de opcion multiple (por ejemplo, que equipo debe atender un ticket) y se obtiene una probabilidad por opcion, integrable en un sistema de triaje sin construir prompts a mano.
- Pipelines de RAG con control de calidad: `answerability` descarta preguntas que los documentos no pueden responder, `query_rewrite` convierte seguimientos en preguntas autonomas y `citations`/`hallucination_detection` verifican cada frase de la respuesta contra las fuentes.
- Moderacion de contenido en plataformas: `guardian-core` actua como filtro de seguridad en linea para mensajes de usuario, con respuestas cortas (por ejemplo, `{"score": "yes"}`) de bajo coste.
- Asistentes de voz: el modelo integra Granite Speech 5.0 TurboCTC para transcribir audio en espanol, ingles, frances, aleman, portugues, italiano o japones y continuar la conversacion en texto dentro del mismo despliegue.
- Despliegue unificado en produccion: un unico servidor vLLM con el modelo y sus adaptadores sustituye a varios modelos especializados (moderador, clasificador, reescritor de consultas), simplificando la infraestructura y el mantenimiento.
- Revision de respuestas generadas por otros modelos: `hallucination_detection` y `citations` permiten auditar frases de una respuesta frente a un corpus documental, util en flujos de cumplimiento normativo.

## Benchmarks y rendimiento

| Metrica | Granite Switch 4.1.2 30B | Granite Switch 4.1.2 8B |
|---|---|---|
| Decision Index | 66,1 | 61,9 |
| Decision Index (revision anterior, 4.1.1) | 51,3 | 46,7 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 186,5 GB en safetensors; con `--max-model-len 32768` el modelo cabe en una unica GPU de 80 GB segun la documentacion oficial. Para contextos mayores (hasta 128K) se recomienda repartir con `--tensor-parallel-size` en varias GPU.
- GPU recomendadas: GPU de 80 GB (A100 80GB, H100 80GB) para un despliegue en una sola tarjeta; configuraciones multi-GPU para contexto completo.
- GPU de consumo: no se indica soporte en GPU de consumo en la informacion disponible; 30.000 millones de parametros en precision completa no caben en tarjetas de 24 GB sin cuantizacion, y no se documentan formatos cuantizados.
- Opciones de despliegue: vLLM (con el paquete `granite-switch>=0.1.2` y extras `vllm,audio`) y Hugging Face Transformers; el ejemplo oficial usa `vllm serve ibm-granite/granite-switch-4.1-30b --max-model-len 32768`. Tambien se menciona el endpoint `/v1/systemone` en vLLM 0.32.
- Latencia y throughput: no disponibles. La documentacion indica que los adaptadores aLoRA responden mas rapido que los LoRA porque reutilizan el trabajo previo de la conversacion, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptadores / especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Switch 4.1 30B | 30.000 M | 128K | 7 adaptadores (decision, seguridad, RAG) + voz en 7 idiomas | Apache 2.0 | Hugging Face (ibm-granite) |
| Granite Switch 4.1 8B | 8.000 M | no disponible | Mismos adaptadores; Decision Index 61,9 | Apache 2.0 | Hugging Face (ibm-granite) |
| Granite 4.1 30B | 30.000 M | 128K | Modelo base sin adaptadores | Apache 2.0 | Hugging Face (ibm-granite) |

No se dispone en la informacion proporcionada de comparativas con modelos de otros proveedores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el adaptador `guardian-core` esta disenado para detectar sesgo social, pero no se detalla su cobertura.
- Riesgo de alucinacion: el propio modelo incluye un adaptador `hallucination_detection` para mitigarlo, lo que sugiere que el riesgo existe y conviene verificar respuestas en contextos criticos.
- Contexto e idioma: el ejemplo de despliegue en una GPU de 80 GB limita a 32.768 tokens, muy por debajo de los 128K del modelo base; los idiomas de texto no estan detallados y la voz solo cubre siete idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes integrados (modelo de voz Granite Speech 5.0 TurboCTC) antes de distribuirlos.
- Dependencias de despliegue: requiere `granite-switch>=0.1.2` y vLLM 0.32 para el endpoint `/v1/systemone`; el uso de adaptadores depende de `chat_template_kwargs`, por lo que clientes que no soporten ese campo no podran invocarlos.
- Cambios entre revisiones: la revision 4.1.2 modifica el prompt del adaptador `decision` respecto a 4.1.1, por lo que prompts antiguos deben actualizarse.
- El recuento de parametros de la model card no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-switch-4.1-30b
- Blog de lanzamiento: https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2
- Modelo base Granite 4.1 30B: https://huggingface.co/ibm-granite/granite-4.1-30b
- Variante 8B: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Modelo de voz Granite Speech 5.0 TurboCTC: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Repositorio granite-switch: https://github.com/generative-computing/granite-switch
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
