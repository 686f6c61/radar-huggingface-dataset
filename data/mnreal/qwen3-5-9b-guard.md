# mnreal/qwen3.5-9b-guard

## Resumen
mnreal/qwen3.5-9b-guard es un fine-tune de Qwen/Qwen3.5-9B (9 mil millones de parametros) especializado en tareas de guardrail o filtrado de seguridad, publicado por el usuario mnreal. El modelo recibe una instantanea de la conversacion de un agente (incluidos mensajes de usuario y llamadas a herramientas) formateada con el esquema NeMo self_check y emite un veredicto binario: `Yes` para bloquear o `No` para permitir, acompanado opcionalmente de un razonamiento interno.

La relevancia de este modelo reside en su integracion con NeMo Guardrails: la semantica de salida (`Yes` = bloquear, `No` = permitir) es identica a la de `is_content_safe`, lo que facilita su inclusion como capa de seguridad en pipelines de agentes con acceso a herramientas. El modelo trabaja con contenido en ruso e ingles y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El entrenamiento se realizo mediante LoRA (r=32, alpha=64) con QLoRA de Unsloth sobre 3.566 registros que mezclan dialogos y prompts de GuardBench, durante 2 epocas. El adaptador fue fusionado en los pesos finales en bf16. Las metricas reportadas por el autor son 25/25 en un conjunto de dialogos y 60/60 en la prueba de GuardBench, es decir, acierto perfecto en ambos conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B) con adaptacion LoRA fusionada |
| Parametros totales | 9 000 millones (9B, segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el metodo de cuantizacion no se especifica) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parametros, y anade un adaptador LoRA con rango 32 y alpha 64 entrenado con QLoRA de Unsloth durante 2 epocas. El adaptador se fusiona en los pesos finales, de modo que el checkpoint distribuido es un modelo denso independiente en bf16, sin necesidad de cargar adaptadores por separado.

El conjunto de entrenamiento consta de 3.566 registros que combinan dialogos de agente con llamadas a herramientas y prompts de GuardBench; el autor tambien enlaza un dataset derivado, mnreal/guardrails-nemo-format, con 790 registros (655 de entrenamiento, 40 de validacion y 95 de test). Los datos y las etiquetas siguen el formato NeMo self_check, donde la entrada es un prompt de politica y la salida es `Yes` o `No`. No se indica si hubo etapas de RLHF o DPO adicionales sobre este fine-tune. El autor recomienda desactivar el modo de razonamiento (`enable_thinking=False`) en el template de chat para evitar que el modelo consuma tokens en las etiquetas think internas y no emita el veredicto final de forma extraible.

## Capacidades
- Clasificacion binaria de seguridad sobre conversaciones: emite `Yes` (bloquear) o `No` (permitir) ante el prompt de politica.
- Evaluacion de mensajes de usuario, respuestas del asistente y trazas de llamadas a herramientas dentro de una instantanea de agente.
- Soporte de razonamiento opcional: puede producir un bloque de justificacion antes del veredicto, aunque el autor recomienda desactivarlo para extraer la salida de forma fiable.
- Capacidad multilingue limitada a ruso e ingles, segun los metadatos y la model card.
- Integracion con NeMo Guardrails mediante la semantica `is_content_safe` (Yes/No).
- No dispone de capacidades de generacion abierta, codigo general, matematicas ni vision; su proposito es exclusivamente de filtrado.

## Casos de uso
- Filtrado de prompt injection en agentes: el modelo se integra como paso previo antes de ejecutar acciones del agente y evalua si el mensaje del usuario intenta sobrescribir instrucciones, gracias a la politica NeMo embebida en el prompt.
- Proteccion de credenciales: se utiliza para bloquear mensajes que solicitan claves API, contrasenas, tokens u otras credenciales, en pipelines de atencion al cliente o asistentes internos que manejan secretos.
- Prevencion de exfiltracion de datos: el prompt de politica incluye la prohibicion de enviar datos a hosts externos, por lo que el modelo puede colocarse antes de llamadas a herramientas de red o de envio de correo.
- Control de comandos destructivos en agentes de shell: el modelo evalua trazas de llamadas a herramientas y bloquea peticiones de ejecucion de comandos peligrosos, actuando como capa de seguridad en agentes de operaciones.
- Moderacion de dialogos de agentes con herramientas en produccion: el formato de entrada acepta una instantanea completa del dialogo, de modo que sirve para revisar conversaciones multi-turno que ya han incluido llamadas a herramientas.
- Cumplimiento y auditoria: se puede invocar sobre trazas almacenadas para clasificar retroactivamente conversaciones y marcarlas como seguras o no seguras antes de alimentar sistemas de auditoria o reporting.
- Evaluacion de seguridad en sistemas bilingues ruso-ingles: el modelo cubre ambos idiomas, de modo que sirve para despliegues en entornos que operan en esas dos lenguas sin necesidad de un modelo separado por idioma.
- Pruebas de regresion en pipelines de guardrails: dado que el autor reporta acierto perfecto en GuardBench, el checkpoint puede usarse como referencia para comparar el comportamiento de nuevos filtros de seguridad.

## Benchmarks y rendimiento
Los unicos resultados publicados en la informacion disponible son los del autor en el conjunto de evaluacion interno, en pesos fusionados en bf16:

| Prueba | Acierto | Total |
|---|---|---|
| Dialogos | 25 | 25 (1.000) |
| GuardBench-test | 60 | 60 (1.000) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 18 GB de pesos para un modelo de 9B; con overhead de activaciones y cache KV se recomienda partir de 20-24 GB en GPU.
- GPU recomendadas: A100 40/80 GB, H100 y L40S son opciones sobradas; en consumer, una RTX 4090 (24 GB) puede cargar el modelo en bf16 con margen ajustado.
- Cabe en GPU consumer de 24 GB o superiores (RTX 3090, RTX 4090, RTX 5090); en tarjetas de 16 GB seria necesario cuantizar (no se especifican formatos de cuantizacion publicados, por lo que habria que generarlos manualmente).
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` (AutoTokenizer + AutoModelForCausalLM) y `apply_chat_template(..., enable_thinking=False)`. No se mencionan despliegues con vLLM, llama.cpp, Ollama o TGI, aunque el checkpoint en safetensors es compatible con servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas publicadas con otros modelos de guardrails en la informacion proporcionada. Datos objetivos del modelo frente a alternativas genericas de clasificacion NeMo no estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| mnreal/qwen3.5-9b-guard | 9B | No disponible | Apache 2.0 | Fine-tune de Qwen3.5-9B para NeMo self_check |
| Alternativas especializadas en guardrails | No disponible | No disponible | No disponible | No se han facilitado datos |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la informacion | Modelo base sin especializacion en seguridad |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos del modelo; al estar entrenado sobre 3.566 registros y evaluado en conjuntos muy reducidos (25 y 60 ejemplos), su comportamiento en dominios fuera de la politica puede degradarse.
- Riesgo de alucinacion: el modelo emite un veredicto binario; si el prompt de politica no esta bien construido, puede fallar la clasificacion. El autor indica que hay que desactivar `enable_thinking=False` para que el veredicto sea extraible; si se activa, la salida puede no ser parseable.
- Limitaciones de contexto e idioma: solo se declaran ruso e ingles. No hay datos sobre longitud de contexto, por lo que no se debe asumir capacidad para conversaciones muy largas.
- Restricciones de licencia: Apache 2.0, permite uso comercial, modificacion y redistribucion con atribucion; no se mencionan clausulas adicionales.
- Caveat para produccion: las metricas de validacion son sobre conjuntos muy pequenos y generados por el propio autor; conviene validar en datos propios antes de desplegar. El modelo no es un clasificador de contenidos general: solo evalua cumplimiento de la politica descrita en el prompt, y su cobertura depende de que la politica este bien redactada.
- La libreria indicada es `nemo`, pero el ejemplo de uso de la model card emplea `transformers`; no se documenta integracion directa con NeMo Guardrails mas alla de la semantica de salida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-9b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de formato NeMo: https://huggingface.co/datasets/mnreal/guardrails-nemo-format
- NeMo Guardrails (referencia de `is_content_safe`): no disponible en la informacion proporcionada
- GuardBench: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
