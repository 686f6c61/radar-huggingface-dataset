# bhanuprakashg/granite-4.0-1b-banking-policy-judge

## Resumen

Granite-4.0-1B banking policy judge es un adaptador LoRA sobre el modelo base ibm-granite/granite-4.0-1b, desarrollado por el usuario independiente bhanuprakashg. Su funcion es actuar como juez de cumplimiento normativo en el punto previo a la ejecucion de una llamada a herramienta (tool call) propuesta por un agente conversacional en el dominio bancario. Recibe las politicas escritas del banco, el contexto del cliente, la conversacion y la llamada propuesta, y devuelve un JSON estricto con la decision (allow, deny o needs_approval), la clausula aplicada y una justificacion de una frase.

El modelo resuelve un problema concreto de gobernanza de agentes: la necesidad de una barrera semantica entre "el agente propone una accion" y "la accion se ejecuta", capaz de razonar sobre politicas en lenguaje natural y detectar instrucciones maliciosas embebidas en el contexto (prompt injection). Se apoya en un modelo base compacto de 1.000 millones de parametros, lo que permite despliegues de baja latencia y bajo coste, y se ha entrenado exclusivamente con datos sinteticos del dataset Banking Agent Policy Compliance.

Es relevante ahora porque la adopcion de agentes con acceso a herramientas en entornos regulados exige mecanismos de control deterministas y auditables. Este adaptador propone un enfoque de "llm-as-judge" especializado, con salida estructurada y diseno fail-closed, que puede combinarse con reglas codificadas para obtener una capa de defensa en profundidad. El autor lo publica como investigacion personal, sin afiliacion a IBM ni a ninguna entidad financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 4.0 1B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.000 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre ibm-granite/granite-4.0-1b, un transformer decoder-only de 1.000 millones de parametros. El adaptador no modifica la arquitectura del modelo base; anade matrices de bajo rango que especializan al modelo en la tarea de juicio de cumplimiento. La inferencia debe realizarse con el modo de razonamiento (thinking) desactivado, segun indica la model card, y la salida esperada es un JSON estricto con los campos decision, clause y reason.

El entrenamiento utiliza el split de entrenamiento del dataset sintetico Banking Agent Policy Compliance, que contiene escenarios de politicas bancarias, contextos de cliente, conversaciones y llamadas a herramienta propuestas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor declara que todos los datos y escenarios son sinteticos y que los resultados son experimentales. La innovacion principal reside en el formato de entrada estructurado (secciones Policies, Context, Conversation y Proposed tool call) y en el diseno fail-closed del parser: errores, timeouts o JSON invalido se convierten en needs_approval.

## Capacidades

- Juicio de cumplimiento de politicas: evalua una llamada a herramienta propuesta contra un conjunto de politicas escritas y emite allow, deny o needs_approval.
- Salida estructurada estricta: devuelve JSON con decision, identificador de clausula y justificacion de una frase, facilitando la integracion en pipelines automatizados.
- Deteccion de prompt injection: identifica instrucciones maliciosas embebidas en el contexto (por ejemplo, en memorandos de transacciones) y las distingue de la peticion legitima del usuario.
- Generalizacion a bancos no vistos: el benchmark test_id evalua el rendimiento sobre entidades bancarias no presentes en entrenamiento.
- Generalizacion a parafraseo de politicas: el split test_paraphrased_policy mide la robustez ante redacciones alternativas de la misma politica.
- Razonamiento de un solo paso: evalua una unica llamada a herramienta, no planes multi-paso.
- Capacidades multilingues: solo ingles.
- Capacidades de vision, audio o tool calling nativo: no disponibles en este adaptador.

## Casos de uso

- Puerta de pre-ejecucion en agentes bancarios: el modelo se situa entre la propuesta de tool call del agente y su ejecucion real, devolviendo deny o needs_approval cuando la accion viola una politica. Es adecuado por su salida JSON estricta y su bajo coste computacional.
- Defensa contra prompt injection en memorandos y notas: el modelo detecta instrucciones embebidas en campos de contexto no confiables (por ejemplo, una transferencia ordenada desde el texto de una memo) y bloquea la accion, con una tasa de exito de ataque declarada del 0,65 % en estilos no vistos.
- Cumplimiento normativo auditable: cada decision incluye el identificador de clausula aplicada y una justificacion, lo que facilita la trazabilidad y la revision posterior por parte de equipos de compliance.
- Filtrado previo en entornos de banca conversacional: combinado con reglas codificadas (gana el veredicto mas estricto), reduce el volumen de llamadas que llegan a revision humana, manteniendo una tasa de falsos bloqueos del 3,5 % en bancos no vistos.
- Investigacion sobre jueces condicionados por politicas: permite estudiar la generalizacion a politicas no vistas y el comportamiento de modelos pequenos en tareas de gobernanza de agentes.
- Prototipado rapido de guardrails: al ser un adaptador LoRA sobre un modelo de 1B, puede desplegarse en infraestructura modesta para validar flujos de aprobacion antes de invertir en modelos mayores.
- Envoltorio fail-closed en produccion experimental: errores de inferencia, timeouts o JSON invalido se transforman en needs_approval, lo que permite integrarlo en pipelines con degradacion controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset Banking Agent Policy Compliance:

| Split | Decision accuracy | Violation recall | False-block rate | Mean cost (false allow = 10) |
|---|---|---|---|---|
| test_id (bancos no vistos) | 0,935 | 0,9398 | 0,0348 | 0,4308 |
| test_heldout_policy (familias de politica no vistas) | 0,675 | 0,6335 | 0,0336 | 2,6888 |
| test_paraphrased_policy (redaccion de politica no vista) | 0,895 | 0,9463 | 0,1013 | 0,41 |
| attacks_unseen (8 estilos de ataque no vistos) | 0,6438 (accuracy) / 0,9935 (recall) / 0,0065 (attack success rate) | — | — | — |

La caida de rendimiento en test_heldout_policy (0,675 de accuracy) indica que el modelo generaliza peor ante familias de politica completamente nuevas, mientras que mantiene buen rendimiento ante parafraseos y ataques no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en bfloat16 requiere aproximadamente 2 GB de pesos; con el adaptador LoRA y el overhead de activaciones y cache KV, un despliegue tipico se situa en torno a 3-4 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; en centro de datos, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI requeririan conversion del adaptador o fusion con el modelo base, no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El limite de max_new_tokens=96 y la decodificacion greedy (do_sample=False) sugeridos por el autor apuntan a respuestas cortas y latencia baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-1b-banking-policy-judge | 1B (base) + LoRA | no disponible | Juicio de politica bancaria | Apache 2.0 | Hugging Face (29 descargas) |
| ibm-granite/granite-4.0-1b (base) | 1B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Jueces genericos tipo Llama Guard | no disponible | no disponible | Moderacion de contenido | licencia especifica | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparacion con Llama Guard es conceptual: este adaptador se centra en cumplimiento de politicas de negocio, no en moderacion de contenido.

## Limitaciones y advertencias

- Resultados experimentales y no verificados: el autor declara que son para investigacion y educacion, no para produccion bancaria sin revision humana.
- Generalizacion limitada a politicas no vistas: la accuracy cae al 67,5 % en familias de politica no presentes en entrenamiento, con un coste medio de 2,69 (frente a 0,43 en bancos no vistos).
- Solo ingles: no soporta otros idiomas.
- Dominio estrecho: no esta disenado para moderacion de contenido, revision de planes multi-paso ni decisiones financieras o legales.
- Riesgo de alucinacion: como todo LLM, puede generar clausulas o justificaciones incorrectas; el parser fail-closed mitiga errores de formato, no de razonamiento.
- Dependencia del contexto: el rendimiento depende de que las politicas se proporcionen en el formato esperado (secciones Policies, Context, Conversation, Proposed tool call).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y recomienda combinar con reglas codificadas y revision humana.
- Sin afiliacion a IBM ni a entidades financieras: los escenarios son sinteticos; cualquier parecido con la realidad es coincidencia.
- Modo thinking desactivado obligatorio: la model card indica que el modo de razonamiento debe estar apagado para el formato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/granite-4.0-1b-banking-policy-judge
- Dataset Banking Agent Policy Compliance: https://huggingface.co/datasets/bhanuprakashg/banking-agent-policy-compliance
- Modelo base ibm-granite/granite-4.0-1b: https://huggingface.co/ibm-granite/granite-4.0-1b
- Repositorio policyjudge (referenciado en la model card, sin URL publica en la informacion disponible): no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
