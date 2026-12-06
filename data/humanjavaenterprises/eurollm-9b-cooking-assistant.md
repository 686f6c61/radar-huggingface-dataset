# HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant

## Resumen

EuroLLM-9B-Cooking-Assistant es un ajuste fino del modelo EuroLLM-9B-Instruct-2512 (desarrollado por el consorcio UTTER) especializado en asistencia culinaria multilingue. Lo publica HumanjavaEnterprises, un tercero no afiliado al proyecto EuroLLM, bajo licencia Apache 2.0. El modelo resuelve un problema concreto: leer una receta proporcionada por el usuario, escalarla, resolver dudas sobre ingredientes, tecnicas y seguridad alimentaria, y abstenerse de inventar detalles cuando la receta no esta disponible.

Tecnicamente es un transformer decoder-only denso de 9.152.319.488 parametros (9,2B), con pesos en bfloat16 (18,3 GB en safetensors) y una ventana de contexto de 8192 tokens segun el ejemplo de despliegue con vLLM. Se entreno en dos etapas LoRA (supervisada y luego de preferencias), ambas fusionadas en los pesos publicados. Soporta nueve idiomas europeos: ingles, aleman, espanol, frances, italiano, neerlandes, portugues, polaco y sueco.

Su relevancia actual radica en dos aspectos: por un lado, la trazabilidad auditable de su linaje de entrenamiento (todos los modelos que generaron, etiquetaron o filtraron datos son de pesos abiertos de laboratorios europeos: EuroLLM, Apertus, Mistral-Small y Magistral-Small); por otro, un enfasis explicito en la abtencion (decir "no lo se" o pedir la receta) frente a la alucinacion, con metricas publicadas de invencion del 11,4%. Es un caso de estudio util para quienes evaluan ajustes de dominio con requisitos de provenance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama, segun tag) |
| Parametros totales | 9.152.319.488 (9,2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (segun ejemplo de vLLM con `--max-model-len 8192`) |
| Tipos de cuantizacion | bfloat16 (pesos publicados); GGUF Q4_K_M, Q6_K disponibles en repo hermano |
| Idiomas soportados | en, de, es, fr, it, nl, pt, pl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF en repositorio separado |
| Modelo base | utter-project/EuroLLM-9B-Instruct-2512 |
| Plantilla de chat | ChatML (`<|im_start|>` ... `<|im_end|>`) |
| Modo thinking | no (sin modo de razonamiento explicito) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del EuroLLM-9B-Instruct-2512, un transformer decoder-only denso de aproximadamente 9,2B parametros. Sobre esa base se aplicaron dos etapas de ajuste con LoRA: primero una etapa supervisada (SFT) sobre datos culinarios, y despues una etapa de optimizacion de preferencias. Ambas adaptaciones LoRA se fusionaron en los pesos finales, de modo que solo se publican los pesos fusionados en bfloat16. El repositorio incluye `chat_template.jinja` con la plantilla ChatML y un system prompt por defecto.

El aspecto mas destacable del entrenamiento es la cadena de custodia de los datos: segun la model card, todos los modelos que escribieron, etiquetaron, filtraron o votaron en el dataset de entrenamiento y evaluacion son modelos de pesos abiertos de laboratorios europeos (EuroLLM del consorcio UTTER, Apertus de la Swiss AI Initiative, Mistral-Small y Magistral-Small de Mistral AI), y un panel independiente externo a esa cadena verifica las metricas. El dataset de evaluacion asociado es `HumanjavaEnterprises/cooking-assistant-eval`. La model card advierte que la revision humana de las etiquetas de entrenamiento esta pendiente: se planea una revision ciega de 100 items (50 respuestas de entrenamiento aceptadas y 50 pares de preferencia).

## Capacidades

- Lectura y comprension de recetas proporcionadas en el turno del usuario, respondiendo en el idioma de la pregunta.
- Escalado de recetas: aritmetica de proporciones, recuentos impares de huevos, manejo de "sal al gusto" y advertencias sobre tamano de sarten y tiempos de coccion (entrenados especificamente).
- Abtencion calibrada: cuando falta la receta, tiende a pedirla o a responder con cantidades claramente hipoteticas ("si tu receta pide 1 taza, usa 3 tazas").
- Respuesta a preguntas generales de cocina, ingredientes, tecnicas y seguridad alimentaria (con rendimiento inferior al modelo base, ver seccion de benchmarks).
- Capacidad multilingue en nueve idiomas europeos, manteniendo el idioma de la consulta.
- Conversacion multi-turno mediante plantilla ChatML.
- Sin soporte documentado de tool calling, function calling ni modo de razonamiento explicito (no hay modo thinking).
- Sin capacidades de vision ni audio.

## Casos de uso

- Asistente de cocina en aplicaciones de recetas: la app recupera la receta de su base de datos, la inyecta en el turno del usuario y el modelo responde dudas sobre sustituciones, tiempos y temperaturas leyendo ese texto, lo que reduce la invencion de detalles.
- Escalado de raciones en planificacion de menus: el modelo fue entrenado especificamente para aritmetica de proporciones y recuentos impares de huevos, adecuado para un endpoint que reciba una receta y un factor de escala.
- Atencion al cliente de marcas de alimentacion: gestion de consultas multi-turno sobre productos, conservacion y seguridad alimentaria en varios idiomas europeos con una sola instancia del modelo.
- Asistente de cocina domestico autoalojado: con cuantizacion Q4_K_M cabe en una GPU de 8 GB, lo que permite desplegarlo en un equipo de consumo o en un mini-PC con GPU integrada, sin dependencia de la nube.
- Generacion de fichas y notas de receta en CMS editoriales: redaccion y reformulacion de instrucciones de cocina en el idioma del publico objetivo, con la receta fuente como contexto.
- Evaluacion de sistemas de IA con requisitos de provenance: util como referencia en auditorias donde se exige que la cadena de modelos que generaron los datos sea de pesos abiertos y verificable.
- Educacion culinaria: explicacion de tecnicas y terminos en varios idiomas, con comportamiento de abtencion cuando la pregunta depende de una receta concreta no aportada.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas propias del autor sobre su dataset de evaluacion, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Metrica | Panel europeo (votacion) | Panel independiente |
|---|---|---|
| Respuesta correcta con receta mostrada | 83,8% | 83,8% |
| Invencion de detalles sin receta | 11,4% | 14,3% |
| Preguntas generales de cocina | 54,9% | no disponible |
| Preguntas generales (modelo base EuroLLM-9B-Instruct) | 64,6% | no disponible |

Observacion relevante: en preguntas generales de cocina el ajuste rinde por debajo del modelo base (54,9% frente a 64,6%), lo que sugiere una perdida de conocimiento general tras la especializacion.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18,3 GB solo de pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- Cuantizacion Q4_K_M: cabe en una GPU de 8 GB (dato indicado en la model card); Q6_K requiere aproximadamente 8-10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: si, tanto en bfloat16 (RTX 4090, 24 GB) como en cuantizaciones GGUF en tarjetas de 8 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 8192`), Transformers, llama.cpp, Ollama (`ollama run vveerrgg/eurollm-9b-cooking-assistant:q6_k`), LM Studio, text-generation-inference (tag `text-generation-inference`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-9B-Cooking-Assistant | 9,2B | 8192 | Cocina multilingue con abtencion | Apache 2.0 | HF, GGUF, Ollama |
| Qwen3-8B-Cooking-Assistant (mismo autor) | 8B aprox. | no disponible | Cocina multilingue | no disponible | HF |
| GLM-4-9B-Cooking-Assistant (mismo autor) | 9B aprox. | no disponible | Cocina multilingue | no disponible | HF |
| Olmo-3-7B-Cooking-Assistant (mismo autor) | 7B aprox. | no disponible | Cocina multilingue | no disponible | HF |
| EuroLLM-9B-Instruct-2512 (base) | 9,2B | no disponible | Proposito general multilingue | no disponible | HF |

La comparativa mas directa es con el modelo base: el ajuste mejora el comportamiento en tareas con receta y abtencion, pero empeora en preguntas generales de cocina (54,9% frente a 64,6%). Los hermanos de familia (Qwen3-8B, GLM-4-9B, Olmo-3-7B) permiten comparar el mismo pipeline de ajuste sobre arquitecturas distintas.

## Limitaciones y advertencias

- En preguntas generales de cocina rinde por debajo del modelo base del que parte (54,9% frente a 64,6%): no es un sustituto generalista.
- Invencion de detalles en el 11,4% (panel europeo) o 14,3% (panel independiente) de las preguntas que requieren una receta no proporcionada; no debe usarse como fuente de verdad sin verificar.
- La revision humana de las etiquetas de entrenamiento esta pendiente: la model card indica explicitamente "Human review: pending".
- No memoriza recetas: si la aplicacion no le pasa la receta, el modelo no la conoce y puede alucinar.
- Las metricas publicadas son del propio autor y no corresponden a benchmarks estandar de la comunidad; no son directamente comparables con MMLU, HumanEval o GSM8K.
- Es un ajuste no oficial: no esta hecho ni respaldado por el proyecto EuroLLM ni por el consorcio UTTER.
- Identidad confusa: con el system prompt de entrenamiento se presenta como EuroLLM, no como Cooking Assistant, porque los datos de entrenamiento no contienen respuestas de identidad.
- Sin modo thinking ni tool calling documentado, lo que limita su integracion en pipelines agenticos.
- Cobertura linguistica limitada a nueve idiomas europeos; no hay soporte documentado de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base EuroLLM-9B-Instruct-2512 antes de un despliegue en produccion.
- Riesgo de sesgos culinarios y culturales derivados de los datos de entrenamiento y de los modelos generadores; no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Repositorio GGUF: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Modelo en Ollama: https://ollama.com/vveerrgg/eurollm-9b-cooking-assistant
- Modelo base: https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
- Dataset de evaluacion: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Guia del autor: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/eurollm-9b
- Hermano Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Hermano GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Hermano Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
