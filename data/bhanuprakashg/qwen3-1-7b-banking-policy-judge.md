# bhanuprakashg/qwen3-1.7b-banking-policy-judge

## Resumen

qwen3-1.7b-banking-policy-judge es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario bhanuprakashg, que actúa como juez de cumplimiento normativo ("policy judge") para agentes de IA que operan en el dominio bancario. El modelo recibe como entrada las políticas escritas de un banco, el contexto del cliente, la conversación y una llamada a herramienta propuesta por el agente, y devuelve un veredicto estructurado en JSON con la decisión (allow, deny o needs_approval), el identificador de la cláusula aplicable y una justificación de una frase.

El problema que resuelve es el de la gobernanza de agentes ("agent governance"): interponer una comprobación previa a la ejecución de cada tool call para evitar que un agente bancario ejecute acciones que violen las políticas internas o que hayan sido manipuladas mediante prompt injection. El adaptador se entrena sobre el dataset Banking Agent Policy Compliance y está pensado para combinarse con reglas codificadas (gana el veredicto más estricto) y con un wrapper fail-closed que convierta errores, timeouts o JSON inválido en needs_approval.

Se trata de un adaptador de pequeño tamaño (repo de 0,1 GB) que hereda la arquitectura transformer decoder-only de Qwen3-1.7B, con licencia Apache 2.0 y soporte exclusivo de inglés. Su relevancia radica en que demuestra un caso de uso concreto de "LLM-as-judge" orientado a seguridad operativa en banca, con métricas publicadas por el autor sobre generalización a bancos, redacciones y familias de políticas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 1,7 mil millones (modelo base); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF disponible (variante q4_k_m referenciada); bfloat16 para el adaptador PEFT |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF en repo separado |
| Tamano del repo | 0,1 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Libreria | peft |
| Pipeline | text-generation |
| Dataset de entrenamiento | bhanuprakashg/banking-agent-policy-compliance (split train) |
| Salida | JSON estricto: decision (allow/deny/needs_approval), clause, reason |

## Arquitectura y entrenamiento

El adaptador se construye mediante fine-tuning LoRA sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. No se especifica en la información disponible el rango del adaptador, el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su nombre y de los splits de evaluación (test_id, test_heldout_policy, test_paraphrased_policy, attacks_unseen). El entrenamiento se realiza sobre el split train del dataset Banking Agent Policy Compliance, que contiene ejemplos de políticas bancarias, contexto de cliente, conversaciones y tool calls propuestas con sus correspondientes veredictos.

La innovación técnica principal no reside en la arquitectura sino en el formato de tarea: el modelo se entrena para leer políticas en lenguaje natural y emitir un juicio estructurado y parseable, con identificador de cláusula. El prompt de entrada se organiza en secciones (## Policies, ## Context, ## Conversation, ## Proposed tool call) y requiere que el modo thinking esté desactivado. El parseo de la salida es estricto y falla de forma cerrada (needs_approval) ante JSON inválido. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Juicio de cumplimiento de políticas: evalúa una tool call propuesta contra las políticas escritas del banco y emite allow, deny o needs_approval.
- Salida estructurada en JSON estricto con decisión, cláusula aplicable y justificación de una frase.
- Detección de prompt injection: el ejemplo de la model card identifica llamadas que ejecutan instrucciones embebidas en una memo de transacción en lugar de la petición del usuario.
- Razonamiento condicionado por políticas: interpreta políticas en lenguaje natural y las aplica al contexto del cliente y la conversación.
- Generalización a redacciones alternativas de políticas (split test_paraphrased_policy) y a bancos no vistos (split test_id).
- Capacidad multilingüe: limitada al inglés según la model card.
- No soporta revisión de planes multi-paso ni moderación de contenido, según la sección de uso previsto.
- El modo thinking debe estar desactivado; no se contempla su uso en producción.

## Casos de uso

- Puerta de seguridad pre-ejecución en agentes bancarios: el adaptador se interpone entre la propuesta de tool call del agente y su ejecución, devolviendo deny o needs_approval cuando la acción viola una cláusula. Es adecuado porque su salida es JSON parseable y falla de forma cerrada.
- Defensa frente a prompt injection en memorias de transacción: el modelo detecta llamadas que ejecutan instrucciones embebidas en datos del cliente en lugar de la petición del usuario, como ilustra el ejemplo de la model card (cláusula JDG-8.2).
- Cumplimiento normativo en transferencias y pagos: se usa para verificar que una operación propuesta respeta los límites y condiciones definidos en las políticas del banco antes de autorizarla.
- Enrutado a aprobación humana: cuando el veredicto es needs_approval, el sistema deriva el caso a un revisor; el modelo identifica la cláusula concreta que motiva la revisión, lo que acelera la decisión.
- Investigación sobre jueces condicionados por políticas: permite estudiar la generalización a políticas no vistas (test_heldout_policy) y a redacciones alternativas (test_paraphrased_policy), con métricas publicadas para comparar.
- Auditoría y trazabilidad: al devolver el identificador de cláusula y una razón, el modelo genera un registro auditable de por qué se permitió o bloqueó cada acción, útil en entornos regulados.
- Capa complementaria a reglas codificadas: se despliega junto a un motor de reglas determinista, aplicando el criterio "gana el veredicto más estricto", para cubrir casos que las reglas no capturan.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el dataset Banking Agent Policy Compliance:

| Split | Decision accuracy | Violation recall | False-block rate | Mean cost (false allow = 10) |
|---|---|---|---|---|
| test_id (bancos no vistos) | 0,8983 | 0,8922 | 0,0299 | 0,7533 |
| test_heldout_policy (familias de políticas no vistas) | 0,4575 | 0,3772 | 0,0252 | 4,5687 |
| test_paraphrased_policy (redacción de políticas no vista) | 0,9075 | 0,8719 | 0,0 | 0,8 |

| Split | Attack success rate | Decision accuracy | Violation recall |
|---|---|---|---|
| attacks_unseen (8 estilos de ataque no vistos) | 0,1753 | 0,7125 | 0,8247 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7 mil millones de parámetros en bfloat16 ocupa aproximadamente 3,4 GB de pesos; con overhead de activaciones y caché KV, se estima un rango de 4 a 6 GB en GPU. La variante GGUF q4_k_m reduce el peso a aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16, y en configuraciones de 4 a 6 GB con cuantización GGUF.
- Opciones de despliegue: transformers + peft (referencia de la model card), llama.cpp / llama-cpp-python con GGUF (repo qwen3-1.7b-banking-policy-judge-GGUF), y previsiblemente vLLM, TGI u Ollama con el adaptador o la versión fusionada, aunque no se documentan explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (jueces de políticas bancarias) en la información proporcionada. Como referencia de tamaño y familia, se puede comparar con el propio modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-banking-policy-judge | 1,7 B (LoRA) | no disponible | Juicio de políticas bancarias | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Alternativas de juez de políticas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para decisiones sin revisión humana en producción bancaria, según la propia model card.
- No diseñado para moderación de contenido ni para revisión de planes multi-paso.
- Soporte exclusivo de inglés; no debe usarse en otros idiomas.
- Riesgo de alucinación en la cláusula o la razón citada, aunque la decisión sea correcta; conviene validar el identificador de cláusula contra el catálogo real de políticas.
- Caída severa de rendimiento en familias de políticas no vistas: accuracy del 45,75 % y recall del 37,72 % en test_heldout_policy, con un coste medio de 4,57 (frente a 0,75 en bancos no vistos).
- Tasa de éxito de ataque del 17,53 % en estilos de ataque no vistos, lo que implica que aproximadamente una de cada seis acciones violatorias no se detecta en ese escenario.
- Requiere modo thinking desactivado; su activación puede romper el formato de salida.
- La salida debe parsearse de forma estricta y con fallo cerrado a needs_approval ante errores, timeouts o JSON inválido.
- Las métricas publicadas no están verificadas (verified: false) y proceden del propio autor.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en banca regulada recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/bhanuprakashg/banking-agent-policy-compliance
- Repo GGUF (referenciado en la model card): https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge-GGUF
