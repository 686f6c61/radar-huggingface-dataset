# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_cotrain_20shot

## Resumen

DexVerse_single_DexFormer_smolvla_few-shot_cotrain_20shot es una política de manipulación robótica diestra (dexterous manipulation) desarrollada por Dexverse-CSI. Se construye a partir del modelo base SmolVLA y entrenada mediante aprendizaje few-shot sobre celdas (tarea, mano) excluidas del conjunto de entrenamiento, con 20 demostraciones adicionales por celda. El problema que resuelve es la generalización a combinaciones tarea-mano no vistas durante el entrenamiento, un reto central en manipulación multi-embodiment con manos robóticas distintas (shadow, allegro, leap, sharpa, wuji, inspire).

La arquitectura combina un histórico de 5 pasos (DexFormer) con el modelo base SmolVLA bajo un brazo robótico único de DexVerse. El checkpoint tiene 452.717.321 parámetros en formato safetensors, ocupa aproximadamente 0,9 GB en el repositorio y se publica como checkpoint de política compatible con LeRobot (`pretrained_model`). Su relevancia radica en que demuestra una mejora sustancial frente a la política 0-shot equivalente: pasa de 125/300 (41,7%) a 195/300 (65,0%) en las 6 celdas excluidas.

La licencia y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA base con histórico DexFormer de 5 pasos |
| Parámetros totales | 452.717.321 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, un modelo visión-lenguaje-acción (VLA) para robótica, y añade un componente DexFormer que incorpora un histórico de 5 pasos observados. Opera sobre un espacio de mano congelado (`DexVerse_DexFormer_space_single_right_full`) y un único brazo de DexVerse. La política se entrena durante 20.000 pasos sobre las 54 celdas de entrenamiento (50 demostraciones por celda) más 20 demostraciones de cada una de las 6 celdas excluidas (tarea, mano), en configuración cotrain.

El entrenamiento es de tipo few-shot: no se entrena desde cero sino por ajuste del modelo base SmolVLA. La evaluación se realiza con 50 episodios por celda sobre disposiciones iniciales nuevas (start layouts), sin evaluar las 54 celdas de entrenamiento. No se dispone de información sobre volumen de tokens, composición del dataset visual, ni sobre uso de RLHF/DPO; se trata de una política robótica, no de un LLM conversacional.

## Capacidades

- Generación de acciones de manipulación robótica diestra a partir de observaciones, con histórico de 5 pasos.
- Manipulación de objetos con manos robóticas de distintos modelos (multi-embodiment): shadow, allegro, leap, sharpa, wuji, inspire.
- Generalización few-shot a celdas (tarea, mano) no vistas durante el entrenamiento.
- Ejecución de tareas concretas evaluadas: golpeo funcional con martillo (FunctionalHammerStrike), vertido de lata (FunctionalPourCan), agarre de olla (GraspPot), levantar tapa (LiftLid), apertura de microondas (OpenMicrowave), recogida de cubo (PickCube).
- Integración con el ecosistema LeRobot como checkpoint `pretrained_model`.
- No se indica soporte de tool calling, function calling, agentes, capacidades multilingües, visión generalista, audio ni modo de razonamiento; la información disponible no lo confirma.

## Casos de uso

- Evaluación de generalización cross-embodiment: uso en laboratorio para medir cuánto mejora el few-shot (20 demos) respecto a la política 0-shot en combinaciones tarea-mano nunca vistas, con protocolo de 50 episodios por celda.
- Investigación en aprendizaje few-shot para robótica: punto de partida reproducible (cotrain, 20-shot) para comparar estrategias de adaptación con pocas demostraciones sobre SmolVLA.
- Manipulación con manos diestras muy distintas entre sí: la política cubre manos con morfologías divergentes (shadow, allegro, leap, sharpa, wuji, inspire), útil en bancos de pruebas que reutilizan una misma política sobre hardware heterogéneo.
- Demostración de tareas de precisión como LiftLid (41/50 en 20-shot frente a 24/50 en 0-shot) o PickCube (41/50 frente a 2/50), donde el ajuste con 20 demos produce la mayor ganancia; aplicable a validación de mejoras de precisión en agarre y apertura.
- Integración en pipelines de robot learning con LeRobot: el checkpoint se carga como `pretrained_model`, lo que facilita incorporarlo a flujos existentes de entrenamiento/evaluación de políticas.
- Análisis de fallos y regresiones entre configuraciones: el repositorio incluye `eval/metrics.json` con resultados por celda, útil para estudiar casos donde el few-shot empeora (por ejemplo, GraspPot:leap pasa de 40/50 a 31/50).

## Benchmarks y rendimiento

| Celda excluida (tarea:mano) | 0-shot | 20-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 3/50 |
| FunctionalPourCan:allegro | 12/50 | 30/50 |
| GraspPot:leap | 40/50 | 31/50 |
| LiftLid:sharpa | 24/50 | 41/50 |
| OpenMicrowave:wuji | 47/50 | 49/50 |
| PickCube:inspire | 2/50 | 41/50 |
| **Total (6 celdas)** | 125/300 (41,7%) | 195/300 (65,0%) |

Evaluación con 50 episodios por celda y disposiciones iniciales nuevas. Las 54 celdas de entrenamiento no se evaluaron. No hay más benchmarks (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia por tamaño, 452,7 M de parámetros en safetensors ocupan aproximadamente 0,9 GB en el repositorio; el requisito real de inferencia depende de las cargas del pipeline VLA (cámaras, histórico de 5 pasos) y no se especifica.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible explícitamente; el tamaño de pesos (≈0,9 GB) sugiere que sí en GPUs consumer con VRAM suficiente, pero no hay confirmación del autor.
- Opciones de despliegue: LeRobot (`pretrained_model`), según los ficheros del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_few-shot_cotrain_20shot | 452,7 M | no disponible | 195/300 (65,0%) en 6 celdas | no disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_single_DexFormer_smolvla_held-out (0-shot) | no disponible | no disponible | 125/300 (41,7%) en las mismas 6 celdas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA base | no disponible | no disponible | no disponible | no disponible | usado como base; no se detalla en esta ficha |

No se han encontrado en la información disponible otros modelos comparables de la misma categoría con datos de rendimiento.

## Limitaciones y advertencias

- Rendimiento bajo en FunctionalHammerStrike:shadow (3/50 en 20-shot, 0/50 en 0-shot): tareas de golpeo funcional con la mano shadow siguen siendo prácticamente no resueltas.
- Regresión con few-shot en GraspPot:leap: empeora de 40/50 (0-shot) a 31/50 (20-shot), lo que indica que añadir 20 demostraciones no garantiza mejora en todas las celdas.
- Evaluación limitada: solo 6 celdas (300 episodios en total, 50 por celda) y únicamente con disposiciones iniciales nuevas; las 54 celdas de entrenamiento no se evaluaron.
- Ámbito restringido: un solo brazo y una sola configuracion de espacio de mano (right, full, congelado); no se reportan resultados en otras morfologías ni brazos.
- Licencia no disponible: no se puede confirmar si permite uso comercial ni redistribución; conviene consultar al autor antes de uso en producción.
- Idiomas no disponibles: no es un modelo de texto multilingüe; no se debe interpretar como tal.
- Descargas y likes en el momento de la ficha: 0; no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación y sesgos: no se reporta información sobre sesgos; al ser una política de accion robótica, el riesgo relevante es de fallos físicos y ejecuciones inseguras en entornos reales.
- Fecha de creación y actualización: 2026-12-31, misma fecha, sin historial posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_cotrain_20shot
- Política 0-shot de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de mano congelado: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
- Ficheros en el repositorio (según model card): `pretrained_model`, `settings.json`, `CONVENTION.md`, `eval/metrics.json`
