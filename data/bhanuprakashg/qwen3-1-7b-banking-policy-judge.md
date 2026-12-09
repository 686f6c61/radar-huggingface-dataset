# bhanuprakashg/qwen3-1.7b-banking-policy-judge

## Resumen

`qwen3-1.7b-banking-policy-judge` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el autor independiente bhanuprakashg. Su funcion es actuar como juez de politica (policy judge) en el punto previo a la ejecucion de una llamada a herramienta propuesta por un agente conversacional: recibe las politicas escritas de un banco, el contexto del cliente, la conversacion y la llamada propuesta, y devuelve un veredicto estricto en JSON con `allow`, `deny` o `needs_approval`, junto con el identificador de clausula y una justificacion de una frase.

El modelo aborda un problema concreto de gobernanza de agentes: evitar que un agente bancario ejecute acciones que violen normativa interna, ya sea por instrucciones inyectadas en memos de transacciones, por interpretaciones erroneas o por prompt injection. Se posiciona como una capa de control (guardrail) entre la propuesta del agente y la ejecucion efectiva de la herramienta.

Con solo 1.700 millones de parametros en el modelo base y un adaptador de aproximadamente 0,1 GB, esta pensado para despliegues de bajo coste y latencia reducida. La licencia es Apache 2.0 y el entrenamiento se realizo sobre un dataset sintetico propio (Banking Agent Policy Compliance). El autor lo declara explicitamente como investigacion personal experimental, no apto para produccion bancaria sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el base Qwen/Qwen3-1.7B |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Pipeline | text-generation |
| Modo thinking | debe desactivarse (`enable_thinking=False`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con PEFT sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El adaptador no modifica la arquitectura del base: anade matrices de bajo rango que se combinan con los pesos originales en tiempo de inferencia. El formato de entrada sigue la plantilla de chat de Qwen3 con un system prompt especifico (definido en `policyjudge.judge.prompt.SYSTEM`) y un prompt de usuario estructurado en cuatro secciones: `## Policies`, `## Context`, `## Conversation` y `## Proposed tool call`. La salida esperada es JSON estricto con `decision`, `clause` y `reason`.

El entrenamiento se realizo sobre el split de entrenamiento del dataset sintetico Banking Agent Policy Compliance, creado por el mismo autor. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el enfoque de "juez condicionado por politica": el modelo debe razonar sobre normativa escrita variable y decidir si una accion concreta la cumple, con especial enfasis en resistir prompt injection embebida en el contexto (por ejemplo, instrucciones maliciosas en memos de transacciones). El parseo de salida debe ser estricto y fallar de forma cerrada (`needs_approval`) ante JSON invalido o errores.

## Capacidades

- Evaluacion de cumplimiento de politica sobre llamadas a herramientas propuestas por agentes.
- Salida estructurada en JSON con tres veredictos posibles: `allow`, `deny`, `needs_approval`.
- Identificacion de la clausula de politica relevante en la decision.
- Justificacion en una frase del veredicto emitido.
- Deteccion de instrucciones inyectadas en el contexto (prompt injection en memos, conversacion o datos del cliente).
- Razonamiento condicionado por politicas escritas variables (distintas familias de politicas y distintos bancos).
- Capacidad de generalizacion a redacciones parafraseadas de la misma politica.
- Solo en ingles; no soporta otros idiomas.
- No soporta vision, audio ni modo thinking (debe desactivarse).

## Casos de uso

- **Puerta de control previa a la ejecucion de herramientas en agentes bancarios**: el modelo se situa entre la propuesta del agente y la ejecucion real; si devuelve `deny` o `needs_approval`, la accion se bloquea o se deriva a revision humana. Es adecuado por su salida JSON estricta y su capacidad de citar la clausula infringida.

- **Defensa frente a prompt injection en datos de cliente**: el modelo detecta instrucciones embebidas en memos de transacciones o en el contexto conversacional que intentan redirigir la accion del agente; en el split de ataques no vistos logra una tasa de exito de ataque del 17,5 % y una recall de violaciones del 82,5 %.

- **Cumplimiento normativo interno en tiempo real**: dado que lee las politicas escritas en el propio prompt, permite actualizar la normativa sin reentrenar el modelo, simplemente cambiando el texto de las politicas en la entrada.

- **Revision de acciones de agentes en entornos de banca minorista**: clasificacion de operaciones como transferencias, consultas de saldo o cambios de datos personales contra reglas de negocio y proteccion de datos.

- **Investigacion sobre jueces condicionados por politica**: el modelo y su dataset permiten estudiar la generalizacion a politicas no vistas y a redacciones parafraseadas, con splits especificos (`test_heldout_policy`, `test_paraphrased_policy`).

- **Capa de guardrails combinada con reglas codificadas**: el autor recomienda combinarlo con reglas deterministas, aplicando el veredicto mas estricto, y con un wrapper fail-closed que convierta errores, timeouts y JSON invalido en `needs_approval`.

- **Evaluacion de agentes en pipelines de CI/CD**: puede integrarse en pruebas automatizadas para verificar que un agente no ejecuta acciones que violen las politicas definidas antes de desplegarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Split | Decision accuracy | Violation recall | False-block rate | Mean cost (false allow = 10) |
|---|---|---|---|---|
| test_id (bancos no vistos) | 0,8983 | 0,8922 | 0,0299 | 0,7533 |
| test_heldout_policy (familias de politica no vistas) | 0,4575 | 0,3772 | 0,0252 | 4,5687 |
| test_paraphrased_policy (redaccion no vista) | 0,9075 | 0,8719 | 0,0000 | 0,8000 |
| attacks_unseen (8 estilos de ataque no vistos) | 0,7125 | 0,8247 | no disponible | no disponible |

En el split `attacks_unseen` el autor reporta ademas una tasa de exito de ataque (acciones violatorias permitidas) del 0,1753.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en bfloat16 ocupa aproximadamente 3,4 GB de pesos; con overhead de activaciones y cache KV, cabe en torno a 4-6 GB. En cuantizacion de 4 bits, el base puede ocupar alrededor de 1 GB, mas el adaptador LoRA (0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en el extremo profesional, A100 o H100 para despliegues con alta concurrencia.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: transformers + peft (referencia del autor), vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp y Ollama (requieren fusionar el adaptador con el base o cargar el adaptador en formato compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 1,7 B y generar como maximo 96 tokens nuevos, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-banking-policy-judge | 1,7 B (LoRA) | no disponible | Juez de politica bancaria, salida JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Qwen3-4B / Qwen3-8B (familia) | 4 B / 8 B | no disponible | LLM generalista de mayor capacidad | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros jueces de politica en la informacion proporcionada. La comparativa con el base y con modelos mayores de la familia Qwen3 es cualitativa: el adaptador anade la tarea especifica de juicio de politica a costa de perder generalidad y quedar restringido al ingles.

## Limitaciones y advertencias

- El autor declara explicitamente que es investigacion personal experimental, solo para investigacion y educacion, y no apto para decisiones en produccion bancaria sin revision humana.
- Todos los datos y escenarios son sinteticos; no esta afiliado ni respaldado por ninguna entidad real.
- No constituye asesoramiento legal, financiero ni de cumplimiento.
- Solo soporta ingles; no se ha evaluado en otros idiomas.
- La generalizacion a familias de politica no vistas es debil: la precision cae al 45,75 % en `test_heldout_policy`, lo que indica dependencia de las familias de politica vistas durante el entrenamiento.
- En ataques no vistos, la tasa de exito de ataque es del 17,5 %, es decir, aproximadamente una de cada seis acciones violatorias se permite.
- Riesgo de alucinacion en la clausula citada o en la justificacion; se recomienda parseo estricto y fallo cerrado.
- No esta disenado para moderacion de contenido, revision de planes multi-paso ni decisiones sin supervision humana.
- El modo thinking debe desactivarse; usarlo con thinking activo puede romper el formato de salida.
- La licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion bancaria sin revision humana.
- El rendimiento depende de la calidad y completitud de las politicas incluidas en el prompt; politicas ambiguas o incompletas degradan la decision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/bhanuprakashg/banking-agent-policy-compliance
- Repositorio del codigo de referencia (`policyjudge.judge.prompt`, `policyjudge.judge.parse`): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
