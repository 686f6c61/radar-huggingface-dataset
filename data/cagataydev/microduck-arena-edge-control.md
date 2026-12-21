# cagataydev/microduck-arena-edge-control

## Resumen

Edge Control es una política de control para robótica simulada publicada por el usuario cagataydev dentro de la competición MicroDuck Arena de Pollen Robotics. Se trata de un controlador entrenado para resolver la prueba "2 m Roller Sprint", en la que un robot bípedo con ruedas pasivas (skates) debe generar propulsión con las articulaciones de las patas manteniendo la alineación de los patines para recorrer 2 metros lo más rápido posible.

El modelo se distribuye como un grafo ONNX (`policy.onnx`) que recibe una observación de 61 valores y produce 14 objetivos articulares a 50 Hz. No es un modelo de lenguaje ni un modelo generativo de propósito general: es una política de control (policy) obtenida mediante PPO en simulación (mjlab, 4.096 mundos simulados) y posteriormente ajustada con un adaptador de 51 parámetros que acopla las patas y corrige el rumbo a partir del giroscopio y de comandos articulares previos.

Su relevancia es acotada pero clara: sirve como referencia reproducible de control en simulación para la comunidad de robótica de Pollen Robotics, con resultados oficiales publicados (2,307 s en la Arena, 5/5 llegadas) y artefactos de evaluación y reproducción incluidos en el repositorio. El autor advierte explícitamente de que es un controlador solo para simulación y que no ha sido validado en robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor PPO con adaptador de 51 parámetros); exportada como grafo ONNX |
| Parametros totales | No disponible (el repositorio indica 0.0 GB y no detalla el número de parámetros del actor; el adaptador añadido tiene 51 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 valores de entrada y 14 salidas de objetivos articulares a 50 Hz |
| Tipos de cuantizacion | No disponible (exportación ONNX en precisión nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), con `manifest.json`, `evaluation.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La política base es un actor PPO entrenado con mjlab sobre 4.096 mundos simulados en la tarea "roller sprint" de Pollen Robotics. Sobre ese actor congelado (checkpoint 750) y sobre la corrección articular de Slipstream, el autor optimizó un adaptador nuevo de 51 parámetros que acopla las patas y corrige el rumbo usando el giroscopio y los comandos articulares previos. Se seleccionó la generación 12 y se limitó su respuesta extra al 95 % tras pruebas de sensibilidad.

La observación que recibe el actor es la observación ordinaria de la Arena: 61 valores, sin posición de circuito ni semilla. La salida son 14 objetivos articulares a 50 Hz. La exportación a ONNX se reproduce con dos scripts de Python (`arena3_skate_rebuild.py`) usando NumPy 2.4.1 y ONNX 1.22.0, verificando el digest del controlador padre y comparando los bytes generados con la política publicada. El comando de avance seleccionado es 0,30 m/s, que es una entrada de control independiente de la velocidad real.

## Capacidades

- Control de locomoción bípeda con ruedas pasivas: genera propulsión con las articulaciones de las patas manteniendo los patines alineados.
- Salida de 14 objetivos articulares a 50 Hz a partir de 61 valores de observación.
- Corrección de rumbo basada en giroscopio y comandos articulares previos mediante el adaptador de 51 parámetros.
- Ejecución determinista en simulación: el autor reporta tiempos y resultados idénticos a los de Crosscut en 256 arranques nuevos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo "thinking", visión, audio ni ninguna capacidad perceptiva más allá de la observación proprioceptiva de la Arena.

## Casos de uso

- Evaluación reproducible de controladores en la MicroDuck Arena: la política se puntúa con `uv run arena score policy.onnx --event roller-sprint-2m` en el checkout de la Arena, lo que permite comparar resultados con otros controladores publicados bajo el mismo evaluador (Arena 0.7.0, runner 5).
- Línea base para investigación en control de robots con ruedas pasivas: sirve como referencia de rendimiento (2,307 s en la Arena, 254/256 llegadas en 256 arranques nuevos) frente a la que medir nuevas políticas.
- Estudio de adaptadores de bajo parámetro sobre actores PPO congelados: el flujo de congelar el actor y optimizar un adaptador de 51 parámetros es replicable para otras tareas de la Arena.
- Análisis de robustez en arranques aleatorizados: el autor reporta 1021/1024 llegadas en validación Linux y 254/256 en los 256 arranques nuevos, lo que permite estudiar la varianza del controlador.
- Investigación sobre comportamiento posterior a la línea de meta: los datos de `coast.json` (caídas en 15/24 con comando activo y 5/24 tras liberar) sirven para estudiar la estabilidad en deceleración.
- Integración en pipelines de simulación en CPU: al ser un grafo ONNX pequeño, puede ejecutarse en CPUs de Hugging Face o en máquinas Linux x86-64 y arm64 sin GPU, lo que facilita barridos de parámetros y pruebas por lotes.

## Benchmarks y rendimiento

| Modelo | Arena | Llegadas | Mediana en éxitos | Media en todos los arranques |
|---|---:|---:|---:|---:|
| Edge Control | 2.307 s | 254/256 | 2.305 s | 2.601 s |
| Crosscut | 1.534 s | 254/256 | 2.305 s | 2.601 s |

Datos adicionales publicados por el autor:

- Evaluación Linux inicial: 2,307 s sobre los cinco arranques estándar, 5/5 llegadas.
- Validación separada: 1021/1024 llegadas, media de 2,420 s.
- 1.024 arranques Linux adicionales: 1021 llegadas, mediana de 2,305 s en éxitos (Slipstream: 1020 llegadas en los mismos arranques).
- Extensión arm64 de la simulación: 24/24 llegadas, pero el pato cae en el segundo adicional en 10/24 ejecuciones con el comando mantenido y 7/24 tras liberarlo.
- Prueba posterior a la línea con comando 0,30 en Apple silicon: 24/24 cruzan la línea; caídas en 15/24 con comando activo y 5/24 tras liberar.
- Las medias incluyen una penalización de 40 s por cada fallo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un grafo ONNX de política de control y el repositorio ocupa 0.0 GB. La inferencia se ejecuta en CPU.
- GPU recomendadas: no se requieren; el autor ejecutó evaluaciones en CPUs de Hugging Face y en Linux x86-64 y arm64.
- Cabe en cualquier GPU consumer y en CPU sin problema, dado el tamaño reducido del grafo.
- Opciones de despliegue: el evaluador oficial es la MicroDuck Arena (`uv run arena score policy.onnx --event roller-sprint-2m`), con Python 3.12 y runner versión 5. La política se carga como ONNX con ONNX Runtime o cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles de forma explícita; la política produce 14 objetivos articulares a 50 Hz, por lo que el bucle de control debe sostener esa frecuencia.

## Comparativa con modelos similares

| Modelo | Arena | Llegadas (256 arranques) | Mediana en éxitos | Media en todos los arranques | Licencia |
|---|---:|---:|---:|---:|---|
| Edge Control | 2.307 s | 254/256 | 2.305 s | 2.601 s | No disponible |
| Crosscut | 1.534 s | 254/256 | 2.305 s | 2.601 s | No disponible |
| Slipstream | No disponible en la Arena | 1020/1024 en los mismos arranques | No disponible | No disponible | No disponible |

Crosscut obtiene mejor tiempo oficial en la Arena (1,534 s frente a 2,307 s), pero el autor señala que en los 256 arranques nuevos ambos controladores devuelven tiempos y resultados idénticos, y atribuye la ventaja de cinco arranques de Crosscut a su entrenamiento de circuito. Slipstream es el controlador padre sobre el que se construye Edge Control.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que es un controlador de sprint solo para simulación y que no ha sido validado en robots físicos.
- Inestabilidad tras la línea de meta: en la extensión arm64, el pato cae en el segundo adicional en 10/24 ejecuciones con el comando mantenido y 7/24 tras liberarlo; en la prueba en Apple silicon, 15/24 y 5/24 respectivamente.
- Dependencia del comando de avance: el comando seleccionado es 0,30 m/s y es una entrada de control independiente de la velocidad real; el CLI de carreras busca velocidades de comando, por lo que puede seleccionar un ajuste distinto.
- Sin posición de circuito ni semilla en la observación: el controlador no dispone de información global del circuito.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que no puede asumirse su reutilización en producción.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües; cualquier uso fuera de control robótico en simulación queda fuera de su ámbito.
- El repositorio no documenta el número total de parámetros del actor ni variantes cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-edge-control
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/official.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/paired.json
- Prueba posterior a la línea: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/coast.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-edge-control/tree/34aac6d992efa00fdfba4ffef2408790ad251531
- Arena de Pollen Robotics: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Reto MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Controlador padre Slipstream: https://huggingface.co/cagataydev/microduck-arena-slipstream/resolve/main/policy.onnx
- Controlador Crosscut: https://huggingface.co/cagataydev/microduck-arena-crosscut/tree/ea703f39ed9c4d824d936d543801ca367c357b79
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-edge-control/resolve/main/media/preview.mp4
- Repetición: https://huggingface.co/cagataydev/microduck-arena-edge-control/blob/main/replay.mp4
