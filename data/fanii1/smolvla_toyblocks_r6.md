# fanii1/smolvla_toyblocks_r6

## Resumen

SmolVLA Toy Blocks r6 es un ajuste fino del modelo de vision-lenguaje-accion (VLA) SmolVLA, desarrollado por el usuario fanii1 sobre la base `lerobot/smolvla_base` de Hugging Face LeRobot. El modelo resuelve una tarea robótica concreta: recoger tres bloques de juguete (verde, azul y rojo) y depositarlos en una cesta dentro del simulador Isaac Sim. Se trata de un proyecto de curso titulado Toy Blocks Collection, Robot Learning from Evaluation Feedback.

El modelo cuenta con 450.046.176 parámetros (aproximadamente 450 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 0,9 GB. Está entrenado con 790 episodios y 820.473 fotogramas del conjunto de datos `fanii1/toyblocks_r6`, usando LeRobot 0.4.4, con un tamaño de lote de 32, fragmentos de acción de 50 y 30.000 pasos de entrenamiento.

Su relevancia radica en que documenta de forma transparente el proceso iterativo de mejora (versiones r2 a r6) con métricas de éxito por semilla, análisis estadístico pareado (test exacto de McNemar) y una descripción honesta de los modos de fallo. Es un ejemplo útil de cómo evaluar políticas robóticas de forma rigurosa en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Lenguaje-Accion (VLA) basada en SmolVLA (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, un modelo de vision-lenguaje-accion orientado a robótica dentro del ecosistema LeRobot. No se proporcionan detalles sobre la arquitectura interna (número de capas, mecanismo de atención, codificador visual o componente de lenguaje) más allá de su naturaleza VLA y de que procesa observaciones visuales y produce acciones motoras en forma de fragmentos de acción de 50 pasos.

El entrenamiento se realizó con LeRobot 0.4.4 sobre 790 episodios y 820.473 fotogramas del dataset `fanii1/toyblocks_r6`, con tamaño de lote 32, fragmentos de acción de 50 y 30.000 pasos. Se aplicó una corrección de máscara de relleno: SmolVLA lee `actions_id_pad`, pero el dataset proporciona `action_is_pad`. La versión r6 se entrenó después de un cambio en el script oficial de rollout (amortiguación articular de 10 en todas las articulaciones y posiciones iniciales fijas por semilla y episodio). No se indica si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Control robótico de manipulación: recoger tres bloques de juguete (verde, azul y rojo) y colocarlos en una cesta en Isaac Sim.
- Generación de acciones motoras en fragmentos de 50 pasos (action chunking).
- Recuperación tras fallos de agarre: en la evaluación, completó la tarea tras un agarre fallido en 12 de 20 casos.
- Procesamiento de observaciones visuales del simulador (naturaleza VLA).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes, multilingüismo, visión general ni audio.

## Casos de uso

- Evaluación de políticas robóticas en simulación: el modelo sirve como referencia para comparar estrategias de entrenamiento (demostraciones programadas frente a demostraciones de recuperación) en la tarea de recogida de bloques, con métricas de éxito por semilla.
- Investigación en aprendizaje por retroalimentación de evaluación: el proyecto de curso que lo origina lo emplea para estudiar cómo la evaluación guía la mejora iterativa entre versiones (r2 a r6).
- Banco de pruebas de scripts de rollout: permite validar cambios en el entorno de evaluación (como el cambio del 14 de diciembre de 2026 en amortiguación articular y posiciones iniciales) y medir su impacto con pruebas pareadas.
- Estudio de modos de fallo en manipulación: los fallos documentados (fallos repetidos en el bloque verde, brazos que dejan de intentarlo y permanecen suspendidos, fallos en el bloque rojo) son útiles para diseñar políticas de recuperación.
- Prototipado de pipelines LeRobot: sirve como ejemplo funcional de carga de una política SmolVLA con `SmolVLAPolicy.from_pretrained` para integrarla en flujos de entrenamiento e inferencia.
- Análisis estadístico de mejoras en políticas: el uso del test exacto de McNemar sobre inicios pareados (r6 frente a r5: 18 a 7 victorias, p = 0,043) ejemplifica cómo comparar versiones de un modelo robótico con rigor.
- Docencia en aprendizaje por refuerzo y robótica: adecuado como caso práctico de ajuste fino de un VLA con dataset propio y evaluación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de evaluación disponibles son específicos de la tarea de recogida de bloques en Isaac Sim. Éxito = los tres bloques en la cesta en 60 s; 50 episodios por conjunto de semillas.

Rollout oficial nuevo (pareado: todos los modelos afrontan los mismos 100 inicios en los conjuntos de semillas 205 y 206):

| Modelo | Semillas 205 + 206 | Semillas 207 + 208 | Fallos en el bloque verde al primer intento (205 + 206) | Completado tras agarre fallido | Congelado 6 s o más |
|---|---|---|---|---|---|
| r4 | 88/100 | – | 11 | no contabilizado | 8 |
| r5 | 81/100 | – | 19 | 2 de 21 | 5 |
| r6 | 92/100 | 89/100 | 18 | 12 de 20 | 1 |

Resultado global de r6: 181/200 (91 %). Test exacto de McNemar sobre inicios pareados: r6 frente a r5, 18 a 7 victorias, p = 0,043; r6 frente a r4, 10 a 6, p = 0,45 (no significativo); r4 frente a r5, 15 a 8, p = 0,21.

Rollout antiguo (antes del 14 de diciembre; conjuntos de semillas distintos por modelo, no pareados):

| Modelo | Datos de entrenamiento | Resultado |
|---|---|---|
| r2 | 187 demostraciones programadas | 60/100 (60 %) |
| r3 | r2 + 116 demostraciones de recuperación | 109/150 (73 %) |
| r4 | r2 + 116 demostraciones de recuperación regrabadas con temporización basada en distancia | 262/350 (75 %) |
| r5 | datos de r4 con pausas largas recortadas (303 episodios) | 92/100 (92 %) |
| r6 | entrenado tras el cambio de rollout | ver tabla anterior |

Modos de fallo de r6 (11 fallos en semillas 207 + 208): la mayoría son fallos repetidos en el primer bloque (verde) hasta agotar los 60 s; en algunos casos el brazo deja de intentarlo y permanece suspendido, y en uno falla el último bloque (rojo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 450 millones de parámetros en safetensors ocupa aproximadamente 0,9 GB en precisión completa (el tamaño del repositorio es de 0,9 GB), pero no se detallan requisitos de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga mediante LeRobot con `SmolVLAPolicy.from_pretrained("fanii1/smolvla_toyblocks_r6")`; no se documentan otros backends (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fanii1/smolvla_toyblocks_r6 | 450.046.176 | no disponible | 181/200 (91 %) en rollout oficial nuevo | apache-2.0 | Hugging Face |
| fanii1/smolvla_toyblocks_r5 | no disponible | no disponible | 92/100 en rollout antiguo; 81/100 pareado | no disponible | Hugging Face (mismo autor) |
| fanii1/smolvla_toyblocks_r4 | no disponible | no disponible | 262/350 (75 %) en rollout antiguo; 88/100 pareado | no disponible | Hugging Face (mismo autor) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo está especializado exclusivamente en la tarea de colocar tres bloques de juguete en una cesta en Isaac Sim; no se documenta generalización a otras tareas, objetos o entornos.
- Fallos documentados: 11 fallos en las semillas 207 + 208, la mayoría por fallos repetidos en el bloque verde hasta agotar los 60 s; también hay casos de brazo suspendido y un fallo en el bloque rojo.
- Comparabilidad de métricas: el script oficial de rollout cambió el 14 de diciembre de 2026 (amortiguación articular de 10 y posiciones iniciales fijas por semilla y episodio); los números anteriores y posteriores a ese cambio no son comparables entre sí.
- Significación estadística parcial: la mejora de r6 frente a r5 es significativa (p = 0,043), pero frente a r4 no lo es (p = 0,45).
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla restricciones adicionales ni condiciones específicas de uso.
- Idiomas soportados: no disponibles; el modelo es robótico y no procesa lenguaje natural de forma documentada.
- Estado del lanzamiento: la model card lo describe como lanzamiento provisional (interim release) del 15 de diciembre de 2026.
- Sin datos de benchmarks generales, sesgos, alucinación ni requisitos de hardware en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fanii1/smolvla_toyblocks_r6
- Dataset de entrenamiento: https://huggingface.co/datasets/fanii1/toyblocks_r6
- Modelo base: https://huggingface.co/lerobot/smolvla_base
