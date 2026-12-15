# kimtaegyu/RL_ER

## Resumen

RL_ER es un conjunto de checkpoints de aprendizaje continuo (lifelong learning) para robótica real, desarrollado por el usuario kimtaegyu y publicado en Hugging Face bajo la librería LeRobot. El modelo se entrena sobre un brazo robótico SO-100 en cuatro tareas secuenciales (colocar un anillo en una varilla, coger un bloque y dejarlo en una caja, recoger una zanahoria y ponerla en una cesta, y apilar dos vasos de papel) mediante aprendizaje por refuerzo con experiencia de repetición (experience replay) cuya asignación por celda (tarea pasada × bin de progreso) es seleccionada por una política PPO.

El interés del proyecto radica en que aborda el olvido catastrófico en robótica real mediante una política de asignación de replay a nivel de celda, en lugar de un muestreo uniforme. Se parte del checkpoint `svla_so100_pretrained_clare` y se generan checkpoints por etapa (`task_k`), junto con informes de hold-out, estadísticas de PPO y mapas de olvido por celda. El repositorio ocupa 3,1 GB y contiene pesos en formato safetensors compatibles con LeRobot.

No se trata de un modelo de lenguaje ni de un modelo multimodal general: es un artefacto de política robótica entrenada con PPO sobre datos de interacción real, sin idiomas ni contexto textual asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de robótica entrenada con PPO sobre LeRobot (arquitectura exacta no disponible; init `svla_so100_pretrained_clare`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; instrucciones en inglés en las tareas) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato `save_pretrained` de LeRobot) |

## Arquitectura y entrenamiento

El modelo se entrena con aprendizaje por refuerzo continuo sobre un brazo SO-100 real. La política de asignación de replay (celda = tarea pasada × bin de progreso) se optimiza con PPO, con un presupuesto de 10 000 pasos por tarea, batch de 24 muestras actuales más 8 de replay, buffer de replay formado por los primeros 5 episodios de cada tarea pasada y hold-out de los últimos 5 episodios de cada tarea. El entrenamiento se lanzó con `real_robot/cl_rl_replay.py --sampler rl --steps 10000 --seed 42` el 15 de diciembre de 2026.

El orden de tareas es secuencial: `task_0` (put_the_ring_on_the_stick), `task_1` (pick_a_block_and_drop_on_the_box_2), `task_2` (new_aicp_carrot) y `task_3` (stack_cup). El checkpoint `task_k` corresponde al modelo entrenado sobre las tareas 0..k. La innovación técnica principal es la selección de la asignación de replay por celda mediante una política PPO, en lugar de un muestreo uniforme o heurístico, lo que permite priorizar qué experiencias pasadas revisar según el progreso en la tarea actual.

## Capacidades

- Control de un brazo robótico SO-100 en tareas de manipulación real (pick-and-place, inserción, apilamiento).
- Ejecución de instrucciones en lenguaje natural en inglés para cada tarea (por ejemplo, "Put the ring on the stick.").
- Aprendizaje continuo secuencial con mitigación del olvido catastrófico mediante replay selectivo.
- Política de asignación de replay entrenada con PPO (componente de decisión de qué experiencias pasadas muestrear).
- Generación de artefactos de diagnóstico: matriz de MSE en hold-out, mapas de olvido por celda y estadísticas de PPO.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje continuo robótico: el conjunto de checkpoints permite reproducir y comparar estrategias de replay (uniforme frente a asignación por celda con PPO) sobre un brazo SO-100 real, usando `compare_vs_er.md` y los mapas de olvido por celda.
- Evaluación de olvido catastrófico: `holdout_report.txt` y `result.json` permiten medir la retención de tareas pasadas tras cada etapa y cuantificar el olvido por tarea y bin de progreso.
- Reentrenamiento de políticas de manipulación en laboratorio: el checkpoint `task_3` sirve como inicialización para nuevas tareas sobre el mismo brazo, aprovechando el estado de replay y la política de asignación guardados en `state.pt`.
- Análisis de políticas de muestreo: `control.jsonl` registra por decisión las cuotas de replay, la señal de olvido F y estadísticas de PPO, útil para estudiar cómo la política adapta el muestreo a lo largo del entrenamiento.
- Reproducción de experimentos: la configuración (`config.json`), la semilla (42) y el script de entrenamiento permiten replicar el pipeline en un entorno LeRobot con el mismo hardware SO-100.
- Integración en pipelines de LeRobot: los pesos en formato `save_pretrained` pueden cargarse directamente con la librería LeRobot para inferencia o continuación del entrenamiento en robots compatibles.
- Docencia y divulgación: el conjunto de artefactos (checkpoints por etapa, informes y logs) sirve como ejemplo completo de un ciclo de aprendizaje continuo con RL en robótica real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye métricas internas del experimento (matriz de MSE en hold-out en `holdout_report.txt`, mapas de olvido por celda en `result.json` y comparación con el run de ER simple en `compare_vs_er.md`), pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 3,1 GB, pero no se detalla el desglose por checkpoint ni la huella de inferencia).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería LeRobot (formato `save_pretrained` con `config.json` y `model.safetensors`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.
- Hardware de robot asociado: brazo SO-100 real para la ejecución de las tareas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia contextual, el propio repositorio incluye una comparación con un run de experience replay simple (`compare_vs_er.md`), pero no se detallan sus resultados numéricos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL_ER (kimtaegyu) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Run de ER simple (referencia interna) | no disponible | no aplica | no disponible | no disponible | referenciado en el repo |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al tratarse de una política entrenada en un entorno físico concreto (SO-100), su comportamiento está ligado a ese hardware y a esas cuatro tareas.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede fallar en tareas fuera de la distribución de entrenamiento o ante variaciones del entorno.
- Limitaciones de contexto o idioma: no hay ventana de contexto textual; las instrucciones de tarea están en inglés y son específicas de cada tarea.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Caveats para producción: el entrenamiento se realizó con una única semilla (42) y 10 000 pasos por tarea; no se reportan métricas de robustez, generalización ni evaluación estadística. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa conocida.
- El tamaño del repositorio (3,1 GB) incluye múltiples checkpoints y artefactos de diagnóstico, no solo un único modelo desplegable.

## Enlaces

- Hugging Face: https://huggingface.co/kimtaegyu/RL_ER
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
