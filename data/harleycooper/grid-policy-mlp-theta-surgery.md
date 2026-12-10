# HarleyCooper/grid-policy-mlp-theta-surgery

## Resumen

GridPolicyMLP es un conjunto de checkpoints de una politica MLP de pequeña escala entrenada con PPO para el entorno Atari Breakout, publicados por el autor HarleyCooper bajo el identificador `HarleyCooper/grid-policy-mlp-theta-surgery`. No se trata de un modelo de lenguaje: es una red neuronal de 17.253 parametros con arquitectura `500 → 32 → 32 → 5` y activacion `tanh`, editada mediante tecnicas de "cirugia en espacio de pesos" (weight-space editing) sin reentrenamiento por refuerzo.

El interes del artefacto reside en la metodologia, no en el modelo en si. El autor aplica un bucle de reparacion guiado por fallos observados en fase de vuelo (failure-driven repair), seguimiento de rescate forzado y preservacion mediante sonda KL sobre 3.000 estados, y compara distintas estrategias de edicion: cirugia de forma cerrada sobre capas `W2`/`W3`, edicion de todas las capas con un modelo llamado Theta-200M, transplante causal de `W1+b1` y edicion directa restringida a `W1+b1`. El mejor checkpoint reportado, `kimi_raw_adam_lr002.npz`, alcanza una media de 16.900 en 3.000 partidas frente a 8.910 del PPO original.

Los checkpoints se distribuyen como ficheros NumPy de aproximadamente 66 KB, sin dependencia de PyTorch, de Theta ni de conexion a internet en tiempo de ejecucion. Es relevante ahora como ejemplo reproducible de edicion de pesos post-entrenamiento en entornos de RL de bajo coste, con trazas por semilla y ablaciones publicadas de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con activacion `tanh`, capas `500 → 32 → 32 → 5` |
| Parametros totales | 17.253 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica RL sobre observaciones de Breakout) |
| Tipos de cuantizacion | no disponible (pesos almacenados como arrays NumPy) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy), aproximadamente 66 KB por checkpoint |

## Arquitectura y entrenamiento

La politica base es un perceptron multicapa de tres capas con activacion `tanh` que mapea una observacion de 500 dimensiones a 5 acciones discretas de Breakout. El entrenamiento original se realizo con PPO y se distribuye como `ppo_baseline.npz`. Sobre esa base, el autor aplica un proceso de edicion en espacio de pesos sin reentrenamiento por refuerzo: se identifican fallos en fase de vuelo (flight-phase failures), se construyen trayectorias de rescate forzado y se valida cada edicion con una sonda KL sobre 3.000 estados para limitar la divergencia respecto a la politica original.

Las variantes publicadas exploran distintas localizaciones de la edicion. `kimi_v4.npz` aplica una cirugia de forma cerrada sobre `W2` y `W3`; `kimi_theta_from_ppo.npz` edita todas las capas mediante un componente denominado Theta-200M; `kimi_theta_w1_transplant.npz` realiza un transplante causal de `W1+b1` desde la variante all-layer; `kimi_theta_w1_direct.npz` restringe la edicion directamente a `W1+b1`; y `kimi_raw_adam_lr002.npz` ejecuta el mismo bucle de fallos y KL en el espacio crudo de pesos con Adam y `lr=0.002`. El autor incluye una ablacion de intercambio causal de capas que sugiere que la capa `W1` concentra la mayor parte de la mejora. No se especifican en la informacion disponible el numero de tokens ni la composicion detallada del dataset de entrenamiento original.

## Capacidades

- Control de politica en Atari Breakout: selecciona entre 5 acciones discretas a partir de observaciones de 500 dimensiones.
- Reparacion dirigida por fallos: los checkpoints incorporan correcciones derivadas de fallos observados, no de reentrenamiento general.
- Preservacion de comportamiento: el bucle de sonda KL sobre 3.000 estados limita la divergencia respecto a la politica de referencia.
- Despliegue autonomo: inferencia con NumPy puro, sin PyTorch, sin Theta y sin conexion a internet.
- Reproducibilidad: trazas por semilla y ablaciones publicadas en un dataset asociado de 32.000 filas.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento extendido.

## Casos de uso

- Investigacion en edicion de pesos: usar los checkpoints como banco de pruebas reproducible para comparar estrategias de cirugia en espacio de pesos frente a reentrenamiento por refuerzo.
- Estudio de reparacion dirigida por fallos: analizar como el bucle de fallos observados y rescate forzado modifica la politica sin pasar por PPO.
- Evaluacion de preservacion KL: emplear la sonda de 3.000 estados como referencia metodologica para medir deriva de politica tras ediciones.
- Despliegue en entornos restringidos: ejecutar la politica en sistemas sin PyTorch ni acceso a red gracias al formato `.npz` de 66 KB.
- Docencia y divulgacion: ilustrar conceptos de RL, PPO y edicion post-entrenamiento con un modelo de 17.253 parametros facil de inspeccionar.
- Reproduccion de ablaciones: replicar la ablacion de intercambio causal de capas para verificar la hipotesis de concentracion de la mejora en `W1`.
- Benchmarking de metodos de edicion: comparar tecnicas de cirugia (forma cerrada, transplante, edicion directa, Adam crudo) sobre una misma politica base.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, media sobre 3.000 partidas de Breakout:

| Checkpoint | Metodo | Media 3.000 partidas | vs PPO (W / L / T) | `fresh_60k` |
|---|---|---:|---|---:|
| `ppo_baseline.npz` | PPO original | 8.910 | — | 9.149 |
| `kimi_v4.npz` | Cirugia cerrada `W2`/`W3` | 12.345 | +3.435 (773 / 44 / 2.183) | 12.667 |
| `kimi_theta_from_ppo.npz` | Theta-200M todas las capas | 12.676 | +3.767 (1.177 / 223 / 1.600) | 12.608 |
| `kimi_theta_w1_transplant.npz` | Transplante causal `W1+b1` | 13.684 | +4.775 (1.177 / 55 / 1.768) | 13.814 |
| `kimi_theta_w1_direct.npz` | Theta-200M sobre `W1+b1` | 15.747 | +6.837 (1.567 / 29 / 1.404) | 15.765 |
| `kimi_raw_adam_lr002.npz` | Fallos + KL en `W` crudo, `lr=0.002` | 16.900 | +7.991 (1.746 / 0 / 1.254) | 16.947 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa aproximadamente 66 KB en disco y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer y en entornos embebidos.
- Opciones de despliegue: inferencia directa con NumPy; existe un Space offline-capable en Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| GridPolicyMLP (este) | 17.253 | Breakout (PPO editado) | MIT | Hugging Face, `.npz` |
| PPO baseline del mismo autor | 17.253 | Breakout (PPO original) | MIT | Incluido en el repo |
| Alternativas externas de politica Breakout | no disponible | Breakout | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Dominio muy restringido: solo Atari Breakout con observaciones de 500 dimensiones y 5 acciones.
- Resultados reportados unicamente por el autor; no hay validacion independiente en la informacion disponible.
- Los benchmarks se limitan a partidas de Breakout; no hay metricas estandar comparables.
- Riesgo de sobreajuste a la sonda KL de 3.000 estados y al conjunto de fallos observados.
- El repo figura con 0 descargas y 0 likes, y tamano de 0.0 GB; la disponibilidad efectiva de los ficheros no esta confirmada.
- Licencia MIT permite uso comercial, pero el ambito de aplicacion practica del modelo es muy limitado.
- No se especifican sesgos, idiomas ni limitaciones de contexto por no aplicar a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/HarleyCooper/grid-policy-mlp-theta-surgery
- Dataset de trazas y ablaciones: https://huggingface.co/datasets/HarleyCooper/theta-kimi-surgery-traces
- Space offline-capable: https://huggingface.co/spaces/HarleyCooper/kimi-theta-offline-breakout
- Codigo y documentacion: https://github.com/HarleyCoops/FailureIsAllYouNeed/tree/theta-kimi-surgery
