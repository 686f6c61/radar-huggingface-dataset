# heobrain/connectailab-rl-heobrain-v1-link01

## Resumen

LINK-01 es un modelo de decisión para robótica entrenado con aprendizaje por refuerzo (PPO) que resuelve la tarea de esquivar obstáculos (`avoid_obstacles`) en un simulador 2D/3D. Lo desarrolla el autor `heobrain` en el marco del proyecto CONNECT AI LAB / AI CITY BUILDERS, y se publica como un artefacto de política ligera: un perceptrón de tres capas (21 → 64 → 64 → 5, activación tanh) serializado en un fichero `brain.json` que se carga con la librería `numpy` y el paquete `connect-tycoon`.

El modelo no es un LLM ni un transformer: es una política de control discreta que, cada 0,5 segundos, elige entre cinco acciones (avanzar, girar a la izquierda, girar a la derecha, rotar en el sitio a la izquierda, rotar en el sitio a la derecha). La locomoción del robot la resuelve un módulo aparte (una red MLP de imitación sobre un CPG, fija y no entrenada con PPO); este repositorio contiene únicamente el "cerebro de decisión".

Su relevancia es educativa y experimental: demuestra un flujo completo de entrenamiento por refuerzo en navegador (web learner), con un contrato de observaciones y acciones bien definido, y reporta una tasa de éxito del 90 % en 20 episodios de prueba con semillas 91001–91020 sobre cursos aleatorios. Está pensado como material didáctico reproducible, no como componente de producción robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) 21 → 64 → 64 → 5, activación tanh; política de RL (PPO) |
| Parametros totales | 21·64 + 64 + 64·64 + 64 + 64·5 + 5 = 6.021 (aprox., según la topología declarada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de decisión de 5 acciones previas (observaciones 17–21) |
| Tipos de cuantizacion | No disponible (pesos en JSON, sin cuantización declarada) |
| Idiomas soportados | Coreano (ko); el modelo no procesa lenguaje, la etiqueta se refiere a la documentación |
| Licencia | Apache 2.0 |
| Formato de pesos | `brain.json` (JSON serializado, cargado con numpy) |

## Arquitectura y entrenamiento

La política es un MLP de dos capas ocultas de 64 unidades con tanh, que mapea un vector de 21 observaciones a 5 logits de acción. Las observaciones combinan información de objetivo (distancia, seno y coseno de la dirección), 11 sensores de distancia distribuidos entre -100° y +100° en pasos de 20°, velocidad frontal, velocidad de giro y las cinco acciones previas (historial de decisión). El entrenamiento se realizó con PPO usando la configuración de Stable-Baselines3: 30 actualizaciones, 61.440 decisiones, learning rate 0,0003, γ = 0,97, GAE λ = 0,95, coeficiente de entropía 0,01, clip 0,2, 8 entornos paralelos, semilla 676 y un tiempo total de 1.292 segundos.

La función de recompensa es explícita y ponderada: progreso +5, alcance del objetivo +10, colisión -2, penalización temporal -0,05 por paso, caída -10 y salida del área -5. El entrenamiento se ejecutó sobre cursos aleatorios (`trained_on: random`), lo que explica la generalización reportada. La curva de validación muestra una progresión de 0 % a 6.144 decisiones, 75 % a 12.288, 100 % desde 18.432 (con una caída puntual al 75 % en 30.720) y 100 % sostenido hasta 61.440. No se emplearon técnicas como RLHF, DPO ni decodificación especulativa; es RL clásico sobre simulación.

## Capacidades

- Toma de decisiones discreta en navegación reactiva: selecciona una de cinco acciones cada 0,5 s a partir de 21 observaciones.
- Evasión de obstáculos en entornos simulados con sensores de distancia de corto alcance (11 haces entre -100° y +100°).
- Persecución de objetivo: codifica distancia y dirección al objetivo mediante seno y coseno.
- Memoria corta de decisiones: incorpora las cinco acciones previas como parte del estado, lo que permite cierta coherencia temporal y evita oscilaciones.
- Generalización a cursos no vistos: entrenado en cursos aleatorios, evaluado con semillas independientes (91001–91020).
- Integración con el simulador web MuJoCo WASM 3.16.0 y con el paquete `connect-tycoon` para cargar el cerebro y ejecutar `brain.act(obs)`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el flujo completo (definir curso, entrenar con PPO en navegador, exportar `brain.json`, reevaluar) sirve como práctica guiada en cursos de RL, con métricas reproducibles y semillas fijas.
- Prototipado rápido de políticas de navegación: sirve como línea base para comparar algoritmos (PPO frente a SAC, DQN) en la misma tarea y contrato de observaciones.
- Validación de pipelines de simulación: al fijar un contrato (`link01-decision/avoid_obstacles/obs21-act5/walker51-14/v1`), permite comprobar la integridad de entornos MuJoCo WASM y de la carga de políticas en JSON.
- Investigación en robustez: la diferencia entre el 90 % en MuJoCo y el 100 % en la aproximación 2D del propio repositorio es un caso de estudio sobre el gap sim-to-sim y la fidelidad del simulador.
- Educación en robótica móvil: ilustra la separación entre locomoción (CPG + MLP de imitación) y decisión (PPO), un patrón habitual en arquitecturas jerárquicas de control.
- Demostraciones interactivas en web: el modelo se puede cargar en el robot web learner y ejecutar en el navegador, útil para talleres y vídeos divulgativos.
- Benchmarking de currículos: la curva de validación publicada permite estudiar el efecto del número de decisiones y de los cursos aleatorios sobre la tasa de éxito.

## Benchmarks y rendimiento

| Prueba | Métrica | Resultado | Semillas | Motor |
|---|---|---|---|---|
| Prueba oficial (20 episodios, cursos aleatorios) | Tasa de éxito | 90 % | 91001–91020 | mujoco-wasm 3.16.0 |
| Prueba oficial | Recompensa media | 20,97 | 91001–91020 | mujoco-wasm 3.16.0 |
| Reevaluación en curso `84f66054` (aproximación 2D) | Tasa de éxito | 100 % | 20 episodios | aproximación 2D propia |
| Reevaluación en curso `84f66054` (aproximación 2D) | Colisiones | 0 % | 20 episodios | aproximación 2D propia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM. La curva de aprendizaje de validación (0 %, 12 %, 75 %, 100 %, 100 %, 75 %, 100 %… hasta 61.440 decisiones) se detalla en la model card.

## Requisitos de hardware

- VRAM: prácticamente nula; el modelo son unos pocos miles de parámetros en JSON y se ejecuta en CPU.
- GPU: no requiere GPU. Funciona en cualquier CPU moderna; el cuello de botella es el simulador (MuJoCo WASM en navegador), no la política.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos embebidos tipo Raspberry Pi, siempre que se ejecute el simulador o el entorno real correspondiente.
- Despliegue: carga directa con `huggingface_hub.hf_hub_download` y `connect_tycoon.link01.brain.WorldBrain`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia: una inferencia es un producto matricial de 21×64 + 64×64 + 64×5, del orden de microsegundos en CPU; el coste real lo domina el paso de simulación (0,5 s por decisión en el bucle de control).
- Throughput: no disponible; depende del entorno de simulación y del bucle de control, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LINK-01 (este modelo) | MLP PPO para evasión de obstáculos | ~6.000 | 5 acciones previas | 90 % éxito en 20 episodios aleatorios | Apache 2.0 | Hugging Face + GitHub |
| Políticas PPO de Stable-Baselines3 (p. ej. `MlpPolicy` en MuJoCo) | MLP PPO genérico | Configurable | Configurable | Depende del entorno | MIT | PyPI / GitHub |
| Políticas de navegación en Habitat / iGibson | CNN/MLP con RL | Variables | Variables | Depende del benchmark | MIT / Apache 2.0 | Repos públicos |
| Modelos de decisión tipo Decision Transformer | Transformer causal | Millones | Decenas de pasos | Depende del dataset | MIT | Repos públicos |

No se dispone de una comparación numérica directa con alternativas en la misma tarea y contrato de observaciones; los datos anteriores son orientativos y no implican una evaluación conjunta.

## Limitaciones y advertencias

- Modelo educativo sobre simulador: la propia model card advierte que debe revalidarse en el robot y el espacio reales antes de cualquier uso físico.
- Sesgo de entrenamiento: entrenado en cursos aleatorios del simulador; puede degradarse en distribuciones de obstáculos, sensores o dinámicas distintas a las del simulador.
- Brecha sim-to-sim: el 90 % en MuJoCo WASM frente al 100 % en la aproximación 2D del repositorio indica que la fidelidad del simulador afecta a las métricas; no debe interpretarse el 100 % como rendimiento real.
- Horizonte de memoria muy corto: solo cinco acciones previas; no planifica a largo plazo ni mantiene mapas del entorno.
- Sin procesamiento de lenguaje: no entiende instrucciones, no soporta tool calling ni agentes multi-paso.
- Dependencia de la librería `connect-tycoon` y del contrato de observaciones exacto (21 valores en el orden especificado); cualquier cambio en el orden o la escala invalida la política.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; el modelo se distribuye "tal cual".
- Riesgo de sobreajuste al contrato `obs21-act5/walker51-14/v1`: no es portable a otros robots sin reentrenamiento.
- No hay datos publicados sobre sesgos demográficos ni de otro tipo, porque el modelo no procesa datos humanos; el riesgo relevante es de comportamiento (oscilaciones, bloqueos) en entornos no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/heobrain/connectailab-rl-heobrain-v1-link01
- Repositorio GitHub CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Simulador web CONNECT AI WORLD (robot lab): https://www.ezerai.xyz/robot-lab/world/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
