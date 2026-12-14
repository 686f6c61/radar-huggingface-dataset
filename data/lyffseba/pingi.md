# lyffseba/pingi

## Resumen

PINGI es un adaptador LoRA sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario lyffseba dentro del bucle de herramientas `pi` y entrenado mediante la plataforma Tinker. El repositorio no contiene pesos: aloja únicamente los ficheros de puntuaciones de una evaluación piloto sobre tareas de código agéntico. El autor lo declara explícitamente como un informe de hallazgos y no como una publicación de pesos, con los checkpoints del adaptador en estado privado.

El resultado central de la evaluación es negativo: sobre 60 tareas nuevas con el modo de razonamiento desactivado, el modelo base resuelve 27/60 frente a 23/60 del piloto. El piloto gana 3 tareas y pierde 7, y todo el déficit se concentra en la fila de escritura de nuevas herramientas a partir de un contrato (`termgrade`), donde cae de 13/30 a 9/30. La fila de reparación de repositorios existentes (`scale800`) se mantiene idéntica en 14/30.

La relevancia del artefacto es metodológica más que de rendimiento: documenta con ficheros de manifiesto, puntuaciones por tarea y hashes un protocolo de evaluación reproducible, y advierte de forma explícita contra promediar conjuntos de tareas distintos o contra interpretar el modo de razonamiento alto como una mejora. El coste de entrenamiento declarado es de 18,73 dólares en Tinker, excluyendo Modal y las evaluaciones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene solo ficheros de puntuaciones JSON/JSONL; los checkpoints son privados) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `thinkingmachines/Inkling-2-Mini`, orientado a tareas de código agéntico dentro del bucle de herramientas `pi`. El entrenamiento se ejecutó en Tinker con un coste declarado de 18,73 dólares, excluyendo Modal y las evaluaciones posteriores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; las etiquetas del repositorio (`rl`, `coding`, `tinker`, `harbor`) sugieren un pipeline de aprendizaje por refuerzo sobre tareas de programación, pero no se detalla el algoritmo ni la recompensa utilizada.

La innovación destacable no es arquitectónica sino de gobernanza experimental: el autor separa tres conjuntos de evaluación congelados y distintos (20 tareas del 22 de noviembre, 60 tareas del 27 de noviembre y 10 tareas del 28 de noviembre) e insiste en que no deben promediarse entre sí. Además, documenta que el modo de razonamiento alto degrada el rendimiento de ambos modelos: sobre las mismas 10 tareas, el base pasa de 7/10 con razonamiento desactivado a 0/10 con razonamiento alto, y el piloto de 3/10 a 1/10, con un límite de generación ampliado de 4.096 a 8.192 tokens.

## Capacidades

- Generación y modificación de código en tareas de reparación de repositorios existentes: el piloto iguala al base con 14/30 en el conjunto `scale800`.
- Escritura de nuevas herramientas a partir de una especificación o contrato: capacidad presente pero degradada respecto al base (9/30 frente a 13/30 en `termgrade`).
- Ejecución dentro de un bucle de herramientas (`pi`) con múltiples turnos: la mediana de turnos es de 16,0 para el piloto frente a 15,0 del base.
- Modo de razonamiento configurable (desactivado o alto): ambos modos están documentados, y el modo alto empeora los resultados en las pruebas realizadas.
- No se documentan capacidades de visión, audio, tool calling genérico, agentes multi-paso fuera del bucle `pi` ni soporte multilingüe.

## Casos de uso

- Evaluación comparativa de adaptadores LoRA en código agéntico: el repositorio sirve como plantilla de protocolo con manifiestos de tareas, puntuaciones por tarea y hashes de ejecución, reutilizable para medir cualquier adaptador sobre el mismo base.
- Reparación de repositorios en pipelines internos: dado que el piloto iguala al base en 14/30 sobre tareas de reparación, puede emplearse en flujos de corrección de errores acotados donde no se requiera escribir herramientas nuevas.
- Auditoría de la degradación por modo de razonamiento: los datos de la comprobación con razonamiento alto permiten justificar la desactivación de cadenas de pensamiento largas en despliegues de código con presupuesto de tokens limitado.
- Reproducción de experimentos de bajo coste: con 18,73 dólares de entrenamiento en Tinker, el flujo es viable para equipos que quieran validar hipótesis de RL sobre código antes de escalar.
- Análisis de coste por tarea en entornos gestionados: la nota de 0,35 dólares en Tinker para la comprobación de 10 tareas permite estimar presupuestos de evaluación.
- Docencia y formación en evaluación de modelos: el contraste entre 11/20 y 23/60 sobre conjuntos distintos ilustra por qué no deben promediarse resultados de manifiestos diferentes.

## Benchmarks y rendimiento

| Conjunto (fecha) | Tarea | Base | Piloto |
|---|---|---:|---:|
| 60 tareas, razonamiento off (2026-11-27) | Reparar repositorio (`scale800`) | 14/30 | 14/30 |
| 60 tareas, razonamiento off (2026-11-27) | Escribir herramienta desde contrato (`termgrade`) | 13/30 | 9/30 |
| 60 tareas, razonamiento off (2026-11-27) | Total | 27/60 | 23/60 |
| 20 tareas (2026-11-22) | Total | 10/20 | 11/20 |
| 10 tareas discrepantes (2026-11-28) | Razonamiento off | 7/10 | 3/10 |
| 10 tareas discrepantes (2026-11-28) | Razonamiento alto | 0/10 | 1/10 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni Terminal-Bench o SWE-bench en la información disponible; el autor indica expresamente que la comparación no es con esos benchmarks ni con Qwen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se usa dentro del bucle de herramientas `pi`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se reporta la mediana de turnos por tarea (15,0 base, 16,0 piloto) y un límite de generación de 4.096 tokens en las pruebas principales y 8.192 en la comprobación con razonamiento alto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en el conjunto de 60 tareas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| PINGI (LoRA) | no disponible | no disponible | 23/60 | apache-2.0 | No (solo puntuaciones; checkpoints privados) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 27/60 | no disponible en la informacion proporcionada | Sí, en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es una publicación de pesos: contiene solo ficheros de puntuaciones y los checkpoints del adaptador permanecen privados, con fecha de expiración de los checkpoints periódicos el 28 de noviembre a las 16:31 UTC.
- El resultado principal es negativo: el piloto pierde 7 tareas y gana 3 frente al base en el conjunto de 60 tareas, con un déficit concentrado en la escritura de herramientas desde contrato.
- El modo de razonamiento alto degrada gravemente el rendimiento en ambos modelos (0/10 y 1/10 sobre las 10 tareas discrepantes), por lo que no debe activarse sin validación previa.
- Los tres conjuntos de evaluación (20, 60 y 10 tareas) son distintos y no deben promediarse; cualquier comparación agregada sería metodológicamente incorrecta.
- No se documentan sesgos conocidos, riesgo de alucinación medido, cobertura de idiomas ni comportamiento fuera del bucle `pi`.
- El autor advierte explícitamente de no escalar el piloto; no se ha iniciado ninguna ejecución de entrenamiento con razonamiento alto ni una ejecución completa de PINGI.
- La licencia apache-2.0 figura en los metadatos del repositorio, pero al no distribuirse pesos, las condiciones de uso comercial del adaptador no son aplicables en la práctica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lyffseba/pingi
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta `pi`: https://pi.dev/
- Código fuente: https://github.com/lyffseba/pingi
- Informe de hallazgos: https://github.com/lyffseba/pingi/blob/main/docs/FINDINGS.md
- Checklist de la siguiente ejecución: https://github.com/lyffseba/pingi/blob/main/docs/NEXT_RUN.md
- Nota XAI: https://huggingface.co/spaces/lyffseba/xai/blob/main/pingi.html
- Manifiesto del conjunto de 60 tareas: `followup-eval/heldout_tasks.json`
- Puntuaciones del base en 60 tareas: `followup-eval/results/base.jsonl`
- Puntuaciones del piloto en 60 tareas: `followup-eval/results/pingi.jsonl`
- Hashes de la ejecución de 60 tareas: `followup-eval/results/run.json`
- Manifiesto del conjunto de 20 tareas: `pilot-results/heldout_tasks.json`
- Puntuaciones del base en 20 tareas: `pilot-results/base.jsonl`
- Puntuaciones del piloto en 20 tareas: `pilot-results/pingi.jsonl`
- Nota de la comprobación con razonamiento alto: `high-check/README.md`
- Manifiesto de las 10 tareas: `high-check/heldout_tasks.json`
- Puntuaciones del base en 10 tareas: `high-check/results/base.jsonl`
- Puntuaciones del piloto en 10 tareas: `high-check/results/pingi.jsonl`
- Hashes de la comprobación con razonamiento alto: `high-check/results/run.json`
