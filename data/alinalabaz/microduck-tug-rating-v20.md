# alinalabaz/microduck-tug-rating-v20

## Resumen

`alinalabaz/microduck-tug-rating-v20` es una política de control para robótica simulada, empaquetada como un único fichero ONNX dentro del marco Microduck de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal de política (61 observaciones de entrada, 14 acciones de salida) que controla una pata robótica en la prueba de "Tug of War" de la Microduck Arena, una competición simulada donde dos patas tiran de un marcador.

El modelo es un remix construido sobre el trabajo de terceros: su red de competición parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`), sobre la que el autor aplicó siete rondas consecutivas de ajuste por aprendizaje por refuerzo contra el campo de la competición. Además, incorpora cinco "rating tapes" (secuencias de acciones en bucle abierto) que utilizan el modelo solo cuando detecta una pose de inicio de bout de rating.

Su relevancia es acotada y experimental: se trata de una entrada de competición con fecha del 25 de diciembre de 2026, pensada únicamente para simulación y vinculada a la "cup 8" ya cerrada. Su interés técnico reside en la ingeniería de búsqueda local y en la trazabilidad del linaje de pesos entre entradas, no en capacidades de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada a ONNX; 61 observaciones de entrada, 14 acciones de salida; cuatro capas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de control con memoria de un paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política es una red de cuatro capas que recibe 61 observaciones del entorno y emite 14 acciones. Incluye un normalizador de observaciones heredado intacto de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), cuyo origen último son las capas ocultas y la escala de observaciones de `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68`. Los pesos finales provienen de ese punto de partida más siete ejecuciones de ajuste por aprendizaje por refuerzo realizadas por el autor contra el campo de la competición; el mayor cambio en cualquier peso fue de 0,088 y el cambio típico de 0,01, por lo que el conocimiento de tiro lo aportan DenRakEiw y rumezhak.

El fichero combina dos modos de funcionamiento. Para los cinco bouts de rating, la política reconoce la pose de inicio a partir de los ángulos articulares y reproduce una secuencia de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Para cualquier otro bout (todos los de competición, que arrancan con una semilla aleatoria secreta), actúa la red ajustada desde el primer paso. Las tapes de rating provienen de búsqueda local y de entradas de DenRakEiw: las semillas 3 y 4 son bouts de `git-pull-force-v16-169004` sin modificar, las semillas 1 y 2 parten de `git-pull-force-rating-v4-169004` con ganancias locales de +0,00216 cm y +0,00002 cm, y la semilla 5 es la tape de `tug-cup8` sin cambios. La puntuación global de rating es de 169,004595 cm, frente a los 169,003958 cm de `tug-cup8` y los 169,004209 cm de `git-pull-force-v16-169004`.

## Capacidades

- Control de una pata robótica simulada en la tarea de Tug of War dentro de Microduck Arena.
- Política reactiva por paso: mapea 61 observaciones a 14 acciones articulares.
- Modo de reproducción de tapes en bucle abierto para los cinco bouts de rating, con detección de inicio por ángulos articulares.
- Diferenciación de escenarios: distingue bouts de rating (dispara tape) de bouts de competición (usa la red ajustada).
- Ejecución embarcada mediante un único fichero ONNX, compatible con la librería `microduck`.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo generativo de texto.

## Casos de uso

- Competición en la Microduck Arena: el modelo se envía como entrada al espacio de Tug of War y actúa automáticamente en los bouts con semilla aleatoria mediante la red ajustada.
- Evaluación comparativa de políticas de control: permite reproducir exactamente cinco bouts de rating con puntuaciones trazables (169,05335 cm en semilla 1, 169,12583 cm en semilla 2, 168,82313 cm en semilla 3, 169,46390 cm en semilla 4 y 168,55677 cm en semilla 5) para auditar mejoras entre entradas.
- Investigación en búsqueda local sobre políticas de control: sirve como registro de referencia del efecto de optimizaciones incrementales en las tapes de rating, con ganancias medibles en centímetros.
- Estudio de linajes de pesos en modelos derivados: ilustra cómo encadenar remixes (jrubiosainz, DenRakEiw, rumezhak, alinalabaz) manteniendo el normalizador de observaciones y documentando cada contribución.
- Integración en pipelines de simulación robótica: al ser un ONNX de un solo fichero con interfaz fija de 61 entradas y 14 salidas, puede cargarse desde la librería `microduck` para ejecutar rollouts sin entrenamiento adicional.
- Demostración educativa de políticas por refuerzo en robótica: muestra la diferencia entre control en bucle abierto (tapes de rating) y control reactivo aprendido (red ajustada con RL) dentro de un mismo artefacto.
- Reproducción de resultados de investigación: las revisiones y orígenes documentados en la model card permiten recuperar los pesos y bouts exactos de cada eslabón de la cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La métrica reportada por el autor es la puntuación en los bouts de rating de la Microduck Arena (distancia en centímetros del marcador cuando la pata de referencia cae al foso):

| Semilla | Puntuación (cm) | Origen de la tape |
|---|---|---|
| 1 | 169,05335 | `git-pull-force-rating-v4-169004@274e3b75` + búsqueda local (+0,00216 cm) |
| 2 | 169,12583 | `git-pull-force-rating-v4-169004@274e3b75` + búsqueda local (+0,00002 cm) |
| 3 | 168,82313 | `git-pull-force-v16-169004@d9cf8190`, sin cambios |
| 4 | 169,46390 | `git-pull-force-v16-169004@d9cf8190`, sin cambios |
| 5 | 168,55677 | `tug-cup8`, sin cambios |
| Media | 169,004595 | — |

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no publica tamaño de parámetros ni peso del fichero (el tamaño del repositorio figura como 0,0 GB).
- GPU recomendadas: no disponibles. La entrada deriva de trabajos previos con entradas etiquetadas como `rocm` (jrubiosainz), lo que sugiere ejecución en GPU AMD, pero no se especifica hardware concreto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante un runtime ONNX y la librería `microduck`; la model card no documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v20` | Política ONNX (remix de 8 bases) | 169,004595 cm | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v16-169004` | Política ONNX | 169,004209 cm | no disponible | Hugging Face |
| `alinalabaz/tug-cup8` | Política ONNX | 169,003958 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (base de esta entrada) | no disponible | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política ONNX (origen de broadcasts) | igual que la entrada "Tug Norris" de GinDuck a cinco decimales | no disponible | Hugging Face |

La diferencia entre esta entrada y `git-pull-force-v16-169004` se limita a las semillas 1 y 2 (mejoras de +0,00216 cm y +0,00002 cm); las semillas 3, 4 y 5 son idénticas. La red subyacente es la misma que la de `tug-cup8`.

## Limitaciones y advertencias

- Solo simulación: la propia model card advierte de que no es un controlador para un robot real.
- Aplicabilidad nula fuera de Microduck Arena: no es un modelo de lenguaje ni de propósito general; las interfaces son 61 observaciones y 14 acciones.
- Licencia no disponible: no se especifica si se permite uso comercial o redistribución, por lo que debe tratarse como restricción potencial.
- Idiomas y sesgos: no aplican en el sentido lingüístico, pero no hay información sobre sesgos de comportamiento del controlador fuera de los escenarios de la arena.
- Riesgo de alucinación: no aplica como tal, pero las tapes en bucle abierto son frágiles a desviaciones de la pose de inicio; la model card indica que en un bout de competición (semilla aleatoria) ninguna tape llega a dispararse.
- Dependencia de terceros: los pesos de la red provienen casi íntegramente de DenRakEiw y rumezhak, y las tapes de jrubiosainz, DenRakEiw y del propio autor; la contribución original es acotada.
- Trazabilidad de origen: la model card admite no saber si la entrada "Tug Norris" de GinDuck o los ficheros de jrubiosainz preceden en las mismas puntuaciones de rating.
- Fecha de caducidad competitiva: es una entrada de la cup 8 ya cerrada; su utilidad competitiva futura es limitada salvo como referencia.
- Sin datos de hardware, latencia ni cuantización: dificulta planificar despliegues en entornos con recursos restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de las capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada de referencia de rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v4-169004
- Entrada de referencia de red: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Entrada de rating v2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Origen de tapes de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Segunda entrada de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
