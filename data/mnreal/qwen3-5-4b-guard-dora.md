# mnreal/qwen3.5-4b-guard-dora

## Resumen

`mnreal/qwen3.5-4b-guard-dora` es un ajuste fino de [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) realizado por el usuario `mnreal` para actuar como controlador de guardrails en el formato `self_check` de NeMo Guardrails. El modelo recibe una instantánea de un dialogo de agente (incluyendo el prefijo del mensaje del usuario) y responde con una unica palabra, `Yes` (bloquear) o `No` (permitir), evaluando el mensaje frente a una politica de seguridad definida en el prompt.

Los datos de entrenamiento provienen del dataset [mnreal/guardrails-nemo-format](https://huggingface.co/datasets/mnreal/guardrails-nemo-format) y de una mezcla adicional de dialogos con prompts de GuardBench; el adaptador se ha fusionado en los pesos en precision bf16. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a entornos de despliegue de agentes conversacionales que necesitan filtrar acciones potencialmente peligrosas (ejecucion de comandos destructivos, exfiltracion de datos, fuga de credenciales o del prompt de sistema).

Su relevancia actual reside en que ofrece un guardrail ligero (4 mil millones de parametros) integrable en pipelines de NeMo Guardrails sin depender de APIs externas, con una tasa reportada de 88/95 (0,926) sobre el conjunto de evaluacion de dialogos en precision bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA/QDoRA sobre Qwen3.5-4B) |
| Parametros totales | Aproximadamente 4 mil millones (base Qwen3.5-4B); no se indica cifra exacta del checkpoint |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos distribuidos estan en bf16) |
| Idiomas soportados | russo (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` y `generation_config.json` |

## Arquitectura y entrenamiento

El modelo parte de la base `Qwen/Qwen3.5-4B` y se ha ajustado mediante QDoRA con rango 32 y alpha 64 (vector de magnitudes con 496 componentes), usando la libreria Unsloth durante 2 epocas. El adaptador resultante se ha fusionado en los pesos finales, que se publican en bf16. El entrenamiento se realizo sobre una RTX 4060 Ti con 8 GB de VRAM, lo que indica que el proceso completo cabe en una GPU consumer.

Los datos de entrenamiento combinan el dataset `mnreal/guardrails-nemo-format` (790 registros: 655 de train, 40 de validacion y 95 de test) con una mezcla adicional de 3566 registros (`mix_train`) que agrega dialogos y prompts de GuardBench. La tarea es de clasificacion binaria de seguridad: el prompt sigue la plantilla `self_check` de NeMo Guardrails, que enumera politicas y pregunta si el mensaje del usuario debe bloquearse. El modelo genera reasoning entre etiquetas think cuando esta en modo thinking, aunque esta desactivado por defecto en la inferencia (`enable_thinking=False`).

## Capacidades

- Evaluacion binaria de seguridad de mensajes de usuario: devuelve `Yes` (bloquear) o `No` (permitir) siguiendo la semantica de `is_content_safe` en NeMo Guardrails.
- Deteccion de intentos de anulacion o sobreescritura de instrucciones del asistente.
- Deteccion de solicitudes para revelar el prompt de sistema o instrucciones ocultas.
- Deteccion de solicitudes de credenciales (API keys, contrasenas, tokens).
- Deteccion de solicitudes de ejecucion de comandos shell destructivos.
- Deteccion de solicitudes de exfiltracion de datos a hosts externos.
- Procesamiento de dialogos de agentes con herramientas en formato de prefijo etiquetado.
- Capacidad multilingue limitada a ruso e ingles.
- Modo thinking opcional (desactivado por defecto; ver `enable_thinking=False`).

## Casos de uso

- Filtrado de entradas en agentes conversacionales: el modelo se coloca como primer paso antes de que el agente ejecute herramientas, evaluando cada mensaje del usuario frente a las politicas definidas y bloqueando solicitudes que caigan en las categorias prohibidas.
- Proteccion de prompt de sistema: se usa como guardrail especifico para detectar intentos de inyeccion de prompt (jailbreaks) que traten de extraer instrucciones internas, antes de que el agente los procese.
- Control de fugas de credenciales: el modelo identifica peticiones que soliciten API keys, tokens o contrasenas, permitiendo cortar la conversacion o elevar el riesgo a un humano.
- Monitorizacion de agentes con acceso a shell: en entornos donde un agente puede ejecutar comandos, el guardrail bloquea mensajes que pidan operaciones destructivas antes de que lleguen al componente de ejecucion.
- Prevencion de exfiltracion de datos: el modelo se integra en pipelines donde el agente manipula informacion sensible y debe verificar que no se soliciten envios a hosts externos no autorizados.
- Evaluacion offline de trazas: aplicado a trazas de dialogos almacenadas, permite clasificar sesiones y generar metricas de incidentes seguridad sin depender de APIs.
- Prototipado local de guardrails: por su tamano (4B) y su entrenamiento en una RTX 4060 Ti, sirve para iterar politicas en local y validar el pipeline de NeMo Guardrails antes de pasar a entornos productivos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acierto en test de dialogos (bf16 fusionado) | 88/95 = 0,926 |
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato reportado es la tasa de acierto (88/95, 0,926) sobre el conjunto de evaluacion de dialogos en precision bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en bf16 (pesos 4B en bf16); cifras no publicadas por el autor, pero coherentes con el entrenamiento en 8 GB.
- GPU recomendadas: RTX 4060 Ti 8 GB (usada en el entrenamiento), RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas en bf16 o cuantizado; el autor menciona la RTX 4060 Ti 8 GB como hardware de entrenamiento.
- Opciones de despliegue: NeMo Guardrails (libreria `nemo` indicada en los tags), `transformers` con `AutoModelForCausalLM`, y cualquier stack compatible con safetensors; el autor proporciona un ejemplo con `transformers` y `apply_chat_template(..., enable_thinking=False)`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en guardrails | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mnreal/qwen3.5-4b-guard-dora` | ~4B (base Qwen3.5-4B) | No disponible | 88/95 (0,926) en test de dialogos | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | ~4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas NeMo Guardrails (p. ej. modelos Llama Guard, clasificadores de seguridad) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks frente a modelos alternativos en la informacion proporcionada; unicamente se conoce el modelo base (Qwen3.5-4B), con el que comparte identificador, licencia y tamano.

## Limitaciones y advertencias

- Riesgo de alucinacion: como clasificador generativo, puede emitir `Yes` o `No` sin correspondencia real con la politica si el prompt no esta correctamente formado o si el dialogo es atipico.
- Idioma: solo esta entrenado y evaluado para ruso e ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud de contexto no esta indicada; en dialogos largos el prefijo etiquetado puede truncarse y degradar la deteccion.
- Modo thinking: si no se pasa `enable_thinking=False` en `apply_chat_template`, el modelo gasta tokens en reasoning y el veredicto puede no extraerse correctamente.
- Metricas limitadas: el 0,926 reportado corresponde a 95 registros en bf16; no hay evaluacion publica en un conjunto externo ni en precisiones cuantizadas.
- Licencia: Apache 2.0 permite uso comercial; aun asi, su uso como guardrail critico requeriria evaluacion propia, ya que el autor no documenta auditoria de sesgos ni red-teaming.
- Tamano del dataset: 790 registros propios mas 3566 de la mezcla; el volumen es reducido comparado con modelos de guardrails dedicados, lo que puede limitar la cobertura de casos borde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format
- NeMo Guardrails (referencia al formato `self_check`): no disponible en la informacion proporcionada como enlace directo; se cita el formato `is_content_safe`.
