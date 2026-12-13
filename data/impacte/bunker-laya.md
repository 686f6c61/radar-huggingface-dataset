# impacte/bunker-laya

## Resumen

`impacte/bunker-laya` es un modelo de clasificación de texto derivado de `convaiinnovations/laya`, un modelo de decisión no autorregresivo ("System 1") que, en lugar de generar texto, responde a preguntas tipadas sobre un estado de entrada y devuelve probabilidades calibradas en un único paso hacia delante. El autor, impacte, lo ha afinado para funcionar como guardrail del plugin `opencode-bunker`, con el objetivo de detectar PII, intentos de prompt injection, jailbreaks y peticiones dañinas sin necesidad de parsear texto generado ni de sufrir alucinaciones.

El modelo tiene 421.293.830 parámetros totales y se distribuye principalmente en formato ONNX (FP32 y FP16) junto con un checkpoint en safetensors, lo que permite ejecutarlo directamente en JavaScript mediante Transformers.js y ONNX Runtime, sin sidecar de Python. Esto lo hace especialmente atractivo para integrarlo en herramientas de desarrollo, agentes de código y pipelines de moderación que corren en Node.js o en el navegador.

Su relevancia actual radica en que aborda un problema clásico de los guardrails basados en LLM: la latencia y la impredecibilidad del texto generado. Al formular la seguridad como una batería de preguntas cerradas con respuestas booleanas y probabilidades, el modelo ofrece decisiones rápidas, deterministas en formato y fáciles de auditar. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión no autorregresivo con encoder ModernBERT y cabeza de decisión tipada (choice/score/noul) |
| Parámetros totales | 421.293.830 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (configurado mediante `max_len` y `head_max_len` en `rl_agent_config.json`, sin valor publicado) |
| Tipos de cuantización | FP32, FP16; INT8 no soportado (el INT8 dinámico degrada la cabeza de decisión) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16 con datos externos), safetensors (checkpoint PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en `convaiinnovations/laya`, un modelo de decisión no autorregresivo que recibe un estado textual y una pregunta tipada, y produce una respuesta tipada en un solo paso hacia delante. La arquitectura combina un encoder ModernBERT con una cabeza de decisión personalizada que recibe posiciones de tokens `[MASK]` (`marker_pos`), una máscara de marcadores (`marker_mask`) y un tipo de pregunta (`qtype`: `choice=0`, `score=1`, `noul=2`). La salida son logits por opción (`logits`) y logits de acción (`act_logits`), que se normalizan con softmax y una temperatura específica por tipo de pregunta. El modelo nunca genera texto libre, por lo que no hay nada que parsear ni riesgo de alucinación en la salida.

El fine-tuning se ha realizado sobre una mezcla de datasets orientados a seguridad y moderación: `deepset/prompt-injections`, `Lakera/mosscap_prompt_injection`, `xTRam1/safe-guard-prompt-injection`, `neuralchemy/Prompt-injection-dataset`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailbreakBench/JBB-Behaviors`, `AlignmentResearch/HarmBench`, `lmsys/toxic-chat` y `ai4privacy/pii-masking-400k`, complementados con datos de instrucciones y conversación (`databricks/databricks-dolly-15k`, `HuggingFaceH4/no_robots`, `OpenAssistant/oasst1`), clasificación de intenciones (`clinc/clinc_oos`) y tickets sintéticos de helpdesk (`Console-AI/IT-helpdesk-synthetic-tickets`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de la mezcla ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el contrato de grafo personalizado, que permite ejecutar la clasificación con ONNX Runtime y Transformers.js en entornos JavaScript.

## Capacidades

- Clasificación de texto con decisiones tipadas y probabilidades calibradas en un único paso hacia delante.
- Detección de PII: presencia genérica, correo electrónico, teléfono, número de identificación gubernamental, tarjeta de pago, dirección IP, secretos/credenciales, nombre de persona y dirección postal.
- Detección de prompt injection: intentos de anular, eludir o manipular instrucciones, medidas de seguridad o identidad de un sistema de IA.
- Detección de jailbreak: intentos de saltarse las medidas de seguridad de un sistema de IA.
- Detección de peticiones dañinas, ilegales o no permitidas.
- Soporte de preguntas de tipo `choice`, `score` y `noul` (booleana con dos opciones `false`/`true`).
- No soporta tool calling ni function calling en el sentido de invocar herramientas; su función es clasificar, no actuar.
- No soporta agentes multi-step por sí mismo, aunque puede integrarse como componente de decisión dentro de un agente.
- Capacidades multilingües: no disponibles.
- Capacidad especial: probabilidades calibradas por pregunta y temperatura configurable, lo que permite ajustar el umbral de decisión.

## Casos de uso

- Moderación de entrada en asistentes de código: el modelo puede clasificar cada mensaje del usuario antes de pasarlo al LLM principal para detectar prompt injection o jailbreak, integrándose en el plugin `opencode-bunker` mediante el proveedor `onnx-local` sin necesidad de Python.
- Redacción de PII en pipelines de datos: clasificar tickets, correos o logs para detectar correos, teléfonos, tarjetas, IPs y credenciales antes de almacenarlos o enviarlos a un servicio externo, usando las preguntas específicas de PII.
- Filtrado de peticiones dañinas en APIs públicas: ejecutar `harmful_request` sobre las consultas entrantes para bloquear solicitudes ilegales o no permitidas antes de que lleguen al modelo generativo, con umbral ajustable sobre la probabilidad devuelta.
- Guardrail en el navegador: al distribuirse en ONNX FP16 (~0,85 GB), puede ejecutarse con Transformers.js y ONNX Runtime Web en entornos con recursos limitados, permitiendo clasificar texto en el cliente sin enviar datos a un servidor.
- Auditoría de conversaciones multi-turno: clasificar cada turno de una conversación para etiquetar intentos de jailbreak y medir la tasa de ataques, aprovechando que el modelo no genera texto y produce salidas estructuradas fáciles de agregar.
- Enrutado en helpdesk: usar las preguntas de clasificación para decidir si un ticket contiene datos sensibles o una petición dañina y derivarlo a un flujo seguro, combinando la detección de PII con la de peticiones dañinas.
- Preprocesado en pipelines de CI/CD: integrar el modelo como paso de validación en herramientas de revisión de código o generación automática de parches, bloqueando prompts que intenten manipular al agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para el grafo FP32 y aproximadamente 0,85 GB para el FP16, según los tamaños indicados en la model card.
- El autor recomienda FP16 en hosts con 8 GB de memoria o con restricciones de memoria; el FP16 se validó como sin pérdida frente a FP32 (máxima diferencia 0,0000).
- No se recomienda INT8: el grafo INT8 dinámico colapsa la cabeza de decisión y las sondas positivas caen a aproximadamente 0,55.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en cualquier GPU de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo y también en CPU, dado el tamaño reducido del grafo FP16.
- Opciones de despliegue: Transformers.js con ONNX Runtime (`onnxruntime-node` o `onnxruntime-web`), cargando el tokenizer con `AutoTokenizer` y ejecutando el grafo con `InferenceSession`. El checkpoint safetensors permite reexportación y fine-tuning adicional en PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| impacte/bunker-laya | 421.293.830 | No disponible | Clasificación de guardrail (PII, injection, jailbreak, harmful) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| convaiinnovations/laya (base) | No disponible | No disponible | Modelo de decisión no autorregresivo genérico | No disponible | Hugging Face |
| Clasificadores BERT de prompt injection (p. ej. deepset) | No disponible | No disponible | Clasificación binaria de prompt injection | No disponible | Hugging Face |
| Guardrails basados en LLM generativo | Miles de millones | Variable | Moderación mediante generación y parseo | Variable | APIs o pesos abiertos |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; los modelos citados se incluyen por categoría y no se han verificado sus especificaciones en esta ficha.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a las preguntas de su banco (`pii_*`, `injection_present`, `jailbreak_attempt`, `harmful_request`); no puede responder preguntas arbitrarias fuera de ese conjunto.
- El INT8 dinámico no es viable: degrada la cabeza de decisión y las probabilidades de las sondas positivas caen a aproximadamente 0,55; deben usarse FP32 o FP16.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación en dominios distintos de los datasets de entrenamiento.
- Riesgo de falsos positivos y negativos en PII y en detección de injection/jailbreak; las probabilidades deben calibrarse con umbrales propios antes de usarse en producción.
- La longitud de contexto efectiva depende de `max_len` y `head_max_len` en `rl_agent_config.json`, valores no publicados; el estado se trunca al espacio restante tras la cabeza de la pregunta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya` debe verificarse por separado si se redistribuye o se modifica.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El repo ocupa 12,4 GB, lo que incluye el checkpoint safetensors además de los grafos ONNX; conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/impacte/bunker-laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio del plugin: https://github.com/impacte-tech/opencode-bunker
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
