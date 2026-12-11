# BurnyCoder/racingmania-pqn-seed1

## Resumen

racingmania-pqn-seed1 es un agente de aprendizaje por refuerzo profundo entrenado para conducir en RacingMania, un videojuego de carreras contrarreloj 3D para navegador construido con three.js y cannon-es (`RaycastVehicle`). Lo desarrolla BurnyCoder como parte de un proyecto de investigación abierta que compara algoritmos de RL (PQN frente a PPO) sobre un mismo entorno de conducción con generación procedural de circuitos. El modelo no es un modelo de lenguaje: es una política de control que recibe el estado del vehículo y 20 puntos de anticipación de la línea central, y emite una de 9 acciones discretas de conducción.

La relevancia del artefacto es metodológica: sirve como línea base reproducible (semilla 1) de PQN (parallelised Q-learning) entrenada con exactamente las mismas entradas, acciones, recompensa y presupuesto de pasos que el generalista PPO del mismo proyecto. Se entrenó durante 1.000.341.504 pasos de agente sobre 48.949 circuitos generados, en 1,1 horas de una sola GPU, y se publica junto con el código, el artículo y los resultados completos de evaluación.

La red es una Q-network de 2 capas de 256 unidades con LayerNorm y una única cabeza de 9 salidas. El objetivo de recompensa es el progreso sobre la línea central. La ficha se centra en sus especificaciones de política, sus resultados de evaluación por conjuntos de circuitos y sus requisitos de despliegue, no en capacidades generativas, que no posee.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-network MLP de 2x256 con LayerNorm y una cabeza de 9 salidas (agente RL, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación compuesta por estado del coche + 20 puntos de anticipación |
| Tipos de cuantizacion | no disponible (se publican pesos PyTorch y ONNX) |
| Idiomas soportados | no aplica (agente de control, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El agente implementa PQN (parallelised Q-learning), una variante de Q-learning con alto grado de paralelismo en la recolección de experiencias. La política es una red totalmente conectada de dos capas de 256 neuronas con LayerNorm que produce valores Q para 9 acciones discretas de conducción. La observación combina el estado del vehículo con 20 puntos de anticipación sobre la línea central del circuito, lo que permite al agente anticipar curvas sin necesidad de visión por computador. El objetivo de recompensa es el progreso sobre la línea central.

El entrenamiento utilizó 48.949 circuitos generados proceduralmente, con estados iniciales mixtos: salida parada y posición aleatoria sobre la línea central con probabilidad 0,5. Se completaron 1.000.341.504 pasos de agente en 1,10 horas de reloj en una única GPU, según declara el autor. La física del entrenamiento es un port a PyTorch por lotes de la misma física de coche que usa el juego en el navegador (cannon-es `RaycastVehicle`), versión de física v1, lo que reduce la brecha simulación-realidad dentro del propio juego. El commit de referencia es `70a35809b494c89e7fa074064a9c8dc961ef0360`.

## Capacidades

- Control de conducción en tiempo real: emite una de 9 acciones discretas a partir del estado del coche y 20 puntos de anticipación de la línea central.
- Generalización a circuitos generados no vistos, con una tasa de finalización del 79,81 % en el conjunto de test generado.
- Generalización parcial a circuitos fuera de rango (out-of-range), con una tasa de finalización del 55,08 %.
- Rendimiento superior al conductor scriptado de referencia en circuitos hechos a mano de la campaña (SWS 1,391, finalización del 100 %).
- Evaluación determinista con la acción más probable desde salida parada y checkpoint final.
- Exportación a ONNX para inferencia fuera de PyTorch.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento; es exclusivamente una política de control.

## Casos de uso

- Línea base reproducible para investigación en RL: sirve para comparar PQN frente a PPO y otros algoritmos bajo un mismo entorno, presupuesto de pasos y conjunto de circuitos, gracias a la semilla fija y a los resultados publicados.
- Conducción automática dentro del juego RacingMania: el agente puede pilotar el coche en el navegador reproduciendo sus acciones sobre la física cannon-es, como demuestran los replays oficiales.
- Estudio de generalización en generación procedural: los conjuntos de test generado, fuera de rango y no filtrado permiten medir cómo decae el rendimiento al ampliar la distribución de circuitos.
- Referencia para el desarrollo de conductores scriptados: el SWS normaliza el tiempo del agente respecto al conductor scriptado, lo que facilita comparar políticas entre sí y con heurísticas.
- Despliegue ligero en entornos con recursos limitados: al ser una MLP pequeña exportable a ONNX, puede ejecutarse en CPU o en GPU de gama baja dentro de un bucle de simulación.
- Docencia y reproducción de experimentos: el repositorio incluye código, artículo y resultados completos, lo que permite reproducir el entrenamiento en una sola GPU en aproximadamente 1,1 horas.
- Evaluación de robustez ante cambios de dominio: el conjunto out-of-range (187 circuitos) permite analizar la caída de finalización (55,1 %) y de SWS (0,725) frente a circuitos dentro de la distribución de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). SWS (success-weighted speed) es la media sobre circuitos de finalización × (tiempo del conductor scriptado / tiempo del agente); 1,0 equivale a completar todos los circuitos tan rápido como el conductor de referencia. Una ejecución determinista por circuito con la acción más probable.

| Conjunto de circuitos | Circuitos | SWS | Tasa de finalización |
|---|---|---|---|
| Campaign (hechos a mano) | 5 | 1,391 | 100,0 % |
| Test (generados no vistos) | 971 | 1,0541 | 79,81 % |
| Unfiltered test | no disponible | 1,1049 | 83,0 % |
| Validation | no disponible | 1,0338 | 78,17 % |
| Training sample | no disponible | 1,0522 | 79,7 % |
| Own training | no disponible | 1,0522 | 79,7 % |
| Out-of-range test | 187 | 0,7251 | 55,08 % |

En el circuito de campaña `campaign-04` (técnico, 666 m, sin saltos, hasta 5° de peralte), el agente completó la vuelta en 26,04 s frente a los 42,52 s del conductor scriptado, es decir, 1,63× su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; una MLP de 2x256 con 9 salidas ocupa del orden de kilobytes en pesos, por lo que cabe holgadamente en cualquier GPU, incluida una integrada.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, en todas; también en CPU y en entornos embebidos.
- Opciones de despliegue: PyTorch (pesos nativos), ONNX Runtime (exportación ONNX incluida) y el propio bucle de simulación del repositorio del proyecto.
- Latencia y throughput estimados: no disponible; el autor no publica cifras de latencia de inferencia, solo el tiempo de entrenamiento (1,10 h en una GPU para 1.000.341.504 pasos).

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | SWS test generado | Finalización test generado | Licencia |
|---|---|---|---|---|---|---|
| racingmania-pqn-seed1 | PQN | MLP 2x256, 9 acciones | 1.000.341.504 pasos, 48.949 circuitos | 1,0541 | 79,81 % | MIT |
| Generalista PPO del mismo proyecto | PPO | no disponible en esta ficha | mismo presupuesto y entradas, según el autor | no disponible | no disponible | no disponible |
| Conductor scriptado de referencia | Heurística | no aplica | no aplica | 1,0 (referencia) | no disponible | no disponible |

La comparación directa con el generalista PPO del proyecto no puede completarse porque sus métricas no figuran en la información proporcionada. El conductor scriptado se usa como referencia de normalización del SWS.

## Limitaciones y advertencias

- Sesgos conocidos: el agente está entrenado exclusivamente sobre circuitos generados proceduralmente; su comportamiento fuera de esa distribución (out-of-range) se degrada notablemente, con una finalización del 55,08 % y un SWS de 0,725.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o de no completar la vuelta en circuitos con características no vistas (por ejemplo, saltos o peraltes superiores a los de entrenamiento).
- Limitaciones de contexto o idioma: no aplica; la observación se limita al estado del coche y 20 puntos de anticipación, sin visión ni información global del circuito.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; conviene revisar los términos del repositorio del proyecto para el código asociado.
- Caveats para producción: los resultados son de una sola semilla y no están verificados (`verified: false` en el model-index); los intervalos de confianza son bootstrap percentil al 95 % sobre circuitos, no sobre semillas. La física corresponde a la versión v1 y cualquier cambio en el motor de física del juego puede invalidar el rendimiento. El modelo es específico de RacingMania y no es transferible a otros dominios sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/racingmania-pqn-seed1
- Repositorio del proyecto (código, artículo y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos de evaluación: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Replay de la mejor vuelta (campaign-04): https://huggingface.co/BurnyCoder/racingmania-pqn-seed1/resolve/main/videos/pqn-seed1_campaign-04.mp4
