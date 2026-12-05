# lair-nyu/pi05_handoff_run2_yor_sim_real_joint_aug-step19999

## Resumen

`pi05_handoff_run2_yor_sim_real_joint_aug-step19999` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el grupo lair-nyu, basado en la arquitectura pi05 del ecosistema openpi. Está entrenado específicamente para la tarea de handover (entrega) de un cubo negro entre un brazo robótico y una mano o receptor, en el espacio de articulaciones (joint space) con acciones absolutas. El modelo combina datos reales de la tarea de handover (lair-nyu/black_cube_handover) con datos generados en simulación (lair-nyu/sim_gen_handover), aplicando aumentación de observaciones solo en el dominio simulado.

El checkpoint corresponde al paso 19.999 de un entrenamiento de 20.000 pasos, ejecutado en una única GPU con batch de 64, usando la herramienta multi-agent-r2s2r sobre el commit `aec5d4d9` de openpi. El repositorio ocupa 12,4 GB e incluye únicamente los pesos (`params/`), las estadísticas de normalización (`assets/norm_stats.json`) y los metadatos del checkpoint; el estado del optimizador (`train_state/`) se ha eliminado, por lo que no es posible reanudar el entrenamiento desde este artefacto.

Es relevante ahora porque representa un ejemplo concreto de entrenamiento sim-a-real (sim-to-real) para manipulación robótica con políticas VLA, un área de investigación activa en la que la combinación de datos simulados y reales busca reducir el coste de recolección de demostraciones reales. La licencia no está declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action, openpi) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos en `params/` (formato openpi, presumiblemente safetensors; no confirmado) |

## Arquitectura y entrenamiento

El modelo se basa en pi05, la arquitectura de política VLA del proyecto openpi, que combina un backbone de visión-lenguaje con un cabezal de acciones para generar comandos motores a partir de observaciones visuales e instrucciones. En este checkpoint las acciones se predicen en espacio de articulaciones (joint space) con valores absolutos, no incrementales. El entrenamiento se realizó con la herramienta multi-agent-r2s2r (config `configs/pi05_handoff_run2_yor_sim_real_joint_aug.py`, commit `ddb13e36`), sobre el commit `aec5d4d9` de openpi, durante 20.000 pasos con batch de 64 en una sola GPU.

El dataset combina la tarea real de handover de cubo negro (lair-nyu/black_cube_handover) con datos generados en simulación (lair-nyu/sim_gen_handover). En el dominio simulado las acciones de articulaciones se obtuvieron como mediciones reales en el fotograma t+4, ya que la simulación no proporciona comandos de articulaciones. La aumentación de observaciones se aplicó únicamente al dominio simulado. El repositorio incluye un `subtask_summary.json` con las subtareas de entrenamiento, recuentos de chunks, proporciones de muestras y episodios reservados para validación. No se dispone de información sobre el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de manipulación en espacio de articulaciones (joint space) con valores absolutos.
- Ejecución de la tarea específica de handover de un cubo negro entre brazo y receptor.
- Procesamiento de observaciones visuales e instrucciones (política VLA).
- Generalización parcial sim-a-real gracias al entrenamiento conjunto con datos simulados y reales.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No se ha documentado modo de razonamiento explícito (thinking mode), visión general, audio ni otras capacidades fuera de la manipulación robótica.

## Casos de uso

- Investigación en manipulación robótica: servir como punto de partida o referencia para experimentos de handover sim-a-real, cargando el checkpoint con la configuración de multi-agent-r2s2r para reproducir o comparar resultados.
- Evaluación de políticas VLA en entornos controlados: desplegar el modelo en un banco de pruebas con un brazo robótico y un receptor para medir tasas de éxito en la tarea de entrega de cubo negro.
- Estudio de transferencia sim-a-real: analizar cómo la combinación de datos simulados (con aumentación de observaciones) y reales afecta al rendimiento en el dominio real, usando los episodios reservados del `subtask_summary.json`.
- Base para fine-tuning en tareas de handover similares: reutilizar los pesos como inicialización para nuevas tareas de entrega de objetos con geometrías o posiciones distintas.
- Docencia y divulgación en robótica con IA: ejemplo práctico de pipeline openpi + multi-agent-r2s2r para mostrar el entrenamiento de políticas VLA con datos mixtos.
- Reproducibilidad de experimentos: al incluir metadatos del checkpoint y la configuración de entrenamiento referenciada, permite replicar el run `run2_yor_simreal_joint_v1` en un entorno con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de pesos ocupa 12,4 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precisión original.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una sola GPU con batch de 64, lo que sugiere que una GPU de gama alta (A100, H100 o similar) es suficiente para el entrenamiento.
- ¿Cabe en GPU de consumo? No confirmado; con 12,4 GB de pesos, una GPU de 24 GB (RTX 3090/4090) podría albergarlos en precisión original, pero no se dispone de datos de cuantización ni de requisitos de memoria en inferencia.
- Opciones de despliegue: openpi (carga mediante `policy_config.create_trained_policy` con la configuración de multi-agent-r2s2r). No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de una política robótica y no de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros checkpoints pi05 comparables ni de políticas VLA alternativas en la información disponible.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea de handover de cubo negro en espacio de articulaciones; no es un modelo de propósito general.
- Dependencia de la configuración de entrenamiento: la carga requiere la configuración de multi-agent-r2s2r (`pi05_handoff_run2_yor_sim_real_joint_aug`), que define la arquitectura y las transformaciones de datos; sin ella no puede instanciarse correctamente.
- Sin estado del optimizador: el `train_state/` se ha eliminado, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Licencia no declarada: no se especifican condiciones de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso en producción.
- Idiomas no declarados: no se documenta soporte multilingüe; las instrucciones estarán limitadas a lo visto en entrenamiento.
- Riesgo de sobreajuste al dominio: al ser un checkpoint de paso 19.999 de un run corto (20.000 pasos) con datos limitados, puede generalizar mal fuera de las condiciones de entrenamiento (posiciones, iluminación, geometría del cubo).
- Sin benchmarks publicados: no hay métricas de éxito ni comparaciones cuantitativas que permitan evaluar su rendimiento de forma objetiva.
- Posibles sesgos en los datos: al combinar datos reales y simulados con aumentación solo en simulación, puede existir una brecha de dominio que afecte a la robustez en el mundo real.

## Enlaces

- Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_run2_yor_sim_real_joint_aug-step19999
- Repositorio multi-agent-r2s2r: https://github.com/LucaMacesanu/multi-agent-r2s2r
- Dataset real de handover: https://huggingface.co/lair-nyu/black_cube_handover
- Dataset simulado: https://huggingface.co/lair-nyu/sim_gen_handover
- openpi (commit de referencia `aec5d4d9effe4206d5a92606ab9343a0436fbd24`): no se proporciona URL directa en la información disponible.
