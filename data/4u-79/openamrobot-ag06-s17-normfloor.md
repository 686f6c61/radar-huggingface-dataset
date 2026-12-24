# 4u-79/openamrobot-ag06-s17-normfloor

## Resumen

OpenAMRobot AG06 S17-4b es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking Transformer) dentro del proyecto OpenAMRobot, publicado por el usuario 4u-79 en Hugging Face. Se trata de un reentrenamiento controlado de una sola variable del modelo S17-4 (`openamrobot-ag06-s17-full`) en el que se introduce `training.norm_min_std: 0.57`, un suelo angular con conciencia de unidades aplicado únicamente a canales de estado de tipo angular del brazo derecho. El cambio afecta a 6 canales concretos (`right_joint_1/2/4/5/6/7.pos`) y no modifica ningún canal del brazo izquierdo ni de acción.

El modelo se entrenó sobre 1.010 episodios aceptados (302.715 fotogramas, 242.167 de entrenamiento) del dataset `manasreddyarumalla/openamrobot-ag04-s17`, durante 5 épocas y 75.680 pasos en 18 h 41 min 37 s. La validación se hace exclusivamente en espacio de acción (L1 físico y normalizado) y el autor declara explícitamente el estado `NOT_VERIFIED_PHYSICAL` y `production_acceptance: NOT_VERIFIED`, sin episodios de validación en bucle cerrado ni test de 100 semillas.

Su relevancia es acotada: no es un modelo de lenguaje generalista sino un artefacto de investigación reproducible (hashes SHA-256 por checkpoint, procedencia de código y datos verificable) destinado a evaluación comparativa de políticas de imitación para el robot AG06. La licencia no está publicada, por lo que no es apto para uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación condicionada por observación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a política de chunking de acciones) |
| Tipos de cuantizacion | no disponible (pesos en `torch` `.pt`, no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de salida de acciones, no generativo de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`act_policy_best.pt`, `act_policy_ema.pt`, `act_policy_last.pt` y 30 snapshots en `step_checkpoints/`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema ACT, un transformer que predice chunks de acciones a partir de observaciones visuales y de estado del robot, diseñado para imitación de acciones en manipulación robótica. Los pesos primarios son el EMA de la época 5 (`act_policy_best.pt`), bit-identico en `model_state_dict` a `act_policy_ema.pt` (`torch.equal=True`, `max_abs_diff=0.0`); la diferencia frente a `act_policy_last.pt` es `max_abs_diff=0.001422`. Se conservan además 30 snapshots EMA cada 2.500 pasos, cada uno con su SHA-256 íntegro.

El entrenamiento se ejecutó sobre 808 episodios de train / 202 de validación (242.167 fotogramas de entrenamiento) durante 5 épocas con 15.136 pasos por época y 75.680 pasos totales. La métrica de pérdida de validación física en L1 cae de 0.3501° (época 1) a 0.1011° (época 5), y la pérdida de validación de prior normalizado de 0.0277 a 0.0084. El peso de KL (`kl_w`) progresa de 2.0 a 10.0, con LR descendente de 9.11e-5 a 5.00e-6. No se especifica en la información disponible el número de tokens de entrenamiento (no aplica estrictamente a un modelo de acciones) ni si hubo etapas de RLHF o DPO.

La innovación declarada es el cambio `norm_min_std: 0.57`, aplicado sobre canales angulares (`right_joint_1/2/4/5/6/7.pos`) para evitar que la normalización amplíe canales de baja varianza. La procedencia de datos, código (`4u-79/openamrobot-embodied-ai` @ `feat/ag06-s17-norm-min-std-floor`) y manifiestos se publica con SHA-256, incluida la política C10 (`gym-dummy-run/mujoco-sim/grocery-pick-lift/d3aa523a9011`).

## Capacidades

- Predicción de chunks de acciones para control robótico (manipulación de un brazo derecho con 7 canales de pose y acciones asociadas).
- Imitación supervisada de políticas a partir de demostraciones; no es un generador de texto, código ni contenido simbólico.
- Salida multi-canal de acciones normalizadas; soporte de `query_stride=1`, `temporal_agg=true` y `temporal_agg_k=0.01` como inferencia de evaluación adoptada.
- Verificación reproducible mediante SHA-256 de pesos, dataset y manifiestos (`normalization_stats.json`, `c10_policy.json`, `input_manifest`).
- No incluye visión generativa, tool calling, agentes de texto, capacidades multilingües ni modos de razonamiento extended thinking.

## Casos de uso

- Evaluación comparativa de políticas de imitación para manipulación robótica: usar `act_policy_best.pt` como referencia frente a `s17-full` para medir el efecto aislado del cambio `norm_min_std` sobre el error L1 físico en validación (0.1011° en la época 5).
- Replicación de experimentos controlados de un solo factor: dado que `normalization_stats.json` y otros artefactos están publicados con SHA-256, un laboratorio puede reproducir exactamente el pipeline de entrenamiento y verificar la igualdad byte a byte.
- Investigación sobre normalización de canales en robótica: el modelo documenta cómo los suelos angulares afectan a 6 canales concretos y pueden auditarse de forma aislada.
- Punto de partida para reentrenamientos sobre el dataset `openamrobot-ag04-s17`: se pueden reanudar snapshots intermedios (`step_checkpoints/act_policy_step_*.pt`) para ajuste fino con configuraciones alternativas.
- Evaluación en simulación MuJoCo sobre la política C10 `grocery-pick-lift`, antes de llevar el modelo a hardware real, siempre que el autor confirme el estado `NOT_VERIFIED_PHYSICAL`.
- Docencia en sistemas de aprendizaje por imitación: los artefactos y métricas por época permiten ilustrar el efecto de `kl_w` creciente y la selección por EMA frente a pesos brutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Los datos disponibles son métricas de entrenamiento y validación de la política:

| Epoca | Paso | Train loss | Train L1 fisico (°) | Val prior L1 norm | Val prior L1 fisico (°) | LR | kl_w |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 15.136 | 0,2204 | 0,4760 | 0,0277 | 0,3501 | 9,11e-5 | 2,0 |
| 2 | 30.272 | 0,0418 | 0,1946 | 0,0208 | 0,2600 | 6,74e-5 | 4,0 |
| 3 | 45.408 | 0,0542 | 0,1449 | 0,0134 | 0,1630 | 3,80e-5 | 6,0 |
| 4 | 60.544 | 0,1002 | 0,1138 | 0,0098 | 0,1190 | 1,41e-5 | 8,0 |
| 5 | 75.680 | 0,0468 | 0,0985 | 0,0084 | 0,1011 | 5,00e-6 | 10,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,2 GB, lo que da una cota superior razonable para el estado completo en memoria en FP32.
- GPU recomendadas: no disponible. No se publica un hardware de referencia; la evaluación Step A se ejecutó en CPU de Mac (mediana de 56 ms / p95 de 60 ms frente a los 33 ms a 30 Hz declarados).
- Compatibilidad con GPU de consumo: no confirmada. Con 2,2 GB de artefactos el modelo es manejable en GPU de consumo, pero el autor no lo certifique.
- Despliegue: no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas ACT en `.pt`). Requiere cargar `act_policy_best.pt` en el código de `4u-79/openamrobot-embodied-ai`.
- Latencia y throughput: Step A reporta 56 ms de mediana y 60 ms de p95 en CPU de Mac; el límite de tiempo de paso registrado en `model_card.json` es de 33 ms a 30 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openamrobot-ag06-s17-normfloor` (este) | no disponible | no aplica | Val L1 fisico 0,1011° (epoca 5) | no disponible | Hugging Face, 4u-79 |
| `openamrobot-ag06-s17-full` | no disponible | no aplica | C10 Gate SHA-256 idéntico al de este modelo (`a26ab9e6...`) | no disponible | Hugging Face, 4u-79 |
| `openamrobot-ag06-act-s11` (archivo S15 congelado) | no disponible | no aplica | no disponible | no disponible | Hugging Face, 4u-79 |
| `openamrobot-ag06-s17-pilot` | no disponible | no aplica | no disponible | no disponible | Hugging Face, 4u-79 |

La comparación directa con modelos de la misma categoría fuera del proyecto no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Estado de gobernanza explícito: `NOT_VERIFIED_PHYSICAL` y `production_acceptance: NOT_VERIFIED`. No hay episodios de validación cerrada ni test de 100 semillas (D12); pendiente de la regla de selección S17-5 y de la asignación de máquina (Issue #24, fase 7 S17-4b).
- La política C10 usada en la puerta de calidad es `grocery-pick-lift/d3aa523a9011`, descrita como umbrales provisionales sin revisar, idénticos a AG04.
- Verificaciones eximidas: `C10_CALIBRATION (not_measured)` y `C10_REAL_EPISODE (synthetic)`. El autor no las ha medido.
- Licencia no publicada: no existe autorización explícita de uso comercial; cualquier explotación en producción requiere consulta previa al autor.
- Sesgos conocidos y riesgo de alucinación: no disponible (no es un modelo generativo de texto). Los fallos previsibles son de precisión física en canales de acción del brazo derecho.
- Limitaciones de contexto e idioma: no aplican en el sentido habitual; la política está condicionada a observaciones y no admite entradas textuales ni multilingües.
- No se incluyen en este repo `act_policy_resume_latest.pt`, `train.log` ni `c10_gate_evidence.*`, lo que limita la auditoría de extremo a extremo.
- Cualquier uso en hardware real debe pasar antes por validación en bucle cerrado y por revisión de la política de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/4u-79/openamrobot-ag06-s17-normfloor
- Código de entrenamiento: https://huggingface.co/4u-79/openamrobot-embodied-ai (rama `feat/ag06-s17-norm-min-std-floor`, commit `cf74d0882ac71a44e0dcf30704ce348f252cf00d`)
- Dataset: https://huggingface.co/datasets/manasreddyarumalla/openamrobot-ag04-s17 (commit `84d9154edd0458c195af372ab2e22d4e43ff7c16`)
- Repositorios relacionados: `https://huggingface.co/4u-79/openamrobot-ag06-s17-full`, `https://huggingface.co/4u-79/openamrobot-ag06-s17-pilot`, `https://huggingface.co/4u-79/openamrobot-ag06-act-s11`
