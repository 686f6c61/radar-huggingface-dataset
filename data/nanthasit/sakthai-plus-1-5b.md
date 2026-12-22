# Nanthasit/sakthai-plus-1.5b

## Resumen

sakthai-plus-1.5b es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario Nanthasit dentro de la familia "SakThai" (House of Sak). Su objetivo es especializar un modelo de 1.500 millones de parámetros en generación de llamadas a herramientas (tool calling y function calling) con salida JSON estructurada, orientado a asistentes conversacionales y flujos de agentes en entornos con recursos limitados, incluida inferencia en CPU.

El modelo se distribuye en formato safetensors con pesos fusionados (merged) y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia actual radica en que demuestra que un modelo pequeño puede alcanzar una tasa de éxito del 100 % en generación de llamadas a herramientas válidas en JSON cuando se evalúa con llama.cpp en cuantización q4_k_m, aunque con una precisión estricta de selección y argumentos mucho más baja (33,7 %).

La model card marca este modelo como **deprecado y superado** por versiones más recientes de la misma familia (sakthai-context-3b-merged-v1 y sakthai-context-0.5b-merged-v8), con una puntuación BFCL v3 AST de referencia del 27,4 %. Aun así, sigue siendo un punto de partida útil para entender la evolución de la familia y para tareas de tool calling sencillas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, basado en Qwen/Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 (≈1,54 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible explícitamente; la evaluación se realizó en q4_k_m con llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con llama.cpp según los tags) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de aproximadamente 1,54 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con técnicas de adaptación de bajo rango, según los tags del repositorio (rsLoRA), y posteriormente se fusionaron los pesos (merged) para obtener un modelo completo listo para inferencia con transformers.

Los datos de entrenamiento declarados son dos conjuntos propios: Nanthasit/sakthai-combined-v11 (2.003 filas de ejemplos multi-fuente de tool calling) y Nanthasit/SimpleToolCalling (2.002 filas de ejemplos estructurados de function calling), lo que suma aproximadamente 4.005 ejemplos. No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo fue entrenado y evaluado con énfasis en la generación de llamadas a herramientas con argumentos en JSON, y que la evaluación de tool calling se realizó con llama.cpp en cuantización q4_k_m en tres intentos.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (chat template de Qwen2.5).
- Tool calling y function calling con salida JSON estructurada, incluyendo el formato `<tool_call>{...}` mostrado en los ejemplos de la model card.
- Selección de herramientas: capacidad de decidir qué función invocar y cuándo no invocar ninguna.
- Soporte de llamadas paralelas (parallel tool calls) según la categoría de evaluación "parallel".
- Modo asistente conversacional con instrucciones de sistema.
- Inferencia en CPU mediante llama.cpp (tag cpu-inference).
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistentes de atención al cliente con integración de herramientas: el modelo puede recibir una consulta del usuario y emitir una llamada JSON a funciones como `get_weather`, `send_email` o consultas a bases de datos, integrándose en un backend que ejecute esas llamadas. Es adecuado por su bajo coste de cómputo y su formato de salida estructurado.
- Automatización de correo y notificaciones: los ejemplos de la model card muestran la generación de llamadas `send_email` con destinatario, asunto y cuerpo, lo que permite construir flujos de automatización de comunicaciones.
- Agentes de un solo paso en pipelines ligeros: para tareas donde el modelo debe elegir una herramienta y rellenar argumentos sencillos (por ejemplo, consultas de tiempo o búsquedas de datos), el modelo ofrece una tasa de éxito del 100 % en generación de JSON válido en la evaluación declarada.
- Prototipado y desarrollo de frameworks de tool calling: por su tamaño reducido y su compatibilidad con transformers y llama.cpp, es útil como banco de pruebas para validar esquemas de herramientas, parsers de JSON y pipelines de agentes antes de pasar a modelos mayores.
- Despliegue en entornos con recursos limitados (edge o CPU): el tag cpu-inference y la evaluación en q4_k_m indican que puede ejecutarse en máquinas sin GPU dedicada, lo que lo hace apto para prototipos locales o servidores modestos.
- Clasificación y enrutamiento de intenciones con salida estructurada: la categoría `irrelevance_no_tools` con 100 % de precisión en la evaluación sugiere que el modelo puede decidir correctamente cuándo no debe invocar ninguna herramienta, útil para enrutadores de conversaciones.
- Evaluación comparativa de modelos pequeños: sirve como referencia para medir la mejora de versiones posteriores de la familia SakThai en tareas de tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. Los valores marcados como "verificado: sí" aparecen como verificados en la model card; el resto no.

| Tarea | Métrica | Valor | Verificado |
|---|---|---|---|
| Tool calling (llama.cpp, 3 intentos, q4_k_m) | Tool Call Success Rate | 1,0 (100 %) | Sí |
| Tool calling (llama.cpp, 3 intentos, q4_k_m) | Valid JSON Arguments | 1,0 (100 %) | Sí |
| Tool calling (llama.cpp, 3 intentos, q4_k_m) | Correct Answer Rate | 1,0 (100 %) | Sí |
| Tool selection (v2) | Selection Accuracy | 84,8 % | No |
| Tool selection (v2) | Arguments Accuracy | 33,7 % | No |
| Tool selection (v2) | Strict Accuracy | 33,7 % | No |
| Commonsense (lighteval) | WinoGrande (WSC) | 59,6 % | No |
| Commonsense (lighteval) | HellaSwag | 34,0 % | No |
| Math (lighteval) | GSM8K | 50,9 % | No |

Además, la model card incluye resultados de sakthai-bench-v2 (500 muestras, ejecución del 2026-08-01) con una puntuación global estricta de 39,65, selección de 39,65 y argumentos de 61,66. El desglose por categoría es el siguiente:

| Categoría | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 32,67 | 100,00 | 32,67 |
| parallel | 137 | 43,80 | 43,80 | 43,80 |
| simple | 122 | 18,85 | 18,85 | 18,85 |
| held_out | - | 16,07 | 16,07 | 16,07 |

La model card también cita una puntuación BFCL v3 AST del 27,4 % como referencia externa para este modelo, dentro del aviso de deprecación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia por tamaño (1,54 B de parámetros), en fp16 rondaría unos 3 GB de pesos, y en cuantizaciones de 4 bits (q4_k_m) aproximadamente 1 GB, aunque estos cálculos no están confirmados en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo está etiquetado como apto para inferencia en CPU (cpu-inference) y fue evaluado con llama.cpp en q4_k_m.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño, es plausible que quepa en GPU de consumo con 4-8 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: transformers (ejemplo de código incluido en la model card), llama.cpp (evaluación realizada con esta herramienta), text-generation-inference (tag text-generation-inference) y endpoints compatibles (tag endpoints_compatible). No se mencionan Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La propia model card incluye una tabla de modelos recomendados de la familia SakThai, que sirve como comparativa interna:

| Modelo | Tamaño y tipo | BFCL v3 AST | bench-v2 selection | Notas |
|---|---|---|---|---|
| sakthai-plus-1.5b (este modelo) | 1,5 B, pesos completos fusionados | 27,4 % (referencia citada en el aviso de deprecación) | 39,65 (strict) | Deprecado |
| sakthai-context-3b-merged-v6 | 3 B, pesos completos | 77,3 % | 89,4 % | Flagship de la familia |
| sakthai-context-1.5b-tools-sft-v7 | 1,5 B, adaptador LoRA | 65,6 % | 90,6 % | Mejor 1.5 B, llamadas paralelas |
| sakthai-context-0.5b-merged-v8 | 0,5 B, pesos completos | 47,6 % | 84,4 % | Edge, ~1 GB |

Frente al modelo base Qwen/Qwen2.5-1.5B-Instruct no se proporcionan métricas comparativas en la información disponible. Tampoco se ofrecen comparativas con modelos de otros autores de tamaño similar (por ejemplo, otros modelos de 1,5 B orientados a tool calling), por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- Modelo deprecado: la model card lo marca explícitamente como "Deprecated / Superseded" y recomienda usar sakthai-context-3b-merged-v1 o sakthai-context-0.5b-merged-v8 en su lugar.
- Precisión de argumentos baja: aunque la generación de JSON válido es del 100 % en la evaluación declarada, la precisión de argumentos y la precisión estricta se sitúan en el 33,7 %, lo que indica que los argumentos generados no siempre son correctos.
- Rendimiento débil en categorías específicas: en sakthai-bench-v2, las categorías "simple" (18,85 %) y "held_out" (16,07 %) muestran una precisión estricta muy baja, y "irrelevance_tools" cae al 32,67 % en selección.
- Razonamiento de sentido común limitado: HellaSwag del 34,0 % y WinoGrande del 59,6 % son valores modestos para un modelo de 1,5 B.
- Idioma: solo inglés declarado; no hay soporte multilingüe confirmado.
- Contexto: la longitud de contexto no está disponible en la información proporcionada, por lo que no se puede garantizar el manejo de conversaciones largas.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; como modelo pequeño ajustado con SFT, el riesgo en dominios fuera de los datos de entrenamiento es relevante.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, sin restricciones adicionales declaradas.
- Entrenamiento con datos propios y limitados (≈4.005 ejemplos): la generalización a esquemas de herramientas no vistos puede ser limitada.
- Los resultados de benchmarks no verificados (marcados como "verified: false") deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-plus-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento 1: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v11
- Dataset de entrenamiento 2: https://huggingface.co/datasets/Nanthasit/SimpleToolCalling
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado (flagship 3B): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo recomendado (1.5B LoRA): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo recomendado (edge 0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo sustituto citado en el aviso de deprecación: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
