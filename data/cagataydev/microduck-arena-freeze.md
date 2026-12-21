# cagataydev/microduck-arena-freeze

## Resumen

`cagataydev/microduck-arena-freeze` es una política de control para robótica (pipeline `robotics`) publicada por el usuario cagataydev, derivada del modelo base `cagataydev/microduck-012-red-light-green-light`. Se trata de un controlador de red neuronal entrenado que, dado un vector de 61 entradas procedentes del simulador MicroDuck Arena, genera 14 salidas de articulación para un robot tipo MicroDuck. El modelo está exportado en formato ONNX (tamaño de repositorio aproximado de 0,1 GB) y se distribuye junto a un manifiesto y scripts de reproducción.

La política implementa el comportamiento "Red Light, Green Light" (luz roja, luz verde) del evento *Sock Heist* de 6 metros: el robot avanza cuando la Arena indica luz verde y se detiene cuando el gigante se gira. El resultado oficial declarado es de 25,520 s de media con 5/5 finalizaciones, y el ensayo local promedia 25,581 s a una velocidad de avance de 0,80 m/s. Es relevante ahora como ejemplo de política de control compacta, exportable a ONNX y evaluable de forma reproducible en un entorno de simulación abierto.

El modelo es exclusivamente para simulación: el propio autor advierte de que no debe usarse para pilotar un robot físico, ya que los comandos de la competición difieren de la rutina original del panel de control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (controlador) exportada a ONNX; arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, sin ventana de contexto) |
| Tipos de cuantización | no disponible (exportación ONNX; el modelo base aparece como cuantizado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con manifiesto JSON (`manifest.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, dimensiones ocultas ni número de parámetros). Se sabe que el controlador original tenía 65 entradas y 15 salidas, y que el exportador (`arena_export.py`) lo adapta a las 61 entradas y 14 articulaciones de la Arena: se fija un pico cerrado y estacionario y se elimina la acción del pico, de modo que la red entrenada permanece congelada. Los 13 valores de comando restantes provienen de la Arena. La pila de control y la marcha entrenada proceden de Pollen Robotics (repositorio `pollen-robotics/microduck-training`).

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se emplearon técnicas de refuerzo o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, que no aplican a un controlador de política.

## Capacidades

- Control de locomoción en simulación: genera comandos de articulación para avanzar por un carril de 6 metros.
- Respuesta a señales de parada: detiene el movimiento cuando la Arena indica luz roja y reanuda la marcha con luz verde.
- Seguimiento de comandos de dirección: consume las órdenes de conducción suministradas por la Arena.
- Ejecución determinista de una política congelada: no requiere entrenamiento adicional para evaluarse en el evento *Sock Heist*.
- Exportación a ONNX: permite inferencia portable en distintos runtimes compatibles con ONNX.
- Reproducibilidad: incluye manifiesto, datos de resultado oficial y local, y un script de evaluación (`arena score`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en competición simulada: usar `policy.onnx` con el comando `uv run arena score policy.onnx --event sock-heist-6m` para obtener una puntuación reproducible en el evento de 6 metros, aprovechando que el autor publica resultados oficiales y locales comparables.
- Referencia base para experimentos de control: emplear esta política congelada como línea base frente a la que medir nuevas políticas de locomoción o de respuesta a señales de parada, dado que el resultado medio (25,520 s) y las cinco finalizaciones están documentados.
- Estudio de adaptación de espacios de acción: analizar cómo el exportador transforma un controlador de 65 entradas y 15 salidas en uno de 61 entradas y 14 articulaciones, útil para investigar compatibilidad entre controladores y entornos.
- Integración en pipelines de simulación ONNX: cargar el modelo en un runtime ONNX dentro de un bucle de simulación para validar latencia y estabilidad numérica antes de escalar a otros eventos.
- Docencia e investigación en robótica: ilustrar el ciclo completo de una política de control entrenada, exportada y evaluada en un entorno abierto, con material de vídeo y datos de resultado adjuntos.
- Comparación de estrategias de arranque: el propio autor señala como siguiente prueba reducir el tiempo perdido acelerando tras la luz verde, por lo que la política sirve para medir mejoras en la fase de aceleración.
- Solo para simulación: cualquier uso en hardware físico queda explícitamente desaconsejado por el autor.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Evento | Sock Heist 6 m |
| Media oficial (5 arranques) | 25,520 s |
| Finalizaciones oficiales | 5/5 |
| Arranque más rápido | 24,675 s |
| Arranque más lento | 27,095 s |
| Media local (5 arranques, avance 0,80 m/s) | 25,581 s |
| Finalizaciones locales | 5/5 |

| Arranque | Tiempo |
|---|---|
| 1 | 25,610 s |
| 2 | 27,095 s |
| 3 | 24,970 s |
| 4 | 24,675 s |
| 5 | 25,250 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella de memoria del modelo es pequeña.
- GPU recomendadas: no disponible; al ser un modelo ONNX de política, la inferencia puede ejecutarse en CPU o en GPU compatibles con ONNX Runtime.
- GPU de consumo: no disponible; por el tamaño del repositorio es previsible que quepa en cualquier GPU de consumo, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime y el entorno de evaluación de MicroDuck Arena (`uv run arena score`).
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de frecuencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cagataydev/microduck-arena-freeze` | no disponible | no aplica | 25,520 s medios, 5/5 en Sock Heist 6 m | no disponible | Hugging Face (ONNX) |
| `cagataydev/microduck-012-red-light-green-light` (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros controladores MicroDuck | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso restringido a simulación: el autor indica explícitamente que no debe emplearse para pilotar un robot físico, porque los comandos de la competición difieren de la rutina original del panel de control.
- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial queda sin determinar y requiere consulta al autor.
- Idiomas no disponibles: no es un modelo de lenguaje y no tiene capacidades lingüísticas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica a un controlador de política, aunque sí existe riesgo de comportamiento no deseado fuera del entorno para el que fue entrenado.
- Dependencia del entorno: el rendimiento depende de las señales de parada y dirección que suministra la Arena; el autor advierte de que diferencias de hardware y numéricas pueden alterar el resultado.
- Reproducibilidad parcial: los resultados oficiales los evalúa el servidor de la Arena con su propia ejecución, y el resultado del vídeo corresponde solo al grupo de carrera del arranque 5.
- Rendimiento limitado por la fase de aceleración: el propio autor identifica margen de mejora en el tiempo perdido acelerando tras la luz verde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-freeze
- Modelo base: https://huggingface.co/cagataydev/microduck-012-red-light-green-light
- Revisión original de la política: https://huggingface.co/cagataydev/microduck-012-red-light-green-light/tree/59501c14a629d060a12f2d3168ccfeb806fd45fd
- MicroDuck Arena: https://pollen-robotics-microduck-arena.hf.space
- Repetición en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB54Z4P9B9M62WC1PVR
- Checkout de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena/tree/a49419a8911052d75628072a38fd3acf1b37abeb
- Pila de entrenamiento de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-training
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/manifest.json
- Exportador: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/arena_export.py
- Datos de resultado oficial: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/result.json
- Mediciones locales: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/local.json
- Revisión enviada: https://huggingface.co/cagataydev/microduck-arena-freeze/tree/72ccab7785c887bed2fffc49d0176c6a2949abd7
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-arena-freeze/blob/main/poster.png
