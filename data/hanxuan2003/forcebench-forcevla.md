# hanxuan2003/ForceBench-ForceVLA

## Resumen

ForceBench-ForceVLA es un repositorio de checkpoints de política robótica ("policy checkpoints") afinados por tarea, publicados como parte del benchmark ForceBench. No es un modelo de lenguaje generativo: se trata de un conjunto de siete políticas de control visuomotor derivadas de la arquitectura pi0/PaliGemma, orientadas a manipulación robótica con énfasis en tareas que requieren control de fuerza (giro de grifos, accionamiento de mandos de cocina, roscado de tuercas, clasificación de piezas). El autor es el usuario hanxuan2003 y el repositorio se publicó en noviembre de 2026.

El interés del artefacto es fundamentalmente de investigación en robótica: proporciona líneas base reproducibles para comparar métodos de manipulación con realimentación de fuerza sobre un conjunto fijo de tareas, con recuentos de éxito históricos documentados por tarea. El paquete es una liberación parcial: falta la tarea Drawer Pull, cuyo payload final no se ha recuperado, y el autor advierte explícitamente de que no se reclama ninguna restauración funcional verificada mediante nuevos rollouts ni instalaciones limpias.

El repositorio ocupa 85,7 GB y contiene pesos en formato de shards dentro de directorios `params/`, junto con `assets/` y metadatos de checkpoint. La licencia declarada es Gemma, heredada de la base pi0/PaliGemma, lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0/PaliGemma (política visuomotora derivada; detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje de propósito general) |
| Licencia | Gemma |
| Formato de pesos | shards en `params/` (formato exacto no disponible), con `assets/` y `_CHECKPOINT_METADATA`; `SHA256SUMS` para verificación |

## Arquitectura y entrenamiento

La model card indica que los parámetros derivan de pi0/PaliGemma, una familia de políticas visuomotoras para control robótico que combina un backbone vision-language con un cabezal de acción. No se detalla en la información disponible la configuración exacta (número de capas, dimensión de las acciones, resolución de entrada, frecuencia de control) ni el procedimiento de afinado por tarea.

El entrenamiento se describe de forma indirecta: cada checkpoint corresponde a una tarea concreta de ForceBench y se acompaña de recuentos de éxito históricos sobre 200 intentos por tarea. El autor señala que la evidencia de evaluación histórica se verificó y vinculó a los hashes del payload actual, pero que los hashes completos de shards no están disponibles para algunos checkpoints, por lo que parte de los resultados se apoyan en auditorías agregadas o de índice retenidas. No se documentan composición del dataset, número de tokens, ni uso de RLHF/DPO.

## Capacidades

- Control visuomotor por tarea: siete políticas independientes, una por tarea (`weight_sort`, `rattle_sort`, `faucet_turn`, `faucet_force_turn`, `stove_turn_on`, `stove_press_turn`, `nut_thread`).
- Manipulación con realimentación de fuerza: las tareas `faucet_force_turn` y `stove_press_turn` implican control de fuerza explícito, no solo posicional.
- Ejecución de políticas preentrenadas: no es un modelo de propósito general; no se documenta tool calling, razonamiento multi-paso ni generación de texto.
- Multilingüismo: no aplica; no hay capacidades de lenguaje declaradas.
- Capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de métodos de manipulación con fuerza: usar los siete checkpoints como líneas base fijas y medir la tasa de éxito de un método propio sobre las mismas tareas, con los recuentos históricos como referencia.
- Reproducción de resultados de ForceBench: descargar una revisión fijada con `snapshot_download`, verificar `SHA256SUMS` y ejecutar en el runtime congelado compatible indicado en la documentación de ForceBench.
- Estudio de tareas de roscado: `nut_thread` (52/200 éxitos históricos) sirve como caso de manipulación de precisión con contacto sostenido.
- Investigación en control de fuerza frente a control posicional: comparar `faucet_turn` (25/200) con `faucet_force_turn` (28/200) para analizar el efecto de la señal de fuerza en el mismo tipo de tarea.
- Análisis de fallos en manipulación de mandos: `stove_turn_on` (20/200) y `stove_press_turn` (24/200) ofrecen escenarios de baja tasa de éxito útiles para estudiar modos de fallo.
- Clasificación y ordenación de objetos: `weight_sort` (71/200) y `rattle_sort` (91/200) como tareas de mayor éxito relativo para validar pipelines de percepción-acción antes de pasar a tareas de fuerza.

## Benchmarks y rendimiento

Los únicos datos publicados son los recuentos de éxito históricos del autor sobre 200 intentos por tarea. No se aportan métricas estandarizadas (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

| Tarea | Directorio | Éxitos históricos |
|---|---|---|
| weight_sort | `checkpoints/weight_sort/9999` | 71/200 |
| rattle_sort | `checkpoints/rattle_sort/9999` | 91/200 |
| faucet_turn | `checkpoints/faucet_turn/9999` | 25/200 |
| faucet_force_turn | `checkpoints/faucet_force_turn/9999` | 28/200 |
| stove_turn_on | `checkpoints/stove_turn_on/9999` | 20/200 |
| stove_press_turn | `checkpoints/stove_press_turn/9999` | 24/200 |
| nut_thread | `checkpoints/nut_thread/9999` | 52/200 |
| Drawer Pull | no incluido | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (85,7 GB) incluye siete checkpoints completos, por lo que el requisito por checkpoint individual es sustancialmente menor, pero no se documenta la cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el autor remite al runtime congelado y al adaptador descritos en la documentación de ForceBench; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para establecer una comparativa de parámetros, contexto o rendimiento. La referencia natural es la propia familia pi0/PaliGemma, de la que estos checkpoints derivan, y el resto de líneas base de ForceBench, pero no se aportan cifras comparativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceBench-ForceVLA | no disponible | no disponible | ver tabla de tareas | Gemma | Hugging Face |
| pi0/PaliGemma (base) | no disponible | no disponible | no disponible | Gemma | no disponible en esta ficha |
| Otras líneas base de ForceBench | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Liberación parcial: falta la tarea Drawer Pull porque el payload final no se ha recuperado.
- Verificación incompleta: el autor no reclama nuevos rollouts, instalación limpia ni restauración funcional mediante loader público; los hashes completos de shards no están disponibles para algunos checkpoints.
- Resultados basados en evidencia histórica: parte de las cifras de éxito dependen de auditorías agregadas o de índice, no de hashes completos verificables.
- Sin datos de sesgo ni de alucinación: no aplican métricas de lenguaje; el riesgo relevante es el fallo físico de la política en entornos reales.
- Licencia Gemma: los parámetros quedan sujetos a los términos de Gemma, `LICENSES.md` y `NOTICE`; las licencias de código no sustituyen los términos del modelo, lo que restringe el uso comercial.
- Exclusión de datos: datasets y tokenizadores no se incluyen en el repositorio.
- Dependencia de normalización: es obligatorio usar la normalización original de cada tarea y un runtime congelado compatible; desviarse invalida la reproducibilidad.
- Sin soporte de idiomas ni de texto: no debe evaluarse como modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanxuan2003/ForceBench-ForceVLA
- Documentación de ForceBench (baseline ForceVLA): https://github.com/forcebench-platform/ForceBench/tree/31acf7353d2f723985e6576a5708f67a81707d61/baselines/forcevla
