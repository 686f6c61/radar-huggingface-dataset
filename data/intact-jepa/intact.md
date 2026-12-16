# INTACT-JEPA/INTACT

## Resumen

INTACT (Isomorphic Intent-to-Action Learning for Search-Free World Models) es un conjunto de checkpoints para modelos del mundo orientados a robotica y control condicionado por objetivos, desarrollado por el grupo INTACT-JEPA (autores del paper: Junhan Sun, Hao Zhao y Guofeng Zhang, vinculados a ZJU3DV). El modelo aborda un problema clasico en planificacion basada en modelos del mundo: la necesidad de realizar busqueda costosa en el espacio de acciones (por ejemplo, CEM con miles de muestras) para encontrar una secuencia que alcance un objetivo. INTACT propone aprender de forma directa la accion a partir de la intencion, eliminando la busqueda en inferencia.

La propuesta se apoya en representaciones JEPA (Joint Embedding Predictive Architecture) y en un esquema de imitation learning condicionado por goal, con un canal explicito de historial de acciones previas. Los resultados auditados reportan un macro success rate del 95,61 % en modo directo (zero search) con el checkpoint E1 task-specific, y del 91,22 % con el encoder compartido E5, superando a la linea base LeWM (66,17 %) y a las variantes "inverse only" (68,19 %) y "goal intent only" (84,92 %) bajo el mismo protocolo.

El repositorio ocupa 179,1 GB e incluye tres variantes principales: INTACT estandar (tres semillas de entrenamiento, cuatro shards de tareas por archivo), la ablacion sin historial de accion previa (INTACT-no-previous-action) y la matriz unificada E5 (INTACT-unified). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo JEPA con aprendizaje isomorfo intencion-a-accion (goal-conditioned imitation learning); detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el contexto operativo es el historial causal de acciones previas hasta el punto de continuacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robotica/control, no linguistico) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo contiene checkpoints con manifiestos y checksums SHA-256; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

INTACT se enmarca en la familia de modelos del mundo JEPA: aprende una representacion latente del entorno y del objetivo, y a partir de ella predice acciones. La innovacion central es el "aprendizaje isomorfo intencion-a-accion", que mapea directamente la intencion (goal) a la accion sin necesidad de busqueda en inferencia. El modelo consume un historial causal estricto de acciones previas a `t` en un punto de continuacion declarado y anade cada accion ejecutada por la politica exactamente una vez.

El entrenamiento es de tipo imitation learning condicionado por objetivo, con variantes controladas para aislar componentes: "inverse only" (solo modelo inverso), "goal intent only" (solo intencion de objetivo) y "goal-displacement INTACT" (el esquema completo). La ablacion history-free elimina el canal de accion previa tanto en entrenamiento como en evaluacion. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo. Se ofrece un verificador local opcional ("Guarded A") que evalua 384 candidatos muestreados alrededor del plan directo, frente a los 9.000 usados por CEM 300x30.

## Capacidades

- Control robotico condicionado por objetivos en tareas de manipulacion y navegacion (PushT, Cube, Reacher, TwoRoom).
- Planificacion "search-free": genera un plan de accion directo en una sola pasada, sin busqueda iterativa en inferencia.
- Modo directo (zero search) y modo con verificador local opcional (Guarded A) para refinar el plan.
- Uso de historial causal de acciones previas para mantener coherencia temporal en la ejecucion.
- Ablacion sin historial disponible para escenarios donde no se puede asumir memoria de acciones.
- Evaluacion reproducible con manifiestos auditables, hashes SHA-256 y ficheros de resultados congelados.
- No dispone de capacidades linguisticas, de vision generativa, tool calling ni agentes conversacionales.

## Casos de uso

- Manipulacion robotica de precision (PushT, Cube): el modelo genera directamente la secuencia de acciones para empujar o colocar objetos en la pose objetivo, con un 100 % de exito reportado en Cube en modo directo.
- Navegacion en entornos con obstaculos (TwoRoom): planificacion de trayectorias hacia un objetivo en espacios con varias habitaciones, con 97,67 % de exito en E1 directo.
- Control de brazo robotico en tareas de alcance (Reacher): generacion de comandos de articulaciones para alcanzar una posicion objetivo, con 97,33 % de exito.
- Despliegue en robotica con restricciones de computo: al eliminar la busqueda CEM (9.000 muestras), el modo directo reduce drasticamente el coste de inferencia, adecuado para control en bucle cerrado a alta frecuencia.
- Investigacion en modelos del mundo: la matriz unificada E5 y las ablaciones permiten reproducir comparativas controladas (LeWM vs. inverse only vs. goal intent only vs. INTACT) bajo el mismo protocolo.
- Integracion en pipelines de imitation learning: los checkpoints con manifiestos y checksums SHA-256 facilitan la trazabilidad y auditoria en entornos de produccion o publicacion cientifica.
- Escenarios sin memoria de acciones: la variante history-free (94,25 % macro SR) es util cuando el sistema no puede mantener un historial causal fiable.

## Benchmarks y rendimiento

Resultados auditados (success rate en %, media +/- desviacion):

| Setting | Inferencia | PushT | Cube | Reacher | TwoRoom | Macro SR |
|---|---|---:|---:|---:|---:|---:|
| Task-specific E1 INTACT | Direct, zero search | 87,44 +/- 1,26 | 100,00 +/- 0,00 | 97,33 +/- 0,00 | 97,67 +/- 1,20 | 95,61 +/- 0,59 |
| Task-specific E1 INTACT | Guarded A 128x3 | 91,56 +/- 0,69 | 99,67 +/- 0,33 | 97,56 +/- 0,51 | 97,56 +/- 1,26 | 96,58 +/- 0,44 |
| Shared-encoder E5 INTACT | Direct, zero search | 86,11 +/- 0,96 | 100,00 +/- 0,00 | 97,22 +/- 0,84 | 81,56 +/- 3,67 | 91,22 +/- 0,51 |
| History-free E1 (ablacion) | Direct, zero search | 85,33 +/- 0,58 | 99,44 +/- 0,38 | 93,44 +/- 0,38 | 98,78 +/- 0,69 | 94,25 +/- 0,08 |

Comparativa unificada E5 (mismo protocolo de encoder compartido):

| Celda controlada | Interfaz nativa | Macro SR oficial |
|---|---|---:|
| LeWM | CEM 300x30 | 66,17 |
| Inverse only | Direct | 68,19 |
| Goal intent only | Direct | 84,92 |
| Goal-displacement INTACT | Direct | 91,22 |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 179,1 GB, pero incluye multiples checkpoints, semillas y shards, por lo que el tamano de un checkpoint individual no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI); el codigo de referencia esta en el repositorio de GitHub del proyecto.
- Latencia y throughput: no disponibles. Cabe senalar que el modo directo elimina la busqueda CEM (9.000 muestras), lo que reduce el coste computacional frente a metodos basados en planificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro SR, protocolo E5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INTACT (goal-displacement) | No disponible | No disponible | 91,22 | MIT | Hugging Face + GitHub |
| LeWM | No disponible | No disponible | 66,17 (CEM 300x30) | No disponible | No disponible |
| Inverse only (ablacion) | No disponible | No disponible | 68,19 | MIT (mismo repo) | Hugging Face |
| Goal intent only (ablacion) | No disponible | No disponible | 84,92 | MIT (mismo repo) | Hugging Face |

La comparativa se limita a las celdas reportadas en la matriz unificada E5 del propio repositorio; no se dispone de datos de otros modelos de modelos del mundo externos.

## Limitaciones y advertencias

- Los benchmarks se limitan a cuatro tareas de simulacion (PushT, Cube, Reacher, TwoRoom); no hay evidencia publicada de transferencia a robotica real.
- No se dispone de informacion sobre sesgos, robustez ante distribuciones fuera de dominio ni comportamiento con ruido en las observaciones.
- El modelo depende de un punto de continuacion declarado y de un historial causal de acciones; la variante history-free muestra una caida en Reacher (93,44 % frente a 97,33 %).
- La interfaz "Guarded A" requiere muestrear 384 candidatos adicionales, lo que incrementa el coste de inferencia frente al modo directo.
- No se especifican requisitos de hardware ni formatos de pesos, lo que dificulta estimar el coste de despliegue.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- El repositorio es muy grande (179,1 GB); la descarga selectiva por directorio es necesaria para evitar bajadas innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/INTACT-JEPA/INTACT
- Paper: https://arxiv.org/abs/2607.26056
- Codigo: https://github.com/zju3dv/INTACT-JEPA
- Project page: https://zju3dv.github.io/INTACT-JEPA/
- Resultados auditados E1: https://huggingface.co/INTACT-JEPA/INTACT/blob/main/INTACT/AUDITED_RESULTS_20260914.json
- Resultados auditados E5: https://huggingface.co/INTACT-JEPA/INTACT/blob/main/INTACT-unified/AUDITED_RESULTS_20260914.json
- Ablacion history-free: https://huggingface.co/INTACT-JEPA/INTACT/tree/main/INTACT-no-previous-action
- Matriz unificada E5: https://huggingface.co/INTACT-JEPA/INTACT/tree/main/INTACT-unified
- Tag paper-e5-goal-v1: https://huggingface.co/INTACT-JEPA/INTACT/tree/paper-e5-goal-v1
- Tag intact-goal-e1-single-p77-v1: https://huggingface.co/INTACT-JEPA/INTACT/tree/intact-goal-e1-single-p77-v1
