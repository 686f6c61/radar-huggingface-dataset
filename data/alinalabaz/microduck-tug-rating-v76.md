# alinalabaz/microduck-tug-rating-v76

## Resumen
`alinalabaz/microduck-tug-rating-v76` es una política de control para el entorno de simulación Tug of War de la competición Microduck Arena, publicada por el usuario de Hugging Face alinalabaz el 27 de diciembre de 2026. El modelo se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, y está etiquetado con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es un agente de control que decide acciones en un robot simulado, por lo que sus capacidades se limitan a la tarea de tirar de una cuerda en simulación.

La política combina dos mecanismos: cinco «cintas» de acciones en bucle abierto para los combates de rating (semillas 1, 2, 3 y otros dos) y una red neuronal afinada mediante aprendizaje por refuerzo para el resto de combates, incluidos los de copa. La red subyacente es la de su versión anterior, `tug-rating-v75`, obtenida por siete ejecuciones sucesivas de RL contra el campo de la copa partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`.

Es relevante en el contexto de la Microduck Arena porque las políticas se comparan por distancia de arrastre en centímetros en combates de rating y de copa; esta entrada reporta 169,022467 cm en rating, ligeramente por encima de las 169,018643 cm de `tug-rating-v75` y de las 169,022462 cm de `jrubiosainz/microduck-tug-r406 search remix`. La mejora es marginal (del orden de milímetros y micrómetros) y proviene de una búsqueda local sobre las cintas de rating, no de cambios en la red.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ONNX de 4 capas (según la model card: "all four layers"); 61 entradas, 14 salidas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX sin cuantización documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo único) |
| Librería | microduck |
| Tarea (pipeline) | robotics |
| Entradas / salidas | 61 observaciones / 14 acciones |
| Tamaño del repositorio | 0,0 GB (reportado por Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La red es una política de control de cuatro capas que recibe 61 observaciones del entorno Tug of War y emite 14 acciones. La arquitectura exacta (dimensiones de capas ocultas, función de activación y normalizador de observaciones) no se detalla en la información disponible; la model card solo indica que el normalizador de observaciones está intacto respecto a la versión anterior y que el afinado movió los pesos de las cuatro capas en menos de 0,09 por peso. La base de la red es `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada.

El entrenamiento consistió en siete ejecuciones sucesivas de aprendizaje por refuerzo contra el campo de la copa, partiendo de `tug-cup7-tug14-search-own`. La versión `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas siete ejecuciones y `tug-rating-v76` a la séptima. El número de pasos, episodios, hiperparámetros y composición de los datos de entrenamiento no está disponible. Además, la política incorpora cinco «cintas» de acciones en bucle abierto grabadas a partir de combates de rating de `jrubiosainz/microduck-tug-r406-eb429a59@8cb73a36` (run `01MAW5GS8X5CH8RPEKYAHX`), sobre las que se aplicó una búsqueda local con ganancias documentadas entre 0,00001 cm y 0,00002 cm.

## Capacidades
- Control robótico en simulación para la tarea Tug of War de Microduck Arena.
- Política de 61 observaciones a 14 acciones en formato ONNX, con inferencia por paso de control.
- Detección de arranques de rating a partir de los ángulos articulares de la pose inicial y reproducción de una cinta de acciones indexada por la acción previa.
- Ejecución de la red afinada en los combates que no son de rating, incluidos todos los de copa, en los que la cinta nunca se activa.
- No soporta tool calling, generación de texto, visión, audio ni razonamiento multilingüe; no es un modelo de lenguaje.
- No es un controlador para un robot real; está limitado a simulación.

## Casos de uso
- Evaluación de políticas en Microduck Arena: la entrada se puede subir a la competición para comparar su distancia de arrastre (169,022467 cm en rating) frente al resto de participantes.
- Combates de copa: la red afinada actúa desde el primer paso ante semillas aleatorias secretas, lo que permite evaluar la robustez de la política frente a condiciones iniciales no vistas.
- Reproducción de combates de rating: las cinco cintas permiten reproducir exactamente los combates de rating de semillas 1, 2 y 3 y los otros dos, útil para depuración y verificación de resultados.
- Investigación en RL aplicado a control: sirve como punto de partida o de comparación para estudiar el efecto de búsqueda local sobre cintas en bucle abierto frente a la política neuronal.
- Integración en pipelines de evaluación de la librería `microduck`: el archivo ONNX único facilita cargar la política y ejecutar combates automatizados sin dependencias de framework adicionales.
- Análisis de diferencias entre versiones: permite medir la contribución de cada versión intermedia (`tug-rating-v7` a `tug-rating-v76`) sobre una métrica continua en centímetros.

## Benchmarks y rendimiento
La información disponible solo proporciona métricas de rating (distancia de arrastre en centímetros) y no benchmarks de modelos de lenguaje.

| Metrica | Valor |
|---|---|
| Rating `tug-rating-v76` (esta entrada) | 169,022467 cm |
| Rating `tug-rating-v75` (versión anterior) | 169,018643 cm |
| Rating `jrubiosainz/microduck-tug-r406 search remix` | 169,022462 cm |
| Cinta seed 1 (grabada de r406, + búsqueda local) | 169,07289 cm (+0,00001 cm) |
| Cinta seed 2 (grabada de r406, + búsqueda local) | 169,18735 cm (+0,00002 cm) |
| Cinta seed 3 (grabada de r406) | 168,82403 cm |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB en Hugging Face y el modelo es un único archivo ONNX de una política de 61 entradas y 14 salidas, por lo que cabe en CPU.
- GPU recomendadas: no disponible; no hay requisitos documentados al no ser un modelo de lenguaje de gran tamaño.
- Ejecución en GPU de consumo: previsiblemente sí dada la escala del artefacto, aunque no se documenta.
- Opciones de despliegue: carga directa del archivo ONNX mediante la librería `microduck` en el entorno de Microduck Arena (Space `pollen-robotics/microduck-arena`). No hay información sobre vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Metrica de rating | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v76` | Política ONNX Microduck | 169,022467 cm | no aplica | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v75` | Política ONNX Microduck | 169,018643 cm | no aplica | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r406-eb429a59` | Política Microduck | 169,022462 cm | no aplica | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck (base) | no disponible | no aplica | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política Microduck (base histórica) | no disponible | no aplica | no disponible | Hugging Face |

Las diferencias entre las entradas de rating son del orden de micrómetros, lo que indica que el rendimiento está muy próximo entre las políticas de la misma familia.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. No se documentan sesgos, aunque la política hereda todo el comportamiento de sus modelos base y de las cintas grabadas.
- Riesgo de sobreajuste a semillas: las cintas de rating están grabadas sobre combates concretos y solo se activan si la pose inicial coincide con la esperada; fuera de esas condiciones actúa la red neuronal.
- Limitación de contexto: no aplica, pero la política está especializada en un único entorno (Tug of War de Microduck Arena) y no generaliza a otras tareas.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar al autor antes de cualquier uso fuera de la competición.
- No es un controlador para robot real: la propia model card advierte que es solo simulación.
- Métricas muy sensibles: las mejoras reportadas son de 0,00001 a 0,00002 cm y pueden estar dentro del ruido de medición del simulador; no debe interpretarse como una mejora sustancial de capacidad.
- El repositorio reporta 0 descargas y 0 likes, sin idiomas especificados y con tamaño 0,0 GB, lo que puede indicar un artefacto todavía en proceso de publicación o de verificación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v76
- Space de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base directa de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Base de rumezhak: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de las cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-r406-eb429a59 (run `01MAW5GS8X5CH8RPEKYAHX`)
- Paper, blog y repositorio adicionales: no disponibles en la información proporcionada.
