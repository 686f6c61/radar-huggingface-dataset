# essobi/KeyStone-0.8B-CB-Critique

## Resumen

KeyStone-0.8B-CB-Critique es un verificador especializado derivado de Qwen/Qwen3.5-0.8B que evalua criticas de borradores generados por modelos de lenguaje. En lugar de producir criticas libres de cientos de tokens o de parsear esquemas de rubrica en el contexto en cada consulta, el checkpoint evalua todos los criterios compilados de aplicabilidad, compuertas duras y calibracion de forma en una unica pasada causal hacia delante mediante el producto escalar entre el estado oculto de cada ranura y la diferencia de vectores de salida para los tokens yes y no.

El modelo compila el banco `qag_cb_critique` (v1.0.0) en 16 ranuras binarias `noul` que cubren la deteccion de defectos reales en el borrador, la identificacion de defectos fantasma, la fidelidad al prompt, la coherencia interna del veredicto y la calibracion de la severidad de la critica. Su relevancia actual radica en que ofrece una verificacion determinista y de baja latencia (41,03 ms frente a 83,13 ms del base) dentro de un pipeline RLVR/GRPO, con AUROC de 0,8560 frente a 0,6029 del modelo base en el split de evaluacion held-out de 164 ejemplos.

Con 852.985.920 parametros en safetensors, licencia Apache-2.0 y pipeline declarado de text-classification aunque etiquetado tambien como image-text-to-text, esta pensado para integrarse como componente de juicio en sistemas de revision automatica de respuestas, no como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B con compilacion de ranuras binarias QAG (slot_h @ (w_yes - w_no)) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B y se especializa como Question-Answer-Gate (QAG) verifier de una sola pasada. Cada uno de los 16 slots binarios se evalua proyectando el estado oculto de la ranura contra la diferencia de logits de los tokens de vocabulario yes y no, con calibracion de temperatura NLL por ranura (valores T_k entre 0,9214 y 1,2482). Los slots se agrupan en cuatro roles: aplicabilidad (`a_*`, 3 slots), compuertas (`G_*`, 7 slots, algunas condicionales como `G_missed_core_bug` o `G_sound_correction_logic` activadas por `a_draft_defective`, y otras por `a_draft_sound` o `a_formal_code_or_math`), forma (`S_*`, 3 slots) y telemetria (`D_*`, 2 slots), mas un slot `PASS` global de fiabilidad de critica CFT sin referencia.

El entrenamiento combina destilacion con calibracion de temperaturas ajustadas sobre un split de evaluacion held-out de 164 ejemplos. Los tags del repositorio indican un proceso de RLVR con GRPO, ademas de conceptos etiquetados como jev e intern-decision. No se especifican en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Evaluacion binaria de 16 criterios de calidad de una critica respecto a un prompt, un borrador candidato y la propia critica, en una unica pasada causal.
- Deteccion de defectos reales en el borrador (`a_draft_defective`), del aval de borradores correctos (`a_draft_sound`) y de la presencia de codigo o matematicas formales (`a_formal_code_or_math`).
- Deteccion de defectos fantasma (`G_phantom_defect`), omisiones de defectos materiales (`G_missed_core_bug`) y verificacion de logicas de correccion (`G_sound_correction_logic`).
- Auditoria de trazabilidad formal en codigo o algebra (`G_formal_trace_check`), fidelidad al prompt (`G_prompt_fidelity`) y coherencia interna del veredicto (`G_internal_coherence`).
- Evaluacion de forma: localizacion precisa (`S_precise_localization`), calibracion de severidad (`S_severity_calibration`) y concision diagnostica (`S_concise_constructive`).
- Telemetria de defectos de critica: nitpicks forzados (`D_nitpick_bloat`) y consejos vagos (`D_vague_handwave`).
- Salida por slot con umbrales de compuerta especificos (0,40 para compuertas de fallo, 0,45-0,50 para compuertas condicionales) y un campo `aggregate` de agregacion.
- Uso como verifier dentro de pipelines RLVR/GRPO: el checkpoint emite senales binarias por criterio utiles como recompensa o filtro.
- El pipeline declarado en el Hub (text-classification) y los tags (image-text-to-text) sugieren soporte multimodal heredado de Qwen3.5, aunque la model card describe exclusivamente entradas de texto (prompt, draft, critique).
- No se documenta explicitly tool calling, function calling, modo thinking ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Filtrado de criticas en pipelines de RLVR/GRPO: el modelo emite, por ranura, senales binarias sobre aplicabilidad, compuertas y forma que pueden usarse directamente como funcion de recompensa o recompensa de filtro en el bucle de entrenamiento, sustituyendo a un juez generativo de cientos de tokens por una pasada de 41 ms.
- Control de alucinaciones en revision automatica de respuestas: `G_phantom_defect` con umbral 0,40 permite rechazar criticas que acusan lineas correctas de codigo o pasos validos, reduciendo falsos positivos en sistemas donde el revisor LLM es mas propenso a inventar errores que el generador.
- Evaluacion de tareas de programacion y matematicas: los slots `a_formal_code_or_math` y `G_formal_trace_check` auditan que la critica rastree control de flujo, entradas limite o algebra, lo que sirve para construir conjuntos de validacion de criticas en benchmarks de codigo tipo HumanEval sin intervencion humana.
- Deteccion de omisiones en revisiones de seguridad y constraint-following: `G_missed_core_bug` (activado cuando el borrador es defectuoso) marca criticas que aprueban un error material o una violacion de restricciones, util en revisiones de politicas y cumplimiento normativo.
- Telemetria de calidad del revisor: `D_nitpick_bloat` y `D_vague_handwave` monitorizan la tendencia del modelo revisor a fabricar reescrituras innecesarias o a dar consejos genericos, permitiendo alertas de deriva en produccion junto a `watchdog_baseline.json`.
- Auditoria de coherencia en revisiones multi-criterio: `G_internal_coherence` con umbral 0,50 comprueba que el resumen del veredicto no contradiga el desglose, un fallo frecuente en criticas generadas por LLM de larga extension.
- Priorizacion de correcciones en revision de codigo asistida: `S_severity_calibration` y `S_precise_localization` identifican criticas que priorizan fallos de correccion sobre preferencias estilisticas y citan linea o clausula exacta, utiles para ordenar hallazgos en un pull request antes de enviarlos al desarrollador.
- Evaluacion económica de criticas en produccion: el modelo evalua los 16 slots en una sola pasada de 41 ms con 0,8B parametros, lo que lo hace viable en GPU consumer o incluso CPU para lotes pequenos, frente al coste de un juez generativo.

## Benchmarks y rendimiento

Resultados del split de evaluacion held-out (`n = 164`) registrados durante la destilacion y el ajuste de temperaturas:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latency |
|---|---|---|---|---|---|---|---|
| Base `Qwen/Qwen3.5-0.8B` | 0.6029 | 0.2595 | 0.0531 | 5.83% | 60.53% | 0.0431 | 83.13 ms |
| Distilled `qag_cb_critique` | 0.8560 | 0.8300 | 0.0137 | 0.00% | 92.11% | 0.7921 | 41.03 ms |

Estado de la promotion gate: PASSED.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB por el tamano del repo (pesos safetensors de 852,98 M parametros), mas overhead de activaciones acorde al contexto de entrada (hasta 4000 caracteres repartidos en los tres campos).
- En cuantizacion de 8 bits la huella rondaria 0,9-1,0 GB y en 4 bits 0,5-0,6 GB; no se publican ficheros GGUF ni recetas de cuantizacion en la informacion disponible.
- GPU recomendadas: no hay recomendacion oficial; por tamano cabe con margen en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, L4, A10, A100 y H100.
- Cabe en GPU consumer: si, incluidas tarjetas con 8-12 GB en bf16, y en GPUs de gama baja o iGPU con cuantizacion.
- Opciones de despliegue: la model card muestra `inference.DecisionEngine(device="cuda")`, un motor propio con `predict({"state": {...}})` y respuesta con claves `answers` y `aggregate`. No se documenta integracion con vLLM, llama.cpp, Ollama, TGI ni endpoints estandar de transformers pese a la etiqueta `endpoints_compatible`.
- Latencia reportada: 41,03 ms por evaluacion de 16 slots, aproximadamente la mitad que el modelo base (83,13 ms) en el mismo split.
- Throughput estimado: no disponible numericamente; al ser una unica pasada causal de 0,8B, el throughput por lote es proporcional al del base con cache de prefijo reutilizada por ranura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KeyStone-0.8B-CB-Critique | 852.985.920 | no disponible | QAG verifier de criticas (16 slots binarios) | AUROC 0,8560; PairWin 92,11%; FPR 0,00%; 41,03 ms | Apache-2.0 | Hugging Face, repo de 1,7 GB |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | Generacion general multimodal | AUROC 0,6029; PairWin 60,53%; 83,13 ms en la misma tarea | no disponible en la ficha, ver repo base | Hugging Face (modelo base) |

No se dispone de otros verificadores de criticas comparables en la informacion proporcionada. Los unicos datos comparativos son los del modelo base frente al modelo destilado en el mismo split de 164 ejemplos. Para juzces generativos de criticas (por ejemplo, evaluadores de rúbrica basados en LLM de mayor tamano) no hay datos de benchmark que permitan comparacion directa.

## Limitaciones y advertencias

- El banco de ranuras es fijo a `qag_cb_critique` v1.0.0; no admite definicion dinamica de rubricas ni slots adicionales sin recompilar.
- Restricciones de longitud de entrada: `prompt` maximo 1000 caracteres, `draft` 1600 y `critique` 1400. Entradas mayores requieren truncado o segmentacion, lo que puede degradar los juicios de fidelidad y trazabilidad.
- Los tres campos `prompt`, `draft` y `critique` son obligatorios; no hay evaluacion sin referencia.
- El benchmark se apoya en un split de 164 ejemplos, pequeno para generalizar sin riesgo de sobreajuste de las temperaturas; conviene validacion propia antes de uso en produccion.
- La calibracion por slot depende de las temperaturas T_k publicadas; reentrenar o recortar pesos sin recalibrar degrada la umbralizacion de compuertas (0,40-0,50).
- Los priors del watchdog (`qag_cb_critique=0.5000`) son tasas positivas de validacion; distribuciones reales muy sesgadas (por ejemplo, criticas casi siempre correctas o casi siempre defectuosas) pueden desactivar la utilidad de telemetria.
- No se informa de sesgos de idioma ni de cobertura multilingue: los idiomas soportados figuran como no disponibles, por lo que el uso fuera de ingles o espanol no esta garantizado.
- Licencia Apache-2.0 con archivo NOTICE de atribuciones: reutilizacion comercial permitida, pero redistribuciones deben preservar avisos y atribuciones de Qwen y del autor.
- Riesgo de alucinacion en el juicio: al ser un verificador de clasificacion binaria por slots, errores de falso positivo en `G_missed_core_bug` pueden avalar borradores defectuosos; el umbral 0,40 esta calibrado en el split held-out y puede no trasladarse a nuevos dominios.
- Las etiquetas de pipeline (`text-classification`) y de modalidad (`image-text-to-text`) no coinciden con la descripcion de entradas de la model card (solo texto), por lo que no se debe asumir soporte multimodal verificado en inferencia.
- No se documentan politicas de seguridad, filtros de contenido ni evaluaciones de toxicidad; debe acompanarse de controles externos.
- Cero descargas y cero likes en el Hub en la fecha de creacion y actualizacion (2026-12-23), sin comunidad de uso validada ni incidencias reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-CB-Critique
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ficheros y atribuciones del repo: archivo NOTICE incluido en el repositorio del modelo
- Baseline de watchdog: `watchdog_baseline.json` en el repositorio del modelo
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados.
