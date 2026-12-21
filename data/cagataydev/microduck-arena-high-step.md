# cagataydev/microduck-arena-high-step

## Resumen

`microduck-arena-high-step` es una política de control robótico entrenada por el usuario cagataydev para el entorno de simulación MicroDuck Arena de Pollen Robotics, concretamente para la prueba de ascenso de colina de 1,5 m (`hill-climb-1m5`). No es un modelo de lenguaje: es un export ONNX que mapea un vector de observación de 61 valores a 14 consignas de articulación a 50 Hz, pensado para ejecutarse dentro del evaluador oficial de la Arena.

La política combina dos mecanismos: en estados cercanos a las trayectorias demostradas aplica la acción más próxima (si la distancia ponderada es inferior a 0,003) y, en el resto del espacio de estados, delega en un controlador de retroalimentación aprendido denominado Hill Ratchet. El resultado oficial en las cinco salidas estándar es de 1,185 s con 5/5 llegadas a meta; en validación independiente sobre 30 salidas nuevas registra 29/30 llegadas con una media de 3,388 s, y en una prueba adicional sobre Apple silicon, 63/64 con 2,359 s de media.

Su relevancia es acotada pero clara para quien trabaja en locomoción simulada: documenta un flujo completo de optimización de trayectorias con búsqueda por entropía cruzada de horizonte decreciente, exportación a ONNX y evaluación reproducible con el runner v5 de Pollen Robotics, incluyendo una separación explícita entre rendimiento en trayectorias conocidas y generalización a estados no vistos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control (no es un transformer ni un LLM); combina recuperación de acciones demostradas por vecino más cercano ponderado y controlador de retroalimentación Hill Ratchet |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de control de horizonte decreciente con secuencias de 14 consignas motoras |
| Tipos de cuantización | no disponible (export ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible en los metadatos de Hugging Face; el vídeo local se publica bajo CC BY-NC-SA 4.0 y el framework y la geometría simulada son de Pollen Robotics |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entrada | Vector de 61 valores (gravedad proyectada, ángulos articulares medidos y acciones previas) |
| Salida | 14 consignas de articulación a 50 Hz |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo no emplea una red transformer ni un modelo de lenguaje. Es una política de control entrenada con búsqueda por entropía cruzada de horizonte decreciente (receding-horizon cross-entropy search) para optimizar secuencias de 14 consignas motoras dentro del modelo físico de la Arena. Las cinco salidas puntuables formaron parte del entrenamiento, lo que explica la diferencia entre el resultado oficial (1,185 s) y la validación sobre salidas nuevas (3,388 s de media).

En tiempo de inferencia, la política ONNX compara la gravedad proyectada, los ángulos articulares medidos y las acciones previas con las observaciones de entrenamiento. Si la distancia ponderada es inferior a 0,003, aplica la acción demostrada más cercana; en cualquier otro estado recurre al controlador Hill Ratchet, publicado como modelo separado (`cagataydev/microduck-arena-hill-ratchet`). La única entrada es la observación estándar del entorno. El framework de entrenamiento y la geometría simulada provienen de Pollen Robotics (`microduck_rl`), y la evaluación se realizó con Python 3.12 y el runner versión 5 sobre el challenge `hill-climb-1m5`.

## Capacidades

- Control de locomoción en simulación para la prueba de ascenso de colina de 1,5 m del MicroDuck Arena.
- Recuperación de trayectorias: reproduce acciones demostradas cuando el estado está a distancia ponderada menor que 0,003 de una observación de entrenamiento.
- Control de retroalimentación en estados no familiares mediante el controlador Hill Ratchet.
- Entrada de 61 valores y salida de 14 consignas articulares a 50 Hz, compatible con el evaluador oficial de la Arena.
- Comando de avance seleccionado de 1,00 m/s como entrada de control (independiente de la velocidad real alcanzada).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas de locomoción: el export ONNX se puntúa con `uv run arena score policy.onnx --event hill-climb-1m5` dentro del checkout de la Arena, lo que permite comparar políticas con el mismo runner y la misma geometría simulada.
- Línea base para experimentos de optimización de trayectorias: sirve como referencia de rendimiento (1,185 s en las cinco salidas estándar) frente a la cual medir nuevas políticas entrenadas con búsqueda por entropía cruzada u otros métodos.
- Estudio de generalización en robótica simulación: la separación entre resultados de entrenamiento y validación (29/30 llegadas, 3,388 s de media) permite analizar la brecha entre memorización de trayectorias y control por retroalimentación.
- Desarrollo de controladores híbridos: el esquema de conmutación por umbral de distancia (0,003) es un patrón reutilizable para combinar recuperación de demostraciones con un controlador de respaldo en otros entornos de simulación.
- Integración en pipelines de simulación a alta frecuencia: al ser un ONNX de tamaño despreciable y con inferencia a 50 Hz, puede ejecutarse en bucles de control junto al simulador sin requisitos de GPU dedicada.
- Análisis de estabilidad post-meta: los datos publicados de inclinaciones sostenidas superiores a 60° en extensiones de un segundo permiten estudiar el comportamiento tras cruzar la línea, con y sin comando activo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Arena oficial, cinco salidas estándar | 1,185 s, 5/5 llegadas |
| Validación independiente en Linux, 30 salidas | 29/30 llegadas, 3,388 s de media |
| Prueba adicional en Apple silicon, 64 salidas | 63/64 llegadas, 2,359 s de media (incluye penalizaciones de tiempo) |
| Estabilidad post-meta (extensiones de 1 s) | Inclinaciones sostenidas > 60° en 5/5 salidas con comando mantenido y 5/5 con comando liberado |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de la Arena anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el export es un único `policy.onnx` de política de control, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; el modelo se ha ejecutado en Apple silicon y en Linux, y el cuello de botella es el simulador, no la política.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del export y la frecuencia de control de 50 Hz.
- Opciones de despliegue: el evaluador oficial de la Arena (`uv run arena score policy.onnx --event hill-climb-1m5`) y el runtime ONNX dentro del simulador de Pollen Robotics; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma aislada; la política debe producir 14 consignas por paso a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cagataydev/microduck-arena-high-step` | Política de control ONNX para `hill-climb-1m5` | no disponible | no aplica | 1,185 s oficial (5/5); 29/30 en validación | no disponible | Hugging Face, export ONNX |
| `cagataydev/microduck-arena-hill-ratchet` | Controlador de retroalimentación de respaldo | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Políticas del challenge `microduck-challenges` de Pollen Robotics | Políticas de referencia del entorno | no disponible | no aplica | no disponible | según el repositorio de Pollen Robotics | GitHub |

La comparación con modelos de lenguaje no procede: el objeto de comparación son otras políticas del mismo entorno de simulación, y no hay datos públicos de rendimiento de alternativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado con las cinco salidas puntuables incluidas en el entrenamiento, lo que sesga el resultado oficial hacia trayectorias familiares.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de extrapolación: en estados no familiares el comportamiento depende íntegramente del controlador Hill Ratchet, con tiempos medios sensiblemente peores (3,388 s frente a 1,185 s).
- Limitaciones de contexto o idioma: no aplica; la limitación real es de dominio, ya que el modelo solo cubre la prueba `hill-climb-1m5` del MicroDuck Arena.
- Restricciones de licencia: la licencia del modelo no está disponible en los metadatos; el vídeo local se distribuye bajo CC BY-NC-SA 4.0 (no comercial) y el framework y la geometría simulada pertenecen a Pollen Robotics, por lo que el uso comercial requiere verificar los términos de esos componentes.
- Solo simulación: la model card indica explícitamente que este export de competición no ha sido validado para robots físicos y debe mantenerse en simulación.
- Estabilidad no demostrada: en extensiones de un segundo tras la línea se observaron inclinaciones sostenidas superiores a 60° en 5/5 salidas, tanto con el comando mantenido como liberado; ninguno de los ensayos establece estabilidad en hardware.
- El comando de avance de 1,00 m/s es una entrada de control y no refleja la velocidad real alcanzada.
- El resultado oficial solo lo determina la Arena; las métricas de validación son orientativas sobre el comportamiento en salidas nuevas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-high-step
- Export ONNX: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/evaluation.json
- Resultados oficiales de las cinco salidas: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/official.json
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/SHA256SUMS
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-high-step/tree/dbad72362ea3bb663fd089e68b2077284bbad481
- Arena de Pollen Robotics: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAXNJSFSH5V7N52SDC
- Controlador Hill Ratchet: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Challenge `hill-climb-1m5`: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia del vídeo local (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-high-step/resolve/main/media/preview.mp4
- Replay: https://huggingface.co/cagataydev/microduck-arena-high-step/resolve/main/replay.mp4
- Simulación local: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/race.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/film.json
