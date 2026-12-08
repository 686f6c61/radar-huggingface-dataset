# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

Microduck game sprinter (PPO) es una política de control para el robot cuadrúpedo Microduck de Pollen Robotics, presentada como participante en la prueba de Sprint de 2 metros de la Microduck Arena. No es un modelo de lenguaje: es una red neuronal de política (policy) que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, entrenada mediante aprendizaje por refuerzo para recorrer un circuito de 2 metros lo más rápido posible en simulación.

El modelo parte de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`) y la afina con PPO (Proximal Policy Optimization) ejecutado íntegramente en CPU, dentro del propio runner y la física de la Arena (MuJoCo 3.10.0, versión 4 del runner). Se realizaron 2950 iteraciones de PPO sobre el circuito sprint-2m con 192 copias paralelas del entorno (96 a partir de la iteración 475) y 64 pasos de control por iteración.

Su relevancia es doble: por un lado, demuestra que es posible obtener resultados competitivos en una competición de robótica simulada sin GPU ni datos nuevos; por otro, sirve como caso de estudio de sobreajuste a la tarea, ya que la política ignora por completo la velocidad comandada y está estrictamente limitada a simulación sin randomización sim-to-real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward 61 → 512 → 256 → 128 → 14 con activación ELU |
| Parametros totales | no disponible (red pequeña; pesos en `policy.onnx`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (exportado en ONNX en precisión original) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible (el repo base no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política es una red feedforward de cuatro capas (61 entradas, capas ocultas de 512, 256 y 128 unidades, 14 salidas) con activación ELU, la misma forma que la referencia de Pollen Robotics. Conserva el normalizador de entrada congelado y este queda integrado en el grafo ONNX, de modo que la entrada son observaciones en bruto. La entrada `obs` tiene forma `[1, 61]` y la salida `actions` `[1, 14]`, con frecuencia de control de 50 Hz. Los 13 slots de comando de la observación se rellenan dentro del grafo con un comando fijo (velocidad frontal 0.55 m/s, velocidad lateral, yaw rate, cabeza y cuerpo a cero), por lo que la orden externa se ignora.

El entrenamiento consistió en 2950 iteraciones de PPO sobre la política de referencia, ejecutadas en CPU dentro del simulador de la Arena (MuJoCo 3.10.0, runner versión 4). La recompensa combina progreso frontal mientras corre el cronómetro de la carrera, con penalizaciones pequeñas por velocidad lateral, yaw rate, deriva hacia las paredes y caída. Se usaron 192 copias paralelas del circuito para las iteraciones 0–474 y 96 desde la 475, con 64 pasos de control por iteración y la perturbación de arranque propia de la Arena. No se usaron GPU, datos nuevos ni cómputo de pago. El checkpoint seleccionado fue `it02950`, validado primero en las semillas oficiales 1–5 y en 20 semillas reservadas (1001–1020) sin caídas.

## Capacidades

- Locomoción de sprint en línea recta sobre el circuito sprint-2m de la Microduck Arena en simulación.
- Control de marcha a 50 Hz con 14 acciones de salida sobre el robot Microduck simulado.
- Robustez moderada a ruido gaussiano en observaciones: con σ = 1e-04 y σ = 1e-03 completa 20/20 carreras en las semillas 1–5.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multietapa ni planificación simbólica.
- No tiene capacidades multilingües.
- No tiene modo thinking, visión ni audio.
- Ignora deliberadamente el comando de velocidad: no responde a consignas de twist.

## Casos de uso

- Evaluación de políticas de referencia en la Microduck Arena: sirve como baseline de sprint-2m para comparar nuevas políticas con un tiempo de 1.416 s en las semillas oficiales.
- Estudio de sobreajuste en RL: útil para analizar cómo una política puede maximizar la recompensa de una tarea concreta ignorando una parte de la observación (los comandos), un fenómeno relevante en investigación de reward hacking.
- Pruebas de robustez a ruido de observación: el modelo permite medir la degradación de una marcha caótica frente a perturbaciones gaussianas de σ = 1e-04 y 1e-03.
- Validación de pipelines de exportación ONNX: al tener entrada y salida bien definidas (`obs` `[1, 61]`, `actions` `[1, 14]`) y normalizador integrado, es útil para probar cadenas de despliegue con ONNX Runtime en CPU.
- Reproducibilidad de experimentos de RL en CPU: demuestra un flujo completo de fine-tuning con PPO sin GPU, replicable en estaciones de trabajo convencionales.
- Docencia de robótica simulada: ejemplo didáctico de entrenamiento por refuerzo con MuJoCo y de las limitaciones de transferir políticas sin randomización sim-to-real.

## Benchmarks y rendimiento

| Evaluación | Resultado | Finishers |
|---|---|---|
| Semillas oficiales 1–5 | 1.416 s (peor 1.42 s) | 5/5 |
| Semillas 1–200 | 1.402 s (p90 1.42 s, peor 1.48 s) | 200/200, 0 caídas |
| Semillas 1–5 con ruido σ = 1e-04, 4 ejecuciones por semilla | rango 1.408–1.424 s | 20/20 |
| Semillas 1–5 con ruido σ = 1e-03, 4 ejecuciones por semilla | rango 1.404–1.420 s | 20/20 |
| Barrido de 21 velocidades comandadas 0.20–1.20 m/s | 1.42 s en todas (el comando se ignora) | 5/5 |

No se han publicado comparaciones con otras políticas en la información disponible. Los tiempos locales pueden diferir en centésimas de segundo según la máquina de la Arena.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU; el propio entrenamiento se realizó en CPU.
- VRAM estimada: no aplica para ejecución en CPU; en GPU el consumo sería mínimo dado el tamaño reducido de la red.
- GPU recomendadas: no necesarias; cualquier GPU consumer serviría si se quisiera acelerar, pero no aporta ventaja relevante.
- Cabe en cualquier GPU consumer y en CPU convencional.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`), integración con el runner de la Microduck Arena y el manifiesto `manifest.json` de `microduck_rl`.
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican cifras de latencia por inferencia, pero el tamaño del grafo hace esperable una latencia muy inferior al periodo de control en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-sprinter-ppo | Política PPO (ONNX) | 61 → 14, 50 Hz | 1.416 s en semillas 1–5; 200/200 sin caídas | no disponible | Hugging Face |
| pollen-robotics/microduck-sprint-2m-reference | Política de referencia (base) | misma forma 61 → 14 | no disponible en la información | no disponible | Hugging Face |
| Otras entradas de la Microduck Arena | Políticas de participantes | variable | no disponible | variable | Hugging Face Spaces |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ignora el comando de velocidad: siempre avanza a su propio ritmo y nunca se detiene por sí sola; no responde a consignas de twist.
- Solo para simulación: nunca se ha ejecutado en un robot físico y se entrenó sin randomización sim-to-real. No debe cargarse en un Microduck real.
- Riesgo de sobreajuste al circuito y a las semillas de entrenamiento; el rendimiento fuera de la distribución de la Arena no está caracterizado.
- Sensible a diferencias de redondeo en coma flotante entre máquinas, que una marcha caótica puede amplificar; los tiempos pueden variar en centésimas de segundo.
- Licencia no declarada: el repo base no declara licencia propia, por lo que el uso comercial queda sin marco legal claro.
- Sin capacidades de lenguaje, tool calling ni razonamiento: no es adecuado para tareas fuera del control locomotor simulado.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero sí un sesgo de comportamiento claro: desobediencia sistemática al comando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
- MuJoCo 3.10.0: https://github.com/google-deepmind/mujoco
