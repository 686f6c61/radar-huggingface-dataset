# hwihwalab/lunarlander-v3-d3qn

## Resumen

LunarLander-v3 D3QN es un agente de aprendizaje por refuerzo profundo entrenado para resolver el entorno Gymnasium Box2D `LunarLander-v3`, un simulador 2D de descenso y aterrizaje lunar con física de gravedad lunar y propulsores de gas frío. Lo desarrolla Hwihwa Lab, un laboratorio de investigación con sede en Corea del Sur, y se publica como baseline fundacional de su línea de estudio sobre aterrizaje invertido de vehículos (Tesla Roadster). No es un modelo de lenguaje: es una política de control entrenada con Dueling Double Deep Q-Network (D3QN) que mapea un vector de estado de 8 dimensiones a 4 acciones discretas.

El agente emplea una arquitectura de dos flujos separados (valor y ventaja) con capas densas de 128-128-64 neuronas y LayerNorm, actualizaciones Polyak del target con tau = 0.001, experience replay y una política de exploración epsilon-greedy con decaimiento de 1,0 a 0,05. El espacio de observación incluye posición, velocidades lineales, ángulo, velocidad angular y estado de ambos trenes de aterrizaje; el de acciones, inactividad, propulsor izquierdo, propulsor principal y propulsor derecho.

Su relevancia práctica es acotada pero clara: sirve como referencia reproducible y bien documentada de un agente D3QN que supera ampliamente el umbral de resolución del entorno (media de recompensa de 311,16 frente al umbral de 200), con un dashboard de telemetría en tiempo real a 50 Hz vía WebSocket y un Space interactivo a 60 FPS. Es útil para docencia, comparación de algoritmos value-based y como punto de partida para tareas de control con dinámica similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dueling Double Deep Q-Network (D3QN), red densa con flujos separados de valor y ventaja |
| Parametros totales | no disponible (red de 8 a 128 a 128 a 64 a 1 y a 4; orden de decenas de miles de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 8 dimensiones por paso; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas; pesos PyTorch) |
| Idiomas soportados | no aplica al modelo; documentacion en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de la libreria `pytorch`); repo de 0.0 GB |

## Arquitectura y entrenamiento

La red es un Q-network dueling con dos cabezas que comparten el estado de entrada de 8 dimensiones: un flujo de valor (8 a 128 a 128 a 64 a 1) y un flujo de ventaja (8 a 128 a 128 a 64 a 4), combinados para producir los Q-valores de las cuatro acciones discretas. Se aplica LayerNorm en las capas ocultas. El doble Q-learning desacopla la seleccion de accion de la evaluacion del target, y las actualizaciones Polyak con tau = 0.001 suavizan la red objetivo. El entrenamiento es off-policy y model-free, con experience replay y exploracion epsilon-greedy que decae de 1,0 a 0,05.

El entorno es `LunarLander-v3` de Gymnasium (Farama Foundation), con fisica Box2D, gravedad lunar y propulsores RCS de gas frio. La recompensa combina proximidad al pad, velocidad de descenso, actitud, consumo de combustible y contacto de los trenes de aterrizaje; el umbral oficial de resolucion es una media de +200 puntos. El autor declara una media pico de evaluacion de 311,16 puntos y una tasa de exito del 100%. No se detalla en la informacion disponible el numero exacto de episodios de entrenamiento, el tamano del buffer de replay, la tasa de aprendizaje ni la semilla utilizada.

## Capacidades

- Control de aterrizaje autonomo en el entorno `LunarLander-v3`: estabilizacion de actitud, amortiguamiento de velocidad vertical y contacto suave entre las banderas de aterrizaje.
- Politica de control discreta sobre 4 acciones (inactividad, propulsor izquierdo, principal, derecho) a partir de un estado continuo de 8 dimensiones.
- Toma de decisiones reactiva paso a paso, sin planificacion multi-paso explicita ni memoria interna.
- Telemetria en tiempo real: el proyecto incluye un dashboard de 3 columnas con actualizacion a 50 Hz por WebSocket y un Space interactivo a 60 FPS.
- Baseline reproducible para investigacion comparativa de algoritmos value-based (DQN, Double DQN, Dueling DQN, D3QN).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues: es un agente de control, no un modelo generativo.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente y su dashboard permiten ilustrar en clase la diferencia entre DQN, Double DQN y Dueling DQN con un entorno visual e intuitivo y un umbral de exito objetivo (+200).
- Baseline de comparacion algorítmica: sirve como referencia D3QN fija contra la que medir PPO, SAC u otros metodos en `LunarLander-v3`, con una media pico declarada de 311,16 y tasa de exito del 100%.
- Prototipado de control de descenso: la formulacion estado-accion (actitud, velocidades, contacto de patas) es trasladable a simuladores de aterrizaje con dinamica simplificada para validar pipelines de entrenamiento antes de escalar a fisicas mas complejas.
- Demostracion interactiva en navegador: el Space de Mission Control permite visualizar la politica en vivo a 60 FPS, util para presentaciones, divulgacion y validacion cualitativa del comportamiento.
- Investigacion en sim-to-real de bajo coste: al ser una red densa pequena, puede ejecutarse en dispositivos de borde o en un bucle de control embebido para experimentos de inferencia en tiempo real.
- Punto de partida para tareas derivadas: el autor lo presenta como base algoritmica de su estudio de aterrizaje invertido de Tesla Roadster, por lo que sirve para reutilizar la infraestructura de entrenamiento y evaluacion en entornos con recompensas similares.
- Generacion de datos de telemetria sintetica: las trayectorias del agente pueden registrarse para analisis de estabilidad, consumo de combustible o ajuste de funciones de recompensa.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor | Entorno |
|---|---|---|
| Peak Mean Evaluation Reward | 311,16 | Gymnasium Box2D LunarLander-v3 |
| Lunar Landing Success Rate | 100% | Gymnasium Box2D LunarLander-v3 |
| Umbral oficial de resolucion | media mayor o igual a +200,0 | Gymnasium Box2D LunarLander-v3 |

No se han publicado en la informacion disponible resultados comparativos con otros algoritmos (PPO, SAC, A2C) sobre el mismo entorno, ni curvas de aprendizaje, ni numero de episodios hasta convergencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la red es una MLP de 8-128-128-64 con dos cabezas, por lo que el checkpoint ocupa del orden de kilobytes a pocos megabytes.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte CUDA sirve. El entrenamiento completo es viable en una GTX 1650, RTX 3060 o superior.
- Cabe en GPU de consumo y tambien en CPU: la inferencia por paso es una pasada hacia adelante de una red densa minima.
- Opciones de despliegue: PyTorch nativo (carga del checkpoint), exportacion a TorchScript u ONNX para inferencia sin dependencia del codigo de entrenamiento, y ejecucion en el bucle del entorno Gymnasium.
- Latencia y throughput: no se publican cifras. El dashboard declara telemetria a 50 Hz y visualizacion a 60 FPS, lo que implica que la inferencia por paso queda muy por debajo de los 16 ms en hardware convencional.
- Requiere el entorno `gymnasium[box2d]` con la version `LunarLander-v3` para reproducir la evaluacion.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Media de recompensa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hwihwalab/lunarlander-v3-d3qn | D3QN (dueling + double) | LunarLander-v3 | 311,16 (declarado) | MIT | Hugging Face, GitHub, Space |
| hwihwalab/tesla-roadster-flip-landing-d3qn | D3QN | Entorno propio de aterrizaje invertido | no disponible | no disponible en la informacion | Hugging Face |
| hwihwalab/tesla-roadster-flip-landing-ppo | PPO | Entorno propio de aterrizaje invertido | no disponible | no disponible en la informacion | Hugging Face |
| Baseline DQN de referencia (Gymnasium) | DQN | LunarLander-v3 | no disponible en la informacion | no aplica | No comparado en la model card |

No se dispone de datos publicados que permitan comparar directamente este agente con soluciones PPO o SAC sobre `LunarLander-v3`; la comparativa se limita a los proyectos hermanos del mismo autor.

## Limitaciones y advertencias

- Entorno especifico: la politica esta entrenada exclusivamente para `LunarLander-v3`; no generaliza a otros entornos ni a fisicas distintas sin reentrenamiento.
- Sin transferencia sim-to-real demostrada: no hay evidencia publicada de que la politica funcione fuera del simulador Box2D.
- Metricas no verificadas: los valores de 311,16 y 100% de exito los declara el autor (`verified: false`); no se acompanan de curvas, numero de episodios ni desviacion estandar entre semillas.
- Sin informacion de varianza: no se documenta el rendimiento medio sobre multiples semillas, por lo que la robustez estadistica del resultado es desconocida.
- Alcance limitado: no es un modelo de lenguaje ni un modelo generativo; no admite prompts, tool calling, vision ni procesamiento de lenguaje natural.
- Sin cuantizaciones publicadas: no se ofrecen variantes GGUF, ONNX ni INT8 en el repositorio; el formato es un checkpoint PyTorch.
- Documentacion bilingue parcial: la model card esta en ingles y coreano; no hay version en castellano.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; conviene conservar el aviso de copyright.
- Repositorio de 0.0 GB y 28 descargas: proyecto de investigacion con mantenimiento incierto y comunidad practicamente inexistente, lo que reduce las probabilidades de soporte ante incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwihwalab/lunarlander-v3-d3qn
- Documentacion en coreano: https://huggingface.co/hwihwalab/lunarlander-v3-d3qn/blob/main/README_KR.md
- Space interactivo (Mission Control): https://huggingface.co/spaces/hwihwalab/lunarlander-v3-d3qn
- Repositorio GitHub: https://github.com/Hwihwa-Lab/lunarlander-v3-d3qn
- Organizacion GitHub: https://github.com/Hwihwa-Lab
- Proyecto hermano D3QN (Tesla Roadster): https://huggingface.co/hwihwalab/tesla-roadster-flip-landing-d3qn
- Proyecto hermano PPO (Tesla Roadster): https://huggingface.co/hwihwalab/tesla-roadster-flip-landing-ppo
- Entorno Gymnasium LunarLander: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Licencia MIT: https://huggingface.co/hwihwalab/lunarlander-v3-d3qn/blob/main/LICENSE
