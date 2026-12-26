# alinalabaz/microduck-tug-rating-v40

## Resumen

`alinalabaz/microduck-tug-rating-v40` es una política de control entrenada por refuerzo para la competición Tug of War de Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: la model card lo declara explícitamente como "simulation only" y lo describe como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida.

El modelo combina dos mecanismos: cinco cintas de acciones de bucle abierto (open-loop) para los cinco "rating bouts" (semillas 1 a 5), que la política reconoce por los ángulos articulares de la pose inicial, y una red neuronal afinada por refuerzo para el resto de combates, incluidos todos los de la copa. La red subyacente es la misma que la de `tug-rating-v39` (respuesta a respuesta), y el punto de partida del afinamiento es `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`.

Es relevante en el contexto de Microduck Arena como un "rating refresh" del 26 de diciembre de 2026: la puntuación de rating reportada es 169.006960 cm, frente a 169.006957 cm de `tug-rating-v39` y 169.006959 cm de `jrubiosainz/microduck-tug-r43 search remix`, el líder en el momento de la construcción. El repositorio ocupa 0.0 GB y no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (según la model card: "all four layers"); política de control para simulación, empaquetada en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 61 observaciones, salida de 14 acciones) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

La política tiene una entrada de 61 observaciones y una salida de 14 acciones, y se distribuye como un único fichero ONNX. Para los cinco rating bouts funciona como un reproductor de cintas de acciones en bucle abierto: identifica el inicio de un rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Para cualquier otro combate (y por tanto para todos los de la copa, que arrancan con una semilla aleatoria secreta) actúa desde el primer paso con la red afinada.

La red de la copa parte de `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` y se afinó mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas; esta entrada corresponde a la séptima (las de `tug-rating-v7` a `tug-rating-v19` serían las primeras). El afinamiento movió las cuatro capas ligeramente (ningún peso cambió más de 0,088; cambio típico de 0,01) y no tocó el normalizador de observaciones. La model card no documenta número de tokens, composición de dataset ni uso de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control robótico en simulación para la tarea de Tug of War (tirar de la cuerda) de Microduck Arena.
- Reproducción determinista de cinco cintas de acciones de bucle abierto para los rating bouts de las semillas 1 a 5.
- Ejecución de política reactiva (red de 4 capas) en combates de copa con semilla aleatoria, actuando paso a paso desde la primera observación.
- Detección del inicio de rating a partir de la pose articular y conmutación al modo de cinta.
- Integración como entrada de la Microduck Arena vía librería `microduck` (pipeline `robotics`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: subir el fichero ONNX como entrada del espacio de la competición para medir su puntuación de rating (169.006960 cm reportados) frente a otras políticas.
- Combates de copa con semilla aleatoria: la red afinada actúa desde el primer paso, adecuada para brackets donde no se conoce la semilla y las cintas nunca se disparan.
- Reproducción de ratings de referencia: para validar el pipeline de evaluación del entorno usando las cinco cintas con puntuaciones conocidas (169.05816, 169.12675, 168.82380, 169.46830 y 168.55779 cm).
- Investigación en aprendizaje por refuerzo aplicado a control: sirve como punto de partida y comparativa para estudiar el efecto de búsqueda local y afinamiento iterativo sobre una política base de 4 capas.
- Análisis de trazabilidad de políticas derivadas: la model card documenta la fuente de cada cinta y del punto de partida, lo que permite auditar cadenas de merges y remixes en un entorno de investigación colaborativa.
- Integración en pipelines de simulación con ONNX Runtime: al ser un único fichero ONNX de 61 entradas y 14 salidas, se puede ejecutar en entornos de simulación ligeros para barridos de hiperparámetros de la propia competición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta puntuaciones de la tarea de rating (distancia en cm), que se recogen en la comparativa inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y es un único fichero ONNX de 4 capas con 61 entradas y 14 salidas; por tamaño debería ejecutarse en CPU, pero la model card no lo confirma.
- GPU recomendadas: no disponible. No se documentan GPU probadas; el entorno de la arena parece soportar distintos backends (algunos nombres de modelos base mencionan ROCm).
- Cabe en GPU consumer: previsiblemente sí por el tamaño del fichero, aunque no está confirmado en la documentación.
- Opciones de despliegue: librería `microduck` (pipeline `robotics`) y ONNX Runtime como backend del fichero ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuación de rating | Base / origen | Observaciones | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v40` (este) | 169.006960 cm | `rumezhak/...search-own@916771bd` + 7 ejecuciones RL; cintas de varios autores | Red de `tug-rating-v39`; remix con cintas de DenRakEiw y jrubiosainz | no disponible |
| `alinalabaz/microduck-tug-rating-v39` | 169.006957 cm | misma red, cintas previas | Versión anterior del mismo autor | no disponible |
| `jrubiosainz/microduck-tug-r43 search remix` | 169.006959 cm | no disponible en la información proporcionada | Líder en el momento de construir v40 | no disponible |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | igual que "Tug Norris" de GinDuck (2026-12-13) a cinco decimales | no disponible | La model card desconoce cuál de los dos llegó antes | no disponible |

## Limitaciones y advertencias

- Diseñado exclusivamente para simulación: la model card indica explícitamente "Not a controller for a real robot"; no debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Solo cubre la tarea Tug of War de Microduck Arena; no es un modelo general y no tiene capacidades de lenguaje, visión ni razonamiento.
- Las cintas de los rating bouts son de bucle abierto y dependen de reconocer la pose inicial; cualquier variación de la pose o de la dinámica de la simulación puede invalidar su reproducción.
- En combates de copa con semilla aleatoria las cintas nunca se activan y el comportamiento depende por completo de la red afinada.
- La puntuación de rating es marginalmente superior a `tug-r39` (0.000003 cm de diferencia), por lo que la mejora es indistinguible a efectos prácticos.
- Los datos de procedencia de las cintas y merges son compuestos (varios autores, varias revisiones); la model card advierte que no conoce el orden de algunos derivados, lo que puede complicar la trazabilidad.
- No se documentan sesgos ni riesgos de alucinación al no ser un modelo de lenguaje, pero tampoco hay evaluación de robustez fuera del entorno de la arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v40
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de la copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelos base citados: `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `DenRakEiw/microduck-songkran-duck-tug14`, `DenRakEiw/microduck-git-pull-force-v17g-169006`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `DenRakEiw/microduck-git-pull-force-v17k-169006`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-r43-83c96729` (todos bajo https://huggingface.co/).
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
