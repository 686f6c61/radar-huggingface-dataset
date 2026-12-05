# Jason4715/58-attune-level-4

## Resumen

`58-attune-level-4` es un repositorio de trabajo publicado en Hugging Face por el usuario Jason4715 que documenta un intento de competir en el subnet 58 (Attune) de la red descentralizada Bittensor. No se trata de un modelo fundacional de lenguaje, sino de un snapshot completo de un pipeline de investigación en robótica: incluye código, scripts, logs, notas de sesión y los pesos entrenados de varias políticas de difusión para control robótico. El objetivo del autor es arrebatar la corona del mecanismo *king of the hill* del subnet, donde un validador enfrenta al modelo retador contra el rey vigente en 240 unidades de simulación (16 tareas RoboTwin por 15 escenas).

El modelo en sí es una política de difusión con arquitectura `vector_v1.1` de 781 millones de parámetros, distribuida en 753 tensores en fp32. Se entrena mediante aprendizaje por refuerzo (PPO con ventajas GRPO y DDIM estocástico) sobre rollouts grabados del modelo rey, combinando imitación y optimización de política. El repositorio ocupa 18,8 GB e incluye los checkpoints finales de varias ejecuciones (`n1R_s3`, `rlk5C`, `n1R`, `n1C`, `n1Rsoupall`, `n1Csoup13`) junto con sus hashes SHA256.

La relevancia de esta ficha es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de competición en un entorno muy específico (robótica simulada, benchmark RoboTwin, subnet Bittensor SN58). Su valor para desarrolladores e investigadores radica en la documentación del proceso de entrenamiento y en las lecciones aprendidas sobre RL aplicado a políticas de difusión, más que en su uso directo como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `vector_v1.1` (política de difusión, U-Net, definida en `vector-orchestrator/packages/vector-runtime/src/vector_runtime/net.py`) |
| Parametros totales | 781M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = observaciones robóticas) |
| Tipos de cuantizacion | no disponible (pesos en fp32, 753 tensores) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una política de difusión `vector_v1.1` con un U-Net de 781M parámetros y 753 tensores en fp32. El entrenamiento parte del modelo rey vigente (`magicvec/vector-mine3`) y aplica PPO con ventajas calculadas por GRPO sobre rollouts grabados con DDIM estocástico (eta 1), con clipping de 0,1, learning rate 3e-6, 3 épocas, KL de 0,3 y EMA de 0,99 sobre el U-Net. La receta `n1R_s3` continúa desde `rlk5C` durante una época adicional sobre todos los datos disponibles (rollouts del rey más rollouts de escenas nuevas generados por `rlk5C`), con semilla 3.

El autor documenta varias conclusiones técnicas relevantes: la autoimitación y el SFT sobre los propios aciertos del rey no superan al rey; el RL aporta entre +1 y +2,5 puntos fuera de muestra; y alrededor de 35 configuraciones de entrenamiento distintas caen sobre una misma línea de retención con cov ≈ 0,41 × KL, lo que sugiere que la dirección del aprendizaje viene de los datos y no de los hiperparámetros. También advierte del sesgo de selección (*winner's curse*) al cribar muchos candidatos sobre un mismo pool, y recomienda confirmar en duelos no vistos.

## Capacidades

- Generación de trayectorias de control robótico en entornos simulados RoboTwin (16 tareas × 15 escenas).
- Política de difusión para acción motora continua, entrenada por RL sobre rollouts.
- Evaluación local reproducible mediante un juez fiel en RTX 3090 (con denoiser OIDN).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión general ni audio.
- Incluye scripts de evaluación (`run_eval.py`), comparación pareada (`paired.py`), verificación G8 (`g8_check.py`) y envío al subnet (`submit/`).

## Casos de uso

- Investigación en RL para políticas de difusión: el repositorio documenta la receta completa (PPO + GRPO + DDIM estocástico) y permite reproducir el entrenamiento sobre un rey concreto, útil para estudiar cómo se comporta el KL frente a la retención fuera de muestra.
- Competición en Bittensor SN58: un minero puede usar los checkpoints y scripts como base para preparar un envío al *king of the hill*, respetando la regla de un único envío por UID.
- Replicación de un juez local fiel: el autor demuestra que una RTX 3090 con OIDN reproduce al validador con diferencias de entre -0,6 y +4,6 puntos según el duelo, lo que sirve para montar un pipeline de evaluación propio antes de gastar la única oportunidad de envío.
- Estudio de autoimitación vs RL: los resultados negativos de las ejecuciones `sp*`, `dpo*`, `expo*` y `fx*` son un caso práctico para investigadores que evalúan si el SFT sobre éxitos del profesor supera al profesor.
- Análisis de *winner's curse* en cribado de candidatos: la comparación entre el proxy de validación (`val_cov`/`val_kl`) y los duelos pareados reales es un ejemplo metodológico para diseñar protocolos de selección de modelos.
- Auditoría de hardware para simulación: las notas sobre RTX 5090 (Blackwell) sobreestimando ~5 puntos sin OIDN son una referencia para quien monte granjas de evaluación en GPUs recientes.

## Benchmarks y rendimiento

El autor publica resultados de duelos pareados contra el rey en la RTX 3090 (mismas unidades, ± error estándar pareado):

| Modelo | a55ec81e | 2583c425 | fea881e0 | 004bac5d | Media |
|---|---|---|---|---|---|
| n1R_s3 (líder) | +4,76 ± 1,96 | +5,26 ± 2,38 (*) | en curso | en cola | ~+5,0 ± 1,5 (2 duelos) |
| rlk5C | 0,0 ± 2,0 | +6,14 ± 2,81 | +1,75 ± 2,40 | -1,76 ± 2,41 | ~+1,5 ± 1,2 |

(*) `n1R_s3` se seleccionó sobre una pantalla del duelo 2583c425, por lo que ese duelo no es independiente; a55ec81e es la prueba limpia.

Reproducibilidad del juez local frente al validador:

| Duelo | Rey local | Rey validador | Diferencia | Mismo resultado por unidad |
|---|---|---|---|---|
| a55ec81e | 86,2 | 86,7 | -0,6 | 84 % |
| fea881e0 | 85,0 | 85,0 | 0,0 | 81 % |
| 004bac5d | 86,8 | 86,5 | +0,3 | 83 % |
| 2583c425 | 83,4 | 78,8 | +4,6 | 72 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 781M parámetros en fp32, lo que supone aproximadamente 3,1 GB solo en pesos, más overhead del runtime y del simulador.
- GPU recomendadas: RTX 3090 (validada como juez fiel), RTX 5090 (desaconsejada por sobreestimar ~5 puntos sin OIDN).
- Cabe en GPU de consumo: sí, en RTX 3090 y presumiblemente en GPUs con ≥8 GB, aunque el cuello de botella real es el simulador RoboTwin, no el modelo.
- Opciones de despliegue: el repositorio usa scripts propios (`scripts/run_eval.py`, `scripts/b3_judge.sh`, `scripts/paired.py`) sobre el runtime `vector-runtime`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 58-attune-level-4 (n1R_s3) | 781M | no aplica | ~+5,0 ± 1,5 vs rey en 2 duelos | other | Hugging Face (repo de trabajo) |
| magicvec/vector-mine3 (rey) | 781M | no aplica | referencia (86,7 / 85,0 / 86,5 / 78,8 según duelo) | no disponible | espejo en repo de reyes del subnet |
| rlk5C | 781M | no aplica | ~+1,5 ± 1,2 vs rey | other | incluido en este repo |
| rlk4A | 781M | no aplica | +0,83 vs rey (insuficiente, requería +3) | no disponible | repo `Jason4715/58-attune-vector-models` |

No se conocen otros modelos públicos comparables fuera del ecosistema SN58; la comparativa se limita a los candidatos del propio autor y al rey vigente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- El resultado depende críticamente del hardware de evaluación: GPUs Blackwell (RTX 5090) sobreestiman ~5 puntos si se renderiza sin OIDN.
- El proxy de validación interna (`val_cov`/`val_kl`) no permite ordenar modelos; solo los duelos pareados reales son fiables.
- Riesgo de *winner's curse*: seleccionar el mejor candidato sobre un pool infla su rendimiento aparente.
- La licencia es "other" y no se detallan términos; el uso comercial queda sin garantías explícitas.
- El repositorio incluye una sesión completa de Claude Code y rutas absolutas (`/root/bt/attune`), lo que puede exponer información operativa del autor.
- Las billeteras y claves de firma no están en el repositorio y el autor advierte explícitamente de no subirlas a hosts alquilados.
- Solo se permite un envío por UID registrado; un envío fallido consume la oportunidad.
- El estado del rey y de los duelos es una foto fija a 2026-11-19 y puede haber cambiado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jason4715/58-attune-level-4
- Repositorio de datos (privado, companion): `Jason4715/58-attune-level-4-data`
- Repositorio de modelos del autor: https://huggingface.co/Jason4715/58-attune-vector-models
- Modelo rey: `magicvec/vector-mine3`
- Bittensor: https://bittensor.com
- Subnet 58 (Attune): no disponible enlace directo en la información proporcionada
- RoboTwin: no disponible enlace directo en la información proporcionada
