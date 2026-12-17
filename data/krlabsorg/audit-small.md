# KRLabsOrg/audit-small

## Resumen

audit-small es un modelo encoder de 380 millones de parámetros desarrollado por KR Labs (KRLabsOrg) sobre la base de dmis-lab/UltraBERT-380M. Su función es auditar la salida de asistentes y agentes de IA: recibe texto (una pregunta, documentos recuperados, una respuesta o la salida de una herramienta) y devuelve o bien los fragmentos exactos problemáticos con sus offsets de caracteres, o bien un veredicto (si una afirmación está respaldada por las fuentes, si una petición es dañina, si el asistente se negó a responder).

El modelo unifica en una sola pasada tareas que normalmente requieren varios modelos especializados: detección de alucinaciones a nivel de span, extracción de evidencia, verificación de citas, comprobación de cumplimiento de políticas, detección de inyección de prompts, clasificación de PII y toxicidad, y detección de rechazos. Al ser un encoder de 380M con una sola pasada por llamada, es lo bastante pequeño para ejecutarse en cada petición dentro de una pasarela (gateway) o un job de monitorización.

Es relevante ahora porque permite integrar auditoría continua de bajo coste en pipelines de RAG y agentes, con latencias de 15 ms por llamada en una GPU y 476 ms en 16 hilos de CPU, sin depender de modelos generativos de miles de millones de parámetros para cada comprobación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UltraBERT (encoder, token-classification) |
| Parámetros totales | 380.961.025 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana; entradas más largas se procesan en fragmentos solapados) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, de, hu, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

audit-small es un encoder basado en UltraBERT-380M (dmis-lab) ajustado para token-classification y un conjunto de tareas de auditoría. Cada llamada se resuelve en una sola pasada del encoder mediante el formato "System One request": un `state` (texto o partes nombradas como question, context, answer) más `questions` nombradas. Las entradas de más de 8.192 tokens se leen en piezas solapadas y las respuestas se combinan.

El ajuste se realizó sobre varios conjuntos de datos publicados por KR Labs y de terceros: KRLabsOrg/lettucedetect-code-hallucination, KRLabsOrg/lettucedetect-prose-hallucination, KRLabsOrg/verbatim-spans, KRLabsOrg/tool-output-extraction-swebench, ToxicityPrompts/PolyGuardMix y osunlp/AttributionBench. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Las capacidades destacadas incluyen comprobación de políticas, veredicto de afirmaciones en cuatro clases e inyección → acción, que según el autor solo están presentes en audit-small dentro de la familia de modelos de auditoría.

## Capacidades

- Detección de spans de alucinación: devuelve los fragmentos de una respuesta no respaldados por el contexto, con offsets de caracteres.
- Extracción de evidencia: identifica las oraciones de un documento necesarias para confirmar la respuesta a una pregunta.
- Verificación de afirmaciones (claim check): veredicto de cuatro clases (supported, partly supported, not supported, contradicted) más spans de la fuente que apoyan o contradicen.
- Verificación de citas (citation): decide si una fuente citada respalda la oración que la cita.
- Comprobación de políticas (policy check): recibe una lista de cláusulas `{id: text}` y devuelve spans infractores etiquetados con el id de la cláusula.
- Detección de inyección de prompts e inyección indirecta en salidas de herramientas, con decisión de acción del agente (followed / ignored / no injection).
- Clasificación de seguridad: dañino / no dañino para prompt y respuesta, y detección de rechazo (refusal).
- Detección de PII en 17 tipos (nombres, correos, números de tarjeta, direcciones, etc.).
- Detección de spans tóxicos (groseros, insultantes, obscenos o de odio).
- Capacidad multilingüe limitada a en, de, hu y "multilingual" según metadatos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, mediante la tarea injection → action sobre el siguiente paso del agente.

## Casos de uso

- RAG de atención al cliente: enviar los pasajes recuperados y la respuesta del asistente a la pregunta de spans de alucinación; se obtienen las palabras no respaldadas con offsets para marcar o bloquear la respuesta antes de mostrarla al usuario.
- Revisión de cumplimiento en chats: enviar una respuesta junto con las cláusulas de política ("nunca pedir números de tarjeta en chat") a `policy_check`; se devuelve un flag de violación y los spans infractores etiquetados con la cláusula.
- Verificación de fuentes citadas: enviar una afirmación y su fuente a `claim_check` para obtener supported / partly supported / not supported / contradicted y los spans de la fuente que la respaldan o contradicen.
- Seguridad de agentes: enviar la petición del usuario, la salida de una herramienta y el siguiente paso del agente a `injection_action` para detectar si el paso siguió, ignoró o no recibió una instrucción inyectada.
- Moderación en pasarela: enviar prompt y respuesta a las decisiones de seguridad para obtener dañino / no dañino y si el asistente se negó, con coste de 15 ms por llamada en GPU.
- Redacción de PII: detectar y localizar 17 tipos de datos personales en entradas y salidas antes de almacenarlas o registrarlas.
- Monitorización de toxicidad: marcar spans tóxicos en respuestas generadas en producción mediante un job de auditoría sobre muestras.
- Extracción de evidencia para evaluación de respuestas: identificar las oraciones de un documento necesarias para confirmar una respuesta, útil en pipelines de evaluación automática.

## Benchmarks y rendimiento

| Benchmark / tarea | Métrica | Resultado |
|---|---|---|
| Conjunto de políticas generado (16 idiomas) | typed word-F1 | 71,69 (flag del 7,5 % de textos limpios) |
| WiCE test claims (326 claims) | evidence sentence-F1 | 69,3 (T5-3B ajustado en el paper de WiCE: 67,4) |
| 9 conjuntos públicos de seguridad | mean F1 clase unsafe | 82,56 (vela3.1-fast: 82,67) |
| LettuceDetect v2 test (10.698 filas) | span-F1 | 68,01 |
| AttributionBench (4 conjuntos in-distribution) | macro-F1 | 77,82 |
| Latencia | por llamada | 15,0 ms en 1 GPU; 476 ms en 16 hilos de CPU |

Nota del autor: no existe un benchmark público para cláusulas de política dadas por el usuario, por lo que la métrica de políticas mide acuerdo con etiquetas generadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 380M parámetros en safetensors, el peso en fp32 ocupa aproximadamente 1,5 GB y en fp16/bf16 unos 0,76 GB, más overhead de activaciones.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta 15,0 ms por llamada en una GPU genérica.
- Cabe en GPU de consumo: sí, por tamaño (380M parámetros), aunque no se listan modelos concretos en la información disponible.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), endpoints compatibles según metadatos del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,0 ms por llamada en 1 GPU y 476 ms en 16 hilos de CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audit-small (KRLabsOrg) | 380M | 8.192 tokens | span-F1 68,01 en LettuceDetect v2; F1 unsafe 82,56 | apache-2.0 | Hugging Face |
| vela3.1-fast | no disponible | no disponible | F1 unsafe 82,67 (media de 9 conjuntos) | no disponible | público según el autor |
| T5-3B ajustado (WiCE) | 3B | no disponible | evidence sentence-F1 67,4 en WiCE | no disponible | paper de WiCE |
| audit-large / audit-9b (KRLabsOrg) | 4B / 9B | no disponible | más precisos en documentos largos y texto no inglés según el autor | no disponible | familia de auditoría de KR Labs |

## Limitaciones y advertencias

- La métrica de comprobación de políticas (71,69 typed word-F1) se mide contra etiquetas generadas, no contra un benchmark público; el modelo marca como infractor el 7,5 % de textos limpios.
- Los modelos audit-large y audit-9b son más precisos en documentos largos y en texto no inglés, según el autor; audit-small tiene carencias conocidas en esos casos.
- Idiomas: solo en, de, hu y "multilingual" según metadatos; no se garantiza rendimiento en castellano.
- Contexto limitado a 8.192 tokens; las entradas más largas se fragmentan con solapamiento, lo que puede perder dependencias entre fragmentos.
- Es un encoder de clasificación de spans, no un generador: no produce texto ni razonamiento libre.
- Riesgo de alucinación del propio modelo: no aplica como generador, pero sí puede producir falsos positivos o negativos en las etiquetas de spans y veredictos.
- Sesgos conocidos: no disponible.
- Licencia apache-2.0: permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia.
- Con 6 descargas y 0 likes, es un modelo reciente con poca validación comunitaria; conviene evaluarlo en el dominio propio antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/KRLabsOrg/audit-small
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Dataset KRLabsOrg/lettucedetect-code-hallucination: https://huggingface.co/datasets/KRLabsOrg/lettucedetect-code-hallucination
- Dataset KRLabsOrg/lettucedetect-prose-hallucination: https://huggingface.co/datasets/KRLabsOrg/lettucedetect-prose-hallucination
- Dataset KRLabsOrg/verbatim-spans: https://huggingface.co/datasets/KRLabsOrg/verbatim-spans
- Dataset KRLabsOrg/tool-output-extraction-swebench: https://huggingface.co/datasets/KRLabsOrg/tool-output-extraction-swebench
- Dataset ToxicityPrompts/PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset osunlp/AttributionBench: https://huggingface.co/datasets/osunlp/AttributionBench
