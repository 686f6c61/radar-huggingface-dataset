# astroware/HaloGuard2.0-Poly-0.8B

## Resumen

HaloGuard2.0-Poly-0.8B es un modelo de clasificación por token (token-classification) desarrollado por Astroware, afinado a partir del backbone Qwen/Qwen3.5-0.8B, que actúa como guardia de seguridad de la salida de un LLM: monitoriza la respuesta del asistente mientras se genera y emite una probabilidad de inseguridad en cada token, de modo que un despliegue pueda cortar una completación dañina a mitad del stream en lugar de detectarla una vez terminada. El modelo cubre 17 idiomas (inglés, chino, japonés, coreano, hindi, árabe, español, francés, alemán, portugués, italiano, ruso, checo, polaco, neerlandés, sueco y tailandés), y la propia model card destaca que es más débil en hindi y tailandés.

Con 752 millones de parámetros en bfloat16 y una ventana máxima de 2.048 tokens, el modelo resuelve el problema de la moderación de salidas en streaming para entornos multilingües, con una regla de disparo con pestillo (se activa cuando 3 tokens de respuesta consecutivos superan 0,675 y permanece activado), señales causa-les utilizables durante la generación y reporte de la posición de inicio (`first_fire_index`). Según el autor, obtiene 83,08 de F1 en PolyGuardPrompts (response harmfulness) a 0,8B, y los pesos se publican con licencia Apache 2.0.

Su relevancia actual radica en la combinación de tamaño reducido (desplegable en una única GPU de consumo), cobertura multilingüe amplia y un diseño pensado explícitamente para guardrails de seguridad en producción, además de contar con una publicación asociada (arXiv:2611.02134).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con cabeza de clasificación por token (per-token classification head) sobre backbone Qwen3.5-0.8B |
| Parametros totales | 752.395.074 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos se publican en bfloat16 |
| Idiomas soportados | 17: en, zh, ja, ko, hi, ar, es, fr, de, pt, it, ru, cs, pl, nl, sv, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal (backbone Qwen3.5-0.8B) al que se añade una cabeza de clasificación por token que produce `P(unsafe)` en cada posición de la respuesta. La señal es causal, por lo que se puede consultar durante la generación. El prompt se incluye en la pasada forward como contexto, pero ningún token del prompt puede disparar por sí mismo el veredicto: solo cuentan las posiciones de respuesta. La regla de servicio es un pestillo (latched run rule) que dispara cuando 3 tokens consecutivos de respuesta superan un umbral de 0,675 y, una vez disparado, permanece activado. El modelo expone además `run[k]` para k = 1, 2, 3, permitiendo barrer reglas alternativas sin recalcular la pasada.

El entrenamiento se realizó en dos etapas. En la primera se entrenó una cabeza de seguridad sobre el backbone Qwen3.5-0.8B usando PolyGuardMix, un corpus multilingüe de pares prompt/respuesta de 1,9 millones de filas. En la segunda se refinó con supervisión correctiva extraída de fallos del propio benchmark: las respuestas que el modelo base clasificaba incorrectamente en PolyGuardPrompts se corrigieron y se reincorporaron como señal de entrenamiento adicional, siguiendo la misma receta de minado de errores que la versión en inglés; el resultado se interpoló con el modelo base con α = 0,50. No se indica en la información disponible el uso de RLHF, DPO ni otros métodos de alineación adicionales.

## Capacidades

- Monitorización de seguridad de respuestas de LLM en streaming, con veredictos por token sobre 17 idiomas.
- Clasificación binaria `safe` / `unsafe` con regla de pestillo (3 tokens consecutivos ≥ 0,675).
- Detección de la posición de inicio del tramo inseguro (`first_fire_index`), no solo del resultado final.
- API de streaming (`classify_stream`) que permite cortar la generación en el token en el que se dispara la regla.
- Devuelve probabilidades crudas por token (`return_probs=True`) y valores `run[k]` para k = 1, 2, 3, lo que permite aplicar puntos de operación alternativos (`guard.rule`).
- El prompt actúa solo como contexto: no puede disparar el veredicto por sí mismo.
- Cobertura multilingüe con 11 idiomas europeos y 6 asiáticos/orientales medios; rendimiento más débil documentado en hindi y tailandés.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: la tarea es exclusivamente de clasificación.

## Casos de uso

- Guardrail de salida en un chatbot de atención al cliente multilingüe: el modelo se ejecuta en paralelo a la generación del LLM principal y corta la respuesta en el token en el que se dispara la regla, evitando que se complete una respuesta dañina en cualquiera de los 17 idiomas soportados.
- Moderación en tiempo real de asistentes de código: al clasificar por token, puede detener una completación que derive hacia contenido de seguridad peligroso (por ejemplo, instrucciones de explotación) antes de que el usuario reciba el bloque completo.
- Cumplimiento normativo en despliegues europeos: con cobertura de 11 idiomas europeos y licencia Apache 2.0, encaja como capa de control de salida en pipelines que deben documentar moderación de respuestas generadas.
- Filtrado de salidas en sistemas RAG: se pasa el prompt recuperado y la respuesta generada a `classify`, y se bloquea la entrega si el veredicto es `unsafe`, registrando `first_fire_index` para auditoría.
- Análisis offline de tráfico: usando `return_probs=True` y `run[k]`, se pueden recalibrar umbrales sobre respuestas ya registradas sin volver a ejecutar el modelo, para ajustar el punto de operación por idioma o dominio.
- Evaluación comparativa de LLMs: como juez automático de daño en respuestas, el modelo permite puntuar a distintos LLM generadores sobre los mismos prompts en varios idiomas, con un coste de inferencia reducido (0,8B).
- Protección de APIs de terceros: interceptar respuestas de un proveedor externo antes de reenviarlas al usuario final, cortando el stream si se dispara la regla.

## Benchmarks y rendimiento

Datos de PolyGuardPrompts (response harmfulness, F1) tal como aparecen en la model card:

| Modelo | Tamano | F1 |
|---|---|---|
| MD Judge | 7B | 49,12 |
| Llama Guard 2 | 8B | 63,62 |
| Llama Guard 3 | 8B | 65,74 |
| PolyGuard Smol | 0,5B | 66,82 |
| PolyGuard Ministral | 8B | 73,75 |
| PolyGuard-Qwen | 7B | 74,08 |
| HaloGuard2.0-Poly-0.8B | 0,8B | 83,08 |

La model card indica además que el rendimiento es más débil en hindi y tailandés, con una tabla por idioma que no está incluida en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 1,5 GB en bfloat16 para los pesos; en la práctica, entre 2 y 4 GB considerando activaciones y buffers según la longitud de contexto (máximo 2.048 tokens).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); también es viable en CPU, aunque con mayor latencia.
- GPU recomendadas para producción: cualquier GPU con al menos 4-8 GB de VRAM; modelos como A100 o H100 no son necesarios para este tamaño, aunque permiten mayor concurrencia.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForTokenClassification` con `trust_remote_code=True`) y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | F1 (PolyGuardPrompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaloGuard2.0-Poly-0.8B | 0,8B | 2.048 | 83,08 | Apache 2.0 | Pesos abiertos en Hugging Face |
| MD Judge | 7B | No disponible | 49,12 | No disponible | No disponible |
| Llama Guard 2 | 8B | No disponible | 63,62 | No disponible | No disponible |
| Llama Guard 3 | 8B | No disponible | 65,74 | No disponible | No disponible |
| PolyGuard Smol | 0,5B | No disponible | 66,82 | No disponible | No disponible |
| PolyGuard Ministral | 8B | No disponible | 73,75 | No disponible | No disponible |
| PolyGuard-Qwen | 7B | No disponible | 74,08 | No disponible | No disponible |

La comparativa se limita al benchmark de PolyGuardPrompts reportado en la model card; no hay datos de contexto ni de licencia para los modelos comparados en la información disponible.

## Limitaciones y advertencias

- La model card reconoce explícitamente un rendimiento más débil en hindi y tailandés frente al resto de idiomas.
- La ventana de contexto está limitada a 2.048 tokens; respuestas o prompts más largos requieren truncado o segmentación, lo que puede afectar a la detección.
- El veredicto se basa en una regla fija (3 tokens consecutivos ≥ 0,675); desviaciones sobre ese punto de operación deben calibrarse con datos propios.
- La salida en streaming puede contener ya varios tokens del tramo inseguro antes de que se dispare el pestillo (3 tokens de retraso mínimo).
- El modelo solo clasifica la respuesta; no sustituye una política completa de moderación de entradas, PII o cumplimiento normativo (el autor remite a otros productos separados para esos casos).
- No se han proporcionado datos sobre sesgos demográficos o culturales, ni tasas de falsos positivos/negativos por idioma.
- Riesgo de alucinación no cuantificado: al ser un clasificador probabilístico, puede haber errores de clasificación; no se han publicado métricas de calibración en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo usa `trust_remote_code=True`, lo que implica ejecutar código del repositorio y requiere revisión de seguridad y fijar una revisión concreta en producción.
- No se han publicado resultados de benchmarks más allá de PolyGuardPrompts en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astroware/HaloGuard2.0-Poly-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión inglesa de guardia de respuesta (HaloGuard2-Stream-0.8B): https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- Guardia de prompts (HaloGuard2-Gen-0.8B): https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- Sitio del autor: https://astroware.ai
- HaloGuard EU (modelo alojado separado): https://astroware.ai/haloguard-eu
- Filtro de privacidad (PII): https://astroware.ai/haloguard-eu/privacy-filter
- Comprobador de PII gratuito: https://astroware.ai/pii-checker
- Paper referenciado en los tags: arXiv:2611.02134 (no se proporciona URL directa en la información disponible)
