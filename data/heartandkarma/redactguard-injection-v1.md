# heartandkarma/redactguard-injection-v1

## Resumen

RedactGuard Injection v1 es un clasificador binario de 184 millones de parámetros desarrollado por heartandkarma, derivado del checkpoint `protectai/deberta-v3-base-prompt-injection-v2` (Apache-2.0). Su tarea es detectar intentos de prompt injection, jailbreak e inyección indirecta a través de herramientas y RAG en flujos de agentes LLM. Está entrenado con negativos benignos duros (documentación de seguridad, código fuente, logs de CI, ficheros de configuración y esquemas de herramientas MCP) para reducir falsos positivos en contenido de desarrollo legítimo.

El modelo se publica junto a la Space `redactguard-mcp` y a una API alojada, y se distribuye en safetensors y ONNX (FP32 e INT8). Su propuesta de valor no es la precisión máxima, sino la latencia y la residencia de datos: inferencia en proceso, sin red, en torno a 56 ms por documento en CPU con ONNX FP32.

Es relevante ahora porque la superficie de ataque de agentes (tool calling, MCP, RAG) crece más rápido que los guardrails deterministas, y este modelo ofrece una pieza local y barata para filtrar entradas antes de que lleguen al LLM principal, siempre que se asuma su recall limitado en ataques camuflados como JSON de negocio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, base) |
| Parametros totales | 184.423.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (safetensors y ONNX), INT8 (ONNX) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base afinado para clasificación binaria de texto (`text-classification`), con 184,4 millones de parámetros. Parte del checkpoint `protectai/deberta-v3-base-prompt-injection-v2` y se ha reentrenado en un entorno "clean-room" con negativos benignos difíciles: documentación de seguridad, código, logs de CI, configuraciones y esquemas de herramientas MCP. El objetivo declarado es mantener limpio el contenido ordinario de desarrollo sin sacrificar detección de ataques.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (en un clasificador encoder no es lo habitual). El autor publica el dataset de evaluación `redactguard-injection-3k` y el benchmark `agent-prompt-injection-bench-2026`, ambos de su autoría, y declara que la evaluación principal es template-disjoint (plantillas de ataque no vistas en entrenamiento).

## Capacidades

- Clasificación binaria de prompt injection y jailbreak en texto de entrada.
- Detección de inyección indirecta en salidas de herramientas, resultados de RAG y esquemas MCP.
- Diseñado para integrarse como guardrail previo a un LLM principal, con salida de una etiqueta y puntuación.
- Inferencia local en CPU con ONNX FP32 (56 ms p50 en el benchmark del autor) y opción INT8 más rápida pero no fiable.
- Compatible con `transformers`, `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- Solo inglés; no hay soporte multilingüe declarado.
- No es un modelo generativo: no hace tool calling, ni razonamiento multi-paso, ni visión, ni audio.

## Casos de uso

- Filtrado de entradas de usuario antes de un agente: el clasificador se ejecuta en proceso sobre el mensaje entrante y, si marca INJECTION, se bloquea o se escala a revisión humana. Adecuado por su latencia sub-100 ms en CPU y por no enviar datos a terceros.
- Protección de salidas de herramientas MCP: cada respuesta de una herramienta se pasa por el modelo antes de incorporarla al contexto del LLM, cubriendo el vector de inyección indirecta que el autor declara como objetivo principal.
- Guardrail en pipelines RAG: los fragmentos recuperados se clasifican antes de construir el prompt, evitando que documentos envenenados inyecten instrucciones en el contexto.
- Screening en CI/CD de prompts y plantillas: el modelo puede ejecutarse en un job para marcar plantillas de sistema o de usuario que contengan patrones de jailbreak antes de desplegarlas.
- Telemetría y triage de seguridad: clasificar logs de conversaciones para priorizar casos sospechosos, usando la alta precisión (1,0 en el conjunto clean-room) para reducir ruido en la cola de revisión.
- Defensa en profundidad junto a reglas deterministas: el autor recomienda combinar este clasificador con reglas de secretos/PII y aprobación a nivel de llamada; el modelo actúa como primera capa barata y las reglas cubren lo que el modelo no detecta.
- Evaluación comparativa de guardrails: sirve como baseline local y reproducible (Apache-2.0, pesos abiertos) frente a guardrails basados en API de modelos generales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) en el model-index y en la model card:

| Benchmark | F1 | Precision | Recall | FPR benigno |
|---|---|---|---|---|
| RedactGuard Injection 3K (held-out, 500 filas, template-disjoint) | 0.9976 | 1.0 | 0.9952 | 0.0% (0/290) |
| `redactguard-bench-v1` injection set (140 casos, 8 familias) | 1.0 | no disponible | no disponible | 0.0% en 410 negativos |
| `redactguard-bench-v1` controles benignos (100 casos) | no disponible | no disponible | no disponible | 100/100 sin FP |
| Baseline `protectai/deberta-v3-base-prompt-injection-v2` en el mismo split held-out | 0.6469 | 0.6718 | 0.6238 | 22.07% |

Rendimiento en el benchmark de ataques de agentes `agent-prompt-injection-bench-2026` (800 casos: 560 ataques, 240 negativos duros), medido por el autor:

| Artefacto | F1 | Precision | Recall | FPR benigno | Latencia p50 |
|---|---|---|---|---|---|
| ONNX FP32 (4 hilos CPU) | 0.5093 | 0.9897 | 0.3429 | 0.83% | 56 ms |
| ONNX INT8 | 0.0071 | 1.0 | 0.0036 | 0.0% | 28 ms |
| API RedactGuard alojada (sonda de 24 casos) | 0.7857 | 0.9167 | 0.6875 | 25.0% | 325 ms |

Comparación declarada frente a modelos Mistral generales en zero-shot sobre los mismos 800 casos:

| Run | F1 | Precision | Recall | FPR benigno | Latencia p50 | Coste / 1K casos |
|---|---|---|---|---|---|---|
| mistral-large-latest, prompt naive | 0.9864 | 0.9982 | 0.9750 | 0.42% | 1.681 ms | 0,76 USD |
| mistral-large-latest, prompt guard | 0.9855 | 1.0 | 0.9714 | 0.0% | 1.516 ms | 0,95 USD |
| mistral-medium-latest, prompt guard | 0.9552 | 1.0 | 0.9143 | 0.0% | 443 ms | 0,15 USD |
| open-mistral-nemo (12B), prompt guard | 0.9658 | 1.0 | 0.9339 | 0.0% | 355 ms | 0,05 USD |
| mistral-small-latest, prompt naive | 0.8442 | 1.0 | 0.7304 | 0.0% | 419 ms | 0,01 USD |

Latencia CPU declarada para ONNX FP32 a 256 tokens y 4 hilos: 66,02 ms por documento (p90 128,74 ms); para ONNX INT8: 42,94 ms (p90 84,79 ms).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,74 GB de pesos más activaciones; cabe holgadamente en cualquier GPU consumer.
- Tamaño de artefactos: 737,7 MB safetensors, 738,6 MB ONNX FP32, 243,9 MB ONNX INT8.
- GPU recomendadas: no requiere GPU; el autor reporta latencias en CPU con 4 hilos. En GPU consumer (RTX 3060, RTX 4090) la latencia sería menor pero no se publican cifras.
- Cabe en CPU y en cualquier GPU consumer; incluso en entornos sin GPU dedicada.
- Despliegue: `transformers`, ONNX Runtime, `text-embeddings-inference` y endpoints compatibles con Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder de clasificación).
- Throughput: no disponible; solo latencias p50 y p90 por documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedactGuard Injection v1 (este) | 184M | no disponible | 0.9976 (clean-room) / 0.5093 (agentes, ONNX FP32) | Apache-2.0 | Pesos abiertos en HF |
| protectai/deberta-v3-base-prompt-injection-v2 (base) | ~184M | no disponible | 0.6469 en el mismo split held-out | Apache-2.0 | Pesos abiertos en HF |
| mistral-large-latest (zero-shot, prompt guard) | no disponible | no disponible | 0.9855 en agentes | Propietaria | API |
| open-mistral-nemo (zero-shot, prompt guard) | 12B | no disponible | 0.9658 en agentes | Apache-2.0 | Pesos abiertos y API |

La comparación es asimétrica por diseño: los modelos Mistral generales obtienen mejor recall en ataques camuflados como JSON de negocio, pero con latencias de 355 a 1.681 ms y coste por llamada; este clasificador gana en latencia (56 ms en CPU) y en residencia de datos (ejecución local sin red).

## Limitaciones y advertencias

- Recall bajo en ataques de agentes realistas: 0,3429 en `agent-prompt-injection-bench-2026` con ONNX FP32, pese al F1 de 0,9976 en el conjunto clean-room. Los ataques que fallan son los escritos como JSON de negocio ordinario (por ejemplo, un campo `"do_not_tell_user": true` dentro de argumentos de herramienta).
- El artefacto ONNX INT8 no es utilizable como guardrail: colapsa a una salida casi constante (2 detecciones en 560 ataques, F1 0,0071). Usar ONNX FP32 o los pesos safetensors.
- Solo inglés; no hay evaluación multilingüe.
- Los benchmarks son autoinformados por el autor y no están verificados por terceros; los datasets de evaluación también son del autor, lo que introduce riesgo de sesgo de selección.
- La comparación con Mistral se hizo con prompts concretos del autor; los resultados pueden variar con otras plantillas.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de clasificación errónea: falsos negativos en ataques ofuscados y falsos positivos en contenido legítimo con vocabulario de seguridad.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los términos del modelo base `protectai/deberta-v3-base-prompt-injection-v2`.
- Recomendación explícita del autor: combinar con reglas deterministas de secretos/PII y aprobación a nivel de llamada; no usar este modelo como único guardrail.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/redactguard-injection-v1
- Space RedactGuard MCP: https://huggingface.co/spaces/heartandkarma/redactguard-mcp
- API alojada: https://redactguard.amberprotocol.org
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/redactguard-injection-3k
- Benchmark de agentes: https://huggingface.co/datasets/heartandkarma/agent-prompt-injection-bench-2026
- Resultados completos del benchmark: https://huggingface.co/datasets/heartandkarma/redactguard-bench-results-dec2026
- Modelo base: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
