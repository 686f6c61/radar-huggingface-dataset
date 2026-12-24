# Itereonox/titan-x1-ppo

## Resumen

Titan-X1 PPO es un conjunto de checkpoints de política entrenados desde cero con aprendizaje por refuerzo para el entorno `TitanX1Env`, un humanoide bípedo simulado en MuJoCo. Lo publica la organizacion Itereonox, con autoría atribuida a Udayan012, y su objetivo es la locomoción erguida emergente y la evitación de obstáculos mediante un LiDAR de pecho de 9 haces que induce desplazamiento lateral.

No es un modelo de lenguaje ni un modelo de fundación: es una política de control motor de tipo Actor-Critic con una MLP pequeña de 128 neuronas por capa y activación Tanh, entrenada con una implementación propia de PPO. Cada checkpoint pesa alrededor de 237 KB, por lo que el interés no está en el tamano sino en servir como referencia reproducible y punto de partida para experimentos de locomoción y evitación reactiva en simulación.

El repositorio se actualizó el 2026-12-19, tiene 0 descargas y 1 like, y se distribuye bajo licencia MIT. Su relevancia actual es limitada fuera del ámbito de la robótica simulada, pero resulta util para quienes quieren investigar PPO aplicado a control continuo sin depender de stacks propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActorCritic: MLP 128 → 128 con activación Tanh y RunningNorm con recorte de observaciones en `[-5, 5]` |
| Parametros totales | No disponible (peso de checkpoint ≈ 237 KB, coherente con una MLP de 128×128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entorno de control continuo, sin ventana textual) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precisión estándar) |
| Idiomas soportados | No aplica (modelo de control motor, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (diccionario PyTorch con claves `model`, `mean`, `var`, `iter`, `return`) |

## Arquitectura y entrenamiento

La política es una red Actor-Critic de dos capas ocultas de 128 unidades con activación Tanh, envuelta con normalización de observaciones (`RunningNorm`) y recorte a `[-5, 5]`. El entrenamiento se realiza con una implementación propia de PPO con `γ = 0.99`, `λ = 0.95`, `clip = 0.2` y coeficiente de entropía `0.0025`. Se usan 2048 pasos por iteración, 6 épocas PPO por iteración y minibatches de 256 muestras. El learning rate sigue un decaimiento lineal de `2.5e-4` a `5.0e-5` durante las primeras 2000 iteraciones y después se mantiene constante en `5.0e-5`.

El entorno, definido en `assets/titan_x1.xml`, combina tres módulos: `stand_env.py` para la postura erguida, `walk_module.py` con una frecuencia de marcha `gait_freq = 1.05 Hz` y `avoidance_module.py`, que incorpora un LiDAR de 9 haces en el pecho y cajas de obstáculo aleatorizadas. El entrenamiento se ejecutó íntegramente en CPU local durante aproximadamente 42 973 segundos (unas 11,9 horas), lo que da una idea clara del coste y de la escala del experimento.

Se publican tres checkpoints: `policy_iter_0200.pt` (iteración 200, ~409,6k pasos, fase temprana con primeros intentos de reacción al LiDAR), `best_policy.pt` (iteración 16 894, ~34,6M pasos, retorno máximo registrado de 8184,22) y `policy_iter_20000.pt` (iteración 20 000, 40,96M pasos, retorno 6720,21, checkpoint final estabilizado).

## Capacidades

- Control motor de un humanoide bípedo en MuJoCo orientado a locomoción erguida emergente.
- Evitación reactiva de obstáculos mediante un LiDAR de pecho de 9 haces, con comportamiento de desplazamiento lateral (strafe).
- Marcha rítmica parametrizada (`gait_freq = 1.05 Hz`) integrada en el módulo de locomoción.
- Despliegue como política determinista o estocástica en entornos MuJoCo personalizados, siempre que se respete el espacio de observación y acción de `TitanX1Env`.
- No dispone de generación de texto, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en locomoción bípeda: sirve como línea base reproducible de PPO desde cero para comparar frente a otras implementaciones (SB3, rl_games) en el mismo entorno MuJoCo.
- Estudio de evitación reactiva con LiDAR: el módulo de 9 haces y las cajas aleatorizadas permiten analizar cómo emerge el strafe sin recompensas de dirección explícitas.
- Reentrenamiento en entornos propios: los checkpoints pueden insertarse en salas MuJoCo personalizadas con obstáculos distintos para medir transferencia de la política.
- Docencia y formación en RL: el tamaño reducido de los pesos (~237 KB) y los scripts de evaluación permiten ejecutar experimentos completos en portátiles sin GPU.
- Currículo de entrenamiento: los tres checkpoints en distintos niveles de iteración (200, 16 894, 20 000) sirven para estudiar la progresión del retorno (de intentos iniciales a 8184,22) y diagnosticar inestabilidad de PPO.
- Reproducción de infraestructura de entrenamiento en CPU: al haberse entrenado ~11,9 horas en CPU local, es un caso práctico para benchmarking de PPO sin aceleradores.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados son los retornos registrados por checkpoint, no comparables con benchmarks de ML estándar (MMLU, HumanEval, GSM8K, etc.) porque se trata de una política de control motor.

| Checkpoint | Iteración | Pasos (aprox.) | Retorno registrado | Tamano |
|---|---:|---:|---:|---:|
| `policy_iter_0200.pt` | 200 | ~409,6k | No disponible | ~237 KB |
| `best_policy.pt` | 16 894 | ~34,6M | 8184,22 | 236,5 KB |
| `policy_iter_20000.pt` | 20 000 | 40,96M | 6720,21 | 236,7 KB |

No se han publicado resultados de benchmarks estándar ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la política es una MLP de 128×128 con ~237 KB de pesos y puede ejecutarse en CPU.
- GPU recomendadas: ninguna imprescindible. Cualquier GPU consumer (GTX 1060 o superior) aceleraría la simulación MuJoCo, pero el entrenamiento original se realizó íntegramente en CPU local.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), asi como en equipos sin GPU dedicada.
- Opciones de despliegue: el repositorio incluye `eval.py` basado en PyTorch y MuJoCo; no se documentan integraciones con vLLM, llama.cpp, TGI ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El tiempo de entrenamiento reportado es ~11,9 horas (42 973 s) en CPU local para 20 000 iteraciones, 2048 pasos por iteración.

## Comparativa con modelos similares

No se han identificado políticas bípedas comparables en la información proporcionada. Como contexto, otras líneas base de locomoción bípeda en MuJoCo (por ejemplo, políticas de Humanoid/Gymnasium o entrenamientos con Stable Baselines3 PPO) utilizan MLPs de tamano similar, pero no se dispone de cifras verificadas para comparar retornos, contexto ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Titan-X1 PPO (`Itereonox/titan-x1-ppo`) | MLP 128→128 (~237 KB por checkpoint) | No aplica | Retorno 8184,22 en `best_policy.pt` | MIT | Hugging Face |
| Políticas PPO Humanoid (Gymnasium) | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (MuJoCo); no se documenta transferencia a hardware real ni robustez a perturbaciones fuera de distribución.
- El retorno del checkpoint final (`policy_iter_20000.pt`, 6720,21) es inferior al del mejor (`best_policy.pt`, 8184,22), lo que sugiere inestabilidad de PPO y hace recomendable usar el mejor checkpoint para evaluación.
- La política depende de la observación normalizada con `RunningNorm` y recorte `[-5, 5]`; reutilizarla fuera de `TitanX1Env` sin reentrenar puede degradar el comportamiento.
- Los pesos `.pt` incluyen `mean` y `var` de la normalización; ignorarlos al cargar el modelo produce resultados incorrectos.
- Licencia MIT: sin restricciones relevantes para uso comercial, pero sin garantías del autor.
- No hay datos sobre sesgos, alucinación o idiomas, al no ser un modelo de lenguaje.
- Tamaño de repo reportado: 0,0 GB (los pesos reales son ~237 KB por checkpoint); no confundir con la ausencia de ficheros.
- 0 descargas y 1 like en el momento de la consulta: no existe validación comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Itereonox/titan-x1-ppo
- Autor: https://huggingface.co/Udayan012
- Organizacion: https://huggingface.co/Itereonox
- Codigo y registro de investigación: https://github.com/Udayan-123/atlas-lite-humanoid
- Demo (vídeo comparativo): https://huggingface.co/Itereonox/titan-x1-ppo/resolve/main/videos/comparison_sheet.mp4
