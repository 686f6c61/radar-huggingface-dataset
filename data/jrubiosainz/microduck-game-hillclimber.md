# jrubiosainz/microduck-game-hillclimber

## Resumen

microduck-game-hillclimber es una política de control para el robot cuadrúpedo Microduck de Pollen Robotics, presentada como participante en la prueba de subida de 1,5 m de la Microduck Arena. No es un modelo de lenguaje: es una red neuronal de política (policy) que genera comandos motores a partir de observaciones proprioceptivas, empaquetada en ONNX para su ejecución en simulación.

Técnicamente es un fine-tune con PPO de la referencia pollen-robotics/microduck-sprint-2m-reference. La red conserva la forma de la referencia (61 → 512 → 256 → 128 → 14 con activación ELU) y su normalizador de entrada congelado, y fue reentrenada íntegramente en CPU dentro del simulador del propio Arena (MuJoCo 3.10.0, runner versión 4). El resultado es una política que completa el circuito de subida en 1,120 s sobre las semillas oficiales, con 200/200 llegadas y cero caídas en las semillas 1-200.

Su relevancia es acotada y muy específica: sirve como referencia reproducible de entrenamiento por refuerzo en CPU para robótica de bajo coste, y como entrada de benchmark en la Arena. No es apta para despliegue físico: ignora el comando de velocidad y nunca se ha entrenado con aleatorización sim-to-real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red densa feedforward 61 → 512 → 256 → 128 → 14, activación ELU |
| Parámetros totales | no disponible (calculable: ~360.000 pesos aproximadamente según la forma de la red) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, ventana de observación única de 61 valores) |
| Tipos de cuantización | no disponible (pesos exportados en ONNX de precisión nativa) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible (el repo base de Pollen Robotics tampoco declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) + manifiesto JSON (`manifest.json`, esquema 2) |
| Entrada | tensor `obs` de forma [1, 61] |
| Salida | tensor `actions` de forma [1, 14] |
| Frecuencia de control | 50 Hz |
| Modelo base | pollen-robotics/microduck-sprint-2m-reference (revisión 3e59e802) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de cuatro capas con activación ELU, sin recurrencia ni atención. Recibe 61 valores de observación crudos (el normalizador de la referencia está integrado en el grafo ONNX) y emite 14 acciones motoras. Dentro del grafo se escriben además 13 valores de comando fijos en los huecos de observación correspondientes, de modo que la velocidad ordenada externamente se ignora por completo: el robot siempre avanza a su propio ritmo (comando interno de 0,55 m/s).

El entrenamiento se realizó con PPO en CPU, sin GPU, sin datos nuevos y sin cómputo de pago, en dos fases encadenadas. Primero, 375 iteraciones PPO sobre sprint-2m (run r1, con las 15 primeras iteraciones dedicadas solo a un crítico nuevo). Después, 3.425 iteraciones sobre el circuito hill-climb-1m5 (run h1 hasta la iteración 1049, y run h2 ramificado desde ese checkpoint). Se usaron 144 copias paralelas del circuito hasta la iteración 1049 y 96 a partir de la 1050, con 64 pasos de control por iteración y la perturbación de arranque propia del Arena. La función de recompensa premia el progreso hacia delante mientras corre el cronómetro y penaliza velocidad lateral, velocidad de guiñada, deriva hacia las paredes y caídas. El checkpoint seleccionado es `it03425`, validado previamente en 20 semillas retenidas (1001-1020) sin caídas.

## Capacidades

- Locomoción cuadrúpeda simulada: completar el circuito de subida de 1,5 m de la Microduck Arena.
- Control a 50 Hz con observaciones proprioceptivas crudas y salida de 14 acciones.
- Robustez a ruido de observación: completa 20/20 ejecuciones con ruido gaussiano σ = 1e-04 y σ = 1e-03 sobre todas las observaciones.
- Reproducibilidad determinista por semilla en el runner del Arena (versión 4, MuJoCo 3.10.0).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No responde a comandos de velocidad: ignora el twist ordenado.

## Casos de uso

- Benchmark de referencia en la Microduck Arena: sirve como entrada de la prueba de subida de 1,5 m y permite comparar políticas de otros participantes bajo el mismo runner y las mismas semillas.
- Reproducción de experimentos de RL en CPU: el pipeline completo (PPO sobre MuJoCo con 96-144 entornos paralelos) se ejecuta sin GPU, útil para laboratorios con hardware limitado.
- Estudio de robustez a ruido numérico: las filas de ruido σ = 1e-04 y 1e-03 documentan cómo un paso caótico amplifica diferencias de redondeo entre máquinas, un caso práctico para evaluar estabilidad de políticas.
- Docencia de reinforcement learning aplicado a robótica: el modelo y su manifiesto permiten diseccionar un ciclo completo de fine-tune PPO sobre una referencia publicada.
- Validación de herramientas de publicación: el `manifest.json` se generó con el código de publicación `microduck_rl` de Pollen, por lo que sirve para probar pipelines de empaquetado de políticas.
- Pruebas de integración del runner del Arena: al ser determinista por semilla y con tiempos documentados, permite verificar regresiones del simulador entre versiones.
- No debe usarse en un robot físico bajo ninguna circunstancia (ver limitaciones).

## Benchmarks y rendimiento

Resultados declarados por el autor con el runner del Arena:

| Ejecución | Puntuación (no llegada = 60 s) | Media de llegadas | Llegadas |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,120 s | 1,120 s (peor 1,14) | 5/5 |
| Semillas 1-200 | 1,114 s | 1,114 s (p90 1,14, peor 1,46) | 200/200, 0 caídas |
| Semillas 1-5, ruido σ = 1e-04, 4 ejecuciones por semilla | 1,116-1,124 s | no disponible | 20/20 |
| Semillas 1-5, ruido σ = 1e-03, 4 ejecuciones por semilla | 1,112-1,120 s | no disponible | 20/20 |

Desglose por semilla en el barrido oficial: semilla 1 = 1,10 s; semilla 2 = 1,12 s; semilla 3 = 1,14 s; semilla 4 = 1,12 s; semilla 5 = 1,12 s. El barrido de 18 velocidades comandadas (0,15-1,00 m/s) devuelve 1,10 s en todas ellas, confirmando que el comando se ignora. El autor advierte que los tiempos locales pueden diferir en centésimas en otra máquina. No se han publicado comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se entrenó y se ejecuta enteramente en CPU; el tamaño del repo es 0,0 GB y la red tiene del orden de 360.000 pesos, por lo que cabe en cualquier equipo convencional.
- VRAM: no requiere GPU. Uso en GPU opcional y trivial (menos de 1 GB en cualquier tarjeta).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para el forward pass a 50 Hz.
- Cabe en GPU de consumo: sí, en cualquier modelo, aunque no es necesario.
- Despliegue: runtime ONNX (onnxruntime) o el runner del Arena; el manifiesto sigue el esquema 2 de `microduck_rl` de Pollen. No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se han publicado cifras de latencia del forward pass.
- Entrenamiento: PPO en CPU con 96-144 entornos paralelos; no requiere GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-game-hillclimber | Política MLP (61→512→256→128→14) | obs [1,61] / acciones [1,14] | PPO, 3.425 iteraciones sobre hill-climb-1m5 | no disponible | Hugging Face, ONNX |
| pollen-robotics/microduck-sprint-2m-reference | Política MLP de referencia | misma forma | entrenamiento original de Pollen | no disponible | Hugging Face |
| Otras entradas de la Microduck Arena | políticas varias | no disponible | no disponible | no disponible | Hugging Face Spaces |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa de tiempos.

## Limitaciones y advertencias

- No apta para robot físico: solo se ha ejecutado en simulación y se entrenó sin aleatorización sim-to-real. El autor prohíbe explícitamente cargarla en un Microduck real.
- Ignora el comando de velocidad: avanza siempre en línea recta a su ritmo y nunca se detiene por sí sola, lo que la inutiliza para control teleoperado o navegación dirigida.
- Licencia no declarada: ni este repo ni el modelo base declaran licencia, lo que genera incertidumbre sobre el uso comercial y la redistribución.
- Dependencia del runner: los tiempos son sensibles a la versión del simulador (MuJoCo 3.10.0, runner v4); otra máquina puede diferir en centésimas o más por amplificación caótica de la marcha.
- Sin datos de sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco hay evaluación de generalización fuera del circuito de subida.
- Riesgo de sobreajuste al circuito: el entrenamiento se hizo sobre un único evento (hill-climb-1m5) con comando fijo; no hay evidencia de transferencia a otras pistas o tareas.
- Sin benchmarks comparativos publicados frente a otras políticas de la Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
