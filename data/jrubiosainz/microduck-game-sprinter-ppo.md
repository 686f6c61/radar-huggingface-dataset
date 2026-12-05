# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

El modelo `microduck-game-sprinter-ppo` es una política de control para robótica entrenada mediante aprendizaje por refuerzo (PPO) y publicada por el usuario jrubiosainz como participante del Sprint de 2 m de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal que mapea observaciones del robot Microduck (61 entradas) a acciones de control (14 salidas) a 50 Hz, empaquetada en formato ONNX. Se trata de un fine-tune del modelo de referencia `pollen-robotics/microduck-sprint-2m-reference`, al que se aplicaron varias rondas de PPO dentro del simulador oficial del Arena (MuJoCo 3.10.0, runner versión 4).

El modelo resuelve una tarea muy concreta: recorrer el circuito de sprint de 2 m (plano, colina, plano, colina y plano) lo más rápido posible en simulación. Según la model card, completa los 200 seeds oficiales sin caídas y con un tiempo medio de 1,088 s. Su relevancia es acotada: es una entrada de competición en un entorno de simulación, no un componente listo para producción ni para un robot físico.

La arquitectura es una red feedforward pequeña (61 → 512 → 256 → 128 → 14 con activación ELU) que conserva el normalizador de entradas congelado del modelo base. El entrenamiento se hizo íntegramente en CPU, sin GPU, sin datos nuevos y sin cómputo de pago. La política ignora el comando de velocidad externo: el twist de avance se escribe dentro del grafo con un valor fijo de 0,55 m/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feedforward (MLP) 61 → 512 → 256 → 128 → 14, activación ELU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión original) |
| Idiomas soportados | no aplica |
| Licencia | no disponible (el repo base no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Entrada | `obs` `[1, 61]`, observaciones en crudo (normalizador incluido en el grafo) |
| Salida | `actions` `[1, 14]` |
| Frecuencia de control | 50 Hz |
| Modelo base | pollen-robotics/microduck-sprint-2m-reference (revision `3e59e802`) |
| Tarea | robótica / reinforcement learning (pipeline: robotics) |
| Simulador | MuJoCo 3.10.0, runner versión 4 (Arena de Pollen Robotics) |

## Arquitectura y entrenamiento

La política es una red MLP de cuatro capas con activación ELU que hereda la forma exacta de la red de referencia de Pollen Robotics (61 entradas, 14 salidas) y mantiene congelado su normalizador de entradas. El entrenamiento se realizó con PPO sobre CPU dentro del runner y la física del propio Arena, en una cadena de runs encadenados: 375 iteraciones sobre sprint-2m (r1), 3.075 iteraciones sobre hill-climb-1m5 repartidas en tres runs (h1 hasta la iteración 1049, h2 ramificado desde ahí hasta 2799, h4 desde 2799), 350 iteraciones de vuelta en sprint-2m (s2), 2.250 iteraciones en hill-climb-1m5 (h5) y 2.500 iteraciones finales en sprint-2m (s4). En varios runs las primeras 15 o 25 iteraciones entrenaron solo un crítico nuevo antes de reanudar el actor.

La innovación técnica principal es la gestión de la recompensa y del currículo: recompensa por progreso hacia delante mientras corre el cronómetro de carrera, penalizaciones pequeñas por velocidad lateral, tasa de giro, deriva hacia las paredes y caída; en los runs h4, s2, h5 y s4 el episodio termina al cruzar la línea, con un bonus único equivalente a correr a 1,5 m/s por cada paso restante antes del horizonte de 2,5 s. Se usaron 96 copias paralelas del circuito en s4 (192 en r1, 144 en h1, 96 en h2, h4, s2 y h5), 64 pasos de control por iteración y la perturbación de arranque propia del Arena. El comando de avance fijo (0,55 m/s, cero lateral, cero giro) se escribe en las 13 ranuras de comando de la observación dentro del grafo, de modo que el twist ordenado externamente se ignora.

## Capacidades

- Control locomotor de sprint en simulación: recorre el circuito de 2 m (plano, colina, plano, colina, plano) a una velocidad interna fija de 0,55 m/s.
- Estabilidad: 200/200 finalizaciones y 0 caídas en los seeds 1-200 según la model card.
- Robustez a ruido de observación: completa 20/20 ejecuciones con ruido gaussiano σ = 1e-04 y σ = 1e-03 sobre cada observación.
- Inferencia determinista a 50 Hz con observaciones en crudo (normalizador integrado en el grafo ONNX).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No responde al comando de velocidad: ignora el twist ordenado y no se detiene por sí mismo.
- Sin capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para el Sprint de 2 m y permite comparar tiempos y tasas de finalización con otras políticas sobre los mismos seeds oficiales.
- Estudio de currículos de RL: la cadena de runs alternando sprint-2m y hill-climb-1m5 documentada en la model card es un ejemplo reproducible de entrenamiento por etapas con reinicio del crítico, útil para investigar estabilidad del entrenamiento PPO.
- Análisis de robustez a ruido numérico: las filas de ruido σ = 1e-04 y σ = 1e-03 permiten estudiar cómo un gait caótico amplifica diferencias de redondeo en coma flotante entre máquinas.
- Docencia de reinforcement learning: el modelo, pequeño y entrenado en CPU, es un caso práctico de PPO con recompensas densas y bonus terminal para cursos y tutoriales.
- Pruebas de integración de la librería `microduck`: el `manifest.json` en schema 2 y el `policy.onnx` permiten validar pipelines de publicación y carga de políticas de Pollen Robotics.
- Investigación de sim-to-real: como caso negativo documentado (sin randomización sim-to-real), ilustra qué falta para transferir una política de este tipo a hardware físico.
- Reproducción de experimentos: la provenance guardada en `metadata_props` (`microduck_game_*`) facilita rastrear el checkpoint y la cadena de runs que originaron el modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (runner del Arena, puntuación con no-finalización = 50 s):

| Ejecución local | Puntuación | Media de finalizadores | Finalizados |
|---|---|---|---|
| Seeds 1-5 (conjunto oficial) | 1,084 s | 1,084 s (peor 1,14) | 5/5 |
| Seeds 1-200 | 1,088 s | 1,088 s (p90 1,10, peor 1,16) | 200/200, 0 caídas |
| Seeds 1-5 con ruido σ = 1e-04, 4 ejecuciones por seed | 1,084-1,092 s (rango) | no disponible | 20/20 |
| Seeds 1-5 con ruido σ = 1e-03, 4 ejecuciones por seed | 1,092-1,096 s (rango) | no disponible | 20/20 |

Salida de `arena score --event sprint-2m`: el barrido de 21 velocidades comandadas entre 0,20 y 1,20 m/s devuelve 1,08 s en todos los casos (el comando se ignora), con tiempos por seed de 1,08 s, 1,06 s, 1,06 s, 1,08 s y 1,14 s. El autor advierte que los tiempos locales son indicativos y pueden diferir en centésimas en la máquina del Arena. No se han publicado comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una MLP de cuatro capas en ONNX y el autor lo entrenó e infirió en CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU moderna basta para la inferencia a 50 Hz.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, aunque es innecesaria.
- Opciones de despliegue: ONNX Runtime (formato nativo del archivo `policy.onnx`), integración con la librería `microduck` y el runner del Arena (MuJoCo 3.10.0, runner versión 4).
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-game-sprinter-ppo (este) | MLP 61→512→256→128→14, ELU | obs [1,61] / actions [1,14] | PPO sobre el base, en CPU, en el Arena | no disponible | Hugging Face |
| pollen-robotics/microduck-sprint-2m-reference | MLP de referencia de Pollen | misma forma que este modelo | no disponible en la información | no disponible (el repo base no declara licencia) | Hugging Face |
| Otras entradas de la Microduck Arena | políticas de RL para la misma tarea | no disponible | no disponible | no disponible | Hugging Face Spaces |

La información disponible no incluye datos de rendimiento de la referencia ni de otras entradas de la Arena, por lo que no es posible establecer una comparación cuantitativa más allá de la forma de la red y del origen del entrenamiento.

## Limitaciones y advertencias

- No apto para robot real: la política solo se ha ejecutado en simulación y se entrenó sin randomización sim-to-real; el autor pide explícitamente no cargarla en un Microduck físico.
- Ignora el comando de velocidad: el twist de avance está fijado a 0,55 m/s dentro del grafo y el modelo nunca se detiene por sí mismo.
- Licencia no disponible: ni este repo ni el modelo base declaran licencia, lo que impide determinar condiciones de uso comercial.
- Sesgos conocidos: no documentados; el modelo opera en un dominio de simulación acotado y no hay información sobre sesgos de comportamiento.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero el gait es caótico y sensible al ruido numérico, como muestran las filas de ruido de la model card.
- Limitaciones de contexto e idioma: no aplica; no es un modelo de lenguaje ni procesa texto.
- Caveat de producción: los tiempos locales pueden diferir en centésimas respecto a la máquina del Arena, y el rendimiento está atado a la versión del runner y de MuJoCo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
