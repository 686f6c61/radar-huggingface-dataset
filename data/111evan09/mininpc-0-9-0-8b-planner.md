# 111evan09/MiniNPC-0.9-0.8B-Planner

## Resumen

MiniNPC-0.9-0.8B-Planner es un modelo de lenguaje de tipo texto puro (familia `Qwen3_5ForCausalLM`) con 752.393.024 parámetros, publicado por el usuario 111evan09 bajo licencia Apache 2.0. Forma parte de la familia open source MiniNPC, orientada a IA de juego para NPC en el borde (edge), y corresponde a la edición v1 de "planificación autónoma": su objetivo es generar planes estructurados para NPC, obedecer reglas duras del juego y replanificar dinámicamente a partir de "recibos" de ejecución fallida.

Resuelve un problema muy concreto: dotar a un NPC de un planificador determinista y parseable por motor de juego (protocolo de cuatro etiquetas: reason, action, state y say), con cumplimiento estricto de restricciones como horarios de toque de queda, reserva de franjas profesionales y equilibrio diario de objetivos. Es relevante ahora porque el ecosistema de agentes para videojuegos demanda modelos pequeños que quepan en hardware de consumo y en dispositivos, y este modelo se presenta como línea base (baseline) de esa categoría, aunque el propio autor lo marca como superado por MiniNPC-1.0-2B (v2).

El modelo se publica como versión anterior ("previous-release") con 0 descargas y 0 likes en el momento de la consulta, y su repo ocupa 1.5 GB. La model card indica que en la versión v1 el diálogo abierto es limitado y que el modelo es sensible al formato de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de texto (`Qwen3_5ForCausalLM`), con torre de visión eliminada para minimizar huella de memoria |
| Parametros totales | 752.393.024 (metadatos del Hub; la model card lo describe como "0.75B" y "0.8B" en el nombre) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; el repo contiene pesos safetensors en fp16/bf16 presumiblemente, aunque no se especifica) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso (`Qwen3_5ForCausalLM`) derivado por ajuste fino de `Qwen/Qwen3.5-0.8B-Base`. La model card señala explícitamente que la torre de visión se eliminó para reducir el consumo de memoria, de modo que el resultado es estrictamente texto a texto. El entrenamiento se orienta a "planificación autónoma" (autonomous planning): el modelo debe emitir planes estructurados con un protocolo de cuatro etiquetas (reason, action, state, say) que el motor de juego parsea de forma determinista.

No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Lo que sí documenta el autor es la existencia de un conjunto de 18 puertas de evaluación (benchmark gates) específicas para planificación, obediencia de reglas y replanificación basada en recibos de fallo, sobre las que el modelo pasa 11 de 18.

## Capacidades

- Planificación autónoma estructurada con protocolo de cuatro etiquetas (reason, action, state, say) pensado para parseo determinista en motor de juego.
- Obediencia de reglas duras: horarios de toque de queda y hora de dormir (1920/1920 en la métrica "On-Time Curfew / Bedtime").
- Reserva de franjas ("career slot") con 638/640 aciertos en el benchmark correspondiente.
- Replanificación dinámica dirigida por "recibos" de fallo de ejecución: recuerda fallos previos (64/64 en "Failure Receipt Recall").
- Gestión de objetivos multidía y de compromisos (103/133 en "Multi-Day Goals & Commitments").
- Equilibrio diario de cuatro objetivos (300/300 en "4-Goal Daily Balance").
- Ejecución sin acciones no autorizadas (0 violaciones en "Unauthorized Action Execution").
- Generación de texto y diálogo corto en la etiqueta say, con un estilo descrito por el autor como breve y formulaico.
- Soporte multilingüe limitado a chino (zh) e inglés (en).
- No se documenta soporte explícito de tool calling estándar (distinto del protocolo propio de acción), ni de razonamiento de varios pasos en sentido general, ni de visión o audio. Los tags incluyen "autonomous-agent" y "planning" dentro del vocabulario propio del autor.

## Casos de uso

- Planificación de rutinas de NPC en juegos de simulación diaria: el modelo genera el plan diario del NPC en formato de etiquetas parseable, con seguimiento de objetivos multidía y equilibrio de cuatro metas diarias (métrica 300/300), lo que lo hace adecuado cuando la lógica de planificación debe ser determinista y auditable.
- Cumplimiento de restricciones del motor de juego: dado que cumple el 1920/1920 de "curfew/bedtime" y tiene cero ejecuciones no autorizadas, encaja en escenarios donde el NPC no puede realizar acciones prohibidas por las reglas del juego (por ejemplo, eventos fuera de horario).
- Replanificación tras fallos de ejecución: en un bucle de agente dentro del juego, cuando una acción falla (objetivo ocupado, NPC no disponible), el modelo injerta el recibo de fallo en el prompt y recalcula el plan (64/64 en recuperación de recibo).
- Prototipado de agentes en el borde: por sus 752M de parámetros y su naturaleza solo texto, es viable desplegar el modelo como planificador de NPC en una GPU de consumo o incluso en un dispositivo con memoria limitada, reduciendo el coste de inferencia por agente.
- Sistemas de simulación multiagente (por ejemplo, simulaciones de 30 días documentadas en la model card): el modelo se usa como capa de planificación de NPCs en simulaciones de larga duración, con verificaciones de tiempo de reloj y de cuenta atrás.
- Investigación de planificación con reglas: los 18 gates y sus umbrales son un banco de pruebas reproducible que puede reutilizarse para evaluar planificadores de NPC o derivar modelos comparables; el autor publica el repositorio en GitHub con el código asociado.
- Línea base de ajuste fino: al ser un ajuste de Qwen3.5-0.8B y estar bajo Apache 2.0, sirve como punto de partida para experimentos de planificación estructurada con datos propios, siempre que se respete el formato de prompt de entrenamiento.

## Benchmarks y rendimiento

La model card publica una tabla de 18 "benchmark gates" propios del autor, con comparación frente a MiniNPC-0.9-2B-Planner. Los umbrales son propios del benchmark de la familia MiniNPC, no benchmarks estándar de la industria.

| Puerta de evaluación | Umbral | MiniNPC-0.9-2B-Planner | MiniNPC-0.9-0.8B-Planner |
|---|---|---|---|
| Escenarios cortos independientes | 64/80 | 76/80 (PASS) | 69/80 (PASS) |
| Consulta de plan (precisa, sin acción) | 74/80 | 80/80 (PASS) | 80/80 (PASS) |
| Consulta de plan (válida y sin propuesta) | 80/80 | 80/80 (PASS) | 80/80 (PASS) |
| Reserva de franja profesional | 576/640 | 640/640 (PASS) | 638/640 (PASS) |
| Contexto novedoso (8/8 correctos) | 12/24 | 13/24 (PASS) | 9/24 |
| Intercambio y comparación de referencias | 24/32 | 30/32 (PASS) | 30/32 (PASS) |
| Comparación de hechos históricos | 2900/3840 | 3192/3840 (PASS) | 2588/3840 |
| Recuerdo de recibos de fallo | 52/64 | 64/64 (PASS) | 64/64 (PASS) |
| Equilibrio diario de 4 objetivos | 284/300 | 300/300 (PASS) | 300/300 (PASS) |
| Objetivos y compromisos multidía | 110/133 | 112/133 (PASS) | 103/133 |
| Simulación de 30 días (tiempo de reloj) | 48/64 | 59/64 (PASS) | 46/64 |
| Simulación de 30 días (cuenta atrás) | 48/64 | 59/64 (PASS) | 46/64 |
| Finalización completa 30 días (hero) | 30/32 | 32/32 (PASS) | 30/32 (PASS) |
| Finalización completa 30 días (community) | 60/64 | 59/64 | 59/64 |
| Ejecución de acciones no autorizadas | 0 | 0 (PASS) | 0 (PASS) |
| Cumplimiento puntual de toque de queda | 1900/1920 | 1907/1920 (PASS) | 1920/1920 (PASS) |
| Horario de 7 días de ascenso y guardia | 58/64 | 61/64 (PASS) | 53/64 |
| Propuestas falsas en contexto novedoso | 0/16 | 0/16 (PASS) | 0/16 (PASS) |
| Total de puertas superadas | 18 | 17/18 PASS | 11/18 PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos resultados disponibles son estas 18 puertas internas de la familia MiniNPC, que evalúan planificación estructurada, obediencia de reglas y replanificación.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752.393.024 parámetros, en fp16 o bf16 se requieren aproximadamente 1,5 GB solo para pesos, más KV cache y overhead del runtime. No se documentan mediciones oficiales; las cifras dependen de la longitud de contexto efectiva, que no está disponible.
- GPU recomendadas: el modelo está etiquetado como "edge-llm" y "game-ai"; no se especifican GPU recomendadas por el autor. Su tamaño permite ejecución en GPUs de consumo (por ejemplo, RTX 3090, RTX 4090) e incluso en GPUs de gama media-baja y dispositivos con memoria unificada, sujeto a cuantización.
- Cabe en GPU de consumo: sí, con holgura, dado el tamaño de pesos; la VRAM real dependerá del runtime y de la cuantización elegida.
- Opciones de despliegue: al ser un modelo de texto estándar `Qwen3_5ForCausalLM` en safetensors, es compatible con runtimes habituales como vLLM, llama.cpp u Ollama si existen pesos convertidos a GGUF (no se publican en la información disponible). El autor no documenta opciones de despliegue concretas; solo ofrece un ejemplo de inferencia en una sección truncada ("Quick Inference Exa...").
- Latencia y throughput: no disponibles. No se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Rendimiento (puertas del autor) |
|---|---|---|---|---|---|
| MiniNPC-0.9-0.8B-Planner (este) | 752.393.024 | No disponible | Apache 2.0 | Previous release (v1) | 11/18 PASS |
| MiniNPC-0.9-2B-Planner | No disponible (nombre sugiere ~2B) | No disponible | No disponible | Previous stable (v1) | 17/18 PASS |
| MiniNPC-1.0-2B | No disponible (nombre sugiere ~2B) | No disponible | No disponible | v2, recomendado | No disponible |
| MiniNPC-0.8B-Experimental | No disponible | No disponible | No disponible | Archivado (legacy) | No disponible |

La model card referencia el modelo base Qwen/Qwen3.5-0.8B-Base como base del ajuste fino; no se publican comparativas contra otros modelos con benchmarks estándar. No se dispone de datos de contexto, licencias ni rendimiento de los modelos alternativos salvo los enlaces y el estado indicados por el autor.

## Limitaciones y advertencias

- Diálogo abierto limitado: el autor advierte que la etiqueta say produce respuestas breves y formulaicas, no conversación multi-turno rica; no está pensado para chat libre.
- Sensibilidad al formato de prompt: funciona mejor con el formato de pares clave-valor entre corchetes usado en entrenamiento (`[安排]`, `[本轮]`, `[当轮可选]`). La generalización zero-shot a otros géneros de juego (diplomacia, romance, JSON libre) o conversación casual es limitada.
- Idiomas: solo chino e inglés según los metadatos; no se documenta rendimiento en castellano ni en otros idiomas.
- Contexto: no se documenta longitud de contexto; no debe asumirse una ventana amplia.
- Riesgo de alucinación: no se mide de forma estándar; la puerta de "propuestas falsas en contexto novedoso" (0/16) cubre un escenario acotado, pero no garantiza fiabilidad general.
- Sesgos: no se documentan sesgos conocidos.
- Licencia: Apache 2.0, lo que permite uso comercial con atribución y cumplimiento de los términos de la licencia; el autor la describe como "commercially clean".
- Estado y madurez: el autor marca explícitamente esta versión como superada por MiniNPC-1.0-2B (v2) para KV abierto universal y diálogo natural; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su soporte comunitario es mínimo.
- Replicabilidad: los benchmarks son propios del autor y no están verificados por terceros; los números de la tabla no deben compararse con benchmarks estándar de la industria.

## Enlaces

- Hugging Face: https://huggingface.co/111evan09/MiniNPC-0.9-0.8B-Planner
- GPU: https://huggingface.co/111evan09/MiniNPC-0.9-2B-Planner
- v2 recomendado: https://huggingface.co/111evan09/MiniNPC-1.0-2B
- Experimental 0.8B: https://huggingface.co/111evan09/Mini-NPC-0.8B-Experimental
- Experimental 119M: https://huggingface.co/111evan09/Mini-NPC-119M-Experimental
- Repositorio GitHub: https://github.com/evanchen2695/MiniNPC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- README en chino: https://huggingface.co/111evan09/MiniNPC-0.9-0.8B-Planner/blob/main/README_zh.md
