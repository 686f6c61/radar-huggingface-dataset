# cagataydev/microduck-arena-high-step

## Resumen

High Step es una política de control para robótica simulada publicada por el usuario de Hugging Face cagataydev dentro del ecosistema MicroDuck Arena de Pollen Robotics. Se trata de un modelo ONNX de pequeño tamaño (repositorio de 0,0 GB) que mapea 61 valores de observación a 14 objetivos articulares a 50 Hz, pensado para resolver el evento de competición "Hill Climb 1,5 m" en el simulador Arena. No es un modelo de lenguaje: es un controlador entrenado específicamente para una tarea de locomoción simulada.

Es relevante porque ejemplifica el uso de optimización de trayectorias offline (búsqueda por entropía cruzada con horizonte decreciente) combinada con un controlador de realimentación aprendido como respaldo para estados fuera de distribución. La política logra 1,185 s oficiales con 5/5 llegadas en los cinco arranques de competición, pero en 256 arranques nuevos se comporta de forma idéntica a su alternativa Hill Ratchet (244/256 llegadas, mediana de 1,435 s), lo que permite evaluar críticamente la diferencia entre rendimiento memorizado y generalización real.

El modelo está marcado como "simulation only" y no ha sido validado para robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX (búsqueda de horizonte decreciente + controlador de respaldo); arquitectura de red no especificada |
| Parametros totales | no disponible (repositorio de 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 valores por paso a 50 Hz |
| Tipos de cuantizacion | no disponible; exportación ONNX estándar |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible (el vídeo local se distribuye bajo CC BY-NC-SA 4.0; el marco y la geometría simulada son de Pollen Robotics) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política se generó mediante búsqueda de entropía cruzada con horizonte decreciente (receding-horizon cross-entropy search) sobre secuencias de 14 objetivos motores en el modelo físico de Arena, con la etiqueta de entrenamiento "hill-climb-1m5". Los cinco arranques puntuados del evento formaron parte del entrenamiento. En cada paso de control, la política ONNX compara la gravedad proyectada, los ángulos articulares medidos y las acciones previas con las observaciones de entrenamiento; si la distancia ponderada es inferior a 0,003, utiliza la acción demostrada más cercana. Para cualquier otro estado recurre al controlador de realimentación Hill Ratchet, publicado como modelo separado. La única entrada es la observación estándar (61 valores) y la salida son 14 objetivos articulares a 50 Hz.

El entrenamiento se apoya en el framework `microduck_rl` y la geometría simulada de Pollen Robotics, ejecutados con Python 3.12 y la versión 5 del runner sobre Arena 0.7.0. No se publican datos sobre tamaño de la red, número de parámetros, composición del dataset ni uso de RLHF/DPO, que no aplican a una política de control.

## Capacidades

- Control de locomoción en simulación para el evento Hill Climb 1,5 m de MicroDuck Arena.
- Inferencia en tiempo real a 50 Hz sobre observaciones de 61 valores y salida de 14 objetivos articulares.
- Conmutación automática entre trayectoria demostrada y controlador de realimentación según umbral de distancia (0,003) sobre el estado de observación.
- Ejecución como exportación ONNX portable, compatible con el evaluador Arena.
- Evaluación reproducible mediante el manifiesto, sumas SHA256 y ficheros de resultados incluidos en el repositorio.
- No incluye capacidades de lenguaje, visión, audio, tool calling ni razonamiento multietapa.

## Casos de uso

- Evaluación comparativa de políticas de control: el modelo sirve como referencia en el evento hill-climb-1m5, con resultados oficiales de 1,185 s y 5/5 llegadas, útil para calibrar otros controladores en la misma prueba.
- Investigación en generalización de controladores: los 256 arranques nuevos (244/256 llegadas, mediana 1,435 s, media 4,183 s con penalizaciones) permiten medir la brecha entre memorización y generalización de una política entrenada sobre los arranques oficiales.
- Docencia y divulgación en robótica simulada: su tamaño reducido y su formato ONNX facilitan ejecutar la política en portátiles con Apple silicon o Linux x86-64 y observar el comportamiento de un controlador real en el simulador Arena.
- Punto de partida para políticas de respaldo: el controlador Hill Ratchet embebido puede reutilizarse como base al entrenar políticas para otros eventos o terrenos de MicroDuck Arena.
- Pruebas de infraestructura de simulación: sirve para validar instalaciones de Arena 0.7.0, runner 5 y Python 3.12 antes de publicar nuevas políticas, gracias a los ficheros de resultados y checksums reproducibles.
- Análisis de estabilidad en continuación tras la línea de meta: los datos de las extensiones de un segundo (inclinaciones sostenidas superiores a 60° en 5/5 arranques con y sin comando activo) permiten estudiar el comportamiento post-meta sin video adicional.

## Benchmarks y rendimiento

| Modelo | Arena | Llegadas | Mediana en éxitos | Media sobre todos los arranques |
|---|---:|---:|---:|---:|
| Hill Ratchet | 1,436 s | 244/256 | 1,435 s | 4,183 s |
| High Step | 1,185 s | 244/256 | 1,435 s | 4,183 s |

- Resultado oficial: 1,185 s y 5/5 llegadas en los cinco arranques estándar del evento hill-climb-1m5, con comando forward de 1,00 m/s (entrada de control, independiente de la velocidad real).
- Validación Linux en 30 arranques: 29/30 llegadas y media de 3,388 s.
- Prueba adicional en Apple silicon: 63/64 llegadas y media de 2,359 s incluyendo penalizaciones.
- Los datos de los 256 arranques nuevos (8668201 a 8668456, Arena 0.7.0, runner 5, Linux x86-64) muestran que ambas políticas obtienen tiempos y resultados idénticos; la ventaja de High Step procede exclusivamente de su entrenamiento en los cinco arranques del curso.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es muy pequeña, por lo que la inferencia cabe con holgura en cualquier hardware con CPU.
- GPU recomendadas: no se especifican; el modelo se ha ejecutado en Apple silicon y en Linux x86-64.
- Cabe en GPU consumer y en equipos sin GPU; la inferencia es en CPU/ONNX a 50 Hz.
- Opciones de despliegue: evaluador Arena de Pollen Robotics con el comando `uv run arena score policy.onnx --event hill-climb-1m5`; no se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el ciclo de control está fijado a 50 Hz y la simulación es determinista con semillas registradas.

## Comparativa con modelos similares

| Modelo | Arena | Llegadas (256 arranques) | Mediana en éxitos | Media | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| High Step | 1,185 s | 244/256 | 1,435 s | 4,183 s | no disponible | ONNX en Hugging Face |
| Hill Ratchet | 1,436 s | 244/256 | 1,435 s | 4,183 s | no disponible | ONNX en Hugging Face |

No se conocen otras políticas comparables dentro del evento hill-climb-1m5 en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como "simulation only": no ha sido validado para robots físicos. Los vídeos y métricas corresponden exclusivamente al simulador Arena.
- Sesgo de memorización: los cinco arranques puntuados formaron parte del entrenamiento, por lo que el tiempo oficial de 1,185 s sobreestima el rendimiento fuera del curso. En arranques nuevos el comportamiento es idéntico al de Hill Ratchet.
- Riesgo de alucinación: no aplica al no ser un modelo generativo de lenguaje; el riesgo equivalente es la extrapolación fuera de distribución, mitigada por el cambio al controlador de realimentación.
- Inestabilidad post-meta: en extensiones de un segundo tras cruzar la línea se registraron inclinaciones sostenidas superiores a 60° en 5/5 arranques tanto con el comando activo como liberado; ninguno de los dos ensayos demuestra estabilidad en hardware.
- Licencia del modelo no disponible en el repositorio; el vídeo local está bajo CC BY-NC-SA 4.0, licencia no comercial que puede afectar a su reutilización en producción. El framework y la geometría simulada son de Pollen Robotics y pueden tener sus propias condiciones.
- Dependencia de versiones: los resultados se obtuvieron con Arena 0.7.0, runner 5 y Python 3.12; otros entornos pueden alterar el comportamiento.
- La velocidad forward de 1,00 m/s es una entrada de control y no refleja la velocidad real medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-high-step
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/manifest.json
- Resultados de evaluación: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/official.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/paired.json
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-arena-high-step/blob/main/SHA256SUMS
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-high-step/tree/dbad72362ea3bb663fd089e68b2077284bbad481
- Modelo Hill Ratchet: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet
- Arena de competición: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAXNJSFSH5V7N52SDC
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-high-step/resolve/main/media/preview.mp4
- Repetición de la Arena: https://huggingface.co/cagataydev/microduck-arena-high-step/resolve/main/replay.mp4
