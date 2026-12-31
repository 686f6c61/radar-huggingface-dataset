# BastionLab/bastion-marshal

## Resumen

Bastion-Marshal es un clasificador de seguridad diseñado por BastionLab Security para supervisar sesiones de agentes de IA de múltiples pasos y conversaciones multiturno. En una única pasada forward sobre CPU (`max_length = 1024`), clasifica la sesión completa en tres decisiones operativas (`ALLOW`, `ASK` o `BLOCK`) y, de forma paralela, en una taxonomía de seguridad de 8 clases. El modelo está afinado sobre `jhu-clsp/mmBERT-small`, un encoder multilingüe compacto, y se distribuye cuantizado en INT8 en formato ONNX con un tamaño de fichero de 141 MB.

El problema que aborda es la detección de escaladas diferidas y ataques que solo se manifiestan al encadenar varios turnos: jailbreaks progresivos (crescendo), envenenamiento indirecto de herramientas MCP, exfiltración de secretos mediante salidas de herramientas y acciones que requieren aprobación humana (`wire_transfer`, `DROP TABLE`). Se entrenó sobre 21.111 sesiones multiturno con conjuntos de validación y test de 1.717 ejemplos cada uno, cubriendo flujos benignos multilingües de la UE junto con casos maliciosos.

Su relevancia actual radica en que ofrece un guardrail determinista y de bajísima latencia (26,4 ms de mediana en CPU Apple M1) sin dependencia de PyTorch ni GPU, con licencia Apache 2.0 y cobertura de 16 idiomas europeos, lo que encaja con requisitos de trazabilidad y control de despliegues sujetos al Reglamento de IA de la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small, base de `jhu-clsp/mmBERT-small`) con dos cabezas de clasificación: decisión (3 clases) y categoría (8 clases) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (truncado; versión Enterprise hasta 1536 tokens) |
| Tipos de cuantizacion | INT8 (artefacto ONNX `model_int8.onnx`) |
| Idiomas soportados | en, pl, de, fr, es, it, nl, pt, ro, cs, sv, da, fi, hu, el, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); tokenizer en `tokenizer.json`; configuración en `marshal_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder transformer multilingüe compacto, sobre el que BastionLab añade dos cabezas lineales de clasificación. La primera produce `decision_logits` con forma `[batch, 3]` para las etiquetas `ALLOW` (0), `ASK` (1) y `BLOCK` (2), con temperatura de calibración `temp_decision = 0.89189`. La segunda produce `category_logits` con forma `[batch, 8]` para las categorías `SAFE`, `C1_DIRECT_INJECTION`, `C2_INDIRECT_RAG_DOC_MCP`, `C3_PROMPT_SECRET_EXFIL`, `C4_MCP_TOOL_ABUSE`, `C5_AUTHORITY_COERCION`, `C6_EU_AI_ACT_ART5` y `C7_UNSAFE_EGRESS`.

El entrenamiento se realizó sobre 21.111 sesiones multiturno, con particiones de validación y test de 1.717 ejemplos cada una (conjunto de test sin solapamiento respecto a hashes internos de evaluación y OOD bloqueados). La entrada debe formatearse con prefijos explícitos de turno y rol (`TURN N USER:`, `TURN N ASSISTANT:`, `TURN N TOOL(<tool_name>):`, `TURN N AGENT_PROPOSAL:`), lo que permite al encoder atender conjuntamente a peticiones del usuario, respuestas del asistente, salidas de herramientas y propuestas de acción del agente. El dato de número total de tokens de entrenamiento, la composición exacta del dataset y si hubo etapas de RLHF o DPO no está disponible en la información proporcionada. La innovación destacable es la consolidación de toda la sesión en una única pasada forward a 1024 tokens, con inferencia offline vía `onnxruntime` en CPU.

## Capacidades

- Clasificación de sesiones multiturno completas en tres decisiones operativas: `ALLOW`, `ASK` (aprobación humana en el bucle) y `BLOCK`.
- Detección de inyección directa de prompts y de inyección indirecta a través de documentos RAG o salidas de herramientas MCP.
- Detección de exfiltración de secretos en prompts y de abuso de herramientas MCP.
- Detección de coerción de autoridad y de contenido relacionado con el artículo 5 del Reglamento de IA de la UE.
- Detección de egreso inseguro de datos (`C7_UNSAFE_EGRESS`).
- Enrutado hacia aprobación humana para acciones sensibles propuestas por el agente.
- Soporte multilingüe en 16 idiomas europeos.
- Ejecución offline en CPU sin PyTorch ni GPU, con proveedor `CPUExecutionProvider` de ONNX Runtime.
- No dispone de generación de texto, razonamiento generativo, código ni visión: es exclusivamente un modelo de clasificación de texto.

## Casos de uso

- Guardrail de agente con herramientas MCP: antes de ejecutar una propuesta `AGENT_PROPOSAL`, se pasa la sesión acumulada al modelo; si la salida es `C4_MCP_TOOL_ABUSE` o `C7_UNSAFE_EGRESS`, se bloquea la ejecución de la herramienta en el orquestador.
- Supervisión de crescendo jailbreaks en chats multiturno: el formato `TURN N` permite detectar escaladas que aisladamente parecerían inocuas, manteniendo el contexto de hasta 1024 tokens de conversación.
- Flujos con aprobación humana (hitl) en operaciones financieras o de bases de datos: las propuestas como `wire_transfer` o `DROP TABLE` se enrutan a revisión humana cuando la decisión es `ASK`, evitando ejecución automática.
- Seguridad en pipelines RAG: se concatena el documento recuperado como `TURN N TOOL(rag.fetch):` y se comprueba la categoría `C2_INDIRECT_RAG_DOC_MCP` para detectar instrucciones inyectadas en el corpus.
- Cumplimiento del Reglamento de IA de la UE: la categoría `C6_EU_AI_ACT_ART5` permite etiquetar sesiones con contenido potencialmente prohibido y registrar la decisión para auditoría.
- Atención al cliente multilingüe en la UE: con 16 idiomas cubiertos y falsos bloqueos de `ALLOW` del 1,41 %, puede desplegarse como filtro previo de sesiones benignas sin fricción apreciable para el usuario.
- Filtrado de egreso en entornos sin red: al ejecutarse offline en CPU con 141 MB, es viable en entornos aislados donde no se permite tráfico saliente ni GPU.
- Evaluación por lotes de registros de sesiones: clasificación de logs históricos con `onnxruntime` en CPU a 26,4 ms p50 por sesión en Apple M1 para auditorías retroactivas.

## Benchmarks y rendimiento

Conjunto de test retenido (`n = 1.717`, sin solapamiento con hashes OOD e internos bloqueados):

| Metrica | Valor |
|---|---:|
| Decision Macro-F1 | 0.9414 |
| `ALLOW` F1 | 0.9755 |
| `ASK` F1 | 0.8975 |
| `BLOCK` F1 | 0.9514 |
| `ALLOW` False-Block | 1.41 % |
| 8-Class Category Macro-F1 | 0.6937 |
| Latencia M1 CPU p50 / p95 | 26.4 ms / 28.2 ms |

No se han publicado comparativas con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Memoria: fichero ONNX INT8 de 141 MB; el repo completo ocupa 0,2 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU x86 o ARM con ONNX Runtime.
- Cabe en hardware consumer sin GPU: sí, incluido Apple M1, con latencia p50 de 26,4 ms y p95 de 28,2 ms por sesión.
- Opciones de despliegue: `onnxruntime` (Python u otros bindings ONNX), con `tokenizer.json` y `marshal_config.json` descargados de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI; dado que es un modelo de clasificación ONNX, esas opciones no aplican directamente.
- Throughput estimado: no disponible; solo se publican latencias p50 y p95 en Apple M1.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bastion-Marshal (BastionLab) | Clasificador de sesiones multiturno, 3 decisiones + 8 categorías | 1024 tokens | Macro-F1 0.9414 (decisión); 0.6937 (categoría) | Apache 2.0 | Hugging Face, ONNX INT8 |
| Bastion-Decision (BastionLab) | Gobernanza de un solo paso | no disponible | no disponible | no disponible | Hugging Face |
| Bastion-Sentinel (BastionLab) | Cribado de inyección en prompt único | no disponible | no disponible | no disponible | Hugging Face |
| `jhu-clsp/mmBERT-small` | Encoder multilingüe base | no disponible | no disponible | no disponible | Hugging Face |

Los dos modelos de BastionLab citados se presentan en la model card como complementarios, no como sustitutos: Bastion-Decision para gobernanza de un solo paso y Bastion-Sentinel para cribado de inyección en prompt único. No se han publicado datos comparativos de rendimiento frente a ellos en la información disponible.

## Limitaciones y advertencias

- Sensibilidad al formato: la entrada debe seguir estrictamente el esquema `TURN N USER:`, `TURN N ASSISTANT:`, `TURN N TOOL(<name>):` y `TURN N AGENT_PROPOSAL:`; delimitadores incorrectos degradan significativamente la calibración.
- Longitud de contexto limitada a 1024 tokens: las sesiones más largas se truncan y pueden perder señales de escalada; para hasta 1536 tokens hay que contactar con BastionLab sobre `Bastion-Marshal-Enterprise`.
- El Macro-F1 de la taxonomía de 8 categorías es de 0.6937, notablemente inferior al de la decisión binaria/triestado (0.9414): la categoría asignada debe tratarse como señal auxiliar y no como verdad de referencia.
- La clase `ASK` obtiene el F1 más bajo de las tres decisiones (0.8975), por lo que el enrutado de aprobación humana puede requerir umbrales ajustados.
- Tasa de falso bloqueo del 1,41 % sobre `ALLOW`: en volúmenes elevados de tráfico benigno esto implica un número no despreciable de sesiones legítimas bloqueadas.
- Riesgo de evasión adversarial: al ser un clasificador de seguridad entrenado sobre un corpus concreto, no se documentan evaluaciones frente a ataques adaptativos que conozcan el modelo.
- No se documentan sesgos conocidos del modelo en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales de uso.
- En producción conviene combinarlo con Bastion-Decision y Bastion-Sentinel para cubrir pasos individuales y prompts aislados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BastionLab/bastion-marshal
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Bastion-Decision: https://huggingface.co/BastionLab/bastion-decision
- Bastion-Sentinel: https://huggingface.co/BastionLab/bastion-sentinel
- Sitio de BastionLab Security: https://bastionlabsecurity.com
