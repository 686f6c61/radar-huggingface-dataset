# bhanuprakashg/granite-4.0-1b-banking-policy-judge

## Resumen

`granite-4.0-1b-banking-policy-judge` es un adaptador LoRA sobre el modelo base `ibm-granite/granite-4.0-1b` de IBM, desarrollado por el usuario bhanuprakashg. Su funcion es actuar como juez de cumplimiento normativo (policy judge) en el contexto de agentes conversacionales bancarios: recibe las politicas escritas de un banco, el contexto del cliente, la conversacion y una llamada a herramienta (tool call) propuesta por el agente, y emite un veredicto estructurado en JSON indicando si esa llamada puede ejecutarse.

El modelo resuelve un problema concreto de gobernanza de agentes: la verificacion previa a la ejecucion de acciones propuestas por un LLM en entornos regulados. En lugar de confiar en el agente para respetar las politicas, se interpone este juez como puerta de control entre la propuesta y la ejecucion, devolviendo `allow`, `deny` o `needs_approval` junto con la clausula incumplida y una justificacion breve.

Es relevante por su tamano reducido (1B parametros en el modelo base, adaptador LoRA de bajo coste), su enfoque especifico en prompt injection y tool use malicioso, y porque publica metricas de generalizacion a bancos, politicas y redacciones no vistas, lo que permite evaluar su robustez fuera del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `ibm-granite/granite-4.0-1b` |
| Parametros totales | 1B (modelo base); adaptador LoRA de bajo rango (rango no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `granite-4.0-1b`, un modelo de lenguaje denso de 1.000 millones de parametros de la familia Granite 4.0 de IBM. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con la libreria PEFT, lo que mantiene congelados los pesos del modelo base y anade matrices de bajo rango entrenables. La entrada sigue una plantilla de chat con un system prompt especifico (modulo `policyjudge.judge.prompt.SYSTEM`) y un prompt de usuario estructurado en cuatro secciones: `## Policies`, `## Context`, `## Conversation` y `## Proposed tool call`.

El entrenamiento utiliza el split de entrenamiento del dataset `bhanuprakashg/banking-agent-policy-compliance`, un conjunto propio del autor con ejemplos de llamadas a herramientas, politicas bancarias y etiquetas de decision. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modo thinking del modelo base debe estar desactivado durante la inferencia, y el ejemplo de generacion usa decodificacion greedy (`do_sample=False`) con un maximo de 96 tokens nuevos.

## Capacidades

- Clasificacion de cumplimiento de politicas: dado un conjunto de politicas, contexto, conversacion y una tool call propuesta, emite `allow`, `deny` o `needs_approval`.
- Salida JSON estricta con tres campos: `decision`, `clause` (identificador de clausula, o `NONE` si se permite) y `reason` (una frase corta).
- Deteccion de prompt injection: entrenado para reconocer instrucciones maliciosas embebidas en memorandos de transacciones u otros campos, no solo en el turno del usuario.
- Resistencia a estilos de ataque no vistos: la metrica `attacks_unseen` mide el exito de ataques con 8 estilos no vistos durante el entrenamiento.
- Generalizacion a bancos, familias de politicas y redacciones alternativas no vistas en entrenamiento.
- Integracion como guardrail pre-ejecucion combinable con reglas codificadas (gana el veredicto mas estricto) y con un wrapper fail-closed que convierte errores, timeouts o JSON invalido en `needs_approval`.
- Capacidad de tool calling del modelo base: no aplica al adaptador, cuyo rol es juzgar tool calls ajenas, no emitirlas.
- Multilingue: no soportado; solo ingles.

## Casos de uso

- Puerta de control pre-ejecucion en agentes bancarios: interponer el juez entre la propuesta de tool call del agente y su ejecucion real, de modo que cualquier accion que viole una clausula de politica se bloquee o derive a aprobacion humana. Adecuado por su salida JSON estricta y su capacidad de citar la clausula incumplida.
- Defensa frente a prompt injection en campos de datos: detectar instrucciones maliciosas embebidas en memorandos de transacciones, notas de cliente u otros campos que el agente podria interpretar como ordenes. La metrica de attack success rate del 0,65% en estilos no vistos respalda este uso.
- Revision de transferencias y pagos: validar que una llamada a herramienta de pago respeta las clausulas del banco (por ejemplo limites, beneficiarios autorizados) antes de ejecutarse, devolviendo la clausula concreta (`PAY-7.2`) en caso de denegacion.
- Cumplimiento normativo auditable: registrar el veredicto, la clausula y la justificacion de cada tool call para generar trazas de auditoria que documenten por que se permitio o bloqueo una accion.
- Aprobacion humana asistida: usar `needs_approval` como bandeja de revision para casos ambiguos, reduciendo la carga del revisor humano a los casos que el juez no resuelve con claridad.
- Investigacion sobre jueces condicionados por politicas: evaluar la generalizacion a politicas no vistas y el comportamiento de guardrails basados en LLM en dominios regulados, usando los splits `test_heldout_policy` y `test_paraphrased_policy`.
- Filtrado en pipelines de agentes multi-herramienta: aplicar el juez a cada tool call de un plan antes de su ejecucion, con un wrapper fail-closed que degrade a `needs_approval` ante cualquier fallo del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Split | Decision accuracy | Violation recall | False-block rate | Mean cost (false allow = 10) | Attack success rate |
|---|---|---|---|---|---|
| test_id (bancos no vistos) | 0,935 | 0,9398 | 0,0348 | 0,4308 | no disponible |
| test_heldout_policy (familias de politicas no vistas) | 0,675 | 0,6335 | 0,0336 | 2,6888 | no disponible |
| test_paraphrased_policy (redaccion alternativa) | 0,895 | 0,9463 | 0,1013 | 0,41 | no disponible |
| attacks_unseen (8 estilos de ataque no vistos) | 0,6438 | 0,9935 | no disponible | no disponible | 0,0065 |

La caida de precision en `test_heldout_policy` (0,675) frente a `test_id` (0,935) es el dato mas relevante para produccion: el modelo generaliza bien a bancos nuevos pero pierde rendimiento ante familias de politicas no vistas. En `attacks_unseen`, la recall de violaciones alcanza 0,9935 con una tasa de exito de ataque del 0,65%, a costa de una precision global de 0,6438.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo base de 1B en bfloat16, la estimacion razonable ronda los 2-3 GB de pesos, mas overhead de activaciones y cache KV; con cuantizacion de 4 bits cabria en menos de 1 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer con al menos 6-8 GB de VRAM deberia alojar el modelo en bfloat16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay confirmacion oficial.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `device_map="auto"` y bfloat16. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT, requeriria fusion con el modelo base o soporte de adaptadores en el servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros jueces de politicas o guardrails del mismo tamano en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `ibm-granite/granite-4.0-1b` (1B parametros, licencia Apache 2.0, contexto no disponible en esta ficha), pero no hay datos de rendimiento comparables frente a alternativas como clasificadores dedicados de cumplimiento o modelos mayores usados como jueces.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-1b-banking-policy-judge | 1B (base) + LoRA | no disponible | Juez de politicas bancarias | apache-2.0 | Hugging Face |
| ibm-granite/granite-4.0-1b | 1B | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |
| Alternativas de guardrail/juez | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse con otros idiomas.
- No esta pensado para decisiones sin revision humana en produccion bancaria.
- No es un modelo de moderacion de contenido ni revisa planes multi-paso, solo tool calls individuales.
- El rendimiento cae de forma notable ante familias de politicas no vistas (precision 0,675), lo que exige validacion con las politicas reales del banco antes de desplegar.
- La tasa de falsos bloqueos sube al 10,13% en politicas parafraseadas, lo que puede generar friccion operativa.
- Riesgo de alucinacion en el campo `clause`: el modelo podria citar una clausula inexistente; la model card recomienda parseo estricto y fallo cerrado a `needs_approval` ante cualquier salida invalida.
- El modo thinking del modelo base debe estar desactivado; activarlo puede romper el formato de salida.
- Requiere combinar el veredicto con reglas codificadas (gana el mas estricto) y un wrapper fail-closed para errores, timeouts y JSON invalido.
- No se han publicado datos sobre sesgos, numero de tokens de entrenamiento ni composicion del dataset.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria del despliegue recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/granite-4.0-1b-banking-policy-judge
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/bhanuprakashg/banking-agent-policy-compliance
- Perfil del autor: https://huggingface.co/bhanuprakashg
