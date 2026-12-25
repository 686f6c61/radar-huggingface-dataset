# lejelly/icwm2027-lawam-cl-smoke

## Resumen

`lejelly/icwm2027-lawam-cl-smoke` es un conjunto de checkpoints publicados por el usuario lejelly (repo de investigación personal) que documenta una prueba de aprendizaje continuo (*continual learning*) sobre el modelo base `jialei02/lawam-pretrain-lerobot`, denominado LaWAM. El experimento se ejecuta sobre tres suites de manipulación robótica del benchmark LIBERO (LIBERO-Spatial, LIBERO-Object y LIBERO-Goal), con un único seed (42) y learning rate fijo, en tareas secuenciales 1 a 5.

El modelo tiene como objetivo evaluar políticas robóticas multitarea (visuomotor policies de tipo *policy expert* con un experto de acción) y analizar el olvido catastrófico a lo largo de tareas mediante la variación de pérdidas auxiliares de predicción latente y destilación de acción latente. Es relevante ahora como punto de comparación abierto (licencia MIT) para investigadores de *continual learning* aplicado a robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo indica que es un policy model con action expert; arquitectura exacta no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (checkpoints en fp32) |
| Idiomas soportados | No disponibles (modelo robótico vision-lenguaje-acción; la model card no detalla idiomas) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (umbrella: tensor selection por stage; checkpoints fp32) |

Otros metadatos del repo: tamaño de 133.4 GB, tags `dataset:jialei02/libero_merged_no_noops_20hz`, `base_model:jialei02/lawam-pretrain-lerobot`, `region:us`. Pipeline no disponible o "no disponible" según metadata de la ficha HF.

## Arquitectura y entrenamiento

La model card describe a LaWAM como una política entrenada sobre `jialei02/lawam-pretrain-lerobot` (modelo base preentrenado), y sobre las suites LIBERO-Spatial, -Object y -Goal. No existen detalles públicos sobre la arquitectura interna (transformer, MoE o híbrida), número de parámetros, ventana de contexto multimodal ni corpus de entrenamiento más allá del dataset citado (`jialei02/libero_merged_no_noops_20hz`).

El esquema de entrenamiento (*continual learning*) está documentado con tres condiciones:
- `off`: solo pérdida de acción (*action loss*).
- `onpd`: acción + `0.1 * latent prediction loss` + `0.1 * latent-action distillation loss`.
- `onpd_in`: las mismas pérdidas que `onpd`, pero las características predichas también se pasan al *action expert*.

Para cada tarea de LIBERO (1 a 5, secuencial, 1.000 updates por tarea) se almacenan 100 *time points* por tarea aprendida (`<suite>/memory_task<k>.json`), junto con `processor_*`, `policy_config` y `action_stats.json` para pre/post-procesado. Los checkpoints se publican como tensores selectivos por tarea (`<suite>/<condition>/stage<k>.safetensors`), cargando el modelo base y sobreescribiendo únicamente los tensores entrenados.

## Capacidades

- Política visuomotora robotica sobre el benchmark LIBERO (manipulación simulada).
- Ejecución de tareas de LIBERO-Spatial, LIBERO-Object y LIBERO-Goal (tareas 1-5 secuenciales).
- Soporte de *continual learning* con distinto régimen de pérdidas (condiciones `off`, `onpd`, `onpd_in`).
- Almacenamiento y reutilización de *time points* (memoria por tarea). 
- No se han documentado capacidades de generación de texto, tool calling, agentes o visión abierta más allá del uso como policy de manipulación.
- Capacidades multilingües: no disponibles en la documentación.
- Capacidades especiales: checkpoints parciales reemplazables sobre el base model; no hay thinking mode ni modalidades adicionales descritas.

## Casos de uso

- Evaluación reproducible de *continual learning* en robótica: usar el patrón de carga "base model + overwrite `stage<k>.safetensors`" para reproducir la curva de olvido catastrófico por tarea y comparar condiciones `off`/`onpd`/`onpd_in`.
- Ablación de pérdidas auxiliares (predicción latente y destilación de acción latente): útil para investigar si las pérdidas latentes reducen el olvido en políticas visuomotoras.
- Investigación de política multitarea en manipulación: servir de punto de comparación con fine-tuning conjunto (multi-task) frente a entrenamiento secuencial con y sin memoria.
- Integración en simulador LIBERO: los artefactos `processor_*`, `policy_config` y `action_stats.json` permiten reconstruir el pipeline de inferencia en simulación con `libero_merged_no_noops_20hz`.
- Benchmarking interno de memoria de tarea: usar `memory_task<k>.json` (100 time points) como referencia para métodos de rehearsal o replay.
- Reproducibilidad para revisión por pares: un solo seed (42), condición y tasas de update fijas, útil para replicar resultados y auditar la robustez del protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe el protocolo (LIBERO-Spatial/-Object/-Goal, tareas 1 a 5, 1.000 updates por tarea, 100 time points) sin reportar tasas de éxito, olvido por tarea ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (arquitectura y número de parámetros no especificados).
- Tamaño del repositorio: 133.4 GB (incluye checkpoints fp32 multi-condición y multi-stage); no implica tamaño del modelo en inferencia.
- GPU recomendadas: no disponibles.
- Capacidad en GPU de consumo: no determinada; al estar en fp32 conviene planificar cuantización/mixed precision si procede, pero no se ofrecen datos.
- Opciones de despliegue: carga sobre el modelo base (`jialei02/lawam-pretrain-lerobot`) sustituyendo tensores; vLLM, llama.cpp, Ollama o TGI no están documentados para este tipo de policy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas en la información disponible contra políticas LIBERO del mismo tamaño, ni datos de otros modelos. Tabla orientativa (datos faltantes marcados):

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lejelly/icwm2027-lawam-cl-smoke` | no disponible | no disponible | no publicado | MIT | HF |
| `jialei02/lawam-pretrain-lerobot` (base) | no disponible | no disponible | no disponible | no disponible | HF |
| Otros policy libres tipo π0 / Octo-like | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible más comparativa.

## Limitaciones y advertencias

- Es un *smoke test* de 1 seed (42) con learning rate fijo; no constituye un resultado metodológico generalizable.
- Los checkpoints son tensores parciales que dependen de la base `jialei02/lawam-pretrain-lerobot` y del pipeline de procesado del repositorio; cargarlos fuera de ese contexto produce resultados inconsistentes.
- Sin métricas publicadas: no hay evidencia de rendimiento numérico que permita recomendar su uso en producción.
- Entrenado sobre un dataset específico de LIBERO (`libero_merged_no_noops_20hz`): el dominio de aplicación es simulación de manipulación, no robótica real ni generalización fuera de LIBERO.
- No hay información sobre sesgos, robustez ni comportamiento fuera de distribución.
- Licencia MIT, permitida para uso comercial, pero la ausencia de datos de rendimiento implica que la responsable de su validación en producción es el usuario.
- El repositorio ocupa 133.4 GB; planificar espacio y ancho de banda para descargar todos los *stages* y condiciones.
- No hay garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lejelly/icwm2027-lawam-cl-smoke
- Modelo base: https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/jialei02/libero_merged_no_noops_20hz
- Paper, blog, repo de código o demos: no disponibles en la información proporcionada.
