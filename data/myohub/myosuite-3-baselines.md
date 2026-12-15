# myohub/myosuite-3-baselines

## Resumen

MyoSuite 3 baselines es un repositorio de checkpoints de politicas de aprendizaje por refuerzo (RSL-RL / PPO) para entornos de simulacion musculoesqueletica de MyoSuite 3, construido sobre MuJoCo. Lo publica el equipo MyoHub y no es un modelo de lenguaje: es un conjunto de pesos entrenados para tareas de control motor (pose de codo, manipulacion, locomocion, imitacion de movimiento) que se cargan en el backend mjlab (GPU) o en CPU mediante la libreria `myosuite`.

El paquete incluye un checkpoint por identificador de entorno (`checkpoints/<env_id>/model_<iter>.pt`), videos de evaluacion renderizados (`evals/eval_<env_id>.mp4`) y manifiestos con el hash del contrato de observacion, la version y el commit de MyoSuite, y la tasa de exito. Todos los checkpoints alcanzan al menos un 25 % de exito determinista (politica de accion media sobre episodios completos), salvo las politicas MuscleMimic, que se evaluan por completitud del clip.

Su relevancia actual radica en que fija una linea base reproducible para investigacion en control motor con musculatura realista: los checkpoints se versionan con etiquetas de MyoSuite (`revision="v3.0"`), se descargan automaticamente desde los tutoriales y `scripts/eval_mjlab_policy.py`, y sirven como punto de partida para comparar algoritmos de RL en entornos musculoesqueleticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de aprendizaje por refuerzo (RSL-RL / PPO) sobre entornos de simulacion musculoesqueletica MuJoCo (mjlab) |
| Parametros totales | No disponible (depende del entorno y del checkpoint; el repo ocupa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), cargables en CPU y en backend mjlab (GPU); el repo incluye tambien videos `.mp4` y manifiestos JSON |

## Arquitectura y entrenamiento

Cada checkpoint es una politica entrenada con RSL-RL usando PPO sobre un entorno de MyoSuite 3 ejecutado en mjlab. Los entornos modelan sistemas musculoesqueleticos en MuJoCo con actuacion muscular (no control directo de articulaciones), lo que exige politicas capaces de gestionar dinamicas de activacion muscular y restricciones biomecanicas. No se especifican en la informacion disponible el numero de parametros de la red, la arquitectura interna de la politica (por ejemplo, capas y dimensiones) ni el presupuesto de entrenamiento.

Los checkpoints estan ligados al contrato de observacion de la version de MyoSuite con la que se entrenaron, por lo que la compatibilidad depende de la version: cada carpeta incluye un `manifest.json` con el hash del contrato, la version y el commit de MyoSuite y la tasa de exito. Las politicas MuscleMimic de cuerpo completo (solo mjlab) incluyen `model_82000.pt` para referencias de clip sobre los acoplamientos articulares del modelo (comportamiento por defecto de MyoSuite tras el PR #633) y `model_81380.pt` para el clip tal como se almacena en MyoSuite 3.0. La imitacion de movimiento proviene del clip de KIT whole-body human motion database dentro de AMASS, reorientado con GMR.

## Capacidades

- Control motor musculoesqueletico en entornos de simulacion MuJoCo: pose de codo, manipulacion y tareas de locomocion.
- Imitacion de movimiento de cuerpo completo (MuscleMimic) mediante seguimiento de clips de referencia.
- Politicas deterministas evaluables con accion media sobre episodios completos.
- Compatibilidad con backend CPU y con backend mjlab (GPU).
- Versionado por etiquetas de MyoSuite (`revision="v3.0"`), con descarga automatica via `find_checkpoint`.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en control motor: usar los checkpoints como linea base para comparar nuevos algoritmos de RL (por ejemplo, variantes de PPO o metodos de RL off-policy) en entornos musculoesqueleticos, gracias a que cada carpeta incluye manifiesto con tasa de exito y contrato de observacion.
- Reproduccion de experimentos: fijar `revision="v3.0"` permite reproducir exactamente las lineas base de MyoSuite 3.0 en publicaciones y validaciones internas.
- Evaluacion de politicas propias: comparar una politica entrenada por el usuario frente a los checkpoints de referencia con `scripts/eval_mjlab_policy.py`, usando la misma metrica de exito determinista.
- Desarrollo de protesis y exoesqueletos simulados: emplear las politicas de manipulacion y locomocion como controladores de referencia en simulacion antes de trasladar estrategias a hardware.
- Imitacion de movimiento biomecanico: las politicas MuscleMimic de cuerpo completo permiten reproducir clips de AMASS reorientados con GMR, util en estudios de cinematica humana.
- Docencia y tutoriales: los checkpoints se descargan automaticamente en los tutoriales de MyoSuite, lo que facilita practicas de RL sin entrenamiento previo.
- Generacion de videos de evaluacion: los `.mp4` incluidos en `evals/` sirven para inspeccion visual cualitativa del comportamiento de cada politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es que todos los checkpoints alcanzan al menos un 25 % de exito determinista (politica de accion media sobre episodios completos), salvo las politicas MuscleMimic, que se evaluan por completitud del clip. Las tasas exactas por entorno estan en `checkpoints/README.md`, que no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo completo ocupa 0,4 GB, por lo que cada checkpoint individual es pequeno y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; las politicas MuscleMimic de cuerpo completo requieren el backend mjlab (GPU), mientras que el resto puede ejecutarse en CPU.
- Cabe en GPU consumer: si, dado el tamano reducido de los checkpoints; no se especifican modelos concretos.
- Opciones de despliegue: `myosuite` (con `find_checkpoint` para descarga automatica), `scripts/eval_mjlab_policy.py`, backend mjlab (GPU) y `huggingface_hub` / CLI `hf download` para obtener los ficheros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myohub/myosuite-3-baselines | Checkpoints RL (PPO/RSL-RL) para MyoSuite 3 | No disponible | No aplica | Apache 2.0 | Hugging Face, revision `v3.0` |
| MyoSuite 3.0 baselines (tag anterior) | Checkpoints RL para MyoSuite 3.0 | No disponible | No aplica | Apache 2.0 | Mismo repo, `revision="v3.0"` |
| Otras lineas base de RL musculoesqueletico | No disponible | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints estan ligados al contrato de observacion de la version de MyoSuite con la que se entrenaron; usarlos con otra version puede romper la compatibilidad.
- La tasa de exito minima reportada es del 25 % en evaluacion determinista, lo que implica que muchas politicas fallan en una fraccion sustancial de episodios.
- Las politicas MuscleMimic solo funcionan en el backend mjlab (GPU) y se evaluan por completitud de clip, no por tasa de exito.
- Los clips de movimiento reorientados provienen de AMASS y estan restringidos a investigacion no comercial segun la licencia de AMASS; el dataset card pide citar AMASS y MuscleMimic.
- La licencia Apache 2.0 del repositorio no elimina las restricciones de la licencia AMASS sobre los datos de movimiento subyacentes.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni tool calling.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/myohub/myosuite-3-baselines
- Repositorio MyoSuite: https://github.com/MyoHub/myosuite
- PR de acoplamientos articulares: https://github.com/MyoHub/myosuite/pull/633
- Referencias de MyoSuite: https://github.com/MyoHub/myosuite/blob/main/docs/source/references.rst
- MuscleMimic (Li et al., 2026): https://arxiv.org/abs/2603.25544
- AMASS (Mahmood et al., ICCV 2019): https://arxiv.org/abs/1904.03278
- GMR (Araujo et al., 2025): https://arxiv.org/abs/2510.02252
- AMASS: https://amass.is.tue.mpg.de
- DOI KIT whole-body human motion database: https://doi.org/10.1109/TRO.2016.2572685
