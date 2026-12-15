# herbertyfreire/microduck-sprint-2m-auto5

## Resumen

`microduck-sprint-2m-auto5` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, funcionando como una política perpetua que mantiene la marcha hasta que se le indica lo contrario. Se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio grafo, de modo que la política consume observaciones en bruto.

El entrenamiento se realizó con el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges`, usando 4096 entornos paralelos, 250 iteraciones máximas y la semilla 15, partiendo de un checkpoint anterior (`model_2497.pt` de la ejecución `auto3`). El checkpoint final es el 2746. No se dispone de información sobre el número de parámetros del modelo, aunque el nombre del repositorio sugiere del orden de 2 millones.

Es relevante porque muestra el flujo completo de publicación de políticas de locomoción para robótica de bajo coste: entrenamiento con RL en simulación, exportación a ONNX con normalización embebida y carga directa en el daemon del robot mediante `robotctl`. No es un modelo de lenguaje ni un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal; arquitectura interna no detallada) |
| Parametros totales | no disponible (el nombre del repo sugiere ~2M, sin confirmar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tarea de entrenamiento | `Mjlab-Sprint2m-MicroDuck` |
| Checkpoint | 2746 (semilla 15) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, activaciones o tipo de política). Lo que sí se documenta es el contrato de interfaz: 61 entradas de observación, 14 salidas de acción, ejecución a 50 Hz y comportamiento perpetuo (la política mantiene la marcha indefinidamente). El normalizador de observaciones está integrado en `policy.onnx`, por lo que el consumidor debe alimentar observaciones sin preprocesar.

El entrenamiento se llevó a cabo con el framework `mjlab-microduck 0.1.0` (commit `1efd853be`) sobre el repositorio `pollen-robotics/microduck-challenges` (commit `02730bf19`). Se usaron 4096 entornos paralelos, un máximo de 250 iteraciones y la semilla 15, con reanudación desde el checkpoint `model_2497.pt` de la ejecución `auto3` (iniciada el 2026-12-15 a las 01:14:58). El entrenamiento comenzó a las 01:42:34Z del mismo día. El autor advierte explícitamente de que el RL con GPU no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción perpetua del robot microduck: mantiene una marcha (sprint) hasta recibir una orden de parada o cambio de política.
- Control reactivo a 50 Hz a partir de 61 observaciones (estado propioceptivo del robot y, presumiblemente, información del entorno).
- Producción de 14 acciones de control por paso.
- Integración directa con el daemon del robot mediante `robotctl policy load <slot> herbertyfreire/microduck-sprint-2m-auto5`.
- Normalización de observaciones embebida en el modelo ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control numérico, no un modelo de lenguaje.

## Casos de uso

- Marcha autónoma en el robot microduck: cargar la política en un slot con `robotctl` para que el robot camine de forma continua sin intervención, aprovechando su naturaleza perpetua y su frecuencia de control de 50 Hz.
- Base para experimentos de locomoción en robótica de bajo coste: sirve como política de referencia para comparar con otras políticas entrenadas en `microduck-challenges` sobre la misma tarea `Mjlab-Sprint2m-MicroDuck`.
- Punto de partida para fine-tuning o currículo de entrenamiento: al haberse entrenado con reanudación desde un checkpoint previo (`auto3`), demuestra el flujo de entrenamiento incremental que otros desarrolladores pueden replicar con `--agent.resume` y `--agent.load-checkpoint`.
- Validación de pipelines de despliegue ONNX en robótica: útil para probar la integración entre el formato ONNX con normalizador embebido, el manifiesto de políticas (esquema 2) y el daemon del robot.
- Investigación en sim-to-real para cuadrúpedos pequeños: la política entrenada en simulación con 4096 entornos paralelos es un candidato para estudiar la brecha entre simulación y robot físico en el microduck.
- Benchmarking de reproducibilidad en RL: el autor documenta el comando exacto, commits, semilla y checkpoint, lo que permite reproducir el experimento y medir la variabilidad entre ejecuciones con la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con una política de ~2M de parámetros en ONNX, la inferencia es muy ligera y previsiblemente cabe en CPU; no se proporcionan cifras.
- GPU recomendadas: no disponibles para inferencia. Para el entrenamiento documentado se usó RL con GPU y 4096 entornos paralelos, pero no se especifica el modelo de GPU.
- Cabe en GPU consumer: previsiblemente sí por el tamaño reducido de la política, aunque no hay datos confirmados.
- Opciones de despliegue: el daemon de microduck mediante `robotctl policy load <slot> <repo>`; el artefacto es `policy.onnx`, ejecutable con cualquier runtime ONNX (ONNX Runtime, etc.).
- Latencia y throughput: no disponibles. El único dato temporal es la frecuencia de control de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para la tarea `Mjlab-Sprint2m-MicroDuck` ni de sus métricas, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `herbertyfreire/microduck-sprint-2m-auto5` | no disponible (~2M según nombre) | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas de `microduck-challenges` | no disponible | no aplica | no disponible | no disponible | Repositorio `pollen-robotics/microduck-challenges` |

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre permisos de uso comercial, modificación o redistribución. Antes de usarla en producción conviene contactar con el autor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- Sin métricas publicadas: no hay datos de rendimiento en simulación ni en robot físico (velocidad, estabilidad, tasa de caídas).
- Entrenamiento no reproducible bit a bit: el propio autor advierte de que el RL con GPU no garantiza los mismos pesos entre máquinas.
- Especialización estrecha: la política está entrenada exclusivamente para la tarea de sprint del microduck; no generaliza a otros robots, tareas ni morfologías.
- Dependencia del contrato de observación: cualquier cambio en las 61 dimensiones de observación o en el orden de las 14 acciones invalida la política; el normalizador embebido asume observaciones en bruto con la distribución de entrenamiento.
- Riesgo de sim-to-real no documentado: no se indica si la política se ha probado en el robot físico ni con qué condiciones de fricción, terreno o carga.
- Idiomas y sesgos: no aplica, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/herbertyfreire/microduck-sprint-2m-auto5
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon de microduck (URL exacta no disponible)
