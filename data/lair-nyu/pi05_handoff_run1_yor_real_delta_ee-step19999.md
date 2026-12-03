# lair-nyu/pi05_handoff_run1_yor_real_delta_ee-step19999

## Resumen

pi05_handoff_run1_yor_real_delta_ee-step19999 es un checkpoint de robótica entrenado por el grupo lair-nyu sobre la familia de modelos pi05 (openpi), orientado a una tarea muy concreta: la entrega (handover) de un cubo negro en un entorno real, con acciones expresadas como delta del efector final (delta-EE) y sin aumento de datos. El repositorio corresponde al paso 19999 de un entrenamiento de 20 000 pasos de la variante denominada run1_yor_real_v1.

El modelo se distribuye como pesos de política entrenada, no como un modelo de lenguaje de propósito general. Se ha entrenado con la herramienta multi-agent-r2s2r sobre un commit específico de openpi, y su carga requiere la configuración de entrenamiento de ese repositorio (que aporta arquitectura y transformaciones de datos). El repositorio incluye únicamente los pesos (params/), las estadísticas de normalización (assets/norm_stats.json) y metadatos del checkpoint; el estado del optimizador se ha eliminado.

Por su naturaleza, es un artefacto de investigación reproducible para experimentos de manipulación robótica con el stack openpi. No es un modelo conversacional ni multilingüe, y la información pública disponible sobre arquitectura interna, datos de entrenamiento y evaluación es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política pi05 del stack openpi; detalles internos no especificados en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | pesos de checkpoint openpi (directorio params/); formato de serialización exacto no especificado |
| Tamaño del repositorio | 12,4 GB |
| Pipeline | robotics |
| Librería | openpi |
| Tarea | handover de cubo negro, acciones delta-EE |
| Checkpoint | paso 19999 de 20 000 |
| Aumento de datos | no (sin augmentation) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia pi05 del ecosistema openpi, que se emplea como política de control para manipulación robótica. La model card no detalla la arquitectura interna (número de capas, dimensión, mecanismo de atención o si incorpora componentes de tipo vision-language-action), por lo que estos datos deben considerarse no disponibles a partir de la información proporcionada. La configuración de entrenamiento concreta es `configs/pi05_handoff_run1_yor_real_delta_ee.py` del repositorio multi-agent-r2s2r, en el commit `5cd1ae59b549aa2e4391582e664fbcd253c7d92b (dirty)`, sobre openpi en el commit `aec5d4d9effe4206d5a92606ab9343a0436fbd24`.

El entrenamiento corresponde a la ejecución run1_yor_real_v1, con 20 000 pasos, sobre el conjunto de datos `lair-nyu/black_cube_handover`, restringido a la tarea de handover real del cubo negro (yor) y sin aumento de datos. Las acciones se representan como delta del efector final. El repositorio incluye `subtask_summary.json`, que recoge las subtareas de entrenamiento, el número de chunks, la proporción de muestras y los episodios reservados para validación. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de ajuste, ni el número de tokens o episodios exactos empleados.

## Capacidades

- Control robótico para una tarea específica de handover de un cubo negro en entorno real.
- Generación de acciones en espacio delta del efector final (delta-EE).
- Ejecución de subtareas definidas en el resumen de entrenamiento (chunks y proporciones documentadas en `subtask_summary.json`).
- Carga mediante el stack openpi con la configuración de entrenamiento de multi-agent-r2s2r.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documenta ningún modo especial (thinking, audio, etc.).

## Casos de uso

- Reproducción de experimentos de handover robótico: permite replicar la ejecución run1_yor_real_v1 cargando el checkpoint con la configuración `pi05_handoff_run1_yor_real_delta_ee` y comparar resultados frente a otros checkpoints del mismo entrenamiento.
- Investigación en manipulación con acciones delta-EE: sirve como política de referencia para estudiar el efecto de representar acciones como deltas del efector final en tareas de entrega de objetos.
- Evaluación de pipelines openpi: útil para validar la integración de openpi con multi-agent-r2s2r y comprobar la carga de pesos, estadísticas de normalización y metadatos del checkpoint.
- Análisis de subtareas y distribución de datos: el archivo `subtask_summary.json` permite estudiar el reparto de muestras por subtarea y los episodios reservados, apoyando análisis de sesgo de datos en el entrenamiento.
- Base para ajuste fino posterior: al conservar pesos y norm_stats, puede servir como punto de partida para reentrenar o adaptar la política a variantes de la tarea (aunque requeriría el estado del optimizador si se quiere reanudar exactamente el entrenamiento, que no está incluido).
- Docencia y divulgación en robótica: ejemplo concreto y reproducible de un checkpoint de política entrenada para una tarea de manipulación, útil en cursos o talleres sobre openpi.
- Comparación de checkpoints intermedios: al ser el paso 19999 de 20 000, permite contrastar el comportamiento casi final del entrenamiento frente a checkpoints anteriores o posteriores del mismo run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni cuantizaciones; el repositorio ocupa 12,4 GB, lo que da una referencia del tamaño en disco de los pesos, no de la VRAM necesaria).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el stack openpi con la configuración de multi-agent-r2s2r (`policy_config.create_trained_policy` con `registry.get_config("pi05_handoff_run1_yor_real_delta_ee")`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints o políticas comparables con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado exclusivamente para el handover de un cubo negro con acciones delta-EE; no generaliza a otras tareas sin reentrenamiento.
- Entrenado sin aumento de datos, lo que puede reducir la robustez frente a variaciones de iluminación, posición u objetos no vistas en el conjunto `lair-nyu/black_cube_handover`.
- La carga requiere la configuración de entrenamiento de multi-agent-r2s2r en un commit concreto (`5cd1ae59b549aa2e4391582e664fbcd253c7d92b (dirty)`) y openpi en `aec5d4d9effe4206d5a92606ab9343a0436fbd24`; cambios en esos repositorios pueden romper la compatibilidad.
- No se incluye el estado del optimizador (`train_state/`), por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin datos publicados de benchmarks, evaluación o métricas de éxito en la tarea, lo que impide valorar su rendimiento de forma objetiva.
- Riesgo de sobreajuste al conjunto de datos concreto y a la configuración de hardware empleada en la recogida de datos.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto, código o conversación.
- Ausencia de información sobre sesgos: al ser un modelo robótico, los sesgos relevantes serían los del dataset de demostraciones, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_run1_yor_real_delta_ee-step19999
- Repositorio de entrenamiento multi-agent-r2s2r: https://github.com/LucaMacesanu/multi-agent-r2s2r
- Configuración de entrenamiento: `configs/pi05_handoff_run1_yor_real_delta_ee.py` (en el repositorio multi-agent-r2s2r)
- Commit de entrenamiento (multi-agent-r2s2r): `5cd1ae59b549aa2e4391582e664fbcd253c7d92b`
- Commit de openpi: `aec5d4d9effe4206d5a92606ab9343a0436fbd24`
- Conjunto de datos: https://huggingface.co/datasets/lair-nyu/black_cube_handover
