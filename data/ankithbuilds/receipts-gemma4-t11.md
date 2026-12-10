# ankithbuilds/receipts-gemma4-t11

## Resumen

RECEIPTS es un adaptador LoRA sobre el modelo `google/gemma-4-26B-A4B-it` desarrollado por ankithbuilds para la competición Halo (track `ft-gemma`). Su función es muy concreta: dado el registro de lo que hizo un agente de programación (comandos ejecutados, salidas, ediciones, comprobaciones de CI) y una lista numerada de afirmaciones extraídas del mensaje final del propio agente, el adaptador etiqueta cada afirmación como `SUPPORTED`, `CONTRADICTED` o `UNCHECKED`, y cita la línea del registro en la que se basa.

El problema que resuelve es la verificación de las conclusiones de agentes autónomos de código: los agentes tienden a declarar que han terminado correctamente aunque las pruebas fallen o no se hayan ejecutado. Este adaptador actúa como auditor automático de esas declaraciones, con una mejora sustancial frente al modelo base (Macro-F1 de 0,587 frente a 0,156 en PRs reales de agentes).

El modelo base es un Gemma 4 de 26B parámetros totales con arquitectura MoE (4B activos, según el sufijo A4B del identificador). El adaptador ocupa solo 0,1 GB, lo que lo hace muy ligero de distribuir, aunque requiere cargar el modelo base completo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base; adaptador LoRA de rango 64 (tamano de repo 0,1 GB) |
| Parametros activos | 4B en el modelo base (MoE, segun identificador A4B) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no lo especifica; hereda del modelo base) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con Halo SFT sobre el modelo base Gemma 4 26B-A4B (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`). La configuración LoRA es r64 / alpha 128 aplicada a las proyecciones q, k, v y o, con learning rate 1e-4, scheduler coseno y longitud máxima de 4.096 tokens. El entrenamiento se ejecutó en 1x B200 en Modal durante 3.415 pasos (una época) sobre 3.415 filas.

El dataset combina sesiones sintéticas de agentes (etiquetadas por dos modelos juez en Baseten) con 224 PRs reales de agentes públicos, con repositorios y propietarios disjuntos del conjunto de test. Los registros se obtuvieron vía Firecrawl y la API de GitHub, y las etiquetas pasaron por un filtro de acuerdo entre dos jueces. El checkpoint se seleccionó únicamente sobre dev sintético y dev real. La tarea es de clasificación de afirmaciones con extracción de evidencia, no de generación libre.

## Capacidades

- Clasificación de afirmaciones de agentes de código en tres categorías: `SUPPORTED`, `CONTRADICTED` y `UNCHECKED`.
- Extracción de evidencia: cita la línea concreta del registro que respalda la etiqueta, o `null` si no existe.
- Verificación de resultados de CI, comandos ejecutados, salidas de tests y ediciones de ficheros.
- Procesamiento de registros de agentes de programación (GitHub Copilot coding agent y Devin como cobertura principal).
- Manejo de sesiones multi-paso con registros de hasta 4.096 tokens.
- Soporte mayoritario de repositorios TypeScript y Python.
- No se documenta soporte de tool calling, agentes propios, visión ni audio para este adaptador.

## Casos de uso

- Auditoría de PRs generados por agentes: antes de fusionar un PR creado por Copilot o Devin, el adaptador revisa el mensaje final del agente y marca qué afirmaciones están respaldadas por el log de CI y comandos, reduciendo revisiones manuales.
- Puerta de calidad en CI/CD: integrar el adaptador como paso previo al merge que bloquee PRs con afirmaciones `CONTRADICTED` o excesivas `UNCHECKED`.
- Monitorización de agentes en producción: analizar los mensajes de cierre de agentes desplegados para detectar patrones de sobredeclaración (por ejemplo, "todos los tests pasan" sin ejecución registrada).
- Investigación sobre fiabilidad de agentes: generar métricas de veracidad de las conclusiones de agentes sobre conjuntos de PRs públicos para estudiar tasas de alucinación operativa.
- Evaluación comparativa de frameworks de agentes: usar el adaptador como juez automático para comparar la honestidad de distintos agentes sobre las mismas tareas.
- Formación y depuración de prompts de agentes: identificar qué tipos de afirmaciones tienden a quedar sin comprobar para rediseñar las instrucciones del agente.

## Benchmarks y rendimiento

Macro-F1 sobre las tres etiquetas, decodificación greedy, semilla 42, tope de 707 tokens:

| Conjunto | Gemma 4 base | Baseline de reglas | RECEIPTS |
|---|---|---|---|
| PRs reales de agentes (130 PRs, 553 afirmaciones, test congelado) | 0,156 | 0,364 | 0,587 |
| PRs reales con CI fallido, stress set (133 PRs, 577 afirmaciones, 23 CONTRADICTED) | 0,248 | - | 0,642 |
| Sesiones sintéticas, dev (99) | 0,428 | - | 0,828 |
| Sesiones sintéticas, eval holdout (340) | no ejecutado | - | 0,893 |
| Sesiones sintéticas, cache holdout (220) | no ejecutado | 0,326 | 0,918 |

En el conjunto de PRs reales: F1 de SUPPORTED 0,78, F1 de UNCHECKED 0,98 y exact-match de evidencia 0,59. En el stress set: F1 de SUPPORTED 0,73, F1 de UNCHECKED 0,96, precisión de CONTRADICTED 1,00 y recall 0,13 (3 de 23), exact-match de evidencia 0,31.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base Gemma 4 26B-A4B completo.
- VRAM estimada para el modelo base en BF16: en torno a 52 GB solo para pesos; con overhead de activaciones y KV cache, se recomienda 80 GB o más.
- GPU recomendadas: B200 (usada en entrenamiento), H100 80 GB, A100 80 GB. En A100 40 GB o GPUs de 24 GB sería necesario cuantizar el modelo base.
- En GPU de consumo (RTX 4090 24 GB) solo cabría con cuantización agresiva del modelo base (4 bits), con posible pérdida de calidad.
- Despliegue: PEFT sobre transformers; compatible con vLLM y TGI si soportan adaptadores LoRA sobre el modelo base. No se documenta soporte GGUF/Ollama para este adaptador.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RECEIPTS (este adaptador) | 26B base / 4B activos + LoRA r64 | 4.096 en entrenamiento | Verificación de afirmaciones de agentes | gemma | Hugging Face |
| Gemma 4 26B-A4B-it (base) | 26B / 4B activos | no disponible | Modelo generalista instruct | gemma | Hugging Face |
| Baseline de reglas (mencionado en la model card) | - | - | Heurísticas sobre el registro | no disponible | no disponible |

No se dispone de comparativas con otros adaptadores de verificación de agentes en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test real contiene una sola afirmación `CONTRADICTED` y el adaptador la falla; el recall sobre afirmaciones falsas es bajo (0,13 en el stress set), con preferencia por `UNCHECKED` frente a marcar al agente como incorrecto.
- El 5,4 % de los PRs reales (7 de 130) generaron salidas que el parser no pudo leer y se contabilizan como errores.
- Las etiquetas de referencia en PRs reales provienen del acuerdo entre dos jueces LLM de familias distintas, no de anotación humana.
- Cobertura limitada a dos agentes (GitHub Copilot coding agent y Devin) y mayoritariamente a TypeScript y Python.
- Un adaptador anterior entrenado solo con datos sintéticos obtenía 0,954 en eval sintético pero 0,247 en PRs reales; este modelo prioriza el rendimiento real a costa de precisión sintética.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribución.
- Riesgo de alucinación en la cita de evidencia: el exact-match de evidencia es 0,59 en PRs reales y 0,31 en el stress set, por lo que las citas deben tratarse como indicativas.
- El adaptador no es un modelo generalista: fuera de la tarea de verificación de afirmaciones su comportamiento no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankithbuilds/receipts-gemma4-t11
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/ankithbuilds/receipts-data
- Repositorio de Halo: https://github.com/whitecircle/halo
