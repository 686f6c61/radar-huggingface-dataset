# lair-nyu/pi05_handoff_run1_yor_real_joint-step19999

## Resumen

pi05_handoff_run1_yor_real_joint-step19999 es un checkpoint de política robótica (policy) entrenado sobre la arquitectura pi05 (Physical Intelligence, familia openpi) y publicado por el grupo lair-nyu. No es un modelo de lenguaje generalista, sino un modelo de control visuomotor especializado en una tarea concreta: la entrega (handover) de un cubo negro entre agentes robóticos, con acciones expresadas en espacio articular absoluto (absolute-joint) y sin comando de base.

El modelo se entrenó durante 20.000 pasos con una única GPU y batch de 64, usando el framework multi-agent-r2s2r sobre el repositorio openpi (commit aec5d4d9). El repositorio ocupa 12,4 GB e incluye únicamente los pesos (`params/`), las estadísticas de normalización (`assets/norm_stats.json`) y un fichero de metadatos; el estado del optimizador (`train_state/`) se ha eliminado, por lo que el checkpoint no sirve para reanudar entrenamiento, solo para inferencia.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea de manipulación específica, no de un modelo de propósito general. La carga requiere el config de entrenamiento de multi-agent-r2s2r, que aporta la arquitectura y las transformaciones de datos, de modo que no es utilizable directamente con las herramientas estándar de openpi sin ese repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (openpi, Physical Intelligence); detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de control robótico, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible (modelo visuomotor, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | pesos openpi en `params/`, más `assets/norm_stats.json` y `_CHECKPOINT_METADATA` |
| Tamaño del repositorio | 12,4 GB |
| Paso de entrenamiento | 19.999 (20k pasos) |
| Hardware de entrenamiento | 1 GPU, batch 64 |

## Arquitectura y entrenamiento

El checkpoint se basa en la arquitectura pi05 distribuida a través de openpi (commit aec5d4d9effe4206d5a92606ab9343a0436fbd24). La model card no detalla la composición interna de la red (número de capas, dimensión de las representaciones, mecanismo de atención o fusión visión-lenguaje-acción), por lo que esos datos no están disponibles. Lo que sí se especifica es el espacio de acciones: acciones articulares absolutas con el comando de base descartado, orientadas a la tarea de handover del cubo negro.

El entrenamiento se realizó con el framework multi-agent-r2s2r, config `configs/pi05_handoff_run1_yor_real_joint.py` (commit ddb13e3620c820bdd5168cfe89d1bfed8d8e0202, marcado como dirty), durante 20.000 pasos en una sola GPU con batch de 64. El dataset es el de handover de cubo negro (lair-nyu/black_cube_handover), restringido a la variante real YOR, sin aumento de datos (no augmentation). El fichero `subtask_summary.json` documenta las subtareas de entrenamiento, el número de chunks, la proporción de muestras y los episodios reservados (held-out). No se indica en la información disponible si hubo RLHF, DPO ni ninguna fase de ajuste por preferencias, algo por otra parte poco habitual en modelos de control.

## Capacidades

- Control visuomotor para manipulación robótica: genera acciones articulares absolutas a partir de observaciones, orientado a la tarea de handover de un cubo negro.
- Ejecución de una tarea de entrega entre agentes (multi-agent handover) en el espacio articular.
- Reproducción de una política entrenada sobre un dataset concreto (black_cube_handover, variante real YOR).
- Inferencia con el stack openpi mediante `policy_config.create_trained_policy` y el config de multi-agent-r2s2r.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo; el modelo es específicamente robótico.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en handover multiagente: el checkpoint sirve como referencia reproducible para estudiar la transferencia de un objeto entre dos manipuladores, dado que la model card documenta config, commit y dataset exactos.
- Reproducción de experimentos: al fijarse el commit de openpi y el commit del config de entrenamiento, un laboratorio puede replicar la política y comparar resultados con sus propias variantes.
- Punto de partida para fine-tuning: al incluir pesos y norm_stats, puede usarse como inicialización para tareas de entrega similares, aunque requerirá el config de multi-agent-r2s2r para cargarse.
- Evaluación de políticas en espacio articular: útil para comparar acciones articulares absolutas frente a otras representaciones (por ejemplo, deltas o comandos de base) en la misma tarea.
- Docencia y divulgación en robótica de manipulación: ejemplo completo de pipeline openpi con dataset, config y checkpoint para ilustrar el ciclo entrenamiento-inferencia.
- Análisis de robustez sin aumento de datos: al haberse entrenado sin augmentation sobre la variante real YOR, permite medir la brecha de generalización respecto a políticas entrenadas con datos aumentados.
- Integración en simuladores o bancos de prueba: la política puede cargarse en un entorno de evaluación que replique la configuración de hardware del dataset original, siempre que se disponga del config de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular, ni comparaciones con otras políticas en la tarea de handover.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,4 GB, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos, pero no se especifica el consumo real en GPU ni el tipo de precisión usado.
- GPU recomendadas: no disponible. El entrenamiento se hizo con 1 GPU y batch 64, pero no se indica el modelo de GPU empleado.
- ¿Cabe en GPU de consumo? No disponible; sin datos de parámetros ni de precisión no puede determinarse.
- Opciones de despliegue: el único camino documentado es openpi con el config de multi-agent-r2s2r (`policy_config.create_trained_policy`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de control robótico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma tarea ni resultados que permitan una comparación rigurosa con alternativas de la familia pi05 u otras políticas de handover. Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para el handover de un cubo negro en la variante real YOR; no es reutilizable fuera de esa tarea sin reentrenamiento.
- Dependencia del config de entrenamiento: la carga exige el repositorio multi-agent-r2s2r y su config `pi05_handoff_run1_yor_real_joint`; no funciona con el flujo estándar de openpi de forma aislada.
- Sin estado del optimizador: al haberse eliminado `train_state/`, no puede reanudarse el entrenamiento desde este checkpoint.
- Config marcado como dirty: el commit del config de entrenamiento aparece como `(dirty)`, lo que implica que el estado exacto del código no está garantizado por un commit limpio; la reproducibilidad puede verse afectada.
- Sin aumento de datos: la política se entrenó sin augmentation, lo que puede reducir su robustez ante variaciones de iluminación, posición u objeto.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Sesgos y alucinación: no se documentan sesgos, pero al ser un modelo de control, el riesgo análogo es la ejecución de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Ausencia de benchmarks: no hay métricas publicadas de éxito que permitan estimar su fiabilidad en producción.
- Idiomas y contexto: no aplica; no es un modelo lingüístico, por lo que las limitaciones de contexto e idioma no son relevantes en el sentido habitual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_run1_yor_real_joint-step19999
- Repositorio multi-agent-r2s2r: https://github.com/LucaMacesanu/multi-agent-r2s2r
- Repositorio openpi (referenciado en la model card, commit aec5d4d9effe4206d5a92606ab9343a0436fbd24): no se proporciona URL directa en la información disponible
- Dataset black_cube_handover (lair-nyu/black_cube_handover): no se proporciona URL directa en la información disponible
