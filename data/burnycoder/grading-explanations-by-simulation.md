# BurnyCoder/grading-explanations-by-simulation

## Resumen

`BurnyCoder/grading-explanations-by-simulation` no es un modelo de lenguaje en el sentido convencional, sino un repositorio de artefactos cientificos asociados al estudio "Grading mechanistic explanations by weights-blind simulation", desarrollado por Libor "Burny" Burian y Victor Levoso en el marco de un hackathon de interpretabilidad mecanicista de la comunidad mechinterp.com. El repositorio contiene los pesos de redes de reemplazo generadas por un agente LLM, transcripciones completas de las ejecuciones, un compilador de referencia libre de agente y modelos entrenados (objetivos, estudiantes destilados y snapshots de entrenamiento).

El objeto de estudio es un transformer de una sola capa entrenado para suma modular (aritmetica modulo un primo), siguiendo el trabajo de Nanda et al. 2023 (arXiv:2301.05217). El agente recibe la tarea, la arquitectura, un auto-test y una explicacion mecanicista del modelo objetivo, y debe escribir los pesos de una red de reemplazo sin acceso a los pesos originales. La evaluacion se realiza comparando la divergencia KL de salida y la similitud de estados ocultos con validacion cruzada.

El repositorio es relevante para investigadores en interpretabilidad mecanicista porque propone un protocolo verificable y reproducible para evaluar la calidad de explicaciones mecanicistas mediante simulacion ciega a los pesos. Incluye una auditoria cientifica publica (26 de noviembre de 2026) con veredictos de hipotesis y limites de medicion, asi como reconstruccion legible por maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de una capa (modelo objetivo de suma modular); redes de reemplazo con 11 arrays de punto flotante en el layout del paper |
| Parametros totales | No disponible (no se especifica el numero de parametros del transformer objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float64 validados por el grader; formato .npz) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (11 arrays de punto flotante); scripts Python (`build_weights.py`); transcripciones Markdown; streams de eventos `.ndjson.gz` y logs `.gz` |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer de una sola capa entrenado en la tarea de suma modular, un caso de estudio clasico de "grokking" en interpretabilidad mecanicista. El repositorio incluye el objetivo retenido `T-new` entrenado tras el congelamiento del protocolo (receta del paper, semilla 11) con sus 401 checkpoints, curvas y metadatos, ademas de `planted_T0` (modelo E3 compilado por referencia para T0) con snapshots tras 100, 1.000 y 10.000 pasos adicionales de entrenamiento.

El entrenamiento de estudiantes incluye tres destilados sobre las probabilidades de salida de T0 (KL a temperatura 1, 20.000 pasos cada uno) y tres estudiantes entrenados para igualar los logits centrados de T0 (error cuadratico, 20.000 pasos cada uno, post hoc, auditoria 9). El agente simulador (Claude Haiku 5.5 en Claude Code; se probaron modelos Qwen locales que se detuvieron en azar) opera offline salvo por el endpoint del modelo, con los pesos objetivo ocultos. La innovacion metodologica principal es la evaluacion ciega a pesos mediante reconstruccion de red de reemplazo y comparacion por KL de salida y similitud de estados ocultos con validacion cruzada.

## Capacidades

- Generacion de pesos de redes de reemplazo a partir de explicaciones mecanicistas en texto (tarea central del agente simulador).
- Ejecucion de scripts Python (`build_weights.py`) para materializar los pesos en formato `.npz`.
- Registro completo de trazas: transcripciones, streams de eventos y logs de peticiones/respuestas del sandbox al modelo.
- Evaluacion automatica mediante grader: KL de salida y similitud de estados ocultos con validacion cruzada.
- Compilacion de referencia libre de agente para cada explicacion de cada objetivo.
- Destilacion de estudiantes sobre probabilidades de salida y sobre logits centrados.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible como capacidad del modelo (el agente usa herramientas en el sandbox, pero no es una capacidad del artefacto publicado).

## Casos de uso

- Evaluacion de explicaciones mecanicistas: un investigador puede usar el protocolo y los artefactos para medir si una explicacion textual de un circuito permite reconstruir los pesos del modelo objetivo, comparando KL de salida y similitud de estados ocultos frente a la explicacion verdadera.
- Reproduccion de experimentos de grokking: los 401 checkpoints de `T-new` y los snapshots de `planted_T0` permiten reproducir curvas de entrenamiento y estudiar la transicion de grokking en suma modular.
- Auditoria de agentes LLM en tareas cientificas: las transcripciones y streams de eventos permiten analizar como razona el agente al escribir pesos, incluyendo fallos (por ejemplo, Qwen3.5-4b y 9b se detuvieron en azar con accuracy 0.009 y KL 4.73-7.63).
- Estudio de destilacion: los estudiantes destilados sobre probabilidades y sobre logits centrados permiten comparar estrategias de destilacion en un dominio controlado y verificable.
- Desarrollo de graders para interpretabilidad: el codigo del grader (KL bidireccional y similitud de estados ocultos con validacion cruzada en entradas ordenadas retenidas) sirve como base para construir evaluadores propios.
- Docencia en interpretabilidad mecanicista: el repositorio incluye paper, poster de NeurIPS y explorador interactivo de resultados, utiles como material didactico reproducible.
- Comparacion de simuladores: las ablaciones con distintos formatos (fmt-code, fmt-math, noselftest) y temperaturas permiten estudiar el efecto del prompt y del simulador en la calidad de la reconstruccion.

## Benchmarks y rendimiento

Resultados reportados en la model card (cohorte de ejecuciones del agente):

| Stage | Target | Explanation | Simulator | T | Variant | N | failed | accuracy | KL_out ↓ (mean ± sd) | HS ↑ (mean ± sd) |
|---|---|---|---|---|---|---|---|---|---|---|
| ablations | T0 | E2 | qwen3.5-4b | 0.6 | – | 1 | 0 | 0.009 | 4.73 | 0.000 |
| ablations | T0 | E2 | qwen3.5-9b | 0.6 | – | 1 | 0 | 0.009 | 7.63 | 0.000 |
| ablations | T0 | E3 | claude-haiku-5-5 | default | fmt-code | 3 | 0 | 1.000 | 0.00175 ± 0.000396 | 0.897 ± 0.0301 |
| ablations | T0 | E3 | claude-haiku-5-5 | default | fmt-math | 3 | 0 | 0.999 | 0.00322 ± 0.00379 | 0.915 ± 0.00311 |
| ablations | T0 | E3 | claude-haiku-5-5 | default | noselftest | 3 | 0 | 1.000 | 0.00376 ± 0.00218 | 0.942 ± 0.0253 |
| ablations | T0 | E4 | qwen3.5-4b | 0.6 | – | 1 | 0 | 0.009 | 4.73 | 0.000 |
| ablations | T0 | W-freq | qwen3.5-4b | 0.6 | – | 1 | 0 | 0.009 | 6.07 | 0.000 |
| controls | T0 | E0 | claude-haiku-5-5 | default | – | 3 | 0 | 1.000 | 0.00455 ± 0.00431 | 0.130 ± 0.109 |
| controls | T0 | W-freq | claude-haiku-5-5 | default | – | 3 | 0 | 1.00 | (truncado en la informacion disponible) | (truncado) |

La auditoria cientifica del 26 de noviembre de 2026 indica que la tendencia de estados ocultos del objetivo principal paso el criterio registrado, pero la tendencia decreciente de KL de salida fallo. En el checkpoint publicado, el KL de frecuencia erronea cae por debajo del rango observado de la explicacion verdadera y E2 esta ausente. Solo la lectura de cota superior pasa en los niveles medidos.

## Requisitos de hardware

- El repositorio ocupa 1.0 GB; el almacenamiento necesario para cargar todos los artefactos es modesto.
- Los pesos de reemplazo son arrays NumPy en float64; se cargan con `numpy.load("weights.npz")` en CPU sin requisitos de GPU.
- El entrenamiento de los modelos objetivo y estudiantes (hasta 20.000 pasos) requiere GPU, pero no se especifica el hardware utilizado en la informacion disponible.
- El agente simulador requiere acceso a un endpoint de modelo (Claude Haiku 5.5 en Claude Code); los modelos Qwen3.5-4b y 9b locales se probaron y se detuvieron en azar.
- Opciones de despliegue: no disponible (no es un modelo servible via vLLM, llama.cpp, Ollama o TGI; es un repositorio de artefactos cientificos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (artefactos de evaluacion de interpretabilidad mecanicista mediante simulacion). El trabajo se relaciona con Nanda et al. 2023 (arXiv:2301.05217) como referencia del modelo objetivo, pero no se ofrece una comparativa de rendimiento entre artefactos equivalentes.

## Limitaciones y advertencias

- La tendencia decreciente de KL de salida fallo el criterio registrado en la auditoria cientifica; solo la lectura de cota superior pasa en los niveles medidos.
- En el checkpoint publicado, el KL de frecuencia erronea cae por debajo del rango observado de la explicacion verdadera y E2 esta ausente.
- El compilador recibio algunos coeficientes de explicacion con mayor precision que el texto del agente, lo que puede introducir ventaja en la reconstruccion de referencia.
- El grader estima predictibilidad lineal bidireccional en entradas ordenadas retenidas; la generalizacion a pares de operandos no ordenados no vistos queda sin medir.
- Los modelos Qwen3.5-4b y 9b locales se detuvieron en azar (accuracy 0.009, KL 4.73-7.63), lo que limita la reproducibilidad con simuladores de menor capacidad.
- Solo 15 de las 116 ejecuciones son de desarrollo (stage-0) y quedan excluidas de la cohorte reportada; el resto constituye la cohorte del agente.
- Los nombres de usuario locales y rutas home en los logs se reemplazan por `user`, pero los logs de peticiones/respuestas no incluyen cabeceras.
- Licencia MIT permite uso comercial, pero el repositorio es material de investigacion, no un modelo listo para produccion.
- No se dispone de informacion sobre sesgos, multilingueismo ni alucinacion en el sentido convencional de un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/grading-explanations-by-simulation
- Modelos objetivo: https://huggingface.co/BurnyCoder/grokking-modular-addition-runs
- GitHub del estudio: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations
- Paper (PDF): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/paper.pdf
- Poster NeurIPS (PDF): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/figures/poster.pdf
- Explorador interactivo de resultados: https://burnycoder.github.io/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/
- Auditoria cientifica (26 nov 2026): https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Reconstruccion legible por maquina: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/results/scientific-audit/reconstruction.json
- Arquitectura del sandbox: https://github.com/BurnyCoder/verifiable-mechanistic-interpretability-by-grading-explanations-using-simulations/blob/main/sandbox_template/ARCHITECTURE.md
- Paper de referencia (Nanda et al. 2023): https://arxiv.org/abs/2301.05217
- Comunidad mechinterp.com: https://mechinterp.com/
