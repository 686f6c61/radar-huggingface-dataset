# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

microduck-game-sprinter-ppo es una política de control para robots cuadrúpedos de tipo Microduck, desarrollada por jrubiosainz como participante del evento Sprint de 2 m de la Microduck Arena organizada por Pollen Robotics. Se trata de un fine-tune de la política de referencia pollen-robotics/microduck-sprint-2m-reference, reentrenada con PPO (Proximal Policy Optimization) sobre la propia física y el runner del simulador del Arena, sin uso de GPU ni de datos adicionales.

El modelo resuelve una tarea muy concreta: recorrer un circuito de sprint de 2 m, además de una variante con colina (hill-climb-1m5), en el menor tiempo posible dentro del simulador MuJoCo. La red mantiene la arquitectura original de la referencia (perceptrón de 61 entradas, capas de 512, 256 y 128 neuronas con activación ELU, y 14 salidas) y conserva congelado el normalizador de entradas. Su relevancia es acotada: es una entrada de competición en simulación, no un modelo de propósito general.

Es importante subrayar que la política ignora la velocidad comandada: escribe un comando interno fijo de 0,55 m/s en las ranuras de observación dentro del grafo, de modo que siempre avanza a su propio ritmo y nunca se detiene por sí sola. No incorpora aleatorización sim-to-real y solo ha sido evaluada en simulación, por lo que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (61 → 512 → 256 → 128 → 14, activación ELU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el repo base no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`, entrada `obs` [1, 61], salida `actions` [1, 14], 50 Hz) |

## Arquitectura y entrenamiento

La política es una red neuronal feedforward de cuatro capas (61 entradas, 512, 256 y 128 unidades ocultas, 14 salidas) con activación ELU, heredada de la referencia de Pollen Robotics (revisión `3e59e802`). El normalizador de observaciones de la referencia se mantiene congelado y está integrado dentro del grafo ONNX, de modo que la entrada son observaciones en bruto. La frecuencia de control es de 50 Hz.

El entrenamiento consistió en una cadena de fine-tunes con PPO ejecutados íntegramente en CPU dentro del runner y la física del Arena (MuJoCo 3.10.0, versión 4 del runner). La secuencia fue: 375 iteraciones PPO sobre sprint-2m (run r1), 3075 iteraciones sobre hill-climb-1m5 (runs h1, h2 y h4 encadenados con reinicios del crítico), y finalmente 1425 iteraciones de vuelta sobre sprint-2m (run s2). Se usaron entre 96 y 192 copias paralelas del circuito por iteración, con 64 pasos de control cada una y la perturbación de arranque propia del Arena. La función de recompensa premia el progreso hacia delante mientras corre el cronómetro, con penalizaciones por velocidad lateral, tasa de giro, deriva hacia las paredes y caída; en las fases finales se añadió un bonus por cruzar la línea de meta. El checkpoint seleccionado es `it01425` del run s2.

## Capacidades

- Control locomotor de un cuadrúpedo Microduck en simulación: marcha de sprint en línea recta a un ritmo interno fijo.
- Recorrido de circuitos con colina (hill-climb-1m5) y terreno plano (sprint-2m).
- Robustez a ruido gaussiano en observaciones (evaluado con σ = 1e-04 y σ = 1e-03).
- Inferencia determinista a 50 Hz en CPU mediante ONNX.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo de razonamiento, visión ni audio.

## Casos de uso

- Participación en la Microduck Arena (evento sprint-2m): el modelo está diseñado específicamente para obtener una puntuación competitiva en este evento, con 1,164 s en las semillas oficiales.
- Referencia de baseline en investigación de RL: sirve como punto de comparación para nuevos fine-tunes sobre la política de Pollen Robotics, ya que documenta la cadena completa de iteraciones y checkpoints.
- Estudio de robustez ante ruido de observación: las filas de ruido del model card permiten analizar cómo un gait caótico amplifica diferencias de redondeo en coma flotante entre máquinas.
- Evaluación de pipelines de simulación: útil para validar el runner v4 del Arena y el formato de manifiesto de políticas `microduck_rl`.
- Reproducción de experimentos de PPO en CPU: la descripción detallada de hiperparámetros, número de entornos paralelos y reinicios del crítico facilita replicar el proceso en hardware sin GPU.
- Docencia y demostración de entrenamiento por refuerzo: ejemplo compacto de cómo un fine-tune con PPO sobre un simulador físico concreto mejora una política de referencia en una tarea acotada.

## Benchmarks y rendimiento

| Evaluación (runner del Arena) | Puntuación (no finisher = 50 s) | Media de finishers | Finalizados |
|---|---|---|---|
| Semillas 1–5 (conjunto oficial) | 1,164 s | 1,164 s (peor 1,18) | 5/5 |
| Semillas 1–200 | 1,162 s | 1,162 s (p90 1,18, peor 1,24) | 200/200, 0 caídas |
| Semillas 1–5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 1,164–1,172 s (rango) | — | 20/20 |
| Semillas 1–5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 1,160–1,168 s (rango) | — | 20/20 |

El barrido de `arena score --event sprint-2m` sobre 21 velocidades comandadas (0,20–1,20 m/s) devuelve 1,14 s en todas ellas, lo que confirma que el comando se ignora. Los tiempos locales son indicativos y pueden diferir en centésimas según la máquina del Arena.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU (el entrenamiento se hizo íntegramente en CPU).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna basta para ejecutar un grafo ONNX de este tamaño.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`), o el runner propio del Arena y la librería `microduck`.
- Latencia y throughput: control a 50 Hz; no se publican cifras de latencia por inferencia más allá de la frecuencia de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-game-sprinter-ppo | no disponible (MLP 61→512→256→128→14) | no aplica | 1,164 s en semillas oficiales, 200/200 finalizados | no disponible | Hugging Face |
| pollen-robotics/microduck-sprint-2m-reference | no disponible (misma topología) | no aplica | referencia base, sin datos de tiempo publicados en esta ficha | no disponible | Hugging Face |
| Otros participantes del Sprint de 2 m del Arena | no disponible | no aplica | no disponible | no disponible | Hugging Face Spaces del Arena |

## Limitaciones y advertencias

- La política ignora la velocidad comandada: siempre avanza a su ritmo interno de 0,55 m/s y nunca se detiene por sí sola.
- Solo ha sido entrenada y evaluada en simulación; no incorpora aleatorización sim-to-real y no debe cargarse en un robot Microduck físico.
- El gait es caótico y sensible a diferencias de coma flotante entre máquinas, lo que puede alterar los tiempos en centésimas o décimas.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta herramientas ni agentes.
- El repositorio base no declara licencia propia, por lo que el uso comercial queda sin marco legal explícito; conviene contactar con el autor o con Pollen Robotics antes de cualquier uso productivo.
- Los resultados de las semillas 1–200 son locales y el propio autor los califica de indicativos.
- No se han publicado datos de sesgos, alucinación ni cobertura idiomática porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
