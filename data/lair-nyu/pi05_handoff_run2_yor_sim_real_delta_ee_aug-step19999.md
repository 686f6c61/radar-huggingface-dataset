# lair-nyu/pi05_handoff_run2_yor_sim_real_delta_ee_aug-step19999

## Resumen

Este repositorio contiene un checkpoint (paso 19999 de un entrenamiento de 20.000 pasos) de un modelo de politica robotica basado en la arquitectura pi05, desarrollado por el grupo lair-nyu. No es un modelo de lenguaje generalista, sino un modelo de control visuomotor para robotica entrenado especificamente para una tarea de entrega de objetos (handover) con un cubo negro, combinando datos reales de un robot YOR con datos generados en simulacion. El modelo se distribuye unicamente como pesos de inferencia dentro del ecosistema openpi, y su carga requiere la configuracion de entrenamiento del repositorio multi-agent-r2s2r.

La relevancia de este checkpoint es acotada y experimental: se trata de un artefacto de investigacion para transferencia sim-a-real (sim-to-real), con acciones parametrizadas en delta del efector final (delta-EE) y aumento de observaciones aplicado solo en simulacion con probabilidad 0,25. Su publicacion permite reproducir la politica y auditar el pipeline de entrenamiento, pero no esta pensado como componente de proposito general ni como modelo conversacional.

Al no incluirse la model card datos de benchmarks, licencia, idiomas ni especificaciones de contexto, la ficha refleja exclusivamente lo verificable en la informacion disponible: identificador, tamano del repositorio (12,4 GB), libreria (openpi), pipeline (robotics) y detalles del entrenamiento descritos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (politica visuomotora del ecosistema openpi); arquitectura concreta no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en formato nativo de openpi) |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | pesos en `params/` para openpi (no se especifica safetensors ni GGUF); incluye `assets/norm_stats.json` y `_CHECKPOINT_METADATA` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05 tal como se implementa en openpi (commit `aec5d4d9effe4206d5a92606ab9343a0436fbd24`), entrenado con el framework multi-agent-r2s2r en su commit `5cd1ae59b549aa2e4391582e664fbcd253c7d92b` (marcado como dirty) y la configuracion `configs/pi05_handoff_run2_yor_sim_real_delta_ee_aug.py`. La tarea es un handover de cubo negro en el que se combinan episodios reales del robot YOR (dataset `lair-nyu/black_cube_handover`) con episodios generados en simulacion (`lair-nyu/sim_gen_handover`). Las acciones se representan como delta del efector final (delta-EE).

El entrenamiento comprende 20.000 pasos y aplica aumento de observaciones unicamente a las muestras de simulacion, con probabilidad p=0,25, una tecnica habitual para reducir la brecha de dominio entre simulacion y realidad. El repositorio incluye solo los pesos (`params/`), las estadisticas de normalizacion (`assets/norm_stats.json`) y los metadatos del checkpoint; se omite `train_state/`, por lo que no es posible reanudar el entrenamiento desde este artefacto. El fichero `subtask_summary.json` documenta las subtareas, el numero de chunks, la proporcion de muestras y los episodios reservados para evaluacion. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control visuomotor para una tarea robotica concreta: entrega (handover) de un cubo negro entre el robot YOR y un interlocutor, ejecutando acciones delta del efector final.
- Aprendizaje conjunto a partir de demostraciones reales y simuladas, con aumento de observaciones solo en el dominio simulado.
- Inferencia dentro del ecosistema openpi mediante `policy_config.create_trained_policy`, requiriendo la configuracion de entrenamiento de multi-agent-r2s2r para reconstruir arquitectura y transformaciones de datos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes multi-paso ni multilingues; el alcance es exclusivamente robotico y de una sola tarea.

## Casos de uso

- Reproduccion de experimentos de handover: cargar el checkpoint con la configuracion `pi05_handoff_run2_yor_sim_real_delta_ee_aug` para replicar la politica entrenada y comparar resultados con variantes del mismo run.
- Investigacion en transferencia sim-a-real: usar el modelo como linea base para medir el efecto del aumento de observaciones (p=0,25) sobre el rendimiento en el robot real YOR.
- Evaluacion de mezclas de datos reales y sinteticos: analizar, a partir de `subtask_summary.json`, como la proporcion de muestras por subtarea influye en la politica final.
- Desarrollo de pipelines de robotica con openpi: integrar el checkpoint como ejemplo funcional de carga de politicas y transformaciones de datos en un flujo de entrenamiento multi-agente.
- Auditoria de checkpoints de investigacion: verificar la trazabilidad entre commits de openpi y multi-agent-r2s2r, y la separacion entre pesos de inferencia y estado de optimizador.
- Base para ajuste fino en tareas de manipulacion similares: partir de estos pesos para adaptar la politica a variantes del handover, siempre que se disponga de la configuracion de entrenamiento correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB e incluye solo pesos, estadisticas de normalizacion y metadatos, por lo que el requisito real depende de la arquitectura pi05, no detallada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no puede confirmarse sin conocer el numero de parametros y el formato de pesos.
- Opciones de despliegue: inferencia mediante openpi con la configuracion de multi-agent-r2s2r; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_handoff_run2_yor_sim_real_delta_ee_aug (este) | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (lair-nyu) |
| Otras variantes de pi05 en openpi | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de politica robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo de una sola tarea: la politica esta entrenada exclusivamente para el handover de un cubo negro con el robot YOR; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Dependencia estricta del codigo: la carga requiere la configuracion de entrenamiento del repositorio multi-agent-r2s2r en el commit indicado; sin ella no es posible reconstruir la arquitectura ni las transformaciones de datos.
- Sin estado de optimizador: al omitirse `train_state/`, el checkpoint no permite reanudar el entrenamiento, solo inferencia o ajuste desde cero del estado.
- Licencia no declarada: no hay informacion sobre condiciones de uso comercial, redistribucion o atribucion; debe contactarse con el autor antes de cualquier uso en produccion.
- Riesgo de sobreajuste al dominio simulado: el aumento de observaciones se aplica solo a simulacion (p=0,25), lo que puede introducir discrepancias si el entorno real difiere del de entrenamiento.
- Ausencia de evaluacion publicada: no hay benchmarks ni metricas de exito reportadas, por lo que el rendimiento real no puede verificarse a partir de la informacion disponible.
- Sesgos y alucinaciones: no aplican en el sentido linguistico, pero si existe riesgo de fallos de politica (agarres erroneos, trayectorias invalidas) fuera de la distribucion de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: artefacto de investigacion sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_run2_yor_sim_real_delta_ee_aug-step19999
- Repositorio de entrenamiento multi-agent-r2s2r: https://github.com/LucaMacesanu/multi-agent-r2s2r
- Dataset real de referencia: lair-nyu/black_cube_handover (referenciado en la model card; URL no proporcionada)
- Dataset simulado de referencia: lair-nyu/sim_gen_handover (referenciado en la model card; URL no proporcionada)
- openpi (commit `aec5d4d9effe4206d5a92606ab9343a0436fbd24`): repositorio no enlazado en la informacion disponible
