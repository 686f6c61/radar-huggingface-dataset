# alinalabaz/microduck-tug-rating-v60

## Resumen

`alinalabaz/microduck-tug-rating-v60` es una política de control para robótica publicada en Hugging Face dentro del ecosistema Microduck, orientada a la competición de simulacion Tug of War de la Microduck Arena. Lo desarrolla el usuario `alinalabaz` y se distribuye como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida, empaquetado con la librería `microduck` y la etiqueta de pipeline `robotics`.

El modelo no es un modelo de lenguaje: es una política de aprendizaje por refuerzo que ejecuta dos comportamientos distintos según el tipo de combate. En los cinco combates de rating reproduce cintas de acciones en lazo abierto obtenidas de otros participantes y refinadas mediante búsqueda local; en cualquier otro combate, incluidos todos los de copa, actúa con una red neuronal afinada por RL durante siete ejecuciones consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada y experimental: es una entrada de arena de simulación, con un rendimiento de rating de 169.009914 cm, y el propio autor advierte de que no es un controlador para un robot real. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (politica de control por RL) exportada a ONNX; cuatro capas segun la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de 61 observaciones, salida de 14 acciones) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (un unico fichero) |
| Libreria | microduck |
| Pipeline | robotics |
| Entrada / salida | 61 observaciones de entrada, 14 acciones de salida |
| Normalizador de observaciones | Sin modificar respecto al modelo base |

## Arquitectura y entrenamiento

La politica se distribuye como un único fichero ONNX que mapea 61 observaciones a 14 acciones. Según la model card, la red tiene cuatro capas y su comportamiento se bifurca en funcion del tipo de combate: en los cinco combates de rating detecta el inicio a partir de los angulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, indexada por la accion emitida en el paso anterior; en el resto de combates, incluidos los de copa, ejecuta la red afinada desde el primer paso. Los combates de copa parten de una semilla aleatoria secreta, por lo que ninguna cinta llega a dispararse en ese escenario.

El entrenamiento de la red subyacente consiste en un ajuste fino por aprendizaje por refuerzo contra el campo de copa en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revision `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. El ajuste fino movio las cuatro capas ligeramente, sin que ningún peso variase más de 0.09, y dejo intacto el normalizador de observaciones. Las cinco cintas de rating proceden de combates publicados por `jrubiosainz` (r208, r206, r134, r202 y r190) y fueron refinadas con búsqueda local del autor, con ganancias de entre 0.00000 y 0.00013 cm. No se documenta el numero de tokens, la composición del dataset ni el uso de RLHF o DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de política en simulación para la tarea Tug of War de la Microduck Arena.
- Reproducción en lazo abierto de cinco cintas de acciones para los combates de rating, con detección del inicio a partir de los ángulos articulares de la pose inicial.
- Ejecución de la red afinada por RL desde el primer paso en el resto de combates, incluidos los de copa con semilla aleatoria secreta.
- Inferencia en un único fichero ONNX con 61 entradas y 14 salidas.
- Capacidad de remezcla: el modelo combina cintas de rating de terceros con una red propia afinada, y la model card detalla la procedencia de cada parte.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Competición en la Microduck Arena Tug of War: el modelo está diseñado específicamente como entrada para la arena y ejecuta tanto los combates de rating como los de copa con el comportamiento descrito en la model card.
- Evaluación comparativa de políticas de control: sirve como referencia para medir el rendimiento de otras políticas frente a un baseline con rating documentado de 169.009914 cm.
- Investigación en ajuste fino por RL sobre políticas de manipulación simulada: el autor documenta siete ejecuciones sucesivas de RL contra el campo de copa, lo que permite replicar o extender el procedimiento.
- Estudio de técnicas de búsqueda local sobre cintas de acciones grabadas: las ganancias de búsqueda local documentadas (0.00000 a 0.00013 cm) son un caso concreto para analizar la sensibilidad de la tarea.
- Reproducción de experimentos de remezcla de políticas: el modelo combina cintas de `jrubiosainz` y una red derivada de `rumezhak` y `DenRakEiw`, con trazabilidad completa de fuentes en la model card.
- Integración en pipelines de simulación con ONNX Runtime: al ser un único fichero ONNX con entradas y salidas fijas (61 y 14), es desplegable en entornos de inferencia estándar para simulación.
- Análisis de robustez ante semillas aleatorias: el comportamiento en combates de copa, que no disparan cintas, permite estudiar la generalización de la política fuera de los escenarios de rating.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento presentes en la model card son métricas específicas de la arena:

| Metrica | Valor |
|---|---|
| Rating global | 169.009914 cm |
| Rating de `tug-rating-v59` | 169.009868 cm |
| Rating de `jrubiosainz/microduck-tug-r208 search remix` | 169.009889 cm |
| Rating tape, seed 1 | 169.07138 cm (refinamiento local: +0.00013 cm) |
| Rating tape, seed 2 | 169.12695 cm (refinamiento local: +0.00000 cm) |
| Rating tape, seed 3 | 168.82381 cm (refinamiento local: +0.00000 cm) |
| Rating tape, seed 4 | 169.46942 cm (refinamiento local: +0.00000 cm) |
| Rating tape, seed 5 | 168.55801 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y el modelo es un único fichero ONNX con 61 entradas y 14 salidas, lo que sugiere un requisito de memoria muy reducido, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime como opción natural dado el formato de pesos; la librería `microduck` es la indicada en los metadatos. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Entorno de ejecución declarado: simulación en la Microduck Arena (Space `pollen-robotics/microduck-arena`).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / E/S | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v60` | Política ONNX para Tug of War | 61 entradas / 14 salidas | 169.009914 cm | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v59` | Política ONNX para Tug of War | No disponible | 169.009868 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r208 search remix` | Política ONNX para Tug of War | No disponible | 169.009889 cm | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX, base del ajuste fino | No disponible | No disponible | No disponible | Hugging Face |

Las diferencias de rating entre los tres primeros son del orden de 0.0001 cm, por lo que la comparativa se limita a métricas de arena y no a benchmarks estándar.

## Limitaciones y advertencias

- El propio autor indica de forma explícita que el modelo es solo para simulación y que no es un controlador para un robot real.
- No se especifica licencia, lo que impide determinar las condiciones de uso comercial o de redistribución.
- El modelo no es un modelo de lenguaje: no soporta generación de texto, código, visión, audio, tool calling ni capacidades multilingües.
- El comportamiento en combates de rating depende de cintas grabadas en lazo abierto y de la detección del inicio a partir de los ángulos articulares de la pose inicial; un cambio en la pose o en la definición del combate puede impedir que las cintas se disparen.
- Las ganancias de búsqueda local son muy pequeñas (entre 0.00000 y 0.00013 cm) y las diferencias frente a otros participantes son del orden de 0.0001 cm, por lo que la superioridad del modelo es marginal y sensible a la configuración de la arena.
- La red subyacente procede de un ajuste fino de siete ejecuciones sobre un modelo de terceros; el normalizador de observaciones no se modificó, lo que limita la adaptación a distribuciones de observaciones distintas.
- No hay datos de sesgos, alucinación ni robustez fuera del entorno de la arena; los riesgos propios de un modelo de lenguaje no aplican, pero tampoco se documenta el comportamiento ante perturbaciones de simulación.
- El repositorio no registra descargas ni likes, y el tamaño es de 0.0 GB, lo que indica que los artefactos pueden no estar completos o no ser verificables desde los metadatos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v60
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la búsqueda remezclada: `jrubiosainz/microduck-tug-r208-b226a28f` (revision `1ecdbee3`)
- Otras fuentes citadas: `jrubiosainz/microduck-tug-r206-1068aa9f@dc41b326`, `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0`, `jrubiosainz/microduck-tug-r202-5a75c7a7@a412429f`, `jrubiosainz/microduck-tug-r190-3c0703fc@77664dc7`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
