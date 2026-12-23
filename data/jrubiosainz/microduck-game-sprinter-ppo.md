# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

`microduck-game-sprinter-ppo` es una política de control para el robot simulado Microduck, desarrollada por el usuario `jrubiosainz` como participación en la prueba de Sprint de 2 m de la Microduck Arena de Pollen Robotics. Se trata de un ajuste fino (fine-tune) de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` mediante aprendizaje por refuerzo con PPO, entrenada íntegramente en CPU dentro del simulador de la propia Arena (MuJoCo 3.10.0, runner versión 4).

El modelo resuelve una tarea concreta de locomoción: recorrer un circuito de 2 m con cambios de rasante (llano, subida, llano, subida y llano) en el menor tiempo posible. La red mantiene la arquitectura de la referencia, un perceptrón multicapa de 61 entradas a 14 salidas con capas ocultas de 512, 256 y 128 neuronas y activación ELU, con el normalizador de entradas congelado.

Su relevancia es acotada pero clara: demuestra que es posible obtener una política competitiva (1,092 s de media en las semillas oficiales, 200/200 finalizaciones sin caídas en las semillas 1-200) sin GPU, sin datos nuevos y sin cómputo de pago, únicamente con PPO sobre el simulador. La política ignora por completo la velocidad comandada y está pensada exclusivamente para simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) 61 → 512 → 256 → 128 → 14 con activación ELU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX, precisión no especificada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el repositorio base tampoco declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La política es un MLP de cuatro capas con dimensiones 61 → 512 → 256 → 128 → 14 y activación ELU, la misma forma que la referencia de Pollen Robotics (revisión `3e59e802`, `policy.onnx` con sha256 `adbc1594ccfc…`). El normalizador de entradas se mantiene congelado y está integrado en el grafo ONNX, de modo que la entrada son observaciones en bruto de 61 dimensiones y la salida son 14 acciones a 50 Hz. Un comando interno fijo (velocidad hacia delante de 0,55 m/s, velocidad lateral, velocidad angular de guiñada, cabeza y cuerpo a cero) se escribe en los 13 slots de comando de la observación dentro del propio grafo, por lo que la velocidad comandada externamente se ignora.

El entrenamiento se realizó con PPO en CPU dentro del runner y la física de la Arena (MuJoCo 3.10.0, runner versión 4), sobre una cadena de fases: 375 iteraciones PPO sobre sprint-2m (run r1), 3075 iteraciones sobre hill-climb-1m5 (runs h1, h2 y h4), 350 iteraciones sobre sprint-2m (run s2), 2250 iteraciones sobre hill-climb-1m5 (run h5) y 2025 iteraciones sobre sprint-2m (run s4). En varias fases se reinició el crítico y se entrenó en solitario durante las primeras 15 o 25 iteraciones. La recompensa combina progreso hacia delante mientras corre el reloj de carrera, penalizaciones pequeñas por velocidad lateral, velocidad de guiñada, deriva hacia las paredes y caídas, y en las fases h4, s2, h5 y s4 un bonus único al cruzar la línea equivalente a la recompensa de correr a 1,5 m/s por cada paso restante hasta el horizonte de 2,5 s. Se usaron 96 copias paralelas del circuito en s4 (192 en r1, 144 en h1, 96 en h2, h4, s2 y h5), 64 pasos de control por iteración y la perturbación de inicio propia de la Arena. El checkpoint seleccionado fue `it02025` de la run s4.

## Capacidades

- Control de locomoción en simulación: recorrido del circuito sprint-2m (llano, subida, llano, subida y llano) con tiempos de 1,08-1,10 s en las semillas oficiales.
- Política reactiva a 50 Hz con observación de 61 dimensiones y salida de 14 acciones.
- Robustez a ruido de observación: con ruido gaussiano σ = 1e-04 y σ = 1e-03, 20/20 finalizaciones en ambos casos con rangos de 1,088-1,096 s.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No responde a comandos de velocidad: la velocidad comandada se ignora dentro del grafo.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: la política puede cargarse directamente en el runner de la Arena para la prueba sprint-2m y compararse con otras entradas mediante `arena score --event sprint-2m`, que en este archivo reporta 1,092 s con 5/5 finalizaciones.
- Estudio de robustez numérica en simulación: las filas de ruido de la model card (σ = 1e-04 y σ = 1e-03, 4 ejecuciones por semilla) sirven como referencia para analizar cómo amplifica el ruido una marcha caótica y para validar reproducibilidad entre máquinas.
- Referencia de entrenamiento con PPO en CPU: la cadena documentada de runs (r1, h1, h2, h4, s2, h5, s4) y la configuración de recompensa sirven como plantilla reproducible para quien quiera repetir el ajuste fino sin GPU ni datos nuevos.
- Benchmark de políticas de locomoción en circuitos con rasante: el resultado de 200/200 finalizaciones sin caídas en las semillas 1-200 (p90 1,12 s, peor caso 1,18 s) permite fijar una línea base cuantitativa para comparar políticas entrenadas con otros algoritmos.
- Integración en pipelines de evaluación automatizada: el formato ONNX con normalizador integrado y el manifiesto en esquema 2 permiten cargar la política desde herramientas compatibles con `microduck_rl` sin pasos de preprocesado adicionales.
- Docencia y divulgación de RL aplicado a robótica: el caso ilustra de forma concreta cómo una recompensa bien diseñada (progreso, penalizaciones laterales y bonus por cruzar la línea) y un número moderado de iteraciones PPO producen una política competitiva en una tarea de sprint.

## Benchmarks y rendimiento

| Evaluación | Resultado | Finalizaciones |
|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,092 s de media (peor 1,10 s) | 5/5 |
| Semillas 1-200 | 1,094 s de media (p90 1,12 s, peor 1,18 s) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | rango 1,088-1,092 s | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | rango 1,088-1,096 s | 20/20 |
| Barrido de 21 velocidades comandadas (0,20-1,20 m/s) | 1,08 s en todas las velocidades | 5/5 |

El barrido de velocidades da el mismo tiempo en todos los puntos porque el comando se ignora y el barrido reporta el valor más bajo; la puntuación final se calcula a 0,20 m/s. Los tiempos locales son indicativos: la máquina de la Arena puede diferir en unas centésimas de segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política es un MLP pequeño, por lo que la inferencia cabe en CPU sin problema.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó íntegramente en CPU y no se empleó GPU ni cómputo de pago.
- Cabe en GPU de consumo: sí, aunque no es necesario; el modelo está pensado para ejecutarse en CPU dentro del runner de la Arena.
- Opciones de despliegue: runner de la Microduck Arena (MuJoCo 3.10.0, runner versión 4), carga directa de `policy.onnx` con el manifiesto `manifest.json` en esquema 2 de microduck policy manifest, y herramientas de `microduck_rl` de Pollen Robotics.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz dentro del simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-sprinter-ppo` | MLP PPO fine-tune | no disponible | 61 dimensiones, 50 Hz | 1,092 s en semillas 1-5; 200/200 finalizaciones | no disponible | Hugging Face, 661 descargas |
| `pollen-robotics/microduck-sprint-2m-reference` | MLP referencia | no disponible | 61 dimensiones, 50 Hz | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base) |
| Otras entradas de la Microduck Arena | políticas de control | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face Spaces |

La comparación directa con la referencia de Pollen no es posible con los datos disponibles: la model card no incluye los tiempos de la política base, solo indica que esta es un fine-tune suyo con la misma forma de red y el normalizador congelado.

## Limitaciones y advertencias

- No apta para robot real: la política ignora la velocidad comandada, siempre corre hacia delante a su propio ritmo y nunca se detiene por sí sola; solo se ha ejecutado en simulación y se entrenó sin aleatorización sim-to-real. La model card advierte explícitamente de que no debe cargarse en un Microduck físico.
- Comportamiento fijo: al ignorar el comando de velocidad, no sirve para tareas que requieran control de velocidad, parada o navegación guiada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Limitaciones de contexto o idioma: no aplica; la política consume observaciones de 61 dimensiones a 50 Hz.
- Restricciones de licencia: el repositorio no declara licencia y el repositorio base tampoco declara licencia propia, por lo que el uso comercial queda sin definir.
- Caveat de producción: los tiempos locales pueden diferir en unas centésimas de segundo respecto a la máquina de la Arena; además, la marcha es caótica y amplifica las diferencias de redondeo en coma flotante entre máquinas, motivo por el que la model card incluye pruebas con ruido de observación.
- Dependencia del entorno: la política está entrenada para el circuito específico de la prueba sprint-2m (llano, subida, llano, subida y llano) y para la física de MuJoCo 3.10.0 con el runner versión 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
