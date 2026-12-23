# MikeG578/q-FrozenLake-v1-4x4-noSlippery

## Resumen

`MikeG578/q-FrozenLake-v1-4x4-noSlippery` es un agente de aprendizaje por refuerzo entrenado con Q-Learning para resolver el entorno `FrozenLake-v1` de Gymnasium en su variante 4x4 sin deslizamiento (`is_slippery=False`). Lo publica el usuario MikeG578 en Hugging Face como parte del ecosistema de modelos entrenados con la librería `rl-zoo`/`stable-baselines3`, que exporta agentes tabulares y de política neuronal con el formato estándar `load_from_hub`.

No es un modelo de lenguaje ni una red neuronal profunda: es una tabla Q serializada en un fichero `q-learning.pkl` que asigna valores de acción a cada par estado-acción del tablero. Su relevancia es práctica y docente: sirve como referencia mínima reproducible para validar pipelines de RL, comparar algoritmos tabulares y demostrar el flujo de carga desde el Hub en entornos deterministas.

El entorno tiene 16 estados (4x4) y 4 acciones (izquierda, abajo, derecha, arriba). Al ser `no_slippery`, las transiciones son deterministas y el agente alcanza recompensa media de 1.00, es decir, resuelve la tarea de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-acción, sin red neuronal) |
| Parametros totales | 16 estados x 4 acciones = 64 entradas Q (tabla tabular); no disponible como recuento de parámetros de red |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de 16 estados discretos) |
| Tipos de cuantizacion | no aplica (tabla de valores en punto flotante serializada en pickle) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python con la tabla Q y metadatos del entorno) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clásico, un algoritmo de diferencias temporales off-policy que actualiza la tabla Q mediante la regla de Bellman con tasa de aprendizaje y factor de descuento configurables. No hay red neuronal, ni fases de preentrenamiento, ni RLHF/DPO: el entrenamiento consiste en episodios de interacción con `FrozenLake-v1` hasta converger.

El entorno `FrozenLake-v1` con `is_slippery=False` es un MDP determinista de 16 estados, 4 acciones, recompensa +1 al alcanzar la casilla objetivo y 0 en el resto. La política resultante es una tabla Q de 16x4 valores que, tras la convergencia, permite seguir el camino óptimo desde el estado inicial hasta el objetivo. La model card no detalla hiperparámetros (alpha, gamma, epsilon, número de episodios), por lo que no se dispone de esa información.

## Capacidades

- Resolución del entorno `FrozenLake-v1` 4x4 en modo determinista (`is_slippery=False`).
- Política greedy derivada de la tabla Q para seleccionar acciones en cada estado.
- Carga directa desde el Hub mediante `load_from_hub` de `rl-zoo`/`stable-baselines3`.
- Compatible con el bucle estándar de Gymnasium (`gym.make(model["env_id"])`).
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es un agente tabular de un único entorno discreto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: ejemplo mínimo y reproducible para explicar Q-Learning tabular, diferencias temporales y convergencia en un MDP determinista de 16 estados.
- Validación de pipelines de RL: comprobar que la instalación de `gymnasium`, `rl-zoo` y `stable-baselines3` carga correctamente un agente desde el Hub y ejecuta episodios sin errores.
- Benchmark de referencia para agentes tabulares: comparar Q-Learning con SARSA, Monte Carlo o policy iteration sobre el mismo entorno con recompensa media como métrica.
- Pruebas de integración en infraestructura de MLOps: verificar flujos de descarga, versionado y carga de artefactos pickle en un registro de modelos.
- Base para experimentos de generalización: reentrenar o adaptar el agente a variantes del entorno (por ejemplo, `is_slippery=True` o tableros mayores) y comparar curvas de aprendizaje.
- Evaluación de robustez de políticas: analizar cómo se degrada la política greedy al introducir estocasticidad en las transiciones, partiendo de una política óptima determinista.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / entorno | Valor |
|---|---|---|
| mean_reward | FrozenLake-v1-4x4-no_slippery | 1.00 +/- 0.00 |

La recompensa media de 1.00 con desviación 0.00 indica que el agente alcanza el objetivo en todos los episodios evaluados, lo cual es consistente con un entorno determinista y una política convergida. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB. El agente es una tabla de 64 valores en punto flotante; no requiere GPU.
- GPU recomendadas: ninguna. Funciona íntegramente en CPU.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos sin acelerador.
- Opciones de despliegue: Python con `gymnasium` y `rl-zoo` (o `stable-baselines3`) para cargar el fichero `q-learning.pkl`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; al tratarse de una consulta a una tabla, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|---|
| MikeG578/q-FrozenLake-v1-4x4-noSlippery | Q-Learning tabular | FrozenLake-v1 4x4 no slippery | Tabla 16x4 | no aplica | mean_reward 1.00 | no disponible |
| Agentes Q-Learning de rl-zoo para FrozenLake-v1 slippery | Q-Learning tabular | FrozenLake-v1 4x4 slippery | Tabla 16x4 | no aplica | no disponible | no disponible |
| Agentes PPO/A2C de rl-zoo para FrozenLake-v1 | Policy gradient con red MLP | FrozenLake-v1 4x4 | Red pequeña | no aplica | no disponible | no disponible |

La comparativa se limita a alternativas del mismo ecosistema `rl-zoo`, ya que no existen modelos de lenguaje comparables para esta tarea. La ventaja del agente Q-Learning tabular es su determinismo, tamaño mínimo y facilidad de inspección; su limitación es que no generaliza fuera del entorno exacto para el que fue entrenado.

## Limitaciones y advertencias

- Específico del entorno: la tabla Q solo es válida para `FrozenLake-v1` 4x4 con `is_slippery=False`; no funciona en tableros mayores ni con transiciones estocásticas.
- Sin licencia declarada: no se especifica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin marco legal claro y conviene contactar con el autor antes de reutilizarlo.
- Formato pickle: el fichero `q-learning.pkl` es un pickle de Python, con el riesgo de seguridad asociado a deserializar pickles de origen no verificado; conviene cargarlo en un entorno aislado.
- Sin verificación de benchmarks: los resultados de `mean_reward` están marcados como `verified: false` en el model-index.
- Sin documentación de hiperparámetros: no se detallan alpha, gamma, epsilon ni número de episodios, lo que dificulta reproducir el entrenamiento.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.
- Repositorio de 0.0 GB y sin descargas ni likes: el artefacto es mínimo y no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/MikeG578/q-FrozenLake-v1-4x4-noSlippery
- Documentación de Gymnasium FrozenLake: https://gymnasium.farama.org/environments/toy_text/frozen_lake/
- Repositorio de rl-zoo (stable-baselines3): https://github.com/DLR-RM/rl-baselines3-zoo
- Repositorio de stable-baselines3: https://github.com/DLR-RM/stable-baselines3
