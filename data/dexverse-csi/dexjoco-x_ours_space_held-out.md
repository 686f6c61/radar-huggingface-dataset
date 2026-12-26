# Dexverse-CSI/DexJoCo-X_Ours_space_held-out

## Resumen
DexJoCo-X_Ours_space_held-out es un repositorio de política robótica diestra publicado por Dexverse-CSI, orientado a la manipulación de una sola mano derecha en el benchmark DexJoCo-X. No es un modelo de lenguaje: se distribuye con el tag de pipeline `robotics` y las etiquetas `dexterous-manipulation` y `cross-embodiment`, lo que lo sitúa en la categoría de políticas de control (habitualmente redes neuronales pequeñas) que mapean observaciones de manipuladores y manos diestras a acciones.

La model card describe un espacio de acciones jerárquico para dedos de 32 dimensiones, marcado explícitamente como versión de desarrollo cuya estructura final aún no está fijada. El entrenamiento cubre 18 celdas y deja tres celdas fuera para evaluación: `hammer_nail` con mano XHand, `pick_bucket` con Allegro y `single_hand_hanoi` con Wuji. Su relevancia para desarrolladores e investigadores radica precisamente en esa configuración: permite evaluar generalización entre encarnaciones (cross-embodiment) y transferencia a manos no vistas durante el entrenamiento, aunque el repositorio está inactivo en la fecha de consulta (0 descargas, 0 likes) y el tamaño de repo figura en 0.0 GB.

Conviene señalar que la información disponible sobre pesos, arquitectura de red y configuración de entrenamiento más allá de `settings.json` es inexistente en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica para manipulación diestra; la arquitectura de red no está disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura de la red neuronal. Lo único descrito es el espacio de acciones: un espacio jerárquico de dedos de 32 dimensiones denominado "Ours", que el autor etiqueta como versión de desarrollo y no definitiva. El alcance está restringido a políticas de un solo brazo, concretamente con la mano derecha.

El entrenamiento, según los datos disponibles, emplea 18 celdas de tarea-mano y deja tres celdas fuera del entrenamiento para evaluación: `hammer_nail:xhand`, `pick_bucket:allegro` y `single_hand_hanoi:wuji`. No se indican el número de demostraciones, el algoritmo de imitación o refuerzo, la composición del dataset ni si hubo fases de ajuste adicionales. Los ajustes concretos de entrenamiento se remiten a un archivo `settings.json` del repositorio, cuyo contenido no está incluido en la información proporcionada.

## Capacidades
- Control de manipulación diestra con una sola mano, concretamente la derecha, en tareas del benchmark DexJoCo-X de una sola extremidad.
- Representación jerárquica de la configuración de los dedos mediante un espacio de 32 dimensiones, pensada para facilitar la transferencia entre morfologías de mano.
- Generalización entre encarnaciones (cross-embodiment), evaluable mediante las tres celdas retenidas que utilizan las manos XHand, Allegro y Wuji.
- No consta soporte de tool calling, agentes, generación de texto, visión ni capacidades multilingües, al no tratarse de un modelo de lenguaje.
- No consta ningún modo especial (thinking, audio u otras modalidades).

## Casos de uso
- Entrenamiento de políticas de agarre para brazos robóticos de un solo brazo con mano derecha: el modelo se utiliza como política base en tareas de pick-and-place y manipulación de objetos, aprovechando que el espacio de 32 dimensiones reduce la complejidad del control de dedos.
- Investigación en transferencia entre encarnaciones: las celdas retenidas (`hammer_nail` con XHand, `pick_bucket` con Allegro y `single_hand_hanoi` con Wuji) permiten medir, de forma controlada, cuánto se degrada el rendimiento al cambiar la mano sin reentrenar.
- Desarrollo de pipelines de aprendizaje por imitación: el espacio jerárquico de dedos puede servir como capa intermedia entre las trayectorias de demostración y las consignas de bajo nivel del actuador.
- Evaluación comparativa de espacios de acción: al declararse "Ours" como una alternativa a otros espacios, el repositorio se presta a comparar su estructura de 32 dimensiones frente a espacios de posición articular o de punto de agarre.
- Prototipado en simulación antes de despliegue real: las políticas de un solo brazo entrenadas en DexJoCo-X son adecuadas para validar tareas como clavar un martillo, recoger un cubo o resolver la Torre de Hanói con una sola mano.
- Reproducción de experimentos: el archivo `settings.json` asociado permite replicar las condiciones de las 18 celdas de entrenamiento y las tres celdas retenidas, siempre que el contenido esté efectivamente disponible en el repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño del repositorio figura como 0.0 GB, por lo que no hay base para estimar memoria de inferencia.
- GPU recomendadas: no disponible.
- Cabeza en GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: no disponible; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables del benchmark DexJoCo-X ni referencias a otras políticas de espacio de acción jerárquico.

## Limitaciones y advertencias
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial o la redistribución de derivados; hay que verificar este extremo antes de cualquier despliegue en producción.
- El espacio de acciones se describe explícitamente como una versión de desarrollo cuya estructura final no está fijada: los resultados obtenidos con esta versión podrían no ser comparables con los de versiones posteriores.
- La política está restringida a manipulación con una sola mano, y concretamente la derecha, por lo que no debe aplicarse a tareas bimanuales ni a manos izquierdas.
- No se documentan sesgos, límites de contexto ni idiomas al tratarse de un modelo robótico, no de lenguaje.
- No consta riesgo de alucinación en el sentido lingüístico, pero sí el riesgo propio de las políticas aprendidas: fallos de generalización fuera de la distribución de las 18 celdas de entrenamiento.
- El repositorio no registra descargas ni likes y tiene un tamaño de 0.0 GB en la fecha consultada, lo que sugiere que los pesos podrían no estar cargados; conviene comprobar la disponibilidad real de artefactos antes de planificar su uso.
- No hay información sobre el contenido de `settings.json`, por lo que no se puede verificar la configuración exacta de entrenamiento.

## Enlaces
- https://huggingface.co/Dexverse-CSI/DexJoCo-X_Ours_space_held-out
