# alinalabaz/microduck-tug-rating-v173

## Resumen

`microduck-tug-rating-v173` es una política de control para robótica simulada, publicada por el usuario `alinalabaz` en Hugging Face, que constituye la entrada número 173 de la cadena de ratings del autor para el torneo Tug of War de la Microduck Arena, un espacio de competición gestionado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una política entrenada por refuerzo para el juego de tirar de la cuerda con un robot Microduck simulado, y se distribuye en formato ONNX bajo la librería `microduck`, con pipeline declarado `robotics`.

El artefacto es un remix: la red neuronal subyacente es idéntica, respuesta por respuesta, a la de la entrada anterior del autor (`tug-rating-v172`), y solo difieren las "cintas de rating" (los datos de evaluación) empleadas para calcular la puntuación. El autor declara una puntuación de 169,723551 cm, frente a 169,723499 cm de su versión previa y 169,723544 cm de la entrada líder de `jrubiosainz` en el momento de la construcción. La relevancia de esta ficha es acotada: documenta un caso de estudio de publicación iterativa en el Hub, cadenas de `base_model` largas y entrenamiento por RL en un entorno de competición, no un modelo de propósito general.

La model card advierte de forma explícita que se trata de un modelo solo de simulación y que no es un controlador para un robot real. El repositorio ocupa 0,0 GB, no registra descargas ni likes, y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica (detalles de capas no disponibles); ficheros en formato ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx`; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red más allá de indicar que la política se distribuye en ONNX y que la librería asociada es `microduck`. El entrenamiento se realizó por aprendizaje por refuerzo contra el campo de competición de la categoría "cup", en siete ejecuciones secuenciales, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es una versión de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. El autor indica que la red de las entradas `tug-rating-v7` a `tug-rating-v19` es la primera de esa serie de siete.

La innovación técnica declarada no está en la arquitectura, sino en el procedimiento de evaluación y selección: el autor mantiene "cintas de rating" (bouts de evaluación) que se refinan de forma iterativa con búsqueda local, y cada nueva entrada publica una versión con las cintas actualizadas. Para esta entrada, la única diferencia respecto a `tug-rating-v172` son esas cintas, con una ganancia de búsqueda local declarada entre 0,00000 y 0,0004 cm por bout. Los cinco bouts de rating proceden de bouts publicados por `jrubiosainz` y han sido mejorados sucesivamente por la búsqueda local del autor y por la de `DenRakEiw`.

La lista de `base_model` incluye más de 100 entradas, con relación `merge`, que documentan la ascendencia completa de la red (cadenas de `jrubiosainz/microduck-tug-r*`, `jrubiosainz/microduck-tug-cup7-rocm-*`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `DenRakEiw/microduck-songkran-duck-tug14`). El autor señala que el Hub limita a 100 entradas de `base_model` y que los pasos más antiguos quedan documentados en las cards de entradas anteriores.

## Capacidades

- Control de política para el juego Tug of War en el simulador Microduck Arena, con salida de acciones de control del robot simulado.
- Ejecución en formato ONNX, apta para inferencia en tiempo real en el bucle de simulación.
- Comportamiento en bouts de "cup" idéntico al de `tug-rating-v172`, al compartir la misma red.
- Evaluación mediante cintas de rating con puntuación en centímetros (169,723551 cm en esta entrada).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.
- No es un controlador para robot físico: la propia model card lo restringe a simulación.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política se inscribe en el espacio `pollen-robotics/microduck-arena` para disputar bouts de Tug of War contra otras entradas y obtener una puntuación en centímetros que permite ordenar políticas dentro de la misma categoría.
- Investigación en optimización de políticas por RL: sirve como referencia reproducible de una cadena de siete ejecuciones de RL sobre una política base (`tug-cup7-tug14-search-own`), útil para estudiar cómo evoluciona el rendimiento con el número de iteraciones.
- Estudio de metodologías de evaluación: las "cintas de rating" con búsqueda local sobre bouts publicados son un ejemplo concreto de protocolo de evaluación iterativa que puede replicarse en otros torneos de robótica simulada.
- Análisis de linaje de modelos en el Hub: la cadena de más de 100 `base_model` con relación `merge` documenta cómo se propaga la ascendencia en publicaciones incrementales y puede usarse para estudiar prácticas de versionado.
- Integración en pipelines de simulación con ONNX Runtime: al distribuirse en ONNX, la política puede cargarse en un bucle de simulación física para reproducir los bouts y verificar las puntuaciones declaradas.
- Docencia en aprendizaje por refuerzo aplicado a robótica: el caso ilustra el ciclo completo de política base, fine-tuning por RL, evaluación en torneo y publicación de artefactos, con la advertencia explícita de que no sirve para hardware real.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que no aplican a una política de control robótico. El único dato de rendimiento declarado es la puntuación de rating en el torneo:

| Entrada | Puntuación (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v173` (esta) | 169,723551 |
| `alinalabaz/tug-rating-v172` | 169,723499 |
| `jrubiosainz/tug-r1120 search remix` (líder al construir) | 169,723544 |

La ganancia de la búsqueda local sobre los bouts heredados se declara entre 0,00000 y 0,0004 cm.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es de tamaño reducido, pero no se publica el número de parámetros ni el tamaño exacto de los ficheros ONNX.
- GPU recomendadas: no disponibles; por el tamaño declarado del repositorio, la inferencia es viable en CPU y en cualquier GPU consumer, aunque no hay cifras oficiales.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del artefacto; sin datos de latencia confirmados.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación declarada (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v173` | Política RL, ONNX | 169,723551 | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/tug-rating-v172` | Política RL, ONNX | 169,723499 | no disponible | Hugging Face |
| `jrubiosainz/tug-r1120 search remix` | Política RL | 169,723544 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política RL (base de la cadena) | no disponible | no disponible | Hugging Face |

Las diferencias entre las tres primeras entradas son del orden de 10⁻⁵ a 10⁻⁶ cm, es decir, indistinguibles en la práctica; la red de v173 y v172 es la misma.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Sin licencia declarada: no se especifican términos de uso comercial ni de redistribución, lo que impide asumir permisos.
- Sin idiomas ni capacidades lingüísticas: no debe evaluarse ni desplegarse como modelo de lenguaje.
- Sin datos de arquitectura, parámetros, cuantización ni benchmarks estándar: la evaluación se limita a la puntuación del torneo.
- Repositorio de 0,0 GB con 0 descargas y 0 likes: no hay evidencia de uso externo ni de validación independiente.
- La puntuación de rating depende de cintas de evaluación mantenidas por el propio autor, con ganancias de búsqueda local del orden de 0,0004 cm; la comparabilidad con otras entradas depende de que los bouts sean los mismos.
- La cadena de `base_model` está truncada a 100 entradas por límite del Hub, de modo que el linaje completo solo se reconstruye consultando cards anteriores.
- Riesgo de sobreajuste a los bouts de evaluación: el procedimiento de búsqueda local sobre cintas publicadas puede optimizar la métrica del torneo sin mejorar la generalización de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v173
- Microduck Arena (espacio de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la cadena: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena cup: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada previa del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v172
