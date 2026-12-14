# Hanifanrn/nadijepa-checkpoints

## Resumen

NadiJEPA es un modelo de mundo (world model) basado en la familia JEPA (Joint Embedding Predictive Architecture) orientado a planificacion jerarquica en entornos de navegacion tipo grid. El repositorio `Hanifanrn/nadijepa-checkpoints` no contiene un modelo de lenguaje, sino un conjunto de checkpoints publicos para reproducir y ejecutar barridos de evaluacion (eval-only) del proyecto `hanriman/nadiJEPA`. Lo desarrolla el usuario Hanifanrn y se distribuye bajo licencia MIT.

El modelo resuelve el problema de planificacion a largo plazo en entornos parcialmente observables mediante una arquitectura de dos niveles (L1 y L2) con horizonte de replanificacion (receding horizon). Los checkpoints incluidos se han entrenado sobre el dataset `fourroom_mini` (250.000 transiciones, con `T1=16` y `clip_start_stride=2`), un entorno de cuatro habitaciones tipico en la literatura de world models y aprendizaje por refuerzo basado en modelos.

La relevancia actual radica en que publica artefactos reproducibles (checkpoints, normalizadores, configuraciones resueltas y metricas de evaluacion) de un sistema de planificacion jerarquica con JEPA, una linea de investigacion activa que busca sustituir la prediccion en espacio de observacion por prediccion en espacio latente. El tamano del repositorio es de aproximadamente 0,1 GB y no se dispone de informacion sobre parametros, contexto ni idiomas, ya que no es un modelo linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con planificacion jerarquica de dos niveles (L1/L2) y receding horizon |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa horizonte temporal `T1=16` en el entorno) |
| Tipos de cuantizacion | no disponible (checkpoints en precision `16-mixed`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`*_object.ckpt`), normalizador (`normalizer.pt`), `config.yaml`, `train_status.json`, `probe_xray_n50.json`, `eval_n50_metrics.yaml` |

## Arquitectura y entrenamiento

La arquitectura es un world model JEPA con planificacion jerarquica. El sistema opera con dos niveles: un nivel L1 con horizonte configurable (`L1_h=4` en la configuracion NadiJEPA, `L1_h=3` en el control) y un nivel L2 que ejecuta llamadas de planificacion por episodio (19,0 llamadas/ep en NadiJEPA frente a 38,0 en el control). Incorpora un mecanismo de "debounce" con umbral `tau=0.0765` y un suelo de `dt=2` que alcanza el 72,8% de los casos. El control utiliza un esquema VarClip con stride fijo `s2=3`.

El entrenamiento se realizo sobre el dataset `fourroom_mini` (`fourroom_tp35_d1`, 250.000 transiciones, `T1=16`, `clip_start_stride=2`), durante 7 epocas y 6.503 pasos, en precision `16-mixed` sobre hardware Kaggle 2x T4. Se dispone de dos brazos: `6_nadijepa_l2` (post-v3, con debounce y floor) y `1b_varclip_s3_l2` (control con stride-3 VarClip). No se documenta en la informacion disponible el uso de RLHF, DPO ni el numero total de tokens de entrenamiento (no aplica en el sentido linguistico). La innovacion destacable es la planificacion jerarquica con receding horizon y el mecanismo de floor-relief para reducir llamadas de planificacion de alto nivel.

## Capacidades

- Planificacion jerarquica en entornos de navegacion tipo grid (four-room).
- Prediccion en espacio latente (JEPA) en lugar de reconstruccion de observaciones.
- Razonamiento multi-paso mediante dos niveles de planificacion (L1 y L2).
- Control de horizonte de replanificacion (`receding_horizon`, `pre_decay_horizon`).
- Barridos de evaluacion configurables (threshold multiplier, overrides de configuracion).
- Reproduccion de experimentos con checkpoints, normalizadores y metricas incluidas.
- No soporta generacion de texto, codigo, vision general, tool calling ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar los checkpoints `6_nadijepa_l2` o `1b_varclip_s3_l2` con `SKIP_TRAINING=True` para reproducir los resultados de 50 tareas (44,0% y 40,0% de tasa de exito) sin reentrenar.
- Evaluacion comparativa de metodos de planificacion: usar el par NadiJEPA/control para medir el efecto del debounce y del receding horizon sobre la tasa de exito y el coste computacional (TFLOPs por episodio).
- Estudio de eficiencia computacional: comparar 19,0 frente a 38,0 llamadas L2 por episodio y 173,21 frente a 153,35 TFLOPs para analizar el compromiso entre calidad de planificacion y coste.
- Desarrollo de agentes basados en modelos en entornos parcialmente observables: integrar el world model como componente de prediccion para planificacion en grid worlds.
- Analisis de robustez ante cambios de configuracion: usar los overrides (`hierarchical_plan_config.*`) para barrer horizontes y umbrales y estudiar la sensibilidad del planificador.
- Docencia y formacion en world models: el repositorio incluye notebooks de Kaggle y scripts de descarga que facilitan la ejecucion end-to-end en hardware modesto (2x T4).

## Benchmarks y rendimiento

| Brazo | Tasa de exito (50 tareas) | TFLOPs/episodio | Llamadas L2/ep | L1_h | Notas |
|---|---|---|---|---|---|
| `6_nadijepa_l2` (seed42) | 44,0% (22/50) | 173,21 | 19,0 | 4 | `tau=0.0765`, `mean_dt=2.83`, floor `dt=2` 72,8%, `T/S=1.245x`, `AUC=0.665` |
| `1b_varclip_s3_l2` (seed42) | 40,0% (20/50) | 153,35 | 38,0 | 3 | `s2=3` fijo, McNemar pareado `p=0.824` frente a NadiJEPA |

La diferencia de tasa de exito entre ambos brazos no es estadisticamente significativa segun la prueba de McNemar reportada (`p=0.824`). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB y los checkpoints se entrenaron en `16-mixed`, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: el entrenamiento se realizo en Kaggle 2x T4; la evaluacion es viable en una unica T4 o equivalente.
- Cabe en GPU consumer: si, dado el tamano del repositorio y la precision mixta empleada.
- Opciones de despliegue: scripts propios del proyecto (`scripts/data/download_dataset.py`), notebooks de Kaggle (`notebooks/kaggle/test/fourroom_mini_e2e.ipynb`) y carga directa de checkpoints PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: no disponibles; se reporta coste computacional por episodio en TFLOPs (173,21 y 153,35) pero no latencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NadiJEPA (`6_nadijepa_l2`) | JEPA + planificacion jerarquica | no disponible | horizonte `T1=16` | 44,0% SR en fourroom_mini (50 tareas) | MIT | Hugging Face |
| VarClip control (`1b_varclip_s3_l2`) | World model con stride-3 VarClip | no disponible | horizonte `T1=16` | 40,0% SR en fourroom_mini (50 tareas) | MIT | Incluido en el mismo repo |
| Otros world models JEPA (p. ej. I-JEPA, V-JEPA) | JEPA | no disponible | no disponible | no disponible | varian | publicos, pero no comparables directamente por tarea |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria en la misma tarea; la unica comparacion directa disponible es la del control interno del propio repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts en lenguaje natural.
- Entrenado unicamente en `fourroom_mini`; no hay evidencia de generalizacion a otros entornos.
- La diferencia frente al control no es estadisticamente significativa (`p=0.824`), por lo que las conclusiones sobre superioridad deben tomarse con cautela.
- Resultados basados en una sola semilla (`seed=42`); no se reporta varianza entre semillas.
- Evaluacion limitada a 50 tareas, lo que reduce la potencia estadistica.
- Riesgo de sobreajuste al entorno y a la configuracion concreta de planificacion.
- Licencia MIT permite uso comercial, pero el modelo carece de garantias de rendimiento en produccion.
- No se documentan sesgos, idiomas ni limitaciones de contexto en el sentido habitual; aplican las limitaciones propias de un world model de investigacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hanifanrn/nadijepa-checkpoints
- Proyecto de referencia citado en la model card: `hanriman/nadiJEPA` (no se proporciona URL directa en la informacion disponible)
- Notebook de evaluacion: `notebooks/kaggle/test/fourroom_mini_e2e.ipynb` (ruta interna del proyecto)
- Script de descarga: `scripts/data/download_dataset.py` (ruta interna del proyecto)
