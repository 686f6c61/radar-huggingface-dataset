# juanginer/wii-tennis-rl

## Resumen

`juanginer/wii-tennis-rl` es una política de aprendizaje por refuerzo entrenada con Soft Actor-Critic (SAC) y self-play para jugar a dobles en Wii Sports Tennis, controlando un Wiimote emulado por jugador a partir de las lecturas brutas del acelerómetro. Lo desarrolla el usuario `juanginer` y el código asociado está publicado en el repositorio `ginerJuanUdesa/wii-tennis`. No es un modelo de lenguaje: es un checkpoint de política (actor) para un entorno de emulación de consola.

El entrenamiento combina escalada contra los 13 niveles de CPU del juego y self-play contra copias congeladas de sí mismo (`gen1` a `gen5`), congelando una nueva copia como rival cuando la política gana el 60 % de los puntos contra todas las copias anteriores y el 80 % contra todos los niveles de CPU. El checkpoint `best.pt` corresponde a la mejor evaluación de validación, alcanzada a los 59,5 millones de frames.

Su relevancia es acotada pero clara: es un ejemplo reproducible de self-play con SAC sobre un entorno de emulación con observaciones crudas de mando, con artefactos de evaluación publicados (rival por rival) y pesos del learner (críticos gemelos, críticos objetivo y temperatura) para continuar el entrenamiento. El repositorio en Hugging Face ocupa 0,0 GB y no registra descargas ni likes en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico SAC (Soft Actor-Critic) sobre observaciones del entorno `wiitennis.env.Match`; arquitectura de red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `best.pt`, `best.learner.pt` |

## Arquitectura y entrenamiento

La política se entrena con SAC, un algoritmo off-policy de máximo de entropía con críticos gemelos y temperatura ajustable. La observación proviene de `wiitennis.env.Match` y la acción se ejecuta sobre un Wiimote emulado, usando el acelerómetro bruto como entrada; el autor indica que hay un mando emulado por jugador para el modo de dobles. La model card no detalla el número de capas, el tamaño de las capas ocultas ni el espacio de acciones.

El procedimiento de entrenamiento tiene dos fases solapadas: primero la política `tenis1` escala el ladder de CPU del juego nivel a nivel; después juega contra copias congeladas de sí misma. Cada vez que gana el 60 % de los puntos contra todas las copias anteriores en conjunto y el 80 % contra todos los niveles de CPU en conjunto, se congela una copia como nuevo rival (`gen1` a `gen5`). El checkpoint `best.pt` es la mejor evaluación de validación del run, a 59,5 millones de frames. El fichero `best.learner.pt` incluye actor, críticos gemelos, críticos objetivo y temperatura; los críticos se ajustaron para este actor con `--fit-critic` durante 4 millones de frames contra los rivales del run.

## Capacidades

- Control de un personaje de dobles en Wii Sports Tennis a partir del acelerómetro bruto de un Wiimote emulado.
- Política estocástica por defecto; el autor indica que `greedy=True` en `actor.act(obs)` juega con la media de la distribución.
- Juego contra los 13 niveles de CPU del juego y contra copias congeladas de sí misma.
- Saque sin faltas en las evaluaciones de validación reportadas.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Investigación en self-play con SAC: el run documenta un criterio concreto de congelación de rivales (60 % contra copias previas y 80 % contra CPU) que sirve como referencia reproducible para diseñar curricula de self-play en entornos de emulación.
- Continuación de entrenamiento: `best.learner.pt` permite reanudar el entrenamiento copiándolo como `learner.pt` en una carpeta de run nueva y cargándolo con `SAC.load_nets`, sin recalcular críticos desde cero.
- Baseline para comparar algoritmos de RL: los resultados rival por rival publicados en `best.json` y `vs_sacv1.json` permiten medir la mejora de un algoritmo alternativo (PPO, TD3, Dreamer) frente a esta política SAC.
- Estudio de políticas con observaciones crudas de mando: sirve como caso de uso de aprendizaje directo desde acelerómetro sin extracción manual de características, útil para proyectos de control con sensores inerciales.
- Evaluación de robustez frente a sí misma: la tabla contra `gen1`–`gen5` (54,6 % de puntos ganados sobre 2000) y contra `sacv1` (54,2 % sobre 2004) permite analizar la dinámica de equilibrio en self-play y detectar ciclos o colapso de estrategia.
- Integración en pipelines de evaluación de emuladores: la API `Actor.load` y `actor.act(obs)` se puede invocar desde scripts de test para partidas automatizadas y generación de métricas de puntos ganados por rival.

## Benchmarks y rendimiento

Evaluación en los arranques de validación, con la política muestreando acciones:

| Rival | Puntos | Ganados |
|---|---|---|
| CPU, los 13 niveles | 2000 | 89,5 % |
| CPU, nivel máximo | ~150 | 92,2 % |
| Copias congeladas propias `gen1` a `gen5` | 2000 | 54,6 % |
| `sacv1` (checkpoint anterior del repo) | 2004 | 54,2 % |

El autor reporta que no cometió faltas de saque en estas evaluaciones. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el tamaño de la red no se detalla, por lo que la inferencia es presumiblemente ligera.
- GPU recomendadas: no disponibles; por el tipo de política (SAC sobre observaciones de un emulador) no se requieren aceleradores de datacenter.
- GPU de consumo: no se especifica compatibilidad, pero el entrenamiento y la inferencia de una política SAC de este tipo son viables en GPU de consumo; no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: carga directa con PyTorch mediante `wiitennis.sac.Actor.load("tenis1/best.pt")`; no se documentan servidores de inferencia (vLLM, TGI, llama.cpp u Ollama no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de RL para Wii Sports Tennis con los que comparar parámetros, contexto, rendimiento o licencia. El único punto de comparación interno es `sacv1`, el checkpoint anterior del mismo repositorio, frente al que esta política gana el 54,2 % de 2004 puntos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sesgos conocidos: no documentados; el entrenamiento se limita al escenario de dobles de Wii Sports Tennis y a los rivales del run.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje), pero la política puede degradarse fuera de la distribución de arranques de validación.
- Rendimiento contra sí misma apenas por encima del 50 % (54,6 % y 54,2 %), lo que indica un equilibrio débil frente a rivales de su propia familia.
- El resultado contra el nivel máximo de CPU se basa en ~150 puntos, una muestra pequeña comparada con los 2000 puntos del resto de evaluaciones.
- Los críticos de `best.learner.pt` se ajustaron con `--fit-critic` durante 4 millones de frames, por lo que no son exactamente los del entrenamiento original; conviene tenerlo en cuenta al reanudar.
- No hay información sobre el espacio de acciones, la arquitectura de red ni el entorno de emulación exacto, lo que dificulta reproducir el entrenamiento sin el repositorio de código.

## Enlaces

- Hugging Face: https://huggingface.co/juanginer/wii-tennis-rl
- Repositorio de código: https://github.com/ginerJuanUdesa/wii-tennis
