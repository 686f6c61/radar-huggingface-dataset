# conditionzero/rl_course_vizdoom_health_gathering_supreme

## Resumen

Se trata de un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de control parcialmente observable en el que el agente debe recoger botellas de salud mientras sobrevive a agentes enemigos. El modelo lo publica el usuario `conditionzero` y forma parte del ecosistema Sample-Factory 2.0, el framework de RL distribuido mantenido por Alex Petrenko y usado habitualmente en cursos de RL.

No es un modelo de lenguaje: el repositorio contiene los pesos de una política entrenada (red neuronal con codificación visual del frame del juego) y sus artefactos de entrenamiento, orientados a su uso con la librería `sample-factory`. Su relevancia práctica es la de material didáctico reproducible o de referencia para experimentos de RL sobre entornos ViZDoom, no la de un sistema desplegable en producción.

El repositorio ocupa 0,1 GB, no presenta descargas ni valoraciones en el momento de redactar la ficha y no incluye información sobre licencia ni sobre idiomas, algo irrelevante en este caso dado que no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL profundo (algoritmo APPO, actor-critic) con procesamiento de observación visual del entorno |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el agente consume observaciones del entorno paso a paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; artefactos de Sample-Factory (checkpoint) cargados mediante `sample_factory.huggingface.load_from_hub` |

## Arquitectura y entrenamiento

El modelo se entrena con APPO, una variante asíncrona de PPO que desacopla la recolección de experiencias del cálculo de gradientes al estilo de IMPALA: varios workers recolectan trayectorias en paralelo contra instancias independientes del entorno y un learner actualiza la política a partir de esas muestras, con ajustes para corregir el desfase entre la política que generó los datos y la política actual. La política consume el frame del escenario de ViZDoom como observación y produce acciones discretas del juego (movimiento y giro).

No se ha publicado en la información disponible el número de pasos de entorno totales, la composición exacta de la red (capas convolucionales y capas densas del *actor* y del *crítico*), ni la configuración de hiperparámetros utilizada. La model card indica que se usó Sample-Factory 2.0 y aporta comandos para descargar, evaluar (`enjoy`) y reanudar el entrenamiento (`train`) con `--restart_behavior=resume`. Tampoco consta información sobre el número de workers, el tamaño de lote o si hubo fases de ajuste fina.

## Capacidades

- Control de un agente en el entorno de ViZDoom `doom_health_gathering_supreme` a partir de observaciones visuales del juego.
- Aprendizaje de políticas de recolección de recursos y supervivencia en un escenario parcialmente observable.
- Evaluación y reanudación del entrenamiento mediante los scripts de Sample-Factory (`enjoy` y `train`).
- Registro de métricas de entrenamiento en TensorBoard, según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento simbólico, código, capacidades multilingües, tool calling, function calling, modo de razonamiento ni capacidades de visión fuera del propio entorno del juego.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: el repositorio sirve como punto de partida reproducible para que los alumnos carguen una política ya entrenada y comprueben su comportamiento en ViZDoom antes de entrenar su propia variante.
- Práctica de carga de modelos desde el Hub con Sample-Factory: permite ilustrar el flujo `load_from_hub`, la evaluación con `enjoy` y la subida con `--push_to_hub` en una sesión de laboratorio.
- Reanudación de entrenamientos: el comando con `--restart_behavior=resume` y `--train_for_env_steps` permite continuar el experimento desde el checkpoint publicado para ampliar el número de pasos de entorno.
- Línea base de comparación: aporta una referencia con recompensa media declarada de 8,47 ± 4,47 sobre `doom_health_gathering_supreme` frente a nuevas políticas entrenadas con otros algoritmos o hiperparámetros.
- Integración en pipelines de entrenamiento distribuido: el checkpoint se puede usar como semilla en experimentos con múltiples workers APPO en clúster o máquina multicore.
- Análisis de métricas y visualización: los registros compatibles con TensorBoard permiten estudiar curvas de recompensa y detectar inestabilidades del entrenamiento en un caso concreto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 8,47 +/- 4,47 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de la política no se detalla en la model card. El repositorio completo ocupa 0,1 GB, lo que sugiere un checkpoint pequeño que previsiblemente cabe en GPU de consumo, aunque no se confirma con datos.
- GPU recomendadas: no disponible. Para entrenar APPO en ViZDoom se usa habitualmente GPU para el learner y CPU para los workers de entorno, pero la ficha no aporta configuración concreta.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del repositorio es plausible, pero debe verificarse en el material del autor.
- Opciones de despliegue: `sample-factory` (carga con `python -m sample_factory.huggingface.load_from_hub -r conditionzero/rl_course_vizdoom_health_gathering_supreme`), ejecución con los scripts `enjoy` y `train`, y seguimiento con TensorBoard.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conditionzero/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 8,47 ± 4,47 | no disponible | Hub de Hugging Face |
| Otras políticas APPO de Sample-Factory sobre ViZDoom | APPO | misma familia de entornos | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá de la propia entrada del modelo.

## Limitaciones y advertencias

- La recompensa declarada (8,47 ± 4,47) presenta una desviación típica muy elevada en relación con la media, lo que indica alta varianza entre episodios y un rendimiento poco estable.
- El resultado figura como no verificado en el `model-index`, por lo que debe tratarse como una cifra declarada por el autor.
- No se indica licencia, por lo que no se puede asumir permiso para uso comercial ni para redistribución.
- El modelo está especializado en un único entorno y no generaliza a otras tareas.
- No hay información sobre sesgos, alucinación ni comportamiento en dominios fuera de ViZDoom; estos conceptos no aplican a una política de RL.
- La model card advierte de que puede ser necesario ajustar `--train_for_env_steps` a un valor suficientemente alto al reanudar, ya que el entrenamiento continúa desde el número de pasos alcanzado.
- Los comandos de la model card usan marcadores genéricos `<path.to.enjoy.module>` y `<path.to.train.module>`; habrá que sustituirlos por los módulos reales del entorno en la instalación local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conditionzero/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
