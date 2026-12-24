# mycel-ai/Ark-1-8B

## Resumen

Ark-1-8B es un modelo compacto especializado desarrollado por mycel-ai como el componente de lenguaje dentro de un agente de investigacion de financiacion (ResearchArk). A partir de una peticion sobre financiacion de investigacion o innovacion, el modelo llama a las herramientas de busqueda y registro del agente, lee los resultados y responde con listas cortas, comparativas y briefings con fuentes citadas, en ingles o aleman.

Se trata de un fine-tuning del modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 (8.918.026.240 parametros de pesos completos registrados en el Hub), con arquitectura Mistral3 y capacidad image-text-to-text, distribuido bajo licencia Apache-2.0. Es el primer modelo de la serie Ark de ResearchArk y esta disenado especificamente para el bucle del agente: llamada a once herramientas de investigacion de financiacion en el formato nativo del modelo base, peticiones de aclaracion cuando falta un dato critico, rechazo de peticiones fuera de alcance y citacion de los registros utilizados.

Su relevancia radica en que demuestra que un modelo de menos de 9.000 millones de parametros, ejecutable en una sola GPU NVIDIA H100 con vLLM, puede superar ampliamente a su base sin ajustar en tareas de agente especializadas. Segun la model card, en una revision humana ciega de 44 peticiones obtuvo credito en 38 frente a 22 necesarias, y en 100 tareas no vistas alcanzo una puntuacion de respuesta de 98,92 frente a 18,62 del modelo base. No obstante, es un especialista y no un asistente general: su comportamiento fuera del arnes y del conjunto fijo de herramientas con el que fue entrenado no ha sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer, pipeline image-text-to-text) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; el modelo base es BF16) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ark-1-8B parte del modelo Mistral3 mistralai/Ministral-3-8B-Instruct-2512-BF16 mediante fine-tuning, segun la relacion `base_model_relation: finetune` declarada en la model card. El pipeline declarado es image-text-to-text, lo que indica que la arquitectura hereda la capacidad multimodal del modelo base, aunque la documentacion publicada se centra en su uso como modelo de lenguaje dentro de un agente textual. El tag `merged` sugiere que los pesos finales se obtuvieron fusionando adaptadores, aunque no se detalla el metodo de fusion.

El entrenamiento se orienta a un contrato concreto de agente: llamadas a once herramientas de investigacion de financiacion en el formato nativo del modelo base, solicitud de aclaraciones focalizadas cuando falta un dato que cambiaria la respuesta, rechazo de peticiones fuera de su ambito y citacion de los registros consultados. Los datos de entrenamiento son peticiones sinteticas ejecutadas a traves de una copia congelada del arnes ResearchArk Agent, segun se describe en la seccion de resultados. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el modelo "solo lee e informa": nunca envia solicitudes, contacta con autoridades ni edita datos.

## Capacidades

- Generacion de texto conversacional en ingles y aleman.
- Orquestacion de agente con llamadas a once herramientas de investigacion de financiacion (tool calling y function calling) en el formato nativo del modelo base.
- Razonamiento en varios pasos dentro del bucle del agente: buscar, leer los resultados de las herramientas y sintetizar la respuesta.
- Busqueda y elaboracion de listas cortas de oportunidades de financiacion con fuentes.
- Evaluacion y comparativa de oportunidades de financiacion, separando criterios registrados de ajuste inferido.
- Redaccion de briefings estructurados con ocho secciones fijas, incluyendo fuentes, actualidad de los datos, incertidumbre y siguientes pasos.
- Solicitud de aclaracion focalizada cuando la falta de un dato impediria una respuesta correcta.
- Rechazo explicito de peticiones fuera de su ambito.
- Citacion de los registros utilizados como fuentes.
- Pipeline image-text-to-text heredado del modelo base (entrada de imagen y texto); no se detalla en la model card su uso en el agente.
- No dispone de modo de razonamiento extendido documentado ni de capacidades de audio.

## Casos de uso

- Equipos que construyen agentes de investigacion de financiacion: Ark-1-8B se puede integrar como el modelo de lenguaje del agente, adaptar a un arnes propio y evaluar con las herramientas propias del equipo. Su entrenamiento con el formato nativo del modelo base y su tamano compacto facilitan la experimentacion en una sola GPU.
- Oficinas de investigacion universitaria: el modelo puede gestionar peticiones como "encuentra convocatorias vigentes de innovacion en energia con plazo abierto y presupuesto superior a X", devolviendo una lista corta con fuentes y sugerencias de seguimiento, en ingles o aleman, con despliegue autoalojado.
- Consultoras de innovacion: para comparar oportunidades de financiacion concretas y generar una tabla comparativa con veredicto, manteniendo separados los criterios registrados de la valoracion inferida, lo que reduce el riesgo de confundir requisitos oficiales con estimaciones.
- Redaccion de briefings para toma de decisiones: el modelo produce briefings estructurados en ocho secciones fijas con fuentes, fecha de actualidad de los datos, incertidumbre y proximos pasos, adecuados para reuniones de comite de financiacion.
- Atencion y soporte en consultas de financiacion en bilingue ingles-aleman: el modelo detecta cuando falta un dato critico (por ejemplo, el pais de la entidad solicitante) y pide una aclaracion focalizada en lugar de asumir valores.
- Investigacion sobre modelos de agente especializados: sirve como ejemplo documentado de fine-tuning de un modelo compacto para un contrato fijo de herramientas, con evaluacion ciega y comparativa contra el modelo base, util para academicos que estudian el ajuste de LLM para agentes.
- Filtrado de peticiones fuera de ambito: el modelo declina explicitamente solicitudes que no son de investigacion de financiacion, lo que permite usarlo como primera barrera en un pipeline de triaje de consultas.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron con peticiones sinteticas ejecutadas a traves de una copia congelada del ResearchArk Agent, el arnes para el que se entreno el modelo.

Revision humana ciega (44 peticiones en ingles y aleman, dos revisores del equipo del proyecto, frente al modelo base sin ajustar):

| Criterio | Ark-1-8B | Base sin ajustar |
|---|---|---|
| Peticiones con credito | 38 de 44 (22 necesarias) | no se indica |
| Comparaciones por pares ganadas | 31 de 35 | no se indica |
| Respuestas juzgadas en solitario aceptadas | 7 de 9 (donde la base no respondio) | no se indica |
| Fallos criticos senalados | 5 | 20 |

Desglose por caso de uso (peticiones que cumplen criterios):

| Caso de uso | Credito | Empates | Derrotas | Sin credito |
|---|---:|---:|---:|---:|
| Buscar y elaborar lista corta | 7 | 0 | 1 | 4 |
| Evaluar y comparar | 19 | 0 | 1 | 0 |
| Briefing con fuentes | 12 | 0 | 0 | 0 |
| Total | 38 | 0 | 2 | 4 |

100 tareas no vistas (mismas plantillas, base de datos congelada nueva, todos los modelos ejecutados el mismo dia):

| Modelo | Puntuacion de respuesta | Filtro factual | Fallos criticos | Sin respuesta |
|---|---:|---:|---:|---:|
| Ark-1-8B (este modelo) | 98,92 | 87,92 | 1 | 0 |
| Ronda 4 a 30k, candidato posterior | 98,46 | 88,15 | 1 | 0 |
| RC1, primer candidato | 93,92 | 82,15 | 6 | 0 |
| Ronda 1, intermedio | no disponible | no disponible | no disponible | no disponible |
| Base sin ajustar | 18,62 | no disponible | 75 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden a evaluaciones propias del arnes y no son comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 8,918 mil millones de parametros y pesos BF16, el peso completo ocupa aproximadamente 17,8 GB, coherente con un repositorio de 17,9 GB. En cuantizacion de 8 bits se estima en torno a 9 GB y en 4 bits en torno a 5 GB (estimaciones calculadas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: la model card indica que el modelo se ejecuta en una sola NVIDIA H100 con vLLM. El modelo base es une Mistral3 de 8B, por lo que en BF16 cabe en GPU de 24-40 GB (por ejemplo A100 40 GB o RTX 4090 con holgura limitada).
- Cabe en GPU de consumo: no se documenta; por tamano, cabria en GPU de consumo de 24 GB (RTX 3090, RTX 4090) en BF16 con margen ajustado o en cuantizacion int8/int4, aunque el autor no lo ha verificado.
- Opciones de despliegue: la model card cita vLLM y la URL incluye `endpoints_compatible` (compatible con Inference Endpoints del Hub). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ark-1-8B | 8,918 mil millones | no disponible | 98,92 en 100 tareas propias; 38/44 en revision ciega | Apache-2.0 | Hugging Face (mycel-ai/Ark-1-8B) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | ~8 mil millones | no disponible | 18,62 en 100 tareas propias (mismo arnes) | no disponible en la informacion proporcionada | Hugging Face |
| RC1 (candidato intermedio de Ark-1) | 8,918 mil millones (mismo linaje) | no disponible | 93,92 en 100 tareas propias; 6 fallos criticos | Apache-2.0 (mismo linaje) | no disponible como modelo publicado |
| Ronda 4 a 30k (candidato posterior de Ark-1) | 8,918 mil millones (mismo linaje) | no disponible | 98,46 en 100 tareas propias; 1 fallo critico | Apache-2.0 (mismo linaje) | no disponible como modelo publicado |

No se dispone de datos de modelos externos de la misma categoria (agentes compactos especializados en financiacion de investigacion) en la informacion proporcionada; la comparativa con el modelo base y candidatos intermedios se extrae de la model card. No hay datos de contexto ni de benchmarks generales que permitan comparar con otros modelos de 8-9 mil millones de parametros.

## Limitaciones y advertencias

- Es un especialista, no un asistente general: fue entrenado y probado dentro de un unico arnes de agente con un conjunto fijo de once herramientas. Su comportamiento con otras herramientas o fuera de ese arnes no esta evaluado.
- Ambito limitado a investigacion de financiacion: el modelo declina peticiones fuera de ese dominio; no es apto para tareas generales de generacion de codigo, matematicas o conversacion abierta.
- Idiomas: solo ingles y aleman; no se ha evaluado su rendimiento en castellano ni en otros idiomas.
- Revision humana realizada por dos miembros del equipo del proyecto, no por evaluadores independientes externos.
- Riesgo de alucinacion: el modelo cita registros, pero las respuestas son informativas y no decisiones de financiacion; la model card advierte de que una persona sigue siendo responsable de toda decision, incluida la elegibilidad.
- Los datos de evaluacion son sinteticos y con una base de datos congelada; no se reporta evaluacion con datos reales en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones; no se identifican restricciones adicionales en la informacion disponible.
- No se publica la longitud de contexto, los tipos de cuantizacion ni datos de latencia/throughput, lo que dificulta dimensionar despliegues en produccion.
- No realizan acciones externas: nunca envia solicitudes, contacta con autoridades ni edita datos, lo que limita los flujos que requieran escritura sobre sistemas.
- El modelo hereda los sesgos y limitaciones de su modelo base, no evaluados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mycel-ai/Ark-1-8B
- DOI: https://doi.org/10.57967/hf/12786
- Evaluacion completa: EVALUATION.md (en el repositorio del modelo)
- Guia de uso: USAGE.md (en el repositorio del modelo)
- Documentacion de entrenamiento: TRAINING.md (en el repositorio del modelo)
- Modelo base: mistralai/Ministral-3-8B-Instruct-2512-BF16 (Hugging Face)
