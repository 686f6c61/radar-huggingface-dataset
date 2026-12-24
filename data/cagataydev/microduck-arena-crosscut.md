# cagataydev/microduck-arena-crosscut

## Resumen
MicroDuck Arena Crosscut es una política de control para robótica simulada, publicada por el usuario cagataydev dentro del ecosistema MicroDuck de Pollen Robotics. El modelo resuelve un problema muy acotado: controlar un robot tipo roller en el evento de sprint de 2 metros de la competición MicroDuck Arena, generando consignas de articulación a partir de observaciones del simulador. No es un modelo de lenguaje ni una red neuronal generativa: es un fichero ONNX que mapea un vector de observación de 61 valores a 14 objetivos de motor a 50 Hz.

Es relevante ahora por los resultados declarados en la simulación oficial: 1,534 s con 5/5 llegadas en los cinco arranques puntuables de la Arena, y 254/256 llegadas en 256 arranques nuevos, con una mediana de 2,305 s en los éxitos. La diferencia clave frente a otras políticas del mismo autor es que las trayectorias de los cinco arranques puntuables se usaron para optimizar el modelo; en estados desconocidos compara la observación proyectada con las observaciones de entrenamiento y, si no hay coincidencia suficiente, delega en un controlador de realimentación.

El modelo es pequeño (el repositorio ocupa 0,0 GB según los metadatos de Hugging Face) y está pensado exclusivamente para simulación. La model card indica explícitamente que no se ha validado en robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (microduck-policy) exportada a ONNX; arquitectura interna de la red no disponible |
| Parametros totales | No disponible (el tamaño del repositorio es 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 valores, salida de 14 objetivos articulares a 50 Hz |
| Tipos de cuantizacion | No disponible (fichero ONNX `policy.onnx`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La política actúa como capa de decisión en bucle cerrado a 50 Hz: recibe la observación estándar del simulador (61 valores) y produce 14 objetivos de motor. El entrenamiento se realizó con búsqueda por entropía cruzada de horizonte recesivo (receding-horizon cross-entropy search) para optimizar secuencias de 14 objetivos de motor dentro del modelo físico de la Arena. Los cinco arranques puntuables formaron parte del entrenamiento, de modo que la política está especializada en esas trayectorias.

El mecanismo de selección de acción es una mezcla: en cada paso de control, la política compara la gravedad proyectada, los ángulos articulares medidos y las acciones anteriores con las observaciones de entrenamiento; si la distancia ponderada es inferior a 0,003 utiliza la acción demostrada más próxima, y en cualquier otro caso recurre al controlador de realimentación Edge Control del mismo autor. Según la model card, en 256 arranques nuevos ambos controladores produjeron tiempos y resultados idénticos, lo que confirma que la ventaja de Crosscut en los cinco arranques puntuables procede de ese ajuste específico al recorrido.

La velocidad de avance seleccionada para la evaluación en Linux es de 0,30 m/s (entrada de control, independiente de la velocidad real). La infraestructura de entrenamiento y la geometría simulada proceden de Pollen Robotics (`microduck_rl` y `microduck-challenges`), con evaluador Arena y runner versión 5 sobre Python 3.12.

## Capacidades
- Control de locomoción de un robot tipo roller en el evento simulado `roller-sprint-2m`.
- Generación de 14 objetivos articulares a 50 Hz a partir de 61 valores de observación.
- Reconocimiento de estados familiares frente a no familiares mediante umbral de distancia ponderada (0,003).
- Ejecución de trayectorias optimizadas de 14 pasos de motor.
- Fallback automático a un controlador de realimentación (Edge Control) en estados fuera de la distribución de entrenamiento.
- Evaluación local reproducible mediante la CLI de Arena.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso
- Benchmarking de políticas en el evento roller-sprint-2m: ejecutar la CLI de Arena con `policy.onnx` para obtener tiempos en los cinco arranques estándar y comparar con otras políticas del mismo entorno.
- Investigación en control robótico simulado: usar la política como referencia de cómo combinar optimización de trayectorias por CEM con una capa de conmutación a controlador clásico.
- Reproducción de experimentos de Pollen Robotics: el repositorio incluye `manifest.json`, `evaluation.json`, `paired.json` y `SHA256SUMS` para verificar reproducibilidad en Linux x86-64.
- Estudio de generalización y distribución fuera de dominio: los resultados sobre 256 arranques nuevos (254/256 llegadas, mediana 2,305 s) sirven para analizar hasta qué punto una política especializada degrada en estados no vistos.
- Análisis de estabilidad tras la línea de meta: la model card documenta inclinaciones sostenidas por encima de 60° en las extensiones de un segundo, útil para diseñar pruebas de robustez adicionales.
- Punto de partida para adaptación a hardware: aunque no está validado físicamente, el formato ONNX y la frecuencia de 50 Hz permiten integrarlo en pipelines de simulación propios como base de transferencia al robot real.
- Validación de evaluadores: usar los ficheros de resultados oficiales y emparejados para comprobar consistencia de versiones de Arena y runner.
- Demostración visual: el repositorio incluye vídeos (`preview.mp4`, `replay.mp4`, `race.mp4`) aptos para documentar resultados en presentaciones técnicas.

## Benchmarks y rendimiento

| Prueba | Tiempo Arena | Llegadas | Mediana en éxitos | Media en todos los arranques |
|---|---:|---:|---:|---:|
| Cinco arranques oficiales (Crosscut) | 1,534 s | 5/5 | No disponible | No disponible |
| 256 arranques nuevos (Crosscut) | 1,534 s | 254/256 | 2,305 s | 2,601 s |
| 256 arranques nuevos (Edge Control) | 2,307 s | 254/256 | 2,305 s | 2,601 s |
| Validación Linux separada | No disponible | 30/30 | No disponible | 2,307 s |
| Validación Apple silicon | No disponible | 64/64 | No disponible | 2,309 s |

Los arranques nuevos corresponden a los identificadores 8668201 a 8668456, simulados con Arena 0.7.0 y runner 5 en Linux x86-64. La media incluye la penalización de tiempo por cada arranque fallido. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware
- VRAM: no disponible; el repositorio ocupa 0,0 GB y el fichero es una política ONNX de entrada 61 y salida 14, por lo que se espera ejecución ligera, aunque no hay datos publicados de memoria.
- GPU recomendadas: no disponible. La evaluación se ejecutó en Linux x86-64 y se incluye una prueba adicional en Apple silicon; no se especifican modelos concretos.
- Cabida en GPU de consumo: no hay datos explícitos, pero el tamaño del artefacto sugiere que es viable en equipos modestos.
- Opciones de despliegue: ejecución mediante ONNX Runtime dentro del evaluador Arena; comando `uv run arena score policy.onnx --event roller-sprint-2m`.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz (20 ms por paso).
- Para carreras, la CLI de Arena busca velocidades de comando y puede seleccionar una configuración distinta a 0,30 m/s.

## Comparativa con modelos similares

| Modelo | Tiempo Arena (5 arranques) | Llegadas (256 arranques) | Mediana en éxitos | Media en todos los arranques | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Crosscut | 1,534 s | 254/256 | 2,305 s | 2,601 s | No disponible | ONNX, Hugging Face |
| Edge Control | 2,307 s | 254/256 | 2,305 s | 2,601 s | No disponible | ONNX, Hugging Face |

En los 256 arranques nuevos ambos controladores son equivalentes: mismos tiempos y número de llegadas. La ventaja de Crosscut (1,534 s frente a 2,307 s) se limita a los cinco arranques puntuables, que formaban parte de su entrenamiento. No hay datos disponibles de otras políticas comparables en la información proporcionada.

## Limitaciones y advertencias
- Las cinco trayectorias puntuables formaron parte del entrenamiento, por lo que el tiempo de 1,534 s describe recorridos familiares y no debe interpretarse como rendimiento general.
- En estados desconocidos el comportamiento recae en el controlador Edge Control; usar los resultados de los 256 arranques nuevos para estimar el rendimiento esperado.
- El modelo no está validado en robots físicos y la model card recomienda mantener esta exportación en simulación.
- En extensiones de un segundo tras la línea de meta se observaron inclinaciones sostenidas superiores a 60° en 5/5 arranques, tanto con el comando mantenido como con el comando liberado; ninguna prueba establece estabilidad del hardware.
- La licencia del modelo no está especificada; solo el vídeo local se distribuye bajo CC BY-NC-SA 4.0, licencia no comercial. Antes de cualquier uso comercial es necesario confirmar términos con el autor.
- No hay información sobre sesgos ni sobre riesgo de alucinación, al no ser un modelo de lenguaje.
- El repositorio no incluye idiomas ni documentación de arquitectura interna de la red; solo se documentan la interfaz (61 entradas, 14 salidas a 50 Hz) y el procedimiento de entrenamiento.
- La puntuación oficial depende de la versión del evaluador Arena y del runner (0.7.0 y versión 5); otras versiones pueden variar los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-crosscut
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/manifest.json
- Resultados de validación: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/evaluation.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/paired.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/SHA256SUMS
- Resultados oficiales de los cinco arranques: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/official.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-crosscut/tree/ea703f39ed9c4d824d936d543801ca367c357b79
- Repetición en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAY6TYH3A3WF53ZQCA
- Modelo comparable Edge Control: https://huggingface.co/cagataydev/microduck-arena-edge-control/tree/34aac6d992efa00fdfba4ffef2408790ad251531
- Marco de entrenamiento microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Retos microduck-challenges: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Evaluador Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Licencia del vídeo local (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-crosscut/resolve/main/media/preview.mp4
- Repetición en vídeo: https://huggingface.co/cagataydev/microduck-arena-crosscut/resolve/main/replay.mp4
- Carrera en vídeo: https://huggingface.co/cagataydev/microduck-arena-crosscut/resolve/main/race.mp4
- Detalles del vídeo: https://huggingface.co/cagataydev/microduck-arena-crosscut/blob/main/film.json
