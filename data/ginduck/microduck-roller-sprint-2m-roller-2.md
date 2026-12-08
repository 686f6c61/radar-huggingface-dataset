# GinDuck/microduck-roller-sprint-2m-roller-2

## Resumen

roller-sprint-2m-roller-2 es una política de control entrenada por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que mapea observaciones proprioceptivas del robot (61 dimensiones) a 14 acciones de articulación a 50 Hz, pensado para ejecutarse sobre ruedas (rollers) en lugar de patas. El autor, GinDuck, lo publica como su segunda iteración de "roller run", partiendo de una receta compartida por TheSauceman.

El modelo resuelve un problema concreto de locomoción: convertir una política de pataleo en una marcha de velocidad que "deja de patinar" y completa cada recorrido en aproximadamente 1,4 segundos. Se distribuye como un archivo ONNX con el normalizador de observaciones embebido, más un manifiesto JSON conforme al esquema 2 del daemon de microduck, lo que permite cargarlo directamente en una ranura de política del robot mediante `robotctl`.

Es relevante en el contexto de la robótica de bajo coste y la investigación en aprendizaje por refuerzo reproducible: el autor documenta task_id, commit, checkpoint, semilla y el comando exacto de entrenamiento, de modo que cualquiera puede reproducir una política comparable (no idéntica, dado que el entrenamiento con GPU no es bit-reproducible). El repositorio es minúsculo (0,0 GB) y las descargas son aún muy bajas (20), lo que lo sitúa como un artefacto de nicho dentro del ecosistema microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (aprendizaje por refuerzo); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (control motor; sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de política | Perpetua (se ejecuta hasta recibir orden de parada) |
| Libreria | microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, activaciones ni tipo de política, p. ej. MLP o red recurrente). Lo que sí se documenta es el pipeline de entrenamiento: se usó mjlab-microduck 0.1.0 (commit 1efd853be) sobre el repositorio microduck-challenges, rama `race-2`, commit b44f7ffc9, con task_id `Mjlab-RollerSprint2m-MicroDuck`. El entrenamiento se lanzó con 2048 entornos paralelos, un máximo de 6000 iteraciones, semilla 1, logger de TensorBoard y nombre de ejecución `roller-2`, comenzando el 2026-11-02. El checkpoint publicado corresponde a la iteración 4250.

El modelo se entrenó con aprendizaje por refuerzo en simulación (entorno mjlab, presumiblemente basado en MuJoCo) y se exportó a ONNX con el normalizador de observaciones integrado en el grafo, de forma que el consumidor debe alimentar observaciones en crudo. La política es "perpetua": no tiene condición de terminación interna y corre de forma continua hasta que el daemon la descarga o la sustituye. El autor advierte explícitamente que reentrenar con la misma semilla produce una política comparable pero no idéntica, por la no determinación bit a bit del entrenamiento con GPU. No se documentan datos sobre recompensas, currículo de entrenamiento ni técnicas de regularización.

## Capacidades

- Locomoción sobre ruedas (rollers) del robot microduck a 50 Hz, con una marcha de velocidad que el autor describe como "corre en lugar de patinar".
- Ejecución de recorridos completos en aproximadamente 1,4 segundos por carrera.
- Política perpetua: mantiene la marcha indefinidamente hasta que se le indica lo contrario.
- Consumo de observaciones en crudo gracias al normalizador embebido en el ONNX.
- Integración con el daemon de microduck mediante `robotctl policy load <slot> <repo>`.
- Compatibilidad con el manifiesto de política esquema 2 del ecosistema microduck.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es exclusivamente un controlador motor.

## Casos de uso

- Carreras y competiciones en la Microduck Arena: la política está entrenada para un task_id de tipo "sprint" y el autor la vincula explícitamente a la liga de carreras; se cargaría en una ranura del robot y se dejaría correr para medir tiempos por vuelta.
- Investigación en aprendizaje por refuerzo reproducible: sirve como referencia para comparar recetas de entrenamiento, ya que el autor publica commit, semilla, checkpoint y comando exacto de reproducción.
- Benchmarking de locomoción sobre ruedas: permite contrastar estrategias de pataleo frente a rodadura en el mismo hardware y a la misma frecuencia de control.
- Desarrollo y validación del daemon microduck: al seguir el esquema 2 del manifiesto, es útil para probar la carga de políticas, la gestión de ranuras y el ciclo de vida de políticas perpetuas en `robotctl`.
- Docencia y divulgación en robótica de bajo coste: un artefacto pequeño (0,0 GB) y de despliegue sencillo en ONNX facilita demostraciones de RL aplicado a robots reales.
- Base para fine-tuning o continuación de entrenamiento: al estar documentado el pipeline con `uv sync` y `uv run train`, se puede partir de esta receta para explorar variantes de recompensa o de escena.
- Replay y análisis visual: la integración con QuackPack permite revisar la ejecución como repetición 3D, útil para depurar comportamientos y comparar políticas en la clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado por el autor es que la política completa cada recorrido en aproximadamente 1,4 segundos, sin especificar la longitud de la pista ni las condiciones de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta como política ONNX, por lo que la huella será muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponible. Para el entrenamiento se emplearon 2048 entornos paralelos en mjlab, lo que sugiere el uso de GPU de datacenter, pero el autor no especifica el modelo.
- Compatibilidad con GPU de consumo: no confirmada; dada la naturaleza del artefacto (política de control en ONNX), es plausible su ejecución en hardware modesto, pero no hay datos que lo verifiquen.
- Opciones de despliegue: el camino documentado es el daemon de microduck mediante `robotctl policy load <slot> <repo>`, con inferencia ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso de control); no se publican medidas de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-roller-sprint-2m-roller-2 | Política RL sobre rollers | microduck (mjlab) | 50 Hz | no disponible | Hugging Face, 20 descargas |
| Otras políticas de la Microduck Arena (p. ej. variantes de pataleo) | Políticas RL | microduck | 50 Hz (por el ecosistema) | no disponible | Repositorio microduck-challenges y Arena |
| Políticas de referencia de quadruped RL de uso general | Políticas RL | Robots cuadrúpedos comerciales | Variable | Variable | No directamente comparables por hardware distinto |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas que permitan una comparación cuantitativa rigurosa; la comparativa se limita a categoría, entorno y disponibilidad.

## Limitaciones y advertencias

- Específica de hardware: entrenada para el microduck sobre rollers; no se espera transferencia a otras plataformas ni a configuraciones con patas sin reentrenamiento.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial, modificación o redistribución; hay que contactar con el autor antes de cualquier uso en producción.
- Sin información sobre sesgos ni robustez: no se documentan evaluaciones de robustez ante perturbaciones, cambios de terreno, carga útil o desgaste de las ruedas.
- Reproducibilidad limitada: el propio autor advierte que el reentrenamiento no es bit-reproducible, por lo que los pesos publicados son el único artefacto exacto.
- Política perpetua sin parada interna: requiere gestión externa (descarga de ranura o parada del daemon) para evitar ejecuciones indefinidas.
- Métricas escasas: el único dato de rendimiento es el tiempo de recorrido (~1,4 s), sin especificar condiciones, lo que dificulta comparaciones fiables.
- Madurez baja: 20 descargas, 0 likes y un repositorio de 0,0 GB; no hay evidencia de uso extendido ni de validación independiente.
- Dependencia del ecosistema: el manifiesto sigue el esquema 2 del daemon de microduck; cambios de versión del daemon o del esquema pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de política (referenciada en la model card): `docs/policy-manifest.md` dentro del repositorio del daemon
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
