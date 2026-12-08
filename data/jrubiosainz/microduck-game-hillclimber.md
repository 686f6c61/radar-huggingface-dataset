# jrubiosainz/microduck-game-hillclimber

## Resumen

Microduck game hill climber es una política de control entrenada por refuerzo para el robot cuadrúpedo de bajo coste Microduck, desarrollado originalmente por Pollen Robotics. Se trata de un fine-tune de la política de referencia `pollen-robotics/microduck-sprint-2m-reference`, reentrenada con PPO para completar la prueba de subida de 1,5 metros de la Microduck Arena, un entorno de competición basado en el simulador MuJoCo. El modelo no es un modelo de lenguaje ni un transformer generativo: es una red neuronal densa que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz.

La relevancia del modelo es acotada y muy específica: demuestra que es posible afinar una política de locomoción de referencia con recursos mínimos (PPO sobre CPU, sin GPU, sin datos nuevos y sin cómputo de pago) hasta obtener un rendimiento competitivo en un circuito concreto. El autor reporta 200/200 finalizaciones sin caídas en las semillas 1-200, con un tiempo medio de 0,965 s sobre un objetivo de 1,5 m.

Conviene subrayar que se trata de un artefacto exclusivamente de simulación, sin aleatorización sim-to-real y con una limitación funcional explícita: ignora por completo el comando de velocidad, ya que este se escribe de forma fija dentro del grafo de la red. No está pensado para su despliegue en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (perceptrón multicapa) 61 → 512 → 256 → 128 → 14, activación ELU |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; el conteo exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada fija de 61 dimensiones) |
| Tipos de cuantizacion | no disponible; pesos exportados en ONNX (float32 presumiblemente) |
| Idiomas soportados | no aplica (modelo robótico, no lingüístico) |
| Licencia | no disponible (el repo base tampoco declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`, entrada `obs` [1, 61], salida `actions` [1, 14], 50 Hz) más `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La política es una red densa de cuatro capas con activación ELU y una forma de entrada/salida idéntica a la de la referencia de Pollen Robotics: 61 observaciones de entrada y 14 acciones de salida, ejecutadas a 50 Hz. El normalizador de entrada se mantiene congelado respecto al modelo base y se ha integrado dentro del grafo ONNX, de modo que la red consume observaciones en crudo. Los 13 slots de comando de la observación se rellenan internamente con un comando fijo (velocidad frontal 0,55 m/s, velocidad lateral, velocidad de guiñada, cabeza y cuerpo a cero), lo que provoca que la orden de twist externa sea ignorada.

El entrenamiento consistió en una cadena larga de fine-tunes con PPO ejecutados íntegramente en CPU dentro del propio runner y la física de la Arena (MuJoCo 3.10.0, runner versión 4). La secuencia incluye 375 iteraciones sobre sprint-2m, 3075 sobre hill-climb-1m5 repartidas en varias ejecuciones ramificadas, 350 de vuelta a sprint-2m y 7025 adicionales sobre hill-climb-1m5, con reinicios de máquina, nuevas semillas y ajustes de hiperparámetros (objetivo KL de 0,01 y suelo de learning rate de 1e-6 en la última ejecución). La función de recompensa combina progreso frontal mientras corre el cronómetro, penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caídas, y un bonus único al cruzar la línea equivalente a correr a 1,5 m/s durante los pasos restantes del horizonte de 2,5 s. Se usaron entre 96 y 192 copias paralelas del circuito según la ejecución, con 64 pasos de control por iteración y la perturbación de arranque propia de la Arena. El checkpoint seleccionado fue `it07025`.

## Capacidades

- Locomoción cuadrúpeda simulada: recorrer un circuito plano con una subida de 1,5 m a velocidad constante autoimpuesta.
- Control reactivo a partir de observaciones proprioceptivas y del entorno (61 dimensiones) con salida de 14 acciones a 50 Hz.
- Robustez limitada al ruido de observación: mantiene la finalización con ruido gaussiano σ = 1e-03 en todas las observaciones.
- Ejecución determinista respecto al comando: la política produce siempre la misma marcha, independientemente de la velocidad comandada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Evaluación de políticas de referencia en la Microduck Arena: sirve como entrada competitiva para la prueba de subida de 1,5 m, ya que el runner oficial la puntúa de forma directa con `arena score --event hill-climb-1m5`.
- Estudio de recetas de fine-tune con PPO en CPU: la cadena de ejecuciones documentada (ramificaciones, reinicios, ajustes de KL y learning rate) es un caso práctico para analizar la estabilidad del entrenamiento por refuerzo con recursos limitados.
- Análisis de sensibilidad al ruido en políticas de locomoción: las filas de ruido σ = 1e-04 y σ = 1e-03 permiten estudiar cómo un patrón de marcha caótico amplifica diferencias de redondeo entre máquinas.
- Reproducción de resultados en simulación: al estar empaquetada en ONNX con el normalizador embebido y un manifiesto schema 2, se puede cargar en el runner de la Arena para verificar los tiempos reportados.
- Docencia y divulgación sobre RL aplicado a robótica: un ejemplo completo y de bajo coste de cómo se pasa de una política de referencia a una especializada en un circuito concreto.
- Comparación de estrategias de recompensa: el bonus por cruzar la línea y las penalizaciones laterales permiten contrastar el efecto de distintos diseños de reward en el tiempo final.
- No es adecuado para control de un robot físico, ni para tareas que requieran obedecer comandos de velocidad o detenerse.

## Benchmarks y rendimiento

| Evaluación | Resultado | Finalizaciones |
|---|---|---|
| Semillas 1-5 (conjunto oficial) | 0,964 s (peor 1,00 s) | 5/5 |
| Semillas 1-200 | 0,965 s (p90 0,98 s, peor 1,06 s) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | rango 0,960-0,968 s | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | rango 0,952-0,964 s | 20/20 |
| Barrido de 18 velocidades comandadas (0,15-1,00 m/s) | 0,96 s en todas | no aplica (comando ignorado) |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ni procede aplicarlos a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explícitamente que el entrenamiento se hizo en CPU; la política ONNX de entrada [1, 61] y salida [1, 14] es de tamaño reducido y no requiere GPU.
- VRAM estimada: no disponible con precisión; por la forma de la red (61 → 512 → 256 → 128 → 14) el requisito es del orden de kilobytes o pocos megabytes, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. Una RTX 4090, A100 o H100 no aportan ventaja relevante para esta carga.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime para cargar `policy.onnx`, junto con el runner y la física de la Microduck Arena (MuJoCo 3.10.0, runner versión 4) para la simulación. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso de control); no se publican medidas de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en subida 1,5 m | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-game-hillclimber | Red densa PPO, fine-tune | no disponible | no aplica | 0,965 s medio, 200/200 | no disponible | Hugging Face |
| pollen-robotics/microduck-sprint-2m-reference | Red densa de referencia | no disponible | no aplica | no disponible (referencia de sprint, no especializada en subida) | no declarada | Hugging Face |
| Otras entradas de la Microduck Arena | Políticas RL de participantes | no disponible | no aplica | no disponible | variable | Hugging Face Spaces |

No se dispone de datos de benchmarks comparativos con otras entradas de la Arena en la información proporcionada.

## Limitaciones y advertencias

- Ignora el comando de twist: la velocidad comandada se sobrescribe dentro del grafo con un valor fijo de 0,55 m/s, por lo que no responde a instrucciones de velocidad ni se detiene por sí misma.
- Solo simulación: no se aplicó aleatorización sim-to-real y el autor advierte explícitamente de que no debe cargarse en un Microduck físico.
- Rendimiento específico de un circuito: los resultados se limitan al evento hill-climb-1m5 de la Arena; no hay evidencia de generalización a otros recorridos.
- Sensibilidad al ruido y al redondeo: la marcha es caótica y amplifica diferencias de coma flotante entre máquinas, con variaciones de pocas centésimas de segundo según el hardware.
- Licencia no disponible: ni el modelo ni el repo base declaran licencia, lo que impide confirmar condiciones de uso comercial.
- Sesgos conocidos: no aplica en el sentido de sesgos lingüísticos; el sesgo relevante es la especialización excesiva en el circuito de entrenamiento.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Dependencia del runner y la versión de MuJoCo: los resultados pueden no reproducirse con versiones distintas del simulador o del runner.
- Los tiempos locales son indicativos y pueden diferir en unas centésimas en la máquina de la Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
