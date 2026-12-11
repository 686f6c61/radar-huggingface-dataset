# BurnyCoder/racingmania-generalist-seed1

## Resumen

racingmania-generalist-seed1 es un agente de aprendizaje por refuerzo (reinforcement learning) entrenado con PPO para conducir en RacingMania, un videojuego de carreras contrarreloj 3D original para navegador construido con three.js y cannon-es. Lo desarrolla BurnyCoder y se publica bajo licencia MIT. No es un modelo de lenguaje: es una política neuronal que mapea el estado del coche y 20 puntos de anticipación de la pista a acciones de conducción (aceleración, freno y dirección, con dos cabezas de tres vías).

El interés del modelo reside en su capacidad de generalización: se entrenó exclusivamente sobre 48.949 pistas generadas proceduralmente, sin ver ninguna pista hecha a mano, y aun así completa circuitos de campaña nunca vistos. La arquitectura es una MLP pequeña (2x256 con activación tanh para actor y crítico), entrenada durante 1.000.341.504 pasos de agente en 1,92 horas sobre una única GPU, lo que lo convierte en un caso práctico de entrenamiento de RL a gran escala en un dominio de simulación física.

Es relevante ahora como referencia reproducible de RL aplicado a conducción autónoma simulada: el autor publica código, paper, resultados completos y vídeos de evaluación, y el modelo declara métricas sobre siete conjuntos de pistas distintos, incluyendo uno fuera de rango que expone los límites de la generalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y crítico), dos cabezas de 3 vías |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación: estado del coche + 20 puntos de anticipación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB; se infiere PyTorch por la librería declarada, sin confirmación) |

## Arquitectura y entrenamiento

El agente usa PPO (Proximal Policy Optimization) con una política y un crítico implementados como perceptrones multicapa de dos capas de 256 unidades con activación tanh. La acción se descompone en dos cabezas de tres vías, presumiblemente para aceleración/freno y dirección. La observación combina el estado del coche con 20 puntos de anticipación sobre la pista, lo que permite al agente "leer" las curvas venideras y elegir velocidad por tramo. El objetivo de recompensa es el progreso sobre la línea central (centreline progress).

El entrenamiento se realizó sobre 48.949 pistas generadas proceduralmente, con estados de inicio mixtos: parado y en posición aleatoria sobre la línea central (p=0,5). Se completaron 1.000.341.504 pasos de agente en 1,92 horas de reloj en una sola GPU, sobre una versión batcheada en PyTorch de la misma física del coche que el juego de navegador (cannon-es `RaycastVehicle`). La versión de física es v1 y el commit de referencia es `a861208dbcd896c0f7fe896657c5ee2ca2f45920`. No se indica en la información disponible si hubo fases de ajuste fino, curriculum learning o reward shaping adicional.

## Capacidades

- Conducción autónoma en pistas de carreras 3D con física de vehículo simulada (cannon-es RaycastVehicle).
- Generalización a pistas generadas no vistas durante el entrenamiento (conjunto de test).
- Generalización parcial a pistas hechas a mano de la campaña del juego, nunca vistas en entrenamiento.
- Lectura anticipada de curvas mediante 20 puntos de look-ahead, con selección de velocidad por curva.
- Arranque desde parado y desde posiciones aleatorias sobre la línea central.
- Política determinista evaluable con la acción más probable.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es una política de control, no un modelo generativo.

## Casos de uso

- Investigación en RL para conducción: sirve como baseline reproducible de PPO en un entorno de física de coche, con código, paper y resultados públicos para replicar el experimento.
- Evaluación de generalización procedural: permite estudiar cómo se degrada el rendimiento al pasar de pistas generadas (SWS 1,214) a pistas fuera de rango (SWS 0,875), un caso concreto de distribution shift.
- Prototipado de IA para videojuegos: el agente puede integrarse como conductor controlado por ordenador en el propio juego de navegador, ya que comparte la física con el puerto de entrenamiento.
- Benchmark de algoritmos de RL: al fijar arquitectura, receta y semilla (seed 1), permite comparar variantes de PPO, reward shaping o curriculum contra una referencia publicada.
- Estudio de eficiencia de entrenamiento: 1.000 millones de pasos en 1,92 horas en una GPU es un caso útil para analizar throughput de entornos batcheados en PyTorch.
- Generación de datos de demostración: las políticas entrenadas pueden producir trayectorias de conducción para imitación, análisis de trazadas o depuración de la física del vehículo.
- Docencia: ejemplo completo y de código abierto de un pipeline de RL (entorno, entrenamiento, evaluación con intervalos bootstrap y vídeos de replay).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). SWS = velocidad ponderada por éxito: media sobre pistas de (terminada) x (tiempo del conductor scriptado / tiempo del agente); 1,0 equivale a completar todas las pistas tan rápido como el conductor de referencia. Una ejecución determinista por pista desde parado con la acción más probable; intervalos del 95 % por bootstrap de percentiles sobre pistas, una sola semilla.

| Conjunto de pistas | Pistas | SWS | Tasa de finalización |
|---|---|---|---|
| Test (generadas no vistas) | no disponible | 1,214 | 0,8146 |
| Validación | no disponible | 1,2362 | 0,8274 |
| Muestra de entrenamiento | no disponible | 1,2496 | 0,839 |
| Entrenamiento propias | no disponible | 1,2496 | 0,839 |
| Fuera de rango (out-of-range) | no disponible | 0,8749 | 0,5775 |
| Campaña (hechas a mano) | no disponible | 1,5896 | 1,0 |
| Test sin filtrar | no disponible | 1,2314 | 0,82 |

El mejor resultado de campaña citado en la model card: pista `campaign-04` (técnica, 666 m, sin saltos, hasta 5° de peralte), completada en 21,60 s frente a 42,52 s del conductor scriptado, es decir, 1,97 veces su velocidad. No se han publicado resultados frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Una MLP de 2x256 con dos cabezas de 3 vías ocupa del orden de unos pocos MB en fp32; no se dispone de cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se completó en una sola GPU en 1,92 horas.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y probablemente en CPU para inferencia de un solo agente.
- Opciones de despliegue: PyTorch nativo; el repo incluye exportación a ONNX según los tags, lo que permitiría ejecución en navegador o con ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma oficial. Por el tamaño de la red, la inferencia por paso debería ser sub-milisegundo en GPU, pero es una estimación, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| racingmania-generalist-seed1 | PPO, MLP 2x256 | no disponible | no aplica | SWS 1,214 en test generado | MIT | Hugging Face + GitHub |
| Otras semillas del mismo proyecto (p. ej. seed 2) | PPO, MLP 2x256 | no disponible | no aplica | citadas en el README del repo, no en esta ficha | MIT | Hugging Face / GitHub |
| Agentes RL de conducción en Trackmania-like (referencias externas) | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación cuantitativa con otros agentes de RL para conducción queda como no disponible.

## Limitaciones y advertencias

- Es un modelo de control específico del dominio RacingMania; no es un modelo de lenguaje ni un agente general.
- Degradación clara fuera de distribución: el SWS cae de 1,214 en test generado a 0,875 en pistas fuera de rango, y la tasa de finalización baja del 81,5 % al 57,8 %.
- El resultado de campaña (SWS 1,590, finalización 1,0) se calcula sobre solo 5 pistas terminadas y con una única semilla, por lo que la incertidumbre es alta.
- Las métricas están declaradas por el autor y marcadas como no verificadas (`verified: false`).
- Una sola semilla de entrenamiento y una sola ejecución determinista por pista; no hay intervalos sobre múltiples semillas.
- Depende de la versión de física v1; cambios en el motor de simulación pueden invalidar la política.
- No se documentan sesgos de otro tipo (sociales, de idioma) porque el dominio no los contempla, pero tampoco se documenta robustez frente a condiciones no entrenadas (saltos, peraltes superiores a 5°, geometrías atípicas).
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene citar el repositorio y el paper originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-generalist-seed1
- Repositorio del proyecto (código, paper y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos de evaluación: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Vídeo de la mejor vuelta (campaña, pista `campaign-04`): https://huggingface.co/BurnyCoder/racingmania-generalist-seed1/resolve/main/videos/generalist-seed1_campaign-04.mp4
