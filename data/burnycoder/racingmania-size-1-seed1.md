# BurnyCoder/racingmania-size-1-seed1

## Resumen

racingmania-size-1-seed1 es un agente de conduccion autonoma entrenado mediante aprendizaje por refuerzo (PPO) para el juego de carreras 3D RacingMania, un titulo original para navegador construido con three.js y cannon-es. El modelo lo desarrolla BurnyCoder como parte de un estudio de ablacion sobre el tamano del conjunto de entrenamiento: en concreto, este checkpoint se entreno sobre una unica pista generada proceduralmente (semilla 1) para medir hasta que punto un solo circuito permite generalizar a pistas no vistas.

El agente no es un modelo de lenguaje: es una politica neuronal que mapea el estado del coche y 20 puntos de anticipacion de la pista a acciones de conduccion discretas (dos cabezas de tres vias cada una). La arquitectura es un perceptron multicapa de dos capas de 256 unidades con activacion tanh, compartido entre actor y critico. El objetivo de entrenamiento es el progreso a lo largo de la linea central del circuito.

Es relevante ahora porque forma parte de una comparativa abierta y reproducible (codigo, paper y resultados publicos) sobre generalizacion en conduccion por refuerzo con generacion procedural de pistas, un problema habitual en agentes de videojuego y en simulacion de conduccion. La licencia MIT y la disponibilidad de pesos en PyTorch y ONNX facilitan su reutilizacion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de 3 vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: estado del coche + 20 puntos de anticipacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El agente sigue el algoritmo PPO (Proximal Policy Optimization) sobre una red MLP de dos capas ocultas de 256 neuronas con activacion tanh, que comparte tronco entre actor y critico y emite dos cabezas de tres vias. La observacion combina el estado del coche con 20 puntos de anticipacion sobre la pista, y el objetivo de recompensa es el progreso respecto a la linea central. Los estados iniciales alternan entre parado y posicion aleatoria sobre la linea central (p=0.5).

Este checkpoint concreto se entreno durante 1.000.341.504 pasos de agente sobre una unica pista generada proceduralmente (semilla 1), con un coste de 1,33 horas en una GPU. Forma parte de una ablacion de tamano del conjunto de entrenamiento (H2) que compara este regimen de una pista con el pool completo. La fisica del simulador de entrenamiento es un port batcheado en PyTorch de la fisica del coche del juego (`RaycastVehicle` de cannon-es), version v1.

## Capacidades

- Control de conduccion en tiempo real: acelera, frena y gira para completar vueltas en circuitos de RacingMania.
- Generalizacion limitada a pistas generadas proceduralmente no vistas durante el entrenamiento.
- Inferencia determinista con la accion mas probable, reproducible a partir de los estados registrados.
- Exportacion a ONNX ademas de PyTorch, para integracion en el juego o en otros entornos.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues: es una politica de control, no un modelo generativo.

## Casos de uso

- Estudio de ablacion cientifica: sirve como referencia del regimen "una sola pista" para comparar con checkpoints entrenados sobre pools mayores y medir la brecha de generalizacion (H2).
- Baseline de conduccion en simulacion: util como punto de partida para experimentos de PPO en fisica de vehiculo con `RaycastVehicle`, al estar el codigo y la fisica portados y disponibles.
- Validacion de pipelines de evaluacion: sus resultados por conjunto de pistas (SWS y tasa de finalizacion) permiten comprobar la infraestructura de evaluacion antes de lanzar entrenamientos costosos.
- Demo interactiva en navegador: los pesos pueden cargarse en el juego RacingMania para reproducir las vueltas registradas ("Watch replay") y mostrar el comportamiento del agente a usuarios.
- Investigacion sobre generacion procedural: al evaluarse sobre pistas generadas, campana hechas a mano y pistas fuera de rango, permite analizar la transferencia entre distribuciones de circuitos.
- Integracion en pipelines de CI de investigacion: la exportacion ONNX y la inferencia determinista facilitan tests de regresion automaticos del comportamiento del agente entre commits.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). SWS (success-weighted speed) es la media sobre pistas de finalizacion x (tiempo del conductor scriptado / tiempo del agente); 1,0 equivale a igualar al conductor de referencia. Una ejecucion determinista por pista desde parado, con intervalos de confianza al 95 % por bootstrap sobre pistas (una semilla).

| Conjunto de pistas | SWS | Tasa de finalizacion |
|---|---|---|
| Test (pistas generadas no vistas) | 0,5387 | 0,3646 |
| Validacion | 0,5077 | 0,3401 |
| Muestra de entrenamiento | 0,4994 | 0,3350 |
| Pistas propias de entrenamiento | 1,6356 | 1,0000 |
| Test fuera de rango | 0,2136 | 0,1444 |
| Campana (hechas a mano) | 0,5844 | 0,4000 |
| Test sin filtrar | 0,5442 | 0,3600 |

La brecha entre las pistas propias (SWS 1,6356, finalizacion 100 %) y cualquier conjunto no visto (SWS en torno a 0,5 y finalizacion en torno al 36 %) cuantifica el sobreajuste del regimen de una sola pista. En el conjunto fuera de rango el rendimiento cae a SWS 0,2136 con solo un 14,44 % de finalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: minima (red MLP de dos capas de 256 unidades); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090, A100 o H100 estan sobredimensionadas para inferencia, aunque el entrenamiento original uso una unica GPU (1,33 h para 1.000 millones de pasos).
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime y el propio juego en navegador mediante three.js.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano de la red se espera latencia de microsegundos a milisegundos por paso en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints de la misma familia con sus especificaciones completas, por lo que no se puede establecer una comparativa numerica fiable con alternativas.

## Limitaciones y advertencias

- Sobreajuste severo al regimen de una sola pista: la finalizacion cae del 100 % en pistas propias al 36,46 % en pistas generadas no vistas y al 14,44 % en pistas fuera de rango.
- El agente se evaluo con una sola semilla y ejecucion determinista; los intervalos de confianza son amplios (por ejemplo, SWS de campana 0,584 con IC [0,000, 1,184]) y no cubren variabilidad de entrenamiento.
- Resultados no verificados (`verified: false`): los numeros proceden de los ficheros del autor y no de una evaluacion independiente.
- Limitado a la fisica v1 del simulador y al dominio concreto de RacingMania; no es transferible a otros juegos o vehiculos sin reentrenamiento.
- No apto para produccion en conduccion real: es un agente de videojuego, sin garantias de seguridad ni robustez fuera de la distribucion de pistas de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero conviene citar el repositorio original y revisar las dependencias (three.js, cannon-es) en un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-size-1-seed1
- Repositorio del proyecto (codigo, paper y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos y clips oficiales de evaluacion: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Video de la mejor vuelta de esta ablacion: https://huggingface.co/BurnyCoder/racingmania-size-1-seed1/resolve/main/videos/size-1-seed1_campaign-01.mp4
