# lollofam/Inkling-2-Mini-TTH-v1

## Resumen

`Inkling-2-Mini-TTH-v1` es un adaptador LoRA (rsLoRA de rango bajo aplicado sobre las capas L6–17) publicado por Lorenzo Famiglini (usuario `lollofam`) sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su propuesta es convertir un modelo autoregresivo estándar en un motor de decisión híbrido capaz de operar en dos modos: un modo "System-1" de una sola pasada (0 tokens generados) que produce marginales calibradas sobre cinco primitivas tipadas (`noul`, `choice`, `score`, `multi_choice`, `rank`), y un modo "Think-Then-Head" que intercala etiquetas think y una re-prefill sobre el estado compartido para recuperar calibración tras el razonamiento. El backbone y el `lm_head` permanecen congelados; solo se entrena el adaptador y una cabeza de 49M de parámetros.

La relevancia técnica reside en que unifica en un único modelo dos familias que hasta ahora estaban separadas: los modelos de decisión de una pasada (que sacrifican generación de texto) y los LLM autoregresivos (que no producen marginales calibradas en una pasada y sufren colapso de calibración tras el chain-of-thought). Además, incorpora bloqueo selectivo por sub-pregunta (`tth_per_question`) y salida temprana en el bucle intermedio (`Loop 2`), con ahorros medidos de latencia y de tokens de razonamiento. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (base `thinkingmachines/Inkling-2-Mini`) con adaptador rsLoRA en capas L6–17 y conmutación en tiempo de ejecución de máscara causal/bidireccional; cabeza de decisión adicional de 49M parámetros |
| Parametros totales | No disponible (el adaptador LoRA y la cabeza suman 49M; el tamaño del backbone no se detalla) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` con backbone y `lm_head` congelados. Sobre las capas L6–17 se aplica un adaptador rsLoRA conmutables: en modo decisión se desactiva la máscara causal (atención bidireccional) para calcular marginales calibradas en un único prefill; en modo generación se restaura `is_causal=True` para preservar la generación nativa con etiquetas think. La cabeza de decisión (49M de parámetros) produce salidas para cinco primitivas: `noul` (probabilidad calibrada de verdadero con margen, pérdida BCE + 0,25 Flip-KL), `choice` (softmax sobre 2–150+ opciones, CE + 0,35 Sym-KL), `score` (distribución ordinal con EMD ordinal), `multi_choice` (BCE multi-etiqueta) y `rank` (permutación listwise con Plackett-Luce).

El entrenamiento combina un pool de 235k registros de la "Phase 7" con destilación de etiquetas suaves desde `Inkling-2-Small` (594B): 45.000 trazas de razonamiento destiladas hacia el LoRA L17 sobre un único A100, con 32k ejemplos y un coste estimado de ~11 USD en trazas del profesor. La destilación se aplicó principalmente a `noul` y `choice`; las otras tres primitivas se supervisan con el pool multi-tarea `heavy_p5_50k`. El umbral de calibración Clopper–Pearson es τ = 0,8503 (α = 0,10). Se reporta cero fuga (zero-leakage) entre conjuntos de evaluación y entrenamiento. La model card menciona ablaciones controladas de las fases 5/6 (48k–58k registros, τ = 0,7873) en el paper acompañante.

## Capacidades

- Generación de texto autoregresiva nativa con etiquetas think, preservada mediante el adaptador conmutable.
- Decisión en una sola pasada (0 tokens) sobre cinco modalidades tipadas: sí/no calibrado, elección múltiple, puntuación ordinal, multi-etiqueta y ranking.
- Procesamiento de múltiples preguntas (1–64) sobre un estado compartido en un único prefill, con 0% de violaciones de esquema reportadas.
- Bloqueo selectivo por sub-pregunta (`tth_per_question`): las sub-preguntas con margen ≥ τ se resuelven a 0 tokens y solo las ambiguas escalan a razonamiento.
- Recuperación de calibración tras el razonamiento mediante re-prefill sobre `[STATE] + trace` en L17.
- Salida temprana en el bucle intermedio (`Loop 2`), con −40,2% de latencia en modo batched.
- Soporte de esquemas JSON empaquetados con estado y preguntas tipadas.
- No se documentan capacidades de visión, audio, tool calling explícito ni multilingüismo en la información disponible.

## Casos de uso

- Guardrails y grounding en RAG: la primitiva `noul` devuelve P(true) calibrada con margen, lo que permite fijar umbrales de abstención o de rechazo de respuestas no soportadas por el contexto recuperado sin generar texto.
- Enrutamiento de herramientas e intención: la primitiva `choice` cubre 2–150+ opciones con softmax y margen, adecuada para clasificar intención (tipo CLINC150) o seleccionar herramienta (tipo BFCL, API-Bank) en una sola pasada.
- Triaje de tickets con múltiples preguntas: un esquema empaquetado con estado compartido y varias preguntas (`is_fraud`, `route_team`, etc.) se resuelve en un único prefill; las sub-preguntas con margen suficiente se bloquean a 0 tokens y solo las dudosas escalan a razonamiento.
- Reranking de candidatos: la primitiva `rank` produce permutaciones listwise con Plackett-Luce, útil para ordenar documentos recuperados o priorizar herramientas antes de una llamada.
- Etiquetado multi-intención y flags de política: `multi_choice` devuelve probabilidades independientes por opción, apropiado para marcar varias políticas o intenciones simultáneas en un mismo texto.
- Escalas de severidad o calidad: `score` devuelve distribución ordinal con puntuación esperada, aplicable a valoraciones 1–5 en moderación o control de calidad.
- Verificación posterior al razonamiento: en modo Think-Then-Head, el modelo genera una traza con etiquetas think y luego re-calibra la respuesta mediante re-prefill en L17, mitigando el colapso de calibración post-CoT (CDUR).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| OOD-Dev, 0 tokens (System-1) | 81,00% de acierto, AUROC 0,8351 |
| OOD-Dev con escalado selectivo (τ = 0,8503, α = 0,10) | 88,50% de acierto escalando solo el 40,33% de las entradas |
| OOD-Dev, TTH al 100% | 88,17% de acierto, AUROC 0,8805 |
| Decision Index 0.3 (n = 2.132), S1 0 tokens | 60,58% Raw / 41,01 Skill |
| Decision Index 0.3 (n = 2.132), TTH 1024 tokens | 68,81% Raw / 53,92 Skill (+16,87 Skill sobre la v2) |
| Bloqueo selectivo por sub-pregunta | 39,0% (1.536 / 3.935) de sub-preguntas resueltas a 0 tokens; 68,73% Raw / 53,73 Skill frente a 68,81% / 53,92 a nivel de registro |
| Salida temprana Loop 2 | −40,2% de latencia en modo batched |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB (adaptador y cabeza), pero el backbone `Inkling-2-Mini` debe cargarse aparte y su tamaño no se detalla.
- GPU recomendadas: el entrenamiento se realizó en una única A100; no se especifican GPU de inferencia recomendadas.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `transformers` (versión 5.24.0 según la model card) con `unsloth` y `unsloth_zoo` instalados desde git; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: solo se reporta la reducción del −40,2% en latencia batched con la salida temprana Loop 2; no hay cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decisión 0 tokens | Generación think | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-TTH-v1 | Adaptador + 49M cabeza sobre Inkling-2-Mini | No disponible | Sí, 5 modalidades, 1–64 preguntas | Sí (adaptador conmutable) | Apache 2.0 |
| Clef | No disponible | No disponible | Sí (multi-pregunta) | No | No disponible |
| GLiDE | No disponible | No disponible | Sí (3–5 tipos, repite contexto M veces) | No (desactiva generación) | No disponible |
| LLM autoregresivo estándar | Variable | Variable | No (solo oráculo de prefijo) | Sí | Variable |

La comparativa se basa en la tabla incluida en la propia model card; no se dispone de datos independientes de parámetros, contexto ni licencias de Clef y GLiDE.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo está diseñado para producir marginales calibradas, pero no se reportan tasas de alucinación en generación libre.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones propias que deben verificarse.
- El checkpoint publicado corresponde a la "Phase 7" (235k registros con destilación de `Inkling-2-Small`); las ablaciones del paper usan τ = 0,7873 y conjuntos distintos, por lo que los números no son directamente comparables.
- La supervisión está desbalanceada: `noul` y `choice` recibieron destilación de 45k trazas del profesor de 594B, mientras que `score`, `multi_choice` y `rank` solo usan el pool `heavy_p5_50k`.
- El despliegue requiere `transformers==5.24.0` y paquetes `unsloth` instalados desde git, lo que añade fragilidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un release reciente sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lollofam/Inkling-2-Mini-TTH-v1
- Código en GitHub: https://github.com/lorenzofamiglini/inkling-2-mini-tth
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
