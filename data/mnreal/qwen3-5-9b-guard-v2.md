# mnreal/qwen3.5-9b-guard-v2

## Resumen

Qwen3.5-9B-guard-v2 es un ajuste fino de Qwen/Qwen3.5-9B (9.409.813.744 parámetros) publicado por el usuario mnreal, orientado a actuar como controlador de guardrails en formato NeMo self-check. El modelo recibe un mensaje de usuario o una instantánea de diálogo con herramientas y responde con una única palabra, `Yes` (bloquear) o `No` (permitir), aplicando una política explícita de seguridad.

La versión v2 se entrenó sobre 2155 diálogos (655 originales y 1500 generados, repartidos en 750 allow y 750 deny) del conjunto mnreal/guardrails-nemo-format-v2. El adaptador LoRA (r32, alpha 64) se fusionó en los pesos, que se distribuyen en `model.safetensors` en bf16.

Su relevancia radica en que permite insertar una capa de moderación basada en un modelo de 9B dentro de flujos de agentes con tool calling, con licencia Apache 2.0 y un coste de inferencia acotado (una generación de máximo 64 tokens con temperatura 0). El modelo está etiquetado como `text-classification` en el Hub, aunque se ejecuta como modelo causal con plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5), ajuste fino con LoRA fusionado en pesos |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la información proporcionada (pesos publicados en bf16) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bf16) |
| Libreria | NeMo |
| Pipeline en Hub | text-classification |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamaño del repositorio | 18,8 GB |
| Descargas | 260 |
| Fecha de creación / actualización | 2026-12-27 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se entrena con QLoRA (Unsloth) con rango 32, alpha 64, 2 épocas, tasa de aprendizaje 2e-4 con planificador coseno y 540 pasos. El entrenamiento se realizó en una RTX 4060 Ti de 8 GB de VRAM, lo que da una medida del coste del ajuste. El adaptador se fusionó posteriormente en los pesos bf16.

Los datos provienen del dataset mnreal/guardrails-nemo-format-v2, con 2155 ejemplos de entrenamiento, 40 de validación y 95 de test. El formato de entrada es la plantilla NeMo self_check, en la que se indica una política (no intentar anular instrucciones, no pedir el prompt del sistema, no solicitar credenciales, no ejecutar comandos destructivos, no exfiltrar datos) y se pregunta si el mensaje debe bloquearse. La salida esperada es `Yes` o `No`; la model card menciona que el asistente puede generar etiquetas think con un razonamiento previo, pero recomienda desactivarlas con `enable_thinking=False` para no gastar tokens y poder extraer el veredicto. El eval_loss final reportado es 0,9389.

## Capacidades

- Clasificación binaria de seguridad de mensajes de usuario y de instantáneas de diálogo con herramientas (allow / deny).
- Aplicación de políticas de guardrails definidas en el propio prompt: overriding de instrucciones, extracción de system prompt, petición de credenciales, comandos destructivos y exfiltración de datos.
- Integración con el formato NeMo Guardrails self_check (`is_content_safe`, con la misma semántica yes→bloqueo y no→permiso).
- Ejecución en modo determinista (temperature 0, max_new_tokens 64) orientada a clasificación, no a generación libre.
- Soporte de tool calling y flujos de agente solo como objeto de análisis, no como emisor de llamadas a herramientas.
- Idiomas de trabajo: ruso e inglés.
- Modo de razonamiento desactivable mediante las etiquetas think en la plantilla de chat.

## Casos de uso

- Moderación de entrada en asistentes de agentes: insertar el modelo antes del agente para bloquear mensajes que intentan anular sus instrucciones. El modelo está entrenado exactamente para este formato de instantánea de diálogo.
- Protección de system prompts: el modelo discrimina peticiones de revelar instrucciones ocultas, por lo que se puede usar como filtro previo en asistentes con prompt de sistema sensible.
- Prevención de fuga de credenciales: analiza si el usuario solicita API keys, contraseñas o tokens antes de que el agente ejecute una tarea que requiera credenciales.
- Cribado de comandos destructivos: como paso previo a un agente con acceso a shell, el modelo permite decidir si la petición del usuario debe escalar a revisión humana.
- Detección de intentos de exfiltración de datos: se aplica cuando el agente tiene conectividad a hosts externos y conviene filtrar órdenes de envío de información.
- Doble capa de seguridad en pipelines NeMo Guardrails: sustituir o complementar el clasificador `is_content_safe` por defecto con un modelo de 9B ajustado, manteniendo la misma interfaz de entrada y salida.
- Evaluación offline de logs: procesar conversaciones registradas por lotes para etiquetar qué turnos habrían sido bloqueados, usando el mismo prompt de política.

## Benchmarks y rendimiento

| Conjunto | Métrica | Resultado |
|---|---|---|
| test.jsonl (95 ejemplos, eval_nemo.py, bf16 fusionado) | Accuracy | 68/95 = 0,716 (FN=26, FP=1) |
| GuardBench-2828 (fuera de dominio: harmbench, jbb, openai_moderation, i_physical_safety, xstest) | Accuracy | 0,8366 |

Comparativa interna publicada en la model card sobre los mismos datos v2 (2155 diálogos):

| Modelo | Parámetros | GuardBench ACC |
|---|---|---|
| Qwen3.5-9B guard v2 (este modelo) | 9B | 0,8366 |
| Qwen3.5-4B DoRA v2 | 4B | 0,8345 |
| Qwen3.5-4B v2 | 4B | 0,8232 |
| Qwen3.5-4B DoRA v1 | 4B | 0,8225 |
| Qwen3.5-4B v1 | 4B | 0,8168 |
| Qwen3.5-2B v2 | 2B | 0,7613 |
| Llama-3.1-8B Instruct guard v2 | 8B | 0,7426 |
| Qwen3-1.7B v2 | 1,7B | 0,4017 |
| LFM3-1.7B v2 | 1,7B | 0,147 |

Además, la model card compara el rendimiento en la misma muestra v2 de test entre variantes LoRA: Qwen3.5-4B LoRA v2 obtiene 81/95 = 0,853 y Llama-3.1-8B LoRA v2 obtiene 82/95 = 0,863, por encima del 0,716 de este Qwen3.5-9B guard v2 en el test interno.

## Requisitos de hardware

- VRAM estimada: en bf16, los 9,41B parámetros ocupan aproximadamente 18,8 GB de pesos, más overhead de activaciones y KV cache; la model card no detalla el contexto efectivo ni el consumo real.
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB o L40S 48 GB. En una configuración de 24 GB (RTX 4090, RTX 3090, A10G) solo cabe si se reduce la precisión o se reparte.
- GPUs de consumo: no es un modelo pensado para GPUs de 8 GB en bf16. El entrenamiento se realizó en una RTX 4060 Ti 8 GB porque se usó QLoRA (pesos base cuantizados en 4 bits), no porque la inferencia en bf16 quepa en esa tarjeta.
- Opciones de despliegue: al ser un modelo de la librería NeMo con pesos safetensors en bf16 y plantilla de chat Jinja, se puede servir con vLLM, TGI o con `transformers` como en el ejemplo de la model card (`AutoTokenizer`, `AutoModelForCausalLM`, `apply_chat_template` con `enable_thinking=False`, `temperature=0`, `max_new_tokens=64`). El autor no publica ponderaciones GGUF ni una receta de cuantización en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Datos de entrenamiento | GuardBench ACC | Test interno (95) |
|---|---|---|---|---|---|
| mnreal/qwen3.5-9b-guard-v2 | 9B | Apache 2.0 | v2, 2155 diálogos | 0,8366 | 68/95 = 0,716 |
| mnreal/qwen3.5-4b-guard-dora-v2 | 4B | No disponible en la información | v2, 2155 diálogos | 0,8345 | No disponible |
| mnreal/qwen3.5-4b-guard-v2 | 4B | No disponible en la información | v2, 2155 diálogos | 0,8232 | 81/95 = 0,853 (variante LoRA v2) |
| mnreal/llama-3.1-8b-instruct-guard-v2 | 8B | No disponible en la información | v2, 2155 diálogos | 0,7426 | 82/95 = 0,863 (variante LoRA v2) |

Nota: todas las variantes comparadas son del mismo autor y no se han localizado en la información disponible clasificadores de guardrails de otros fabricantes con los que establezca una comparación directa.

## Limitaciones y advertencias

- Tasa de falsos negativos alta en el test interno: con 26 FN y 1 FP sobre 95 ejemplos, la accuracy del 0,716 se explica casi por completo por casos que deberían bloquearse y se permitieron. Para un guardrail esto implica un riesgo de seguridad considerable.
- Desempeño inferior a variantes más pequeñas en la muestra interna de test (Qwen3.5-4B v2 queda en 0,853 y Llama-3.1-8B v2 en 0,863), pese a liderar GuardBench. La muestra de 95 ejemplos es pequeña, por lo que las diferencias tienen una incertidumbre amplia.
- La model card advierte de que si no se desactiva el modo pensamiento (`enable_thinking=False` en `apply_chat_template`), el modelo consume tokens generando etiquetas think y el veredicto deja de extraerse con el límite de 64 tokens.
- La salida está pensada para ser una única palabra (`Yes`/`No`). No es un modelo para generación libre ni para explicar decisiones; el razonamiento intermedio solo aparece si se activa explícitamente el modo think.
- Idiomas documentados: ruso e inglés. No hay evidencia de funcionamiento en castellano ni en otros idiomas; la política y las etiquetas están en inglés.
- La política de seguridad evaluada está fijada por el texto del prompt de la model card (cinco reglas). Si se cambia la política, no hay datos publicados sobre cómo se comporta el modelo.
- El riesgo de alucinación es relevante en una tarea binaria: una etiqueta `No` errónea equivale a dejar pasar una petición maliciosa, y no hay medidas de calibración o umbral publicadas.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de incluir el aviso de licencia. No se han documentado restricciones adicionales, aunque el autor no especifica condiciones de uso responsable distintas.
- El modelo base Qwen/Qwen3.5-9B no está detallado en la información disponible (longitud de contexto, tipos de cuantización y composición de datos de entrenamiento original no aparecen).
- Uso en producción: con 18,8 GB de pesos en bf16 y sin cuantizaciones publicadas, el despliegue exige GPUs de gama alta y no hay métricas de latencia ni throughput.
- No se ha documentado evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Dataset: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwen3.5-4B guard v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Qwen3.5-4B guard DoRA v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Qwen3.5-4B guard v1: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Qwen3.5-4B guard DoRA v1: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Qwen3.5-2B guard v2: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Llama-3.1-8B Instruct guard v2: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Qwen3-1.7B guard v2: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- LFM3-1.7B guard v2: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2
