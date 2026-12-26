# jrubiosainz/microduck-game-sprinter-ppo

## Resumen
`microduck-game-sprinter-ppo` es una política de control para el robot cuadrúpedo Microduck de Pollen Robotics, entrenada por el proyecto MICRODUCK GAME (usuario `jrubiosainz`) como participante del Sprint de 2 m de la Microduck Arena. Parte del modelo de referencia `pollen-robotics/microduck-sprint-2m-reference` y lo afina con PPO (Proximal Policy Optimization) sobre la física MuJoCo 3.10.0 del propio simulador del Arena.

El resultado es una política de red neuronal de pequeñas dimensiones (61 entradas, capas de 512, 256 y 128 con activación ELU, y 14 salidas) que completa los 2 m del sprint en 1.184 s de media sobre las semillas oficiales 1–5, con 200/200 llegadas y 0 caídas en las semillas 1–200. Toda la cadena de entrenamiento se ejecutó en CPU, sin GPU, sin datos nuevos y sin cómputo de pago.

Su relevancia es acotada pero clara para la comunidad de robótica open source: demuestra que un fine-tune de PPO con presupuesto mínimo puede mejorar sustancialmente una política de referencia en una tarea de locomoción simulada, y el repositorio incluye un artefacto ONNX listo para cargar en el runner del Arena. La contrapartida es importante: la política ignora las órdenes de velocidad, no se ha entrenado con aleatorización sim-to-real y solo debe ejecutarse en simulación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully connected: 61 → 512 → 256 → 128 → 14, activación ELU; política PPO (actor) con normalizador de entrada congelado e integrado en el grafo |
| Parametros totales | no disponible en la información proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación puntual de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX, presumiblemente float32) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible (el repositorio base de Pollen no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento
La política mantiene la forma exacta de la red de referencia: un MLP de 61 entradas (observaciones del robot más 13 canales de comando) a 14 salidas (acciones de control), con capas ocultas de 512, 256 y 128 unidades y activación ELU. El normalizador de entrada se hereda congelado de `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`, `policy.onnx` con sha256 `adbc1594ccfc…`). Un detalle relevante: los 13 canales de comando se sobrescriben dentro del grafo con un comando fijo (velocidad lineal 0,55 m/s, velocidad lateral cero, yaw y cabeza/cuerpo a cero), por lo que la política ignora la consigna de giro que recibe desde fuera.

El entrenamiento se encadenó en cuatro fases PPO ejecutadas en CPU sobre el runner y la física del Microduck Arena (MuJoCo 3.10.0, versión 4 del runner): 375 iteraciones sobre `sprint-2m` (run r1), 3.075 iteraciones sobre `hill-climb-1m5` repartidas entre los runs h1, h2 y h4 (con reinicios del crítico desde cero en algún tramo), y 1.100 iteraciones finales sobre `sprint-2m` en el run s2. La recompensa premia el progreso hacia adelante mientras corre el reloj de carrera y aplica penalizaciones pequeñas por velocidad lateral, velocidad angular yaw, deriva hacia las paredes y caída; en h4 y s2 un episodio termina al cruzar la línea, con una bonificación equivalente a la recompensa de correr a 1,5 m/s por cada paso restante hasta el horizonte de 2,5 s. Se paralelizaron 96–192 copias del circuito según el run, con 64 pasos de control por iteración y la perturbación de arranque del propio Arena. El checkpoint elegido es `it01100` del run s2.

## Capacidades
- Generación de locomoción de sprint en línea recta sobre el circuito `sprint-2m` del Microduck Arena, a 50 Hz.
- Ejecución determinista y muy estable: 200/200 llegadas y 0 caídas en las semillas 1–200 del runner local.
- Robustez a ruido de observación: mantiene 20/20 llegadas con ruido gaussiano σ = 1e-4 y σ = 1e-3 sobre las semillas 1–5, con tiempos en el rango 1.176–1.184 s.
- Integración en el simulador mediante ONNX autocontenido: una entrada `obs` de forma `[1, 61]` y una salida `actions` de forma `[1, 14]`, con el normalizador incluido en el grafo.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no aplica (modelo de control numérico).
- Capacidad especial: ignora la velocidad comandada y ejecuta siempre su propia marcha; no se detiene por sí mismo.

## Casos de uso
- Benchmarking de políticas de locomoción en simulación: sirve como referencia competitiva en el evento Sprint de 2 m de la Microduck Arena, con un tiempo de 1.184 s en las semillas oficiales.
- Estudio de fine-tune con presupuesto mínimo: el repositorio documenta toda la cadena (r1 → h1 → h2 → h4 → s2) con número de iteraciones y tamaño de lote, útil para reproducir o comparar estrategias de PPO en CPU.
- Pruebas de robustez numérica del runner: las filas con ruido σ = 1e-4 y σ = 1e-3 sirven para medir la sensibilidad de la política a diferencias de precisión entre máquinas.
- Validación de integración ONNX en pipelines de simulación: el archivo `policy.onnx` con forma fija `[1, 61]` → `[1, 14]` y 50 Hz permite comprobar el cargado y la ejecución del runner sin dependencias de framework de entrenamiento.
- Evaluación de la transferencia entre circuitos: la política se entrenó sobre `sprint-2m` y `hill-climb-1m5`, por lo que puede usarse para estudiar cuánto generaliza una política de sprint a un circuito con pendiente.
- Comparación de estrategias de recompensa: la inclusión del bonus de 1,5 m/s por pasos restantes en h4 y s2 permite analizar su efecto frente a runs sin ese término.

## Benchmarks y rendimiento
| Evaluación (runner local del Arena) | Puntuación (no finalizar = 50 s) | Media de finalistas | Finalizados |
|---|---|---|---|
| Semillas 1–5 (conjunto oficial) | 1.184 s | 1.184 s (peor 1.20 s) | 5/5 |
| Semillas 1–200 | 1.184 s | 1.184 s (p90 1.22 s, peor 1.24 s) | 200/200, 0 caídas |
| Semillas 1–5 con ruido σ = 1e-4, 4 ejecuciones por semilla | 1.180–1.184 s (rango) | no disponible | 20/20 |
| Semillas 1–5 con ruido σ = 1e-3, 4 ejecuciones por semilla | 1.176–1.180 s (rango) | no disponible | 20/20 |

Ejecución de `arena score --event sprint-2m` sobre el archivo, con barrido de 21 velocidades comandadas entre 0,20 y 1,20 m/s: todas las entradas del barrido devuelven 1.16 s porque el comando se ignora y el evaluador informa la puntuación mínima, que corresponde a 0,20 m/s. Desglose por semilla oficial: semilla 1 = 1.16 s, semilla 2 = 1.18 s, semilla 3 = 1.20 s, semilla 4 = 1.18 s y semilla 5 = 1.20 s, con puntuación agregada de 1.184 s y 5/5 finalizados. Los tiempos locales son indicativos: la máquina del Arena puede diferir en centésimas de segundo.

## Requisitos de hardware
- Inferencia en CPU: la model card indica que el entrenamiento PPO completo se hizo en CPU; el artefacto ONNX es un MLP de tres capas ocultas, por lo que la inferencia cabe en cualquier CPU moderna sin aceleración.
- VRAM estimada: no disponible; no requiere GPU.
- GPU recomendadas: no aplica; no se reporta uso de GPU en entrenamiento ni inferencia.
- ¿Cabe en GPU de consumo? Sí, con cualquier GPU de consumo si se desea ejecutar en CUDA, aunque no aporta beneficio frente a CPU para este tamaño de red.
- Opciones de despliegue: el `policy.onnx` se carga en el runner del Microduck Arena (versión 4 del runner, MuJoCo 3.10.0); también puede ejecutarse con cualquier runtime de ONNX (ONNX Runtime, etc.). Soporte de vLLM, llama.cpp, Ollama o TGI: no aplica.
- Latencia y throughput: no se reportan valores de latencia ni throughput; la frecuencia de control del contrato es de 50 Hz.

## Comparativa con modelos similares
| Modelo | Arquitectura | Contexto / observación | Rendimiento en sprint-2m | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-sprinter-ppo` | MLP 61→512→256→128→14, ELU (PPO fine-tune) | 61 dimensiones, 50 Hz | 1.184 s en semillas 1–5; 200/200 en semillas 1–200 | no disponible | HF, ONNX + manifest |
| `pollen-robotics/microduck-sprint-2m-reference` | MLP 61→512→256→128→14, ELU | 61 dimensiones, 50 Hz | no disponible en la información proporcionada | no disponible | HF, `policy.onnx` |
| H1 / H2 / H4 y run s2 intermedios (mismo proyecto) | misma arquitectura | 61 dimensiones, 50 Hz | no disponible por checkpoint | no disponible | no publicados como repositorios independientes en la información disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- No apta para robot real: solo se ha ejecutado en simulación y se entrenó sin ninguna aleatorización sim-to-real. La model card advierte explícitamente de que no debe cargarse en un Microduck físico.
- Ignora la consigna de velocidad: los 13 canales de comando se sobrescriben dentro del grafo con un valor fijo de 0,55 m/s, por lo que el barrido de velocidades de `arena score` devuelve el mismo tiempo en las 21 entradas. No responde a órdenes de avance, frenado o giro.
- No se detiene por sí misma: al no atender los comandos, carece de comportamiento de parada controlada.
- Especificidad de tarea y circuito: entrenada sobre `sprint-2m` y `hill-climb-1m5`; no hay evidencia en la información disponible de generalización a otros eventos, circuitos o morfologías.
- Sensibilidad numérica: la model card señala que una marcha caótica amplifica las diferencias de redondeo en coma flotante entre máquinas; los tiempos locales pueden variar en centésimas o cientosimas de segundo respecto a la máquina del Arena.
- Sesgos conocidos: no aplica en el sentido habitual de sesgos de lenguaje; no se reportan sesgos de comportamiento más allá de la especialización en la tarea.
- Riesgo de alucinación: no aplica (modelo de control numérico).
- Licencia: no declarada ni en este repositorio ni en el repositorio base, lo que impide confirmar condiciones de uso comercial; debe tratarse como uso no verificado hasta que el autor o Pollen Robotics la expliciten.
- Advertencia de procedencia: la model card indica que el fine-tune se construyó con ayuda de GitHub Copilot; conviene revisar la procedencia y los términos aplicables antes de reutilizar el código o los pesos en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada.
