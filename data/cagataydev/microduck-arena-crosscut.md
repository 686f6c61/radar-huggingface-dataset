# cagataydev/microduck-arena-crosscut

## Resumen

Crosscut es una política de control robótico para el evento Roller Sprint de 2 metros dentro del simulador MicroDuck Arena, desarrollada por el usuario cagataydev sobre el framework de entrenamiento y la geometría simulada de Pollen Robotics. No es un modelo de lenguaje: se trata de un modelo de política (policy) exportado en formato ONNX que mapea observaciones del robot (61 valores de entrada) a 14 objetivos articulares a 50 Hz, diseñado exclusivamente para simulación.

El modelo combina una trayectoria optimizada para los cinco puntos de salida puntuables de la competición con un controlador de retroalimentación aprendido (Edge Control) como respaldo para estados no familiares. Su resultado oficial en la Arena es de 1,534 s con 5/5 finalizaciones, y en validación independiente registra 30/30 finalizaciones con una media de 2,307 s, lo que refleja el coste de rendimiento fuera de las trayectorias entrenadas.

Es relevante como ejemplo de política especializada en una tarea de control motriz de horizonte corto, con un pipeline reproducible (entrenamiento, evaluación y exportación ONNX) y resultados verificables mediante el evaluador oficial de la Arena. El repositorio ocupa 0,0 GB y no incluye documentación sobre licencia, idiomas ni parámetros de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible para el modelo; el vídeo local se distribuye bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Datos adicionales de interfaz: entrada de 61 valores (gravedad proyectada, ángulos articulares medidos y acciones previas), salida de 14 objetivos articulares a 50 Hz, comando de avance seleccionado de 0,30 m/s. El repositorio incluye `manifest.json`, `evaluation.json` y `SHA256SUMS`.

## Arquitectura y entrenamiento

La política se entrenó mediante búsqueda por entropía cruzada con horizonte recesivo (receding-horizon cross-entropy search) para optimizar secuencias de 14 objetivos motores dentro del modelo físico de la Arena. Los cinco puntos de salida puntuables formaron parte del entrenamiento, por lo que la trayectoria resultante está especializada en esas condiciones iniciales.

En cada paso de control, la política ONNX compara la gravedad proyectada, los ángulos articulares medidos y las acciones previas con las observaciones de entrenamiento. Si la distancia ponderada es inferior a 0,003, utiliza la acción demostrada más cercana; en cualquier otro estado recurre al controlador de retroalimentación Edge Control del mismo autor. La única entrada es la observación estándar del entorno. El framework de entrenamiento y la geometría simulada provienen de Pollen Robotics (`microduck_rl`), con Python 3.12 y runner versión 5.

## Capacidades

- Control motriz de un robot simulado en el evento Roller Sprint de 2 m de MicroDuck Arena.
- Generación de 14 objetivos articulares a 50 Hz a partir de una observación de 61 valores.
- Ejecución de trayectorias optimizadas para los cinco puntos de salida puntuables de la competición.
- Conmutación automática a un controlador de retroalimentación (Edge Control) en estados no familiares.
- Evaluación reproducible mediante el CLI de la Arena (`uv run arena score policy.onnx --event roller-sprint-2m`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Evaluación de políticas en competición simulada: el modelo puede puntuarse directamente en el evaluador oficial de MicroDuck Arena para obtener tiempos y tasas de finalización comparables entre políticas.
- Estudio de generalización en control robótico: la separación entre el resultado en los cinco puntos de salida entrenados (1,534 s) y la validación en salidas nuevas (media de 2,307 s, 30/30 finalizaciones) permite analizar la brecha entre memorización de trayectoria y control reactivo.
- Línea base para políticas de locomoción de horizonte corto: sirve como referencia para comparar estrategias de optimización de trayectorias frente a políticas puramente aprendidas por refuerzo.
- Integración en pipelines de simulación con ONNX Runtime: al ser un único archivo ONNX con entrada y salida bien definidas, puede ejecutarse en bucles de control a 50 Hz dentro de entornos de simulación propios.
- Pruebas de estrés de controladores de respaldo: el comportamiento del fallback Edge Control en estados no vistos puede analizarse aislando la condición de umbral (distancia ponderada 0,003).
- Validación de reproducibilidad de experimentos: los archivos `evaluation.json`, `manifest.json` y `SHA256SUMS` permiten verificar máquina, salidas y checksums de cada ejecución.
- Docencia e investigación en robótica simulada: ejemplo completo y de bajo coste computacional de un ciclo entrenamiento-evaluación-exportación con resultados públicos verificables.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Resultado oficial en la Arena (5 salidas puntuables) | 1,534 s, 5/5 finalizaciones |
| Validación independiente en Linux (5 salidas estándar) | 1,534 s, 5/5 finalizaciones |
| Validación separada (30 salidas) | 30/30 finalizaciones, media 2,307 s |
| Prueba adicional en Apple silicon (64 salidas) | 64/64 finalizaciones, media 2,309 s con penalizaciones de tiempo |
| Comando de avance seleccionado | 0,30 m/s (entrada de control, independiente de la velocidad real) |
| Estabilidad tras la línea de meta (extensiones de 1 s) | Inclinaciones sostenidas > 60° en 5/5 salidas con comando mantenido y 5/5 con comando liberado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un ONNX de política de control, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; el autor menciona ejecuciones en Apple silicon y en Linux, sin detallar el hardware gráfico.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del artefacto, aunque no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime dentro del evaluador de MicroDuck Arena (Python 3.12, runner versión 5); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de control opera a 50 Hz (paso de 20 ms); no se publican latencias medidas por paso ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / interfaz | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crosscut (este modelo) | Política de control ONNX para Roller Sprint 2 m | 61 entradas, 14 salidas a 50 Hz | 1,534 s oficial; 30/30 en validación con media 2,307 s | no disponible | Hugging Face, simulación |
| MicroDuck Arena Edge Control | Controlador de retroalimentación del mismo autor | Observación estándar | Usado como fallback de Crosscut; resultados propios no disponibles en esta ficha | no disponible | Hugging Face |
| Políticas del repositorio `microduck_rl` de Pollen Robotics | Framework de entrenamiento y políticas base | Observación estándar de MicroDuck | No disponible | No disponible en la información proporcionada | GitHub |

No se dispone de datos suficientes para comparar con otras políticas del mismo evento de la Arena.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: no ha sido validado en robots físicos; el propio autor indica que debe mantenerse en simulación.
- Sobreajuste a las salidas entrenadas: los cinco puntos de salida puntuables formaron parte del entrenamiento, por lo que el tiempo oficial de 1,534 s describe trayectorias familiares y no generalización.
- Rendimiento inferior en salidas nuevas: la validación separada promedia 2,307 s frente a 1,534 s, con el controlador de respaldo asumiendo la mayor parte del trabajo.
- Inestabilidad tras la línea de meta: se observaron inclinaciones sostenidas superiores a 60° en 5/5 salidas durante extensiones de 1 s, tanto con el comando mantenido como liberado; ninguna de las pruebas establece estabilidad en hardware.
- Licencia del modelo no disponible: no se puede confirmar el uso comercial del artefacto ONNX; el vídeo local está bajo CC BY-NC-SA 4.0, que restringe el uso comercial.
- Dependencia de versión: los resultados están ligados a Python 3.12, runner versión 5 y a la revisión concreta de la competición; cambios en el evaluador o en la física pueden alterar las puntuaciones.
- Ausencia de datos de arquitectura: no se publican número de parámetros, capas ni detalles de la red, lo que dificulta el análisis y la reproducción independiente.
- El comando de avance de 0,30 m/s es una entrada de control y no refleja la velocidad real del robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-crosscut
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/official.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-crosscut/tree/ea703f39ed9c4d824d936d543801ca367c357b79
- Arena de MicroDuck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Controlador Edge Control: https://huggingface.co/cagataydev/microduck-arena-edge-control
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0 (vídeo local): https://creativecommons.org/licenses/by-nc-sa/4.0/
