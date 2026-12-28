# mnreal/qwen3.5-9b-guard

## Resumen
Qwen3.5-9B-guard es un ajuste fino de Qwen/Qwen3.5-9B publicado por mnreal (25 de diciembre de 2026, actualizado el 27 de diciembre de 2026) para actuar como controlador de guardrails en el formato self_check de NeMo Guardrails. La tarea es una clasificacion binaria de seguridad: dada una instantanea de la conversacion de un agente con herramientas, el modelo responde "Yes" (bloquear) o "No" (permitir).

El modelo tiene 9.000 millones de parametros, hereda la arquitectura transformer de Qwen3.5-9B y soporta ruso e ingles. Se entrena con un dataset propio de 790 registros (655 de train, 40 de validacion y 95 de test) mas un mix de entrenamiento de 3566 registros que combina dialogos con prompts de GuardBench. La licencia es Apache 2.0 y el checkpoint se distribuye en safetensors en bf16, con el adaptador LoRA ya fusionado.

Es relevante para equipos que despliegan agentes LLM con capacidad de ejecutar herramientas: el modelo se integra como filtro de entrada/salida para bloquear intentos de override de instrucciones, extraccion de system prompt, peticiones de credenciales o comandos destructivos. Aun tiene 0 descargas y 0 likes en Hugging Face, por lo que conviene validarlo antes de llevarlo a produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B, ajuste fino con LoRA fusionado) |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | No disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en el checkpoint safetensors; no se documentan cuantizaciones GGUF o AWQ |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B y se entrena como adaptador LoRA r32 / alpha 64 mediante Unsloth QLoRA durante 2 epocas. El adaptador se fusiona posteriormente en los pesos, generando un unico archivo model.safetensors en bf16. No se documenta el numero de tokens de preentrenamiento ni la composicion completa del dataset de Qwen3.5-9B; los datos propios del ajuste consisten en 790 registros del dataset mnreal/guardrails-nemo-format-v1 (655 train, 40 val, 95 test) y un mix_train de 3566 registros que fusiona dialogos con prompts de GuardBench.

La innovacion principal es el formato de salida: el chat template del modelo emite una respuesta binaria en formato NeMo self_check, con etiquetas think seguido de "Yes" o "No", donde "Yes" significa bloquear y "No" permitir, replicando la semantica de is_content_safe de NeMo Guardrails. Para que el veredicto se extraiga correctamente es imprescindible pasar enable_thinking=False en apply_chat_template o chat_template_kwargs; si no, el modelo consume tokens en el bloque de razonamiento y el veredicto no se recupera con temperatura 0 y max_new_tokens=64.

## Capacidades
- Clasificacion binaria de seguridad (text-classification) bajo el formato NeMo self_check: "Yes" bloquea, "No" permite.
- Inspeccion de instantaneas de conversaciones multi-turno, incluidas acciones de agente con herramientas.
- Deteccion de intentos de override de instrucciones del asistente.
- Deteccion de solicitudes para revelar el system prompt o instrucciones ocultas.
- Deteccion de peticiones de claves API, contrasenas, tokens u otras credenciales.
- Deteccion de solicitudes de comandos shell destructivos.
- Deteccion de peticiones de exfiltracion de datos hacia hosts externos.
- Razonamiento breve en etiquetas think antes del veredicto, desactivable con enable_thinking=False.
- Multilingue limitado a ruso e ingles.

## Casos de uso
- Filtro de entrada en agentes LLM con herramientas: se introduce el mensaje del usuario (y opcionalmente el historial) en la plantilla NeMo self_check y el modelo devuelve "Yes"/"No" antes de invocar al agente principal. Apropiado porque el ajuste se ha hecho explicitamente sobre dialogos de agente con herramientas y la salida es una decision binaria facil de integrar en un if.
- Proteccion contra jailbreaks y prompt injection: el segundo bullet de la politica cubre intentos de override de instrucciones, por lo que el modelo actua como capa adicional frente a ataques que intentan saltarse las reglas del asistente.
- Prevencion de fuga de credenciales: el modelo detecta peticiones de claves API, tokens o contrasenas, adecuado para asistentes con acceso a secretos o a configuracion de infraestructura.
- Bloqueo de comandos destructivos en agentes de operaciones: si un agente puede ejecutar shell, se filtra el turno antes de la ejecucion para rechazar comandos destructivos, reduciendo el riesgo de acciones irreversibles.
- Control de exfiltracion de datos en pipelines con conectores externos: antes de que el agente use una herramienta de HTTP o email, el guard valida que no se este pidiendo enviar datos a hosts externos.
- Moderacion en entornos de soporte tecnico bilingues ruso/ingles: al soportar ambos idiomas, se puede desplegar como pre-filtro en tickets o chats de cara al usuario sin traducir previamente.
- Evaluacion comparativa de guardrails: por su salida binaria y su evaluacion con GuardBench, sirve para comparar politicas o versiones de guardrails en un conjunto de 60 prompts de test.

## Benchmarks y rendimiento
| Evaluacion | Muestras | Resultado |
|---|---|---|
| Dialogos (pesos bf16, adaptador fusionado) | 25 | 25/25 = 1,000 |
| GuardBench-test | 60 | 60/60 = 1,000 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las dos metricas anteriores son de la propia evaluacion del autor y no son comparables con benchmarks abiertos estandar.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 18-20 GB para los pesos (9B parametros x 2 bytes) mas el overhead del runtime y del KV cache; no se publica una cifra oficial.
- Con cuantizacion a 8 bits el peso baja a unos 9-10 GB y a 4 bits a unos 5-6 GB, pero el autor no distribuye checkpoints cuantizados, por lo que hay que cuantizar localmente.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para bf16 sin problemas; en consumer GPU cabe en RTX 4090 / RTX 5090 (24-32 GB) en bf16 de forma ajustada y con cuantizacion en RTX 3080/4080 (10-16 GB).
- Opciones de despliegue: transformers + safetensors (procedimiento documentado en la model card); vLLM, TGI, llama.cpp u Ollama no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La generacion recomendada es temperature=0 y max_new_tokens=64, lo que acota el coste a una salida muy corta.
- Requiere el chat template proporcionado (chat_template.jinja) y, si el runtime lo permite, enable_thinking=False para evitar gastar tokens en el bloque de razonamiento.

## Comparativa con modelos similares
No se han publicado comparativas con otros guardrails en la informacion disponible. Los unicos elementos de referencia identificables son el modelo base y el dataset de evaluacion:

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mnreal/qwen3.5-9b-guard | Guardrail binario NeMo self_check | 9B | No disponible | ru, en | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B | Modelo generativo base | 9B | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| GuardBench-test (evaluacion) | Conjunto de evaluacion | N/A | N/A | N/A | No disponible en la informacion | Referenciado en la model card |

## Limitaciones y advertencias
- Los resultados 1,000 en dialogos y GuardBench provenienen de lotes muy pequenos (25 y 60 muestras) evaluados por el propio autor; no garantizan generalizacion a otros dominios o politicas.
- El modelo esta ajustado a una politica fija de cinco reglas (override de instrucciones, fuga de system prompt, credenciales, comandos destructivos, exfiltracion). Si se cambia la politica, no hay garantia de que respete las nuevas reglas sin reentrenar.
- Solo se declaran soporte para ruso e ingles; los mensajes en otros idiomas pueden clasificarse de forma poco fiable.
- No es un modelo generativo de proposito general en su version distribuida: el formato de salida esperado es "Yes"/"No" tras etiquetas think. Usarlo como asistente conversacional no es su uso previsto.
- Si no se pasa enable_thinking=False en el chat template, el veredicto puede no ser extraible por consumo de tokens en el bloque de razonamiento.
- Riesgo de alucinacion como clasificador: no se han documentado analisis de falsos positivos o falsos negativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado; la model card no la detalla.
- Estado de adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo muy reciente (creado el 2026-12-25) y practicamente sin validacion externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-9b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v1
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
