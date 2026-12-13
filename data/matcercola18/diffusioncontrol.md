# matCercola18/DiffusionControl

## Resumen

DiffusionControl es una colección de checkpoints de modelos de difusión condicional entrenados para sintetizar controladores de realimentación certificados en sistemas de control. El proyecto lo desarrolla el usuario matCercola18 y el código, los protocolos y los resultados viven en el repositorio de GitHub `matCercola18/matte_server`, rama `icml-experiments`, bajo el directorio `DiffusionControl/`. No es un modelo de lenguaje: es un generador de controladores que produce trayectorias y matrices de ganancia para plantas dinámicas concretas.

El repositorio de Hugging Face ocupa 81,3 GB y contiene únicamente checkpoints finales (sin checkpoints intermedios ni `Last_*`), organizados por familias de sistemas: Furuta (QUBE-Servo 2), péndulo, SISO Lur'e, MIMO 2x2, MIMO inestable acoplado, Witsenhausen y baselines CVAE. Los pesos se distribuyen en formato `.pth` (PyTorch) y las familias mantienen las rutas del repositorio original, de modo que el código que carga `models/<nombre>.pth` funciona tras un `snapshot_download`.

La relevancia del proyecto es metodológica: aplica modelos de difusión como generadores condicionados por la dinámica de la planta para producir controladores con certificados de estabilidad (por ejemplo, TVLQR o sectores de Popov), incluyendo resultados negativos documentados y validación en hardware real del QUBE-Servo 2. La licencia es "other" y no se declaran idiomas ni pipeline estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión condicional (U-Net 1D y MLP; también CVAE como baseline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: condicionamiento por planta y estado) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | `.pth` (PyTorch); datasets en `.npz` y `.pt` |

## Arquitectura y entrenamiento

La familia principal emplea un generador U-Net 1D condicional que produce trayectorias de control; la variante `rig1wg` usa un U-Net de 5 canales que además emite la programación de ganancias TVLQR K(t). Existen también gemelos de regresión (`reg_*`), ablaciones con MLP (`mlp_*`), variantes con física informada (`pg_*`, `abl_dl_*`) y baselines CVAE. El condicionamiento incluye parámetros de la planta (por ejemplo, fricción mp, Lp, Dr, Dp, Coulomb Cr, Cp; tensión de cabecera Vref; inercia y ganancia del motor) y el estado del sistema.

El entrenamiento se organiza en rondas con datasets y bancos de plantas asociados: `furuta_nmpc_bank_v5merged.npz`, `furuta_bank_f3.npz`, `data/round2/mimo_unstable/`, `data/round2/mimo_sof_scaling/` y `data/round2/furuta_resynth_b2/`, entre otros. Los checkpoints finales llevan el número de pasos en el nombre (por ejemplo, `s96000`, `s40000`, `s6000`). El ajuste fino en hardware se realizó sobre la unidad medida del QUBE-Servo 2, con parámetros identificados en el banco (`qube_params_rig1.json`). No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO, por lo que no aplica.

## Capacidades

- Generación de trayectorias de control condicionadas por la dinámica de la planta (Furuta, péndulo, SISO Lur'e, MIMO 2x2, MIMO inestable acoplado).
- Síntesis de controladores de realimentación con certificados: sectores de Popov, realimentación de salida (SOF) y BMI.
- Generación conjunta de la programación de ganancias TVLQR K(t) en la variante de 5 canales (`rig1wg`).
- Condicionamiento por fricción y tensión de cabecera en las familias Furuta v5, f2 y f3.
- Re-síntesis en línea sobre el modelo unificado F3 (registros de episodios en `furuta_resynth_b2`).
- Escalado de realimentación de salida para m=2..5 con bancos de 1k, 3k, 8k y 16k plantas.
- Ablaciones controladas: gemelos de regresión, MLP, física informada y baselines CVAE.
- Ajuste fino sobre hardware real con tolerancias de planta (±10 % y ±30 % en mp y Lp).
- No dispone de tool calling, agentes, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Control de un QUBE-Servo 2 en laboratorio: cargar `qube_rig1/rig1_s6000.pth` y generar controladores para un banco de 2000 plantas alrededor de la unidad medida; el informe reporta 16/16 capturas con TVLQR de seguimiento calculado.
- Validación de robustez frente a incertidumbre de parámetros: usar `qube_rig1w/rig1w_s6000.pth` con mp y Lp ±30 % para estudiar masa añadida o un péndulo distinto.
- Generación completa de controlador con ganancias: emplear `qube_rig1wg/rig1wg_s8000.pth` (U-Net de 5 canales) cuando se necesita K(t) además de la trayectoria; el informe reporta 6/6 capturas.
- Síntesis de realimentación de salida en MIMO inestable: usar `round2/mimo_sof_scaling_full/d3f{m}{n}_{diff,reg}_s*_s96000.pth` para m=2..5 con bancos de 8k plantas y comparar contra el gemelo de regresión.
- Investigación en control no lineal: reproducir los experimentos de Furuta con fricción condicionada (`round2/furuta_v5/v5_s{0,1,2}_s96000.pth`) y el dataset `furuta_traj_dataset_v5.pt` para estudiar el efecto de mp, Lp, Dr, Dp, Cr y Cp.
- Estudio de resultados negativos: analizar `Best_nonlinear_cond_popov_L_sector/_closedloop/_distill`, documentados como resultados negativos, para entender los límites del enfoque.
- Re-síntesis en línea: reproducir los episodios de `data/round2/furuta_resynth_b2/` sobre el modelo unificado F3 para evaluar la adaptación en tiempo de ejecución.
- Comparación de metodologías: entrenar o evaluar los baselines CVAE (`Best_cvae_*`) frente a los generadores de difusión en las mismas familias.

## Benchmarks y rendimiento

Los únicos resultados cuantitativos presentes en la información disponible son las tasas de captura en hardware del QUBE-Servo 2:

| Modelo | Condicionamiento | Resultado |
|---|---|---|
| `qube_rig1/rig1_s6000.pth` | Banco de 2000 plantas, mp y Lp ±10 % | 16/16 capturadas (TVLQR de seguimiento) |
| `qube_rig1w/rig1w_s6000.pth` | mp y Lp ±30 % | no ejecutado |
| `qube_rig1wg/rig1wg_s8000.pth` | Genera también K(t) (5 canales) | 6/6 capturadas |
| `qube_armprov/armprov_s6000.pth` | Brazo provisional pre-sysid | obsoleto |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de control) ni comparaciones numéricas con otros métodos más allá de las referencias a los documentos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 81,3 GB, pero cada checkpoint individual es de tamaño no especificado.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; los checkpoints son U-Net 1D y MLP, lo que sugiere que las variantes individuales podrían caber en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: carga directa con PyTorch (`.pth`) y `huggingface_hub.snapshot_download`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DiffusionControl | Difusión condicional para síntesis de controladores | no disponible | no aplica | 16/16 y 6/6 capturas en QUBE-Servo 2 | other | Hugging Face (81,3 GB) |
| Baselines CVAE del mismo proyecto (`Best_cvae_*`) | CVAE | no disponible | no aplica | documentado en `ablations.md` | other | mismo repositorio |
| Gemelos de regresión (`*_reg_*`) | Regresión | no disponible | no aplica | comparación en `mimo_unstable_family.md` | other | mismo repositorio |

No se dispone de información sobre modelos externos comparables de síntesis de controladores por difusión en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni responde a prompts conversacionales; cualquier uso fuera de síntesis de controladores no está soportado.
- La licencia "other" no especifica términos de uso comercial; es necesario consultar el repositorio de GitHub antes de cualquier despliegue en producción.
- Los checkpoints están entrenados para plantas concretas (Furuta, péndulo, SISO Lur'e, MIMO 2x2, MIMO inestable, Witsenhausen); su validez fuera de esas dinámicas no está garantizada.
- El modelo `qube_rig1w` no se ha ejecutado en hardware y `qube_armprov` está obsoleto y superado.
- Los modelos `Best_nonlinear_cond_popov_L_sector/_closedloop/_distill` son resultados negativos documentados y no deben usarse como controladores funcionales.
- Los ficheros de la ronda 2 no conservan las rutas del repositorio; es necesario apuntar los loaders explícitamente.
- El repositorio incluye solo checkpoints finales; no hay checkpoints intermedios para reanudar entrenamiento.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque no aplican a este tipo de modelo; el riesgo principal es la generalización a plantas fuera de la distribución de entrenamiento.
- El tamaño del repositorio (81,3 GB) exige planificación de almacenamiento y ancho de banda para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/matCercola18/DiffusionControl
- Repositorio de código: `matCercola18/matte_server`, rama `icml-experiments`, directorio `DiffusionControl/`
- Documentación interna: `DiffusionControl/docs/` (incluye `furuta_generated_trajectory_v4.md`, `pendulum_multi_solution.md`, `physics_informed_generation.md`, `ablations.md`, `ood_shift.md`, `witsenhausen.md`, `furuta_friction_hardware_ready.md`, `furuta_robustness.md`, `mimo_unstable_family.md`, `furuta_online_resynthesis.md`, `qube_hardware_report.md`, `RESULTS.md`)
- No se han encontrado en la información disponible enlaces a papers, blogs, demos ni repositorios adicionales.
