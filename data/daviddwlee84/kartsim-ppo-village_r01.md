# daviddwlee84/kartsim-ppo-village_R01

## Resumen

`kartsim-ppo-village_R01` es una política de aprendizaje por refuerzo (PPO) entrenada para completar el time attack de la pista `village_R01` en KartSim, una reconstrucción comunitaria del simulador de carreras KartRider. El modelo lo publica el usuario `daviddwlee84` en Hugging Face y se ha entrenado con `kartsim-gym`, su propio entorno Gymnasium para KartSim.

A diferencia de los modelos de lenguaje, no se trata de un transformer generativo: es una política neuronal que recibe 82 características de estado del simulador y emite acciones discretas mediante cinco cabezas con dimensiones `[4, 3, 2, 2, 2]` (96 identificadores planos). La decisión se toma cada 32 ms (repetición 2), lo que da una frecuencia de control de aproximadamente 31 Hz.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una política PPO que completa el circuito con un 100 % de tasa de finalización en 21 carreras (1 determinista y 20 muestreadas), con un mejor tiempo de 102,640 s y un P95 de 105,072 s. El checkpoint usa el formato nativo de KartSim (`{"policy", "heads", "state", "args"}`), por lo que es cargable tanto desde `kartsim-gym` como desde el `train.py --race` y el panel de entrenamiento de KartSim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal PPO (red de política con 5 cabezas discretas); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana de observación de 82 características de estado por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint nativo de KartSim con claves `policy`, `heads`, `state`, `args` (compatible con PyTorch) |

## Arquitectura y entrenamiento

El modelo es una política entrenada con PPO (Proximal Policy Optimization) sobre el entorno `kartsim-gym`, que envuelve el simulador KartSim (commit `6c631c8ca1c8ad5986823602b1b5da181052a9e4`). La observación consiste en 82 características de estado del vehículo y la pista, y la acción se factoriza en cinco cabezas discretas de tamaños 4, 3, 2, 2 y 2, lo que produce 96 identificadores planos en total. La política decide cada 32 ms con una repetición de 2 pasos del simulador.

La model card no detalla el número de parámetros, la arquitectura interna de la red (capas, anchuras, activaciones), el número de pasos de entrenamiento, la composición del dataset de rollouts ni si se aplicaron técnicas adicionales como reward shaping, currículo o regularización. Tampoco se especifica el hiperespacio de PPO (clipping, GAE, entropía, learning rate). La pista objetivo es `village_R01` en modo time attack con kart de práctica, en solitario y con el estándar de velocidad CN.

## Capacidades

- Control de conducción en el simulador KartSim para la pista `village_R01` en modo time attack.
- Toma de decisiones discreta a 31 Hz aproximadamente (intervalo de 32 ms, repetición 2).
- Ejecución determinista y estocástica: la model card reporta tanto una carrera determinista como carreras muestreadas.
- Carga directa en el ecosistema KartSim: `kartsim-gym` (módulo `baselines.ppo.load`), `train.py --race` y el panel de entrenamiento de KartSim.
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Referencia de baseline para PPO en KartSim: usar el checkpoint como punto de partida o comparación al entrenar nuevas políticas en `village_R01`, gracias a sus métricas publicadas (100 % de finalización, P50 de 104,224 s).
- Evaluación reproducible de entornos `kartsim-gym`: el snippet de la model card permite lanzar una carrera completa con `race(policy.as_policy(), runtime.workspace(("village_R01",)), "village_R01")` y verificar el tiempo obtenido.
- Generación de datos de demostración para imitación: las trayectorias muestreadas de la política pueden servir como datos de comportamiento experto para entrenar políticas por imitation learning o para inicializar RL posterior.
- Integración en el panel de entrenamiento de KartSim: al usar el formato nativo (`policy`, `heads`, `state`, `args`), el checkpoint se puede cargar directamente en `train.py --race` para visualizar la conducción y depurar el comportamiento.
- Estudio de robustez estocástica: comparar la carrera determinista (102,640 s) con la distribución muestreada (P50 104,224 s, P95 105,072 s) para analizar la varianza de la política bajo distintas semillas.
- Benchmarking de simuladores de carreras: emplear el tiempo de vuelta y la tasa de finalización como métrica comparable entre versiones de KartSim o entre algoritmos de RL aplicados al mismo circuito.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Carrera determinista | 102,640 s |
| Mejor carrera muestreada | 102,640 s |
| P50 muestreado | 104,224 s |
| P95 muestreado | 105,072 s |
| Tasa de finalizacion (21 carreras) | 100 % |
| Pista | `village_R01` (kart de practica, solitario, CN speed standard) |
| Commit de KartSim | `6c631c8ca1c8ad5986823602b1b5da181052a9e4` |

No se han publicado resultados de benchmarks comparativos con otras políticas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB (checkpoint muy pequeño), por lo que es plausible ejecutarlo en CPU, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. Dado el tamaño reducido del checkpoint y la naturaleza del entorno (simulador KartSim), no se especifican requisitos de GPU.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del artefacto es esperable que sí, pero no está documentado.
- Opciones de despliegue: carga mediante `kartsim-gym` (`kartsim_gym.hub.download`, `kartsim_gym.baselines.ppo.load`), ejecución con `kartsim_gym.evaluate.race` y `kartsim_gym.runtime.workspace`, o carga en `train.py --race` de KartSim. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el intervalo de decisión es de 32 ms con repetición 2, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No disponible. La model card no referencia otras políticas PPO para KartSim ni benchmarks comparativos con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en la model card ni en los metadatos de Hugging Face, por lo que el uso comercial queda sin cobertura legal clara.
- Especialización extrema: la política está entrenada solo para la pista `village_R01` en modo time attack con kart de práctica, en solitario y con estándar de velocidad CN; no se documenta generalización a otras pistas, modos o configuraciones.
- Dependencia de versión: el comportamiento está ligado al commit `6c631c8ca1c8ad5986823602b1b5da181052a9e4` de KartSim; cambios en el simulador pueden alterar la observación o la dinámica y degradar el rendimiento.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco se documenta el comportamiento ante condiciones fuera de distribución (colisiones, tráfico, cambios de física).
- Varianza de la política: la diferencia entre la carrera determinista (102,640 s) y el P95 muestreado (105,072 s) indica una dispersión de aproximadamente 2,4 s, relevante si se exige consistencia estricta.
- Sin datos de entrenamiento: no se especifican hiperparámetros, número de pasos ni semillas, lo que dificulta la reproducción exacta.
- Aviso legal del autor: KartSim es una reconstrucción comunitaria de KartRider; el modelo es un artefacto de investigación, no contiene recursos del juego y KartRider es una marca registrada de sus propietarios.

## Enlaces

- Hugging Face: https://huggingface.co/daviddwlee84/kartsim-ppo-village_R01
- KartSim (repositorio): https://github.com/kbl13350/KartSim
- kartsim-gym (repositorio): https://github.com/daviddwlee84/kartsim-gym
