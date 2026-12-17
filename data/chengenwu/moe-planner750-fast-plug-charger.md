# chengenwu/moe-planner750-fast-plug-charger

## Resumen

`chengenwu/moe-planner750-fast-plug-charger` es una política de robótica basada en una mezcla de expertos (MoE) de 7 niveles de resolución, entrenada mediante el pipeline vig-dagger para la tarea de inserción de enchufe (PlugCharger) en el entorno de simulación ManiSkill. El modelo aprende por imitación a partir de 750 demostraciones generadas por un planificador de movimiento rápido (`fast-motion planner`) del repositorio de datos `chengenwu/fast-exp-plug-charger`, de las cuales 735 se usan para entrenamiento y el resto para validación.

El entrenamiento abarca 92 030 muestras y 86 280 actualizaciones (60 épocas) con semilla 0. El checkpoint es solo de pesos: sirve para DAgger y evaluación, pero no permite reanudar el entrenamiento. El repositorio ocupa 0,2 GB y no incluye información sobre licencia ni idiomas, lo que limita su uso comercial sin consultar al autor.

Su relevancia radica en que ejemplifica una receta concreta de imitación con MoE y umbrales de VIG (valor de información) calibrados por percentiles, reproducible a partir de los ficheros `thresholds.json` y `demo_scores.npz` incluidos en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de 7 niveles de resolucion, politica de imitacion para robotica |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control por pasos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint weights-only (formato concreto no disponible) |

## Arquitectura y entrenamiento

La política emplea una mezcla de expertos con 7 niveles de resolución, entrenada con el pipeline vig-dagger, una variante de DAgger que selecciona muestras según un valor de información (VIG). El entrenamiento se realizó sobre las primeras 750 demostraciones del planificador de movimiento rápido del repositorio `chengenwu/fast-exp-plug-charger` (carpetas `raw/planner/` y `raw/planner_baselines/`), con 735 demostraciones para entrenamiento y el resto para validación, totalizando 92 030 muestras y 86 280 actualizaciones en 60 épocas con semilla 0.

El repositorio incluye `base/thresholds.json`, con los percentiles de VIG calculados sobre cada cuarta imagen de las 750 demostraciones (26 579 imágenes), y `base/demo_scores.npz` con las puntuaciones por imagen. Los umbrales de VIG en los percentiles p65, p70, p75, p80, p85, p90 y p95 son 0,02023, 0,02271, 0,02604, 0,03034, 0,03630, 0,04524 y 0,06038, respectivamente. El checkpoint es la política base de la configuración `configs/threshold_planner750.yaml` (`moe.download`).

## Capacidades

- Control robótico por imitacion para la tarea PlugCharger en ManiSkill.
- Politica de mezcla de expertos con 7 niveles de resolucion, lo que permite especializacion por regimen de la tarea.
- Entrenamiento y evaluacion mediante DAgger (el checkpoint carga para DAgger y evaluacion).
- Seleccion de muestras guiada por VIG mediante umbrales por percentiles calibrados sobre el dataset.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en imitacion robótica: reproducir la receta vig-dagger con MoE sobre el dataset `fast-exp-plug-charger` para estudiar el efecto de los umbrales de VIG por percentiles en el rendimiento de la política.
- Evaluacion comparativa de políticas en ManiSkill: usar el checkpoint como línea base frente a otras políticas entrenadas con el mismo planificador de movimiento rápido.
- Entrenamiento iterativo con DAgger: cargar el checkpoint como política inicial y continuar el ciclo de agregacion de datos con el pipeline vig-dagger (no permite reanudar el entrenamiento original, pero si iniciar nuevas rondas).
- Analisis de seleccion de datos: emplear `thresholds.json` y `demo_scores.npz` para estudiar que imagenes de las demostraciones tienen mayor valor de informacion y disenar estrategias de muestreo.
- Prototipado de tareas de insercion precisa: la tarea PlugCharger es representativa de ensamblaje con tolerancias ajustadas, util para validar pipelines de control antes de transferir a otros entornos.
- Referencia metodologica: servir de ejemplo reproducible de configuracion MoE con umbrales calibrados por percentiles en un repositorio de datos abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, lo que sugiere que el checkpoint cabe con holgura en GPU de consumo, pero no se especifica el tamano del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamano del repo (0,2 GB), aunque no confirmada en la informacion.
- Opciones de despliegue: no disponible; el checkpoint es weights-only y se carga para DAgger y evaluacion en el pipeline vig-dagger.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (políticas MoE para PlugCharger en ManiSkill) en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Checkpoint weights-only: no permite reanudar el entrenamiento original, solo cargar para DAgger y evaluacion.
- Entrenado exclusivamente con 735 demostraciones de un planificador de movimiento rápido en la tarea PlugCharger; no hay evidencia de generalizacion a otras tareas, entornos o distribuciones.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling, agentes ni multilingues.
- No se documentan sesgos, tasas de alucinacion ni metricas de exito de la tarea en la informacion disponible.
- El modelo depende del pipeline vig-dagger y de la configuracion `configs/threshold_planner750.yaml`; su uso fuera de ese ecosistema no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/chengenwu/moe-planner750-fast-plug-charger
- Repositorio de datos citado en la model card: `chengenwu/fast-exp-plug-charger` (no se proporciona URL directa en la informacion disponible)
- Configuracion citada: `configs/threshold_planner750.yaml` (no se proporciona URL directa en la informacion disponible)
