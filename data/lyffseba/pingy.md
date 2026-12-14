# lyffseba/pingy

## Resumen

PINGI es un adaptador LoRA entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario lyffseba dentro del bucle de herramientas `pi`. El repositorio no contiene pesos: es un informe de resultados (findings report) que documenta el proceso de ajuste fino con refuerzo (RL) orientado a tareas de ingeniería de software, reparación de repositorios y escritura de herramientas a partir de contratos. La relevancia del proyecto es metodológica: publica de forma transparente los resultados negativos de un piloto de RL, algo poco habitual en el ecosistema open source.

El resultado principal es un conjunto de 60 tareas nuevas evaluadas el 27 de noviembre de 2026, donde el piloto obtuvo 23/60 frente a los 27/60 del modelo base. El piloto resolvió 3 tareas nuevas pero perdió 7, y todo el déficit se concentra en la fila de escritura de contratos. El autor advierte explícitamente de que no se debe escalar este piloto ni tratar el repositorio como una publicación de pesos.

No se dispone de información sobre arquitectura, tamaño de parámetros ni longitud de contexto del modelo base en la documentación proporcionada. El adaptador se entrenó con Tinker por un coste de 18,73 dólares, excluyendo Modal y las evaluaciones posteriores. Los checkpoints finales permanecen privados y sin expiración programada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los checkpoints son privados; el repositorio solo contiene archivos de puntuaciones) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA ajustado sobre `thinkingmachines/Inkling-2-Mini` dentro del bucle de herramientas `pi`. El entrenamiento se realizó con Tinker y combinó ajuste fino con refuerzo (RL) sobre tareas de código: reparación de repositorios existentes y escritura de nuevas herramientas a partir de una especificación contractual. El coste de entrenamiento reportado es de 18,73 dólares en Tinker, excluyendo el coste de Modal y las evaluaciones posteriores.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO más allá del bucle de RL mencionado. Tampoco se detalla ninguna innovación arquitectónica (decodificación especulativa, atención lineal, etc.). El autor indica que no se inició ninguna ejecución de entrenamiento con configuración `high` ni una ejecución completa de `pingi`.

## Capacidades

- Generación de código orientada a reparación de repositorios existentes (tarea `scale800`).
- Escritura de nuevas herramientas a partir de un contrato o especificación (tarea `termgrade`).
- Operación dentro de un bucle de herramientas (`pi`) con múltiples turnos: la mediana de turnos fue de 15,0 para el base y 16,0 para el piloto.
- Ejecución con modo de razonamiento desactivado (thinking off) y con razonamiento alto (thinking high); este último degradó el rendimiento en ambos modelos.
- No se documentan capacidades de visión, audio, tool calling genérico ni multilingüismo más allá de lo implícito en el modelo base.

## Casos de uso

- Reparación automatizada de repositorios: el adaptador se evaluó en 30 tareas de reparación (`scale800`) obteniendo 14/30, idéntico al base; sería adecuado para pipelines de mantenimiento de código donde el modelo base ya rinde de forma aceptable.
- Escritura de herramientas desde contratos: aunque el piloto perdió rendimiento aquí (9/30 frente a 13/30), el escenario sirve para estudiar cómo el RL afecta a la generación guiada por especificaciones.
- Investigación en RL para código: el repositorio documenta metodología, costes y resultados negativos, útil para equipos que diseñan experimentos de ajuste con refuerzo.
- Evaluación de modos de razonamiento: los datos de thinking off frente a thinking high permiten analizar el impacto del modo de razonamiento en tareas de ingeniería.
- Reproducción de experimentos: los manifiestos, puntuaciones y hashes publicados permiten replicar las evaluaciones sobre conjuntos congelados de tareas.
- Auditoría de adaptadores LoRA: el informe sirve como plantilla para documentar adaptadores cuyo rendimiento no supera al base antes de decidir su publicación.

## Benchmarks y rendimiento

Conjunto de 60 tareas nuevas, thinking off (2026-11-27):

| Tarea | Base | Piloto |
|---|---:|---:|
| Reparar repositorio existente (`scale800`) | 14/30 | 14/30 |
| Escribir herramienta desde contrato (`termgrade`) | 13/30 | 9/30 |
| Total 60 tareas | 27/60 | 23/60 |

Conjunto anterior de 20 tareas (2026-11-22):

| Tarea | Base | Piloto |
|---|---:|---:|
| Total 20 tareas | 10/20 | 11/20 |

Reevaluación de las 10 tareas donde los modelos discreparon (2026-11-28):

| Mismo conjunto de 10 tareas | Base | Piloto |
|---|---:|---:|
| Thinking off | 7/10 | 3/10 |
| Thinking high | 0/10 | 1/10 |

El autor advierte de que estas cifras no corresponden a Terminal-Bench, SWE-bench ni a una comparación con Qwen, y que no deben promediarse entre conjuntos distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el bucle `pi` es el entorno de ejecución mencionado, pero no se detallan opciones como vLLM, llama.cpp u Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en las 60 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PINGI (piloto) | no disponible | no disponible | 23/60 | apache-2.0 | Solo puntuaciones; pesos privados |
| Inkling-2-Mini (base) | no disponible | no disponible | 27/60 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que no se debe escalar el piloto ni tratar el repositorio como una publicación de pesos: los checkpoints son privados.
- El piloto rinde peor que el modelo base en el conjunto principal (23/60 frente a 27/60), con un déficit concentrado en la escritura de herramientas desde contrato.
- El modo thinking high degradó el rendimiento en ambos modelos (0/10 y 1/10 en el subconjunto de 10 tareas).
- Los conjuntos de evaluación son pequeños (60, 20 y 10 tareas) y no deben promediarse entre sí.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- La licencia apache-2.0 figura en los metadatos, pero al no publicarse pesos, su aplicabilidad práctica al adaptador es limitada.
- Los checkpoints periódicos tenían expiración programada (el más temprano a las 16:31 UTC del 28 de noviembre de 2026).

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/lyffseba/pingy)
- [Modelo base Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Herramienta pi](https://pi.dev/)
- [Findings](https://github.com/lyffseba/pingi/blob/main/docs/FINDINGS.md)
- [Next-run checklist](https://github.com/lyffseba/pingi/blob/main/docs/NEXT_RUN.md)
- [Código fuente](https://github.com/lyffseba/pingi)
- [Nota XAI](https://huggingface.co/spaces/lyffseba/xai/blob/main/pingi.html)
- [Manifiesto 60 tareas](followup-eval/heldout_tasks.json)
- [Puntuaciones base 60 tareas](followup-eval/results/base.jsonl)
- [Puntuaciones piloto 60 tareas](followup-eval/results/pingi.jsonl)
- [Hashes 60 tareas](followup-eval/results/run.json)
- [Manifiesto 20 tareas](pilot-results/heldout_tasks.json)
- [Puntuaciones base 20 tareas](pilot-results/base.jsonl)
- [Puntuaciones piloto 20 tareas](pilot-results/pingi.jsonl)
- [Nota thinking high](high-check/README.md)
- [Manifiesto thinking high](high-check/heldout_tasks.json)
- [Puntuaciones base thinking high](high-check/results/base.jsonl)
- [Puntuaciones piloto thinking high](high-check/results/pingi.jsonl)
- [Hashes thinking high](high-check/results/run.json)
