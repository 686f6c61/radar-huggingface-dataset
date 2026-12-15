# Linslab/ManiLadder_PI05_Models

## Resumen

ManiLadder PI05 Models es un repositorio de checkpoints de políticas robóticas de manipulación para el benchmark ManiLadder, que comprende 112 tareas de manipulación. Lo publica el autor Linslab y contiene tres familias de métodos: una política pequeña de Flow Matching con backbone RADIO congelado (una por tarea), políticas PI0.5 ajustadas con LoRA en distintos ámbitos de entrenamiento (tarea única, nivel de dificultad, suite y todas las tareas) y políticas congeladas "Astra" escritas por un agente de codificación GPT-6 Astra. No es un modelo de lenguaje generalista, sino un conjunto de checkpoints de control robótico.

El repositorio resultó de la fusión, el 16 de noviembre de 2026, de los antiguos `Linslab/ManiLadder_Models` y `Linslab/ManiLadder_PI05_Models`. El tamaño total ronda los 744 GB, de los cuales unos 431 GB corresponden a pesos LoRA de PI0.5, 269 GB a los bundles de Astra (que incluyen demostraciones) y 44 GB a los checkpoints de Flow Matching. La licencia es MIT.

Su relevancia radica en que ofrece una comparativa reproducible de tres enfoques distintos (política pequeña de Flow Matching, PI0.5 con LoRA y políticas de script congeladas) sobre el mismo conjunto de 112 tareas, lo que permite estudiar transferencia entre niveles y escalado de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de manipulación robótica: backbone RADIO congelado + cabeza transformer de Flow Matching (small_flow_matching_policy); PI0.5 con adaptadores LoRA (pi05); políticas de script congeladas generadas por agente (astra) |
| Parametros totales | No disponible (depende del checkpoint; el repo completo ocupa unos 744 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) y estadísticas de normalización (`norm_stats.json`); los bundles de Astra incluyen datos de referencia y ficheros de protocolo |

## Arquitectura y entrenamiento

El repositorio agrupa tres métodos. `small_flow_matching_policy/` contiene una política de tarea única formada por un backbone RADIO congelado y una cabeza transformer de Flow Matching; hay un checkpoint por tarea para 111 de las 112 tareas (PressFitSoftPeg-v1 no tiene). `pi05/` contiene políticas PI0.5 ajustadas con LoRA, organizadas por ámbito de entrenamiento: tarea única (112 tareas), tareas previas de referencia (62), un nivel de dificultad (niveles 1 a 4), transferencia entre niveles, una suite por cada suite de nivel 2 (6 suites), transferencia entre suites, escalado de datos en la suite rígida de nivel 2 con 20, 50, 100 y 200 demostraciones por tarea, y una política única para las 112 tareas (`all_tasks/all112/`). `astra/` contiene políticas de script congeladas, una por tarea (112 tareas), escritas por un agente de codificación GPT-6 Astra (Agent-D20-E20), junto con datos de referencia y ficheros compartidos de protocolo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Los datos de demostración asociados están en los datasets enlazados (`Linslab/ManiLadder_Dataset` y `ChongkaiGao/ManiLadder_preprocessed_dataset`). La fusión del repositorio añadió la ejecución de tarea única de DualArmRubikCube-v1, la política para todas las tareas, las políticas de escalado de datos y doce políticas Astra adicionales. Los ficheros de índice (`results.csv`, manifiestos) se actualizaron a las rutas nuevas, aunque notas anteriores a la fusión pueden citar rutas antiguas como `raw/<task>` o `preprocessed/<task>`.

## Capacidades

- Control de políticas de manipulación robótica para 112 tareas del benchmark ManiLadder.
- Políticas de tarea única, por nivel de dificultad, por suite y multitarea (una sola política para las 112 tareas en PI0.5).
- Transferencia entre niveles de dificultad y entre suites.
- Escalado de datos: políticas entrenadas con 20, 50, 100 y 200 demostraciones por tarea en la suite rígida de nivel 2.
- Políticas de script congeladas (Astra) generadas automáticamente por un agente de codificación.
- Descarga selectiva por patrones con `huggingface_hub.snapshot_download`.
- No dispone de generación de texto, visión general, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de métodos de control robótico: usar los tres conjuntos (`small_flow_matching_policy`, `pi05`, `astra`) sobre las mismas 112 tareas para comparar Flow Matching con backbone congelado, PI0.5 con LoRA y políticas de script congeladas en condiciones idénticas.
- Estudio de transferencia entre niveles de dificultad: cargar `pi05/level_transfer/level<B>_from_level<A>/` para medir cuánto generaliza una política entrenada en un nivel cuando se evalúa en otro.
- Análisis de escalado de datos: usar `pi05/suite_data_scaling/level2_rigid_n<N>/` con N = 20, 50, 100 y 200 para trazar curvas de rendimiento frente al número de demostraciones por tarea.
- Política multitarea en producción de laboratorio: desplegar `pi05/all_tasks/all112/` como política única para las 112 tareas cuando no se quiera mantener un checkpoint por tarea.
- Reproducción de tareas concretas: descargar solo el checkpoint de una tarea (por ejemplo `pi05/single_task/StackBlock-v1/*`) con `snapshot_download` y `allow_patterns` para experimentos acotados sin bajar los 744 GB completos.
- Generación automática de controladores: usar los bundles de `astra/` como referencia de políticas de script congeladas y sus datos de referencia para estudiar la síntesis de controladores por agentes de codificación.
- Integración en pipelines de investigación: cargar los checkpoints `.pt` y `norm_stats.json` en el código del repositorio `HeegerGao/maniladder` para entrenamiento, ajuste fino o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas de resultados de cada subcarpeta (`small_flow_matching_policy/README.md`, `pi05/README.md`, `astra/README.md`) y al fichero `pi05/multi_task_results.csv`, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa unos 744 GB (431 GB PI0.5, 269 GB Astra, 44 GB Flow Matching), pero el tamaño de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` con `allow_patterns` para descarga selectiva; el código de entrenamiento y evaluación está en `https://github.com/HeegerGao/maniladder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ManiLadder PI05 Models | Conjunto de políticas (Flow Matching, PI0.5 LoRA, Astra) | 112 tareas de manipulación | MIT | Hugging Face (repo de 744 GB) |
| PI0.5 (base) | Política robótica generalista | No especificado | No disponible | No disponible en la información |
| Políticas de imitación por tarea (p. ej. ACT, Diffusion Policy) | Políticas de tarea única | No especificado | No disponible | No disponible en la información |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades conversacionales; su uso está restringido a control de manipulación robótica.
- El repositorio es muy grande (unos 744 GB); es imprescindible usar `allow_patterns` para descargar solo los checkpoints necesarios.
- La tarea PressFitSoftPeg-v1 no tiene checkpoint en `small_flow_matching_policy/`.
- Las notas y metadatos anteriores a la fusión del 16 de noviembre de 2026 pueden citar rutas antiguas (`raw/<task>`, `preprocessed/<task>`, `multi_task/...`) que ya no existen en el repositorio.
- No se detallan sesgos, tasas de alucinación ni limitaciones de idioma porque no aplican a un conjunto de políticas de control.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets asociados ni sobre los pesos de modelos base (RADIO, PI0.5) que puedan imponer sus propias licencias.
- No hay información sobre requisitos de hardware ni latencias, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Linslab/ManiLadder_PI05_Models
- Dataset de demostraciones crudas: https://huggingface.co/datasets/Linslab/ManiLadder_Dataset
- Dataset de demostraciones preprocesadas: https://huggingface.co/datasets/ChongkaiGao/ManiLadder_preprocessed_dataset
- Código: https://github.com/HeegerGao/maniladder
- README de políticas Flow Matching: `small_flow_matching_policy/README.md` (dentro del repositorio)
- README de PI0.5: `pi05/README.md` (dentro del repositorio)
- README de Astra: `astra/README.md` (dentro del repositorio)
