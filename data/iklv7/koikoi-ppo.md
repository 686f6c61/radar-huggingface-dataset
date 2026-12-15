# IKLv7/koikoi-ppo

## Resumen

`koikoi-ppo` es un conjunto de agentes de refuerzo (reinforcement learning) para el juego de cartas japonés Hanafuda en su variante Koi-Koi, desarrollado por el usuario IKLv7 y publicado en Hugging Face con licencia MIT. El modelo no es un modelo de lenguaje: es un agente de decision entrenado con PPO (Proximal Policy Optimization) mediante self-play para el entorno `koikoi-env`, un juego de informacion imperfecta con 50 acciones posibles y observaciones de 315 dimensiones en `float32`.

El repositorio incluye tres variantes de pesos en formato `.npz` (NumPy): `ppo-v1-strong` (arquitectura Transformer), `ppo-v1-medium` (MLP) y `ppo-v1-weak` (MLP). La variante `strong` alcanza un 76,1% de victorias contra un oponente greedy y un 99,5% contra uno aleatorio en 4.000 partidas de 12 rondas, con una diferencia media de +26,7 y +116,8 puntos respectivamente.

Su relevancia practica radica en que la inferencia funciona exclusivamente con NumPy, sin necesidad de PyTorch ni GPU, lo que permite ejecutar el agente en entornos muy ligeros. El tamano del repositorio es de 0,0 GB, coherente con pesos de red pequenos para un juego de cartas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante strong); MLP (variantes medium y weak) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observacion es un vector `float32[315]`) |
| Tipos de cuantizacion | no disponible (pesos en `.npz` de NumPy, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) |

## Arquitectura y entrenamiento

El agente se entrena con PPO en regimen de self-play sobre el entorno `koikoi-env` (version 1.0.0). La variante `strong` emplea una arquitectura Transformer, mientras que `medium` y `weak` usan perceptrones multicapa (MLP). La entrada es la observacion del entorno `float32[315]` (`OBS_VERSION = 1`) y la salida son logits sobre 50 acciones junto con una estimacion de valor, lo que corresponde a una cabeza de politica y una cabeza de valor propias de PPO.

El entrenamiento se realizo bajo la configuracion de reglas por defecto del entorno (`RuleConfig()`); si se usa con otras reglas, el sistema emite un aviso. Los hiperparametros de entrenamiento estan registrados en el campo `meta` de cada fichero de pesos, aunque no se detallan en la model card. El autor indica que los ficheros `ppo-v1-*` no se modificaran en el futuro. Como dato adicional, el autor entren6 durante una hora dos agentes disenados para explotar a `strong` y ninguno consiguio vencerle en el computo global, lo que sugiere cierta robustez frente a estrategias adversariales especificas.

## Capacidades

- Juego de Hanafuda Koi-Koi en regimen de informacion imperfecta, con 50 acciones discretas y observaciones de 315 dimensiones.
- Seleccion de accion mediante politica entrenada con PPO y self-play.
- Estimacion de valor de estado (cabeza de valor) para apoyar el entrenamiento o el analisis.
- Tres niveles de fuerza: `strong` (Transformer), `medium` (MLP) y `weak` (MLP), utiles como oponentes de dificultad variable.
- Inferencia en NumPy puro, sin dependencias de PyTorch ni de GPU.
- No soporta tool calling, agentes multi-paso, capacidades multilingues, vision ni audio, ya que no es un modelo de lenguaje.

## Casos de uso

- Oponente para entrenar agentes propios en `koikoi-env`: `ppo-v1-strong` sirve como rival de referencia al 76,1% de victorias contra greedy, lo que permite medir la mejora de un agente nuevo frente a un baseline no trivial.
- Curriculum de dificultad en investigacion de RL: usar `weak`, `medium` y `strong` en secuencia para estudiar como escala el aprendizaje al aumentar la calidad del oponente.
- Evaluacion de algoritmos de RL en juegos de informacion imperfecta: el entorno y los agentes permiten comparar PPO frente a otras familias (DQN, CFR, MCTS) con una metrica de victorias y diferencia de puntos documentada.
- Demostraciones y prototipos de juego en navegador o en entornos sin GPU: al requerir solo NumPy, el agente puede embeberse en aplicaciones ligeras o en servidores sin aceleracion.
- Analisis de estrategia en Koi-Koi: la cabeza de valor permite inspeccionar la evaluacion del estado y estudiar decisiones en posiciones concretas.
- Benchmarking de robustez adversarial: el resultado del autor (dos agentes explotadores no lograron superar a `strong`) ofrece un punto de partida para estudiar la resistencia de politicas self-play frente a oponentes disenados especificamente.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (12 rondas por partida, 4.000 partidas, asientos alternados, semillas 0 a 3999; la tasa de victoria se mide desde el lado del modelo y el parentesis indica la diferencia media de puntos por partida):

| Modelo | Arquitectura | Vs greedy | Vs random |
|---|---|---|---|
| `ppo-v1-strong.npz` | Transformer | 76,1% (+26,7) | 99,5% (+116,8) |
| `ppo-v1-medium.npz` | MLP | 49,2% (+0,2) | 96,9% (+82,6) |
| `ppo-v1-weak.npz` | MLP | 25,1% (−19,6) | 89,7% (+54,7) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros agentes de RL o a jugadores humanos) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con NumPy; no requiere GPU ni PyTorch.
- VRAM estimada: no aplica (ejecucion en CPU); el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponible; no es necesario acelerador.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: paquete `koikoi-env` (instalacion via `pip install git+https://github.com/IK-Lv7/koikoi-env@v1.0.0`) o descarga directa de los `.npz` con `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Como referencia interna del propio repositorio:

| Variante | Arquitectura | Vs greedy | Vs random | Licencia |
|---|---|---|---|---|
| `ppo-v1-strong` | Transformer | 76,1% (+26,7) | 99,5% (+116,8) | MIT |
| `ppo-v1-medium` | MLP | 49,2% (+0,2) | 96,9% (+82,6) | MIT |
| `ppo-v1-weak` | MLP | 25,1% (−19,6) | 89,7% (+54,7) | MIT |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas generales; su dominio se limita a Koi-Koi en `koikoi-env`.
- Entrenado con la configuracion de reglas por defecto (`RuleConfig()`); usarlo con otras reglas provoca un aviso y el comportamiento puede degradarse.
- Depende de la version del entorno: la observacion asume `OBS_VERSION = 1` y un vector de 315 dimensiones; cambios en la version de `koikoi-env` pueden romper la compatibilidad.
- Sesgos conocidos: no documentados; al ser un agente self-play, su politica refleja las limitaciones del propio entorno y del regimen de entrenamiento.
- Riesgo de explotacion: el autor solo verifico que dos agentes explotadores entrenados durante una hora no superaron a `strong`; no hay garantia frente a estrategias adversariales mas elaboradas.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: no hay informacion sobre latencia, estabilidad numerica ni comportamiento en entornos concurrentes; los ficheros `ppo-v1-*` se declaran inmutables, lo que fija la version pero impide mejoras incrementales sobre esos nombres.

## Enlaces

- Hugging Face: https://huggingface.co/IKLv7/koikoi-ppo
- Entorno `koikoi-env`: https://github.com/IK-Lv7/koikoi-env
- Version del entorno usada: https://github.com/IK-Lv7/koikoi-env/tree/v1.0.0
