# BurnyCoder/racingmania-specialist-finetune-campaign-05-seed1

## Resumen

RacingMania specialist finetune campaign-05 seed1 es un agente de refuerzo (reinforcement learning) entrenado con PPO para conducir un coche en RacingMania, un videojuego de carreras contrarreloj 3D para navegador construido con three.js y cannon-es. El modelo no es un modelo de lenguaje: es una política neuronal que mapea el estado del coche y 20 puntos de anticipación de la pista a acciones de dirección y pedales. Lo desarrolla BurnyCoder como parte de un proyecto de investigación sobre aprendizaje por refuerzo en juegos de carreras con generación procedural de circuitos.

Este checkpoint concreto es un especialista obtenido por fine-tuning del generalista seed 1 sobre un único circuito hecho a mano (campaign-05, "Grand Tour", 1.111 m con 2 saltos y peralte de hasta 12°). Entrenó 200 millones de pasos de agente durante 0,26 horas en una GPU, partiendo de pesos que ya sabían conducir pistas generadas. Su relevancia está en el estudio del olvido catastrófico: la model card compara explícitamente su rendimiento en su circuito de entrenamiento con lo que pierde en pistas no vistas.

La arquitectura es un MLP de 2x256 con activación tanh y dos cabezas de 3 vías (dirección izquierda/ninguna/derecha y gas/derrape/freno). Se distribuye en PyTorch y ONNX, licencia MIT, y el repositorio asociado incluye código, paper y resultados completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y crítico), dos cabezas de 3 vías |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación: estado del coche + 20 puntos de anticipación, ventana configurable `window_k`) |
| Tipos de cuantizacion | no disponible (se distribuye en fp32 PyTorch y ONNX) |
| Idiomas soportados | no aplica (agente de control, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `final.pt` (PyTorch, incluye `agent`, `norm`, `ppo`, `env_cfg`, `obs_dim`) y `policy.onnx` (observación + normalizador congelado + actor en un grafo) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa con dos capas ocultas de 256 unidades y activación tanh, compartido entre actor y crítico (ActorCritic), con dos cabezas de clasificación de 3 vías cada una. La observación combina el estado del coche con 20 puntos de anticipación sobre la línea central de la pista; el objetivo de recompensa es el progreso respecto a esa línea central. El entrenamiento usa PPO sobre un port a PyTorch de la física del coche del juego (cannon-es `RaycastVehicle`), lo que permite entrenar en lotes mucho más rápido que en el navegador.

Este checkpoint parte de los pesos del generalista seed 1 y se afina exclusivamente sobre el circuito campaign-05 durante 200.278.016 pasos de agente (0,26 horas de reloj en una GPU). Los estados iniciales se muestrean con salida parada y posición aleatoria sobre la línea central a partes iguales (p=0,5). El commit de git asociado es `01ec251c45cee81d3f6dde5cea78f8ac85e02769`. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación, ya que no aplican a un agente de control.

## Capacidades

- Control de conducción en tiempo real: produce acciones discretas de dirección (izquierda/ninguna/derecha) y pedales (gas/derrape/freno) a partir del estado del coche y la geometría futura de la pista.
- Conducción sobre el circuito de entrenamiento (campaign-05): completa vueltas con salida parada en 32,78 s, 1,71 veces más rápido que el conductor scriptado de referencia (56,07 s).
- Generalización parcial a pistas generadas no vistas: mantiene una tasa de finalización del 54,9 % en 971 pistas de test generadas proceduralmente.
- Inferencia determinista: selecciona la acción más probable, lo que permite reproducibilidad exacta de las evaluaciones.
- Exportación a ONNX: la política completa (observación + normalizador + actor) se ejecuta en el navegador dentro del juego.
- Replay de evaluaciones: los estados registrados durante la evaluación se reproducen en el navegador para verificar visualmente cada ejecución.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: es un agente de control específico de dominio.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar este especialista afinado con el especialista entrenado desde cero permite cuantificar cuánto conocimiento general pierde el fine-tuning sobre una sola tarea; la model card está diseñada explícitamente para este análisis.
- Baseline de referencia en experimentos de RL: sirve como punto de partida reproducible (seed 1, commit fijado, curvas de entrenamiento y validación incluidas) para comparar nuevas variantes de PPO o de recompensa.
- Conducción autónoma simulada en el navegador: el `policy.onnx` se integra directamente en el juego web para que el coche conduzca en vivo con "Watch AI", útil para demos y validación visual del comportamiento.
- Evaluación de robustez ante generación procedural: con 971 pistas de test no vistas y métricas por pista en `eval/`, permite estudiar la degradación del rendimiento según la dificultad del circuito generado.
- Estudio de transferencia de políticas: al partir de un generalista, el checkpoint documenta el efecto de especializar una política en un único escenario, un caso práctico de transfer learning en RL.
- Reproducción de resultados: los ficheros `run.json`, curvas y CSV de evaluación permiten replicar exactamente las métricas declaradas, algo poco habitual en checkpoints de RL publicados.
- Docencia de deep RL: el tamaño reducido del MLP y la disponibilidad del código del entorno lo hacen adecuado para prácticas donde el alumnado entrene y evalúe políticas propias.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). SWS (success-weighted speed) es la media sobre pistas de terminada × (tiempo del conductor scriptado / tiempo del agente); 1,0 significa terminar todas las pistas tan rápido como la referencia scriptada. Una ejecución determinista por pista desde parado con la acción más probable; intervalos bootstrap al 95 % sobre pistas (una sola semilla).

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Finalizadas |
|---|---|---|---|
| Campaign (hechas a mano) | 5 | 1,057 [0,307, 1,808] | 60,0 % |
| Test (generadas no vistas) | 971 | 0,842 [0,794, 0,890] | 54,9 % |

Resultado destacado en su pista de entrenamiento: 32,78 s frente a los 56,07 s del conductor scriptado (1,71× su velocidad).

## Requisitos de hardware

- VRAM para inferencia: mínima; el MLP 2x256 ocupa del orden de unos pocos MB en fp32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; el entrenamiento declarado se completó en 0,26 horas en una sola GPU (modelo no especificado en la información disponible). Para inferencia basta CPU con ONNX Runtime.
- GPU consumer: sí, cualquier tarjeta moderna e incluso integradas; el cuello de botella es el entorno de simulación, no la red.
- Opciones de despliegue: PyTorch (cargando `final.pt` dentro del repositorio con `uv sync`), ONNX Runtime (`policy.onnx`) y el propio juego web en el navegador vía ONNX.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño de la red y el uso de ONNX, la inferencia por paso es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | SWS test | Licencia |
|---|---|---|---|---|---|
| Este modelo (specialist finetune campaign-05, seed1) | PPO | MLP 2x256 tanh | Fine-tuning 200M pasos sobre campaign-05 desde generalista seed 1 | 0,842 (971 pistas) | MIT |
| Specialist from-scratch campaign-05 (mismo proyecto) | PPO | MLP 2x256 tanh | Entrenamiento desde cero sobre campaign-05 | no disponible en esta ficha | MIT |
| Generalist seed 1 (mismo proyecto) | PPO | MLP 2x256 tanh | Entrenamiento sobre pistas generadas | no disponible en esta ficha | MIT |

Las alternativas del mismo proyecto se mencionan en la model card (el especialista desde cero y el generalista de partida), pero sus métricas concretas no se incluyen en la información proporcionada. No se conocen modelos externos comparables publicados con estas características en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado solo para campaign-05 y pierde rendimiento en pistas no vistas (SWS 0,842 y solo 54,9 % de finalización en el conjunto de test generado).
- Tasa de finalización baja incluso en su conjunto de entrenamiento (60 % en las 5 pistas de campaña), con intervalos de confianza muy amplios (SWS entre 0,307 y 1,808) por el reducido número de pistas y una sola semilla.
- Métricas no verificadas: los resultados del model-index están declarados por el autor (`verified: false`) y no han sido auditados por terceros.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones, tool calling ni multilingüismo; cualquier uso fuera del control de conducción en RacingMania carece de sentido.
- Dependencia del entorno: la política asume la física y el formato de observación del port a PyTorch del juego (versión de física v1); cambios en la simulación pueden invalidar el comportamiento.
- Riesgo de sobreajuste al circuito: al entrenar solo en una pista, puede explotar particularidades de su geometría (saltos, peralte) que no se transfieren a otros trazados.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene citar el repositorio original y el commit de referencia.
- Sin datos de sesgos sociales (no aplica) ni de alucinación en el sentido de modelos generativos; el riesgo equivalente es la selección de acciones erróneas en situaciones no cubiertas por el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-05-seed1
- Repositorio del proyecto (código, paper y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Vídeos de evaluación del proyecto: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Vídeo de la ejecución oficial de este modelo: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-05-seed1/resolve/main/videos/specialist-finetune-campaign-05-seed1_campaign-05.mp4
- Documentación de formatos (sección "Policy model"): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game/blob/main/docs/formats.md
