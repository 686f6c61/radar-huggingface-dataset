# jrubiosainz/microduck-game-sprinter

## Resumen

Microduck game sprinter es una política de control por aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste MicroDuck, desarrollada por el usuario jrubiosainz como entrada para la prueba de 2 metros del Microduck Arena. Se trata de un fine-tune de la política HannesVonEssen/microduck-running, a la que se aplicaron 1850 iteraciones de PPO sobre el simulador propio de la Arena (MuJoCo 3.10.0) para optimizar el tiempo de sprint en llano.

El modelo resuelve una tarea muy concreta: recorrer 2 metros en línea recta lo más rápido posible. No es un modelo de propósito general ni un modelo de lenguaje: es una red neuronal de política (61 entradas, 14 salidas) exportada a ONNX que se ejecuta a 50 Hz dentro del simulador. Su relevancia es la de un artefacto de competición reproducible: entrena en CPU, sin GPU ni datos nuevos, y documenta de forma exhaustiva las semillas, checkpoints y condiciones de evaluación.

La política ignora deliberadamente el comando de velocidad (twist) que recibe y siempre corre hacia delante a su propio ritmo. Está pensada exclusivamente para simulación y no debe cargarse en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected 61 → 512 → 256 → 128 → 14 con activación ELU; normalizador de entrada congelado e integrado en el grafo |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; el recuento no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`, entrada `obs` [1, 61], salida `actions` [1, 14], 50 Hz) más `manifest.json` (schema 2 de microduck) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de cuatro capas (61 → 512 → 256 → 128 → 14) con activación ELU, heredando la forma y el normalizador congelado de la política base HannesVonEssen/microduck-running (revisión `9f45af1f`, iteración 12.195). El entrenamiento se realizó con PPO sobre CPU dentro del runner y la física propios de la Arena, usando el playground `Vottivott/microduck-playground@828d950` y `pollen-robotics/microduck_rl@d424a0c`.

La cadena de entrenamiento parte de la política base y aplica 1850 iteraciones de PPO sobre el circuito sprint-2m (run hs1, cuyas primeras 25 iteraciones entrenaron solo un crítico nuevo). La función de recompensa premia el avance hacia delante mientras corre el cronómetro de carrera, con penalizaciones pequeñas por velocidad lateral, velocidad de guiñada, deriva hacia las paredes y caída; en hs1 el episodio termina al cruzar la línea con un bonus único equivalente a correr a 1,5 m/s por cada paso restante antes del horizonte de 2,5 s. Se usaron 96 copias paralelas del circuito, 64 pasos de control por iteración y la perturbación de arranque propia de la Arena. El checkpoint `it01850` se seleccionó entre 37 checkpoints de tres runs (hs1, s2 y s4) por ser el de menor tiempo oficial sin caídas. Un comando interno fijo (1,0 m/s de avance, cero lateral, guiñada, cabeza y cuerpo) se escribe en las 13 ranuras de comando de la observación dentro del grafo, de modo que el twist comandado se ignora.

## Capacidades

- Locomoción de sprint en línea recta sobre terreno llano en simulación, a una velocidad interna fija de 1,0 m/s.
- Finalización fiable de la prueba de 2 m: 200/200 terminaciones y 0 caídas en las semillas 1–200.
- Robustez a ruido de observación gaussiano: 20/20 terminaciones con σ = 1e-04 y con σ = 1e-03.
- Inferencia a 50 Hz con observaciones en bruto (normalizador incluido en el grafo ONNX).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No responde al comando de velocidad: la salida es independiente del twist solicitado.

## Casos de uso

- Evaluación comparativa en el Microduck Arena: sirve como entrada de referencia para la prueba sprint-2m, con un tiempo oficial de 1,048 s sobre las semillas 1–5.
- Baseline de investigación en RL para locomoción: permite reproducir una cadena PPO completa (base → 1850 iteraciones) sobre un simulador MuJoCo concreto y comparar checkpoints.
- Estudio de robustez a ruido de observación: las filas con σ = 1e-04 y σ = 1e-03 permiten analizar cómo un gait caótico amplifica diferencias de redondeo entre máquinas.
- Docencia y divulgación de RL aplicado a robótica: el entrenamiento en CPU y sin datos nuevos lo hace accesible para demostraciones en aula o talleres.
- Pruebas de integración de pipelines ONNX en robótica simulada: valida el ciclo observación (61) → política → acción (14) a 50 Hz dentro de un runner existente.
- Benchmarking de selección de checkpoints: el proceso de elegir 1 de 37 checkpoints por tiempo y ausencia de caídas es un ejemplo metodológico reutilizable.
- Análisis de sim-to-real: como caso negativo documentado (sin randomización y sin validación en hardware), sirve para ilustrar qué falta antes de transferir una política a un robot físico.

## Benchmarks y rendimiento

| Condición | Puntuación (no terminar = 50 s) | Media de los que terminan | Terminados |
|---|---|---|---|
| Semillas 1–5 (conjunto oficial) | 1,048 s | 1,048 s (peor 1,08) | 5/5 |
| Semillas 1–200 | 1,051 s | 1,051 s (p90 1,08, peor 1,12) | 200/200, 0 caídas |
| Semillas 1–5, ruido σ = 1e-04, 4 runs por semilla | 1,052–1,056 s (rango) | — | 20/20 |
| Semillas 1–5, ruido σ = 1e-03, 4 runs por semilla | 1,040–1,064 s (rango) | — | 20/20 |

En la ejecución de `arena score --event sprint-2m` sobre este archivo, el barrido de 21 velocidades comandadas entre 0,20 y 1,20 m/s devuelve siempre 1,06 s (el comando se ignora y el barrido reporta el mínimo); por semilla: seed 1 = 1,06 s, seed 2 = 1,08 s, seed 3 = 1,04 s, seed 4 = 1,02 s, seed 5 = 1,04 s, con puntuación final de 1,048 s y 5/5 terminados. Los tiempos locales son indicativos y pueden diferir en centésimas en la máquina de la Arena. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una MLP pequeña (61 → 512 → 256 → 128 → 14) que cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se requiere GPU; el autor entrenó e infirió en CPU.
- ¿Cabe en GPU de consumo? Sí, con cualquier GPU de consumo, aunque es innecesaria; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`), el runner de la Arena y el playground `Vottivott/microduck-playground` con MuJoCo 3.10.0.
- Latencia y throughput: inferencia a 50 Hz según la model card; no se publican cifras de latencia por paso ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (sprint-2m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-sprinter | no disponible (MLP 61→512→256→128→14) | no aplica | 1,048 s (semillas 1–5); 200/200 sin caídas | Apache-2.0 | Hugging Face, 65 descargas |
| HannesVonEssen/microduck-running (base) | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Referencia sprint-2m de Pollen (revisión `8f3bfe59` de este repo) | 37 parámetros (wrapper CMA-ES) | no aplica | 3,156 s en el tablero de la Arena | Apache-2.0 | Hugging Face |
| Fine-tune PPO previo de Pollen sprint-2m (revisión `f6241b55`) | no disponible | no aplica | 1,084 s en el tablero de la Arena | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Ignora el twist comandado: siempre corre hacia delante a su propio ritmo y nunca se detiene por sí mismo; no es apto para control direccional.
- Solo simulación: nunca se ha ejecutado en hardware y se entrenó sin randomización sim-to-real. No debe cargarse en un MicroDuck físico.
- La política base, según su propia model card, tampoco está validada en hardware.
- Tiempos locales indicativos: la máquina de la Arena puede diferir en centésimas de segundo, y un gait caótico amplifica las diferencias de redondeo entre máquinas.
- Riesgo de caída no nulo fuera de las condiciones evaluadas: el checkpoint hs1 it2025, más rápido (1,044 s), cayó en dos de las semillas 1–200 y fue descartado.
- Sesgos conocidos: no se documentan sesgos sociales por no tratarse de un modelo de lenguaje; el sesgo relevante es el sobreajuste al circuito y a las condiciones de la Arena.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de validación en hardware limita su aplicabilidad real.
- Sin datos de benchmarks estándar ni de rendimiento en otras tareas de locomoción distintas del sprint en llano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter
- Modelo base: https://huggingface.co/HannesVonEssen/microduck-running
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Playground de entrenamiento: https://github.com/Vottivott/microduck-playground/commit/828d950134e29a8d04cbb51720a22c8729047fb7
- Repositorio de RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl/commit/d424a0c899f6b33cbd3daeb279913134349c0b63
- Primera revisión del repo: https://huggingface.co/jrubiosainz/microduck-game-sprinter/tree/8f3bfe597c11e1d25ff8a50ca02386da6322c8ec
- Segunda revisión del repo: https://huggingface.co/jrubiosainz/microduck-game-sprinter/tree/f6241b55b1c44fa3f49c1ab113b1778dead2ec5a
