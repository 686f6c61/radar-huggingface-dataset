# firzahdzm/susnet56-ff-r4-6daffc6c

## Resumen

`susnet56-ff-r4-6daffc6c` es un artefacto de compresión publicado en Hugging Face por el usuario `firzahdzm`, correspondiente a una ronda (Ronde 4, categoría boss, modelo continuo) de un "turnamento de compresión" denominado Gradients 21/12. No es un modelo de lenguaje en el sentido convencional: se trata de una pipeline de compresión freeform sobre una arquitectura llamada SUSNET56, evaluada en la tarea `6daffc6c`.

El repositorio ocupa 2,3 GB (el artefacto evaluado por el jurado pesa 2.261.285.001 bytes) e incluye la carpeta `artefak/` con el artefacto evaluado y `log/` con registros de ejecución (res, run, steps). El autor reporta un `test_loss` de 1,3003343 frente a una referencia de 1,3916551, es decir, una mejora de −0,0913; sin embargo, la puntuación final de la competición (2.261.285.001) queda un 40,69 % por encima de la mejor puntuación registrada en la tarea (1.607.270.703), por lo que la ficha se marca como "kalah" (perdida) en la propia model card.

El artefacto no es un envío oficial del torneo y no se acompañan los datos de la tarea. Para desarrolladores e investigadores, su interés es exclusivamente de análisis de metodologías de compresión y reproducibilidad de pipelines de evaluación, no como modelo de IA generativa utilizable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de compresión freeform SUSNET56) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto de 2.261.285.001 B en `artefak/`) |

## Arquitectura y entrenamiento

La model card únicamente indica que el artefacto procede de una "pipeline de compresión freeform SUSNET56" sobre la tarea `6daffc6c`, ejecutada con el código `c9e3004` de la rama `ff-pendaratan-r-2812` en su configuración por defecto y sin interruptores adicionales. No se detalla la arquitectura de red subyacente, el número de parámetros, la composición de los datos de entrenamiento ni la existencia de etapas de RLHF o DPO.

El único dato cuantitativo de entrenamiento publicado es la pérdida de test: 1,3003343 frente a la referencia de 1,3916551, lo que supone una mejora de 0,0913 y un presupuesto de pérdida de 0. La puntuación se calcula con la fórmula `tamaño × exp(curvatura × max(0, adicional − presupuesto)²)`, métrica en la que un valor menor es mejor. El autor advierte además que las columnas de penalización y estado del `log/res/result.json` y de `VONIS.md` se calculan con una herramienta interna de fórmula antigua (knee 1,04, cap 1,08, curvatura 2500) que no es la usada por el validador para tareas con presupuesto en nats desde el torneo del 21/12.

## Capacidades

- No se trata de un modelo generativo: no se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión o audio.
- No se reporta soporte de tool calling ni de function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- No se reporta capacidad multilingüe (el idioma de la documentación es indonesio y se desconoce el comportamiento en otros idiomas).
- Capacidad evaluada exclusivamente: compresión freeform de un objetivo de la tarea `6daffc6c` medida mediante `test_loss` y la métrica penalizada de tamaño y pérdida.
- El repositorio incluye logs de ejecución (`log/res`, `log/run`, `log/steps`) que permiten auditar el proceso de compresión.

## Casos de uso

- Análisis de compresión de modelos: comparar la relación entre tamaño del artefacto y pérdida de test frente a la referencia (2.261.285.001 B y loss 1,3003343 frente a 1,3916551), útil para estudiar el compromiso tamaño-pérdida de la pipeline SUSNET56.
- Reproducción de experimentos de torneo: el código y la rama citados (`c9e3004`, `ff-pendaratan-r-2812`) permiten recrear la configuración "bawaan tanpa sakelar" por defecto para validar resultados.
- Auditoría de métricas de evaluación: los archivos `log/res/result.json` permiten revisar la discrepancia entre la fórmula antigua de penalización y la fórmula de presupuesto en nats usada por el validador.
- Estudio de pipelines freeform: como ejemplo de compresión sin restricciones de estructura, útil para investigar métodos de poda, cuantización o compresión no estructurada comparables.
- Base para comparativas entre rondas: la colección "susnet56 ff 21/12" con cuatro repositorios `susnet56-ff-r*` permite contrastar el efecto de distintas rondas sobre el tamaño total y la pérdida.
- Documentación de casos fallidos: el resultado (+40,69 % respecto al mejor de la tarea) sirve como referencia de compromiso mal calibrado entre tamaño y pérdida al estudiar el diseño de funciones de recompensa para compresión.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia |
|---|---|---|
| test_loss | 1,3003343 | 1,3916551 |
| Mejora de loss (adicional) | −0,0913 | presupuesto 0 |
| Tamaño del artefacto evaluado | 2.261.285.001 B | — |
| Penalización aplicada | ×1,0000 | — |
| Puntuación final (tamaño × penalización) | 2.261.285.001 | 1.607.270.703 (mejor de la tarea) |
| Diferencia frente al mejor | +40,69 % (peor) | — |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- No se dispone de estimaciones de VRAM para inferencia ni de GPU recomendadas, al no documentarse el modelo subyacente.
- No hay información sobre si el artefacto cabe en GPU de consumo (RTX 4090, etc.) ni sobre su ejecución con vLLM, llama.cpp, Ollama o TGI.
- No se reportan latencias ni throughput.
- Para el análisis del artefacto, el único requisito conocido es espacio en disco suficiente para 2,3 GB de repositorio (2.261.285.001 B en `artefak/`, más los logs) y, si se desea reproducir la pipeline, el código de la rama `ff-pendaratan-r-2812` y los datos de la tarea `6daffc6c`, que no se incluyen en el repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| firzahdzm/susnet56-ff-r4-6daffc6c | Artefacto de compresión | no disponible | no disponible | score 2.261.285.001 (mejor de la tarea: 1.607.270.703) | no disponible | Hugging Face |
| Otros repos de la colección "susnet56 ff 21/12" (`susnet56-ff-r*`) | Artefactos de compresión | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de lenguaje convencionales | LLM | no comparable | no comparable | no aplicable | no aplicable | no aplicable |

No se dispone de otros modelos comparables de la misma categoría (artefactos de compresión de torneos) con datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo utilizable para tareas de IA generativa: no hay pesos, arquitectura ni interfaz de inferencia documentados.
- El autor declara explícitamente que el resultado queda un 40,69 % por encima del mejor de la tarea, es decir, es un resultado perdedor ("kalah") en el torneo.
- Los datos de la tarea `6daffc6c` no se incluyen en el repositorio, lo que impide verificar la evaluaci��n de forma independiente.
- Las columnas de penalización y estado en `log/res/result.json` y `VONIS.md` usan una fórmula obsoleta de la herramienta interna; solo es válida la tabla de la model card.
- La licencia no está disponible, por lo que el uso comercial queda sin claridad legal.
- La documentación está en indonesio y no se ha publicado información sobre regiones, sesgos o alucinaciones, que no aplican a este tipo de artefacto.
- Riesgo de confusión: el nombre puede sugerir un modelo de red neuronal de 56 capas, pero no hay evidencia en la información disponible de una arquitectura concreta.

## Enlaces

- Hugging Face: https://huggingface.co/firzahdzm/susnet56-ff-r4-6daffc6c
- Colección HF "susnet56 ff 21/12": referenciada en la model card, sin URL directa en la información disponible.
