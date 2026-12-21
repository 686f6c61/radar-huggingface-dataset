# cagataydev/microduck-arena-overdrive

## Resumen

Overdrive es una política de control (controller) entrenada mediante aprendizaje por refuerzo para la competición de simulación MicroDuck Arena, en la categoría de sprint de 2 metros. Lo desarrolla el usuario cagataydev y se apoya en el framework de entrenamiento y el entorno simulado de Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal de política que recibe 61 valores de entrada (observaciones del estado del robot) y produce 14 objetivos articulares a 50 Hz, exportada en formato ONNX para su ejecución en el simulador.

Su relevancia radica en el resultado obtenido: 1,099 s en las cinco salidas estándar de la Arena, con 5/5 finalizaciones, y 255/256 finalizaciones en 256 salidas no vistas con una mediana de 1,105 s. La política se entrenó continuando un PPO desde la actualización 1800 hasta la 2500, con 4.096 mundos paralelos en mjlab, adaptando un controlador caminante previo (Sock Heist) a carrera continua sobre terreno plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (feedback controller) entrenada con PPO; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 valores) |
| Tipos de cuantizacion | no disponible (exportación en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el vídeo local se distribuye bajo CC BY-NC-SA 4.0; la licencia de los pesos no se indica) |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

La política es una red de retroalimentación (feedback network) que procesa 61 valores de observación y emite 14 objetivos articulares a 50 Hz. Se entrenó con PPO reanudado en la actualización 1800 sobre Hugging Face Jobs, con 4.096 mundos paralelos en mjlab, y la versión exportada corresponde a la actualización 2500. El punto de partida fue el controlador caminante Sock Heist, adaptado a carrera continua sobre terreno plano.

La función de recompensa premia la velocidad hacia delante temprana durante el medio segundo de aproximación y el primer medio segundo del cronómetro, y penaliza el movimiento lateral. Una misma red gestiona todas las salidas. Además, se ajustaron 15 coeficientes mediante búsqueda por entropía cruzada, que modifican el escalado de entradas, los offsets de sensores y las salidas motoras; la exportación proviene de la ronda 35 de esa búsqueda. El comando de avance seleccionado es de 1,20 m/s, un valor de control independiente de la velocidad real.

## Capacidades

- Control de locomoción en simulación: genera comandos motores a 50 Hz para un robot MicroDuck en la prueba de sprint de 2 m.
- Carrera en línea recta: penaliza el desplazamiento lateral y mantiene trayectoria recta sobre terreno plano.
- Aceleración en la aproximación: optimiza la velocidad en el medio segundo previo y el primer medio segundo cronometrado.
- Generalización entre salidas: la misma red de retroalimentación sirve para todas las posiciones de salida.
- Robustez medida: 255/256 finalizaciones en salidas no vistas, con una caída registrada.
- Ejecución en ONNX: exportación portable para el evaluador de la Arena.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación comparativa de políticas en la MicroDuck Arena: la política se puntúa con el evaluador oficial (`uv run arena score policy.onnx --event sprint-2m`) para obtener tiempos y tasa de finalización frente a otros controladores como Breakaway.
- Investigación en aprendizaje por refuerzo para locomoción: sirve como referencia reproducible de un pipeline PPO con 4.096 mundos paralelos en mjlab y búsqueda de hiperparámetros por entropía cruzada.
- Benchmark de controladores de sprint en simulación: permite medir mediana, media con penalizaciones y tasa de éxito sobre conjuntos de salidas fijos (por ejemplo, las salidas 49051307 a 49051562).
- Estudio de transferencia desde marcha a carrera: documenta la adaptación de un controlador caminante (Sock Heist) a carrera continua, útil para analizar qué cambios de recompensa habilitan el cambio de marcha.
- Análisis de estabilidad post-meta: el autor comprobó inclinaciones sostenidas superiores a 60° en extensiones de un segundo tras la línea (0/5 con el comando mantenido, 2/5 con el comando liberado), un caso de estudio sobre el comportamiento tras cruzar el objetivo.
- Integración en pipelines de simulación con Python 3.12 y runner versión 5: la exportación ONNX se carga en el entorno de la Arena para pruebas automatizadas de políticas.

## Benchmarks y rendimiento

| Metrica | Overdrive | Breakaway (referencia) |
|---|---:|---:|
| Cinco salidas estándar (Arena) | 1,099 s | 1,313 s |
| Finalizaciones en 256 salidas no vistas | 255/256 | 254/256 |
| Mediana en finalizaciones | 1,105 s | 1,310 s |
| Media con penalizaciones (256 salidas) | 1,301 s | 1,689 s |
| Validación separada | 30/30 finalizaciones, media 1,104 s | no disponible |
| Comprobación en Apple silicon | 5/5 estándar y 64/64 adicionales, media 1,116 s | no disponible |

Datos adicionales de la comparación interna del autor con las mismas 256 salidas Linux: Breakaway obtuvo 250/256 finalizaciones, mediana de 1,305 s y media con penalizaciones de 2,446 s; Overdrive, 255/256, 1,105 s y 1,298 s respectivamente. El mean incluye la penalización de tiempo de la Arena por cada salida fallida. Estas cifras proceden de simulaciones separadas en Arena 0.7.0, runner 5, Linux x86-64.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política es una red pequeña en ONNX, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en Hugging Face Jobs con 4.096 mundos paralelos en mjlab, lo que requiere aceleración, pero la inferencia de la política es ligera.
- GPU de consumo: no hay datos publicados; por el formato ONNX y el tamaño del artefacto, es plausible su ejecución en CPU o en GPU de consumo, aunque no está confirmado.
- Opciones de despliegue: el evaluador oficial de la Arena (`uv run arena score policy.onnx --event sprint-2m`) con Python 3.12 y runner versión 5; ejecución directa del ONNX.
- Latencia y throughput: la política emite comandos a 50 Hz; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Arena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Overdrive | no disponible | no aplica (61 entradas) | 1,099 s; 255/256 finalizaciones | no disponible | Hugging Face (cagataydev) |
| Breakaway | no disponible | no aplica | 1,313 s; 254/256 finalizaciones | no disponible | Hugging Face (cagataydev) |
| Sock Heist (walker base) | no disponible | no aplica | no disponible | no disponible | citado como base de entrenamiento |

## Limitaciones y advertencias

- Solo simulación: el propio autor indica que la exportación de competición no ha sido validada para robots físicos.
- Riesgo de caída: una de las 256 salidas no vistas terminó en caída; la media con penalizaciones (1,301 s) es notablemente peor que la mediana (1,105 s).
- Estabilidad tras la línea: en extensiones de un segundo con el comando liberado se observaron inclinaciones sostenidas superiores a 60° en 2 de 5 salidas.
- Dependencia del comando: el comando de avance seleccionado (1,20 m/s) es una entrada de control y no equivale a la velocidad real; la CLI de la Arena puede seleccionar otro valor al buscar velocidades.
- Licencia de los pesos no indicada: el vídeo local está bajo CC BY-NC-SA 4.0, pero no se declara la licencia del modelo, lo que impide confirmar si el uso comercial está permitido.
- Ámbito muy restringido: entrenado únicamente para sprint de 2 m sobre terreno plano; no cubre otras pruebas, terrenos irregulares ni tareas de percepción.
- Sin documentación de arquitectura interna ni de número de parámetros, lo que dificulta la reproducibilidad completa más allá del código del framework de Pollen Robotics.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-overdrive
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-overdrive/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-overdrive/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-overdrive/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-overdrive/blob/main/official.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-overdrive/blob/main/frozen.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-overdrive/blob/main/SHA256SUMS
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-overdrive/tree/e164878cbd2aa1ef6495c92dd36b0f1e3da9bee0
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABCHCVW01G2SNWA51SK
- Breakaway (modelo comparable): https://huggingface.co/cagataydev/microduck-arena-breakaway
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0 (vídeo local): https://creativecommons.org/licenses/by-nc-sa/4.0/
