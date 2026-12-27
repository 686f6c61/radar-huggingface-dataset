# DenRakEiw/microduck-git-pull-force-v17zs-169009

## Resumen

`DenRakEiw/microduck-git-pull-force-v17zs-169009` es un checkpoint de política de control para el robot simulado microduck (plataforma de robótica open source de Pollen Robotics), especializado en la tarea de "tug of war" (tirar de una cuerda) y publicado en formato ONNX bajo la librería `microduck`. El repositorio pertenece al usuario DenRakEiw y se presenta como un finetune de `jrubiosainz/microduck-tug-r216-0cfcff12`, sin que se especifiquen hiperparámetros, número de pasos de entrenamiento ni tamaño del conjunto de datos.

La model card describe el fichero como una combinación de dos componentes: una red "cup" entrenada por el autor mediante self-play y promediado de checkpoints propios, y cinco "rating bouts" que son cintas de acciones fijas obtenidas por búsqueda local a partir de checkpoints de otros autores (`jrubiosainz`, `alinalabaz`, `GinDuck`). El valor numérico que acompaña al nombre (169.009) corresponde a la distancia en centímetros alcanzada en la tarea, según la nomenclatura los autores.

El modelo es relevante únicamente en el contexto de un ecosistema muy concreto de competiciones y torneos de agentes de control entrenados por refuerzo sobre el simulador microduck. Se declara explícitamente como "simulation only, not for a real robot", con lo que no debe confundirse con un modelo de lenguaje ni con una política transferible a hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robótica; red neuronal no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el formalismo de observación es de 61 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Entrada | vector de observacion de 61 dimensiones |
| Salida | vector de accion de 14 dimensiones |
| Framework | microduck (Pollen Robotics) |
| Tipo de tarea | tug of war (locomocion / traccion) |
| Modelo base | jrubiosainz/microduck-tug-r216-0cfcff12 |
| Relacion con el base | finetune |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de red (capas, anchura, función de activación ni tipo de red). Lo que sí se indica es que el fichero combina dos piezas: una "cup network" entrenada por el autor mediante self-play y posteriormente promediada a partir de checkpoints propios (la técnica de model averaging se menciona explícitamente, pero sin especificar el número de checkpoints ni la ventana de promediado), y cinco "rating bouts" que no son redes sino secuencias de acciones fijas ("action tapes").

Estas cinco cintas de acciones provienen de una cadena larga de búsquedas locales encadenadas entre tres autores (`DenRakEiw`, `jrubiosainz`, `alinalabaz`), con la participación puntual de `GinDuck`. Cada iteración parte del mejor resultado anterior y aplica una búsqueda local que mejora ligeramente la distancia alcanzada. Los valores reportados para los cinco seeds son 169,071436 cm (seed 1), 169,126952 cm (seed 2), 168,82381 cm (seed 3), 169,469422 cm (seed 4) y 168,55801 cm (seed 5). La model card aclara que "nothing of the networks of those entries is used", es decir, las cintas heredan los resultados pero no los pesos.

No se indica el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica a este tipo de modelo). Tampoco se documenta la función de recompensa ni el entorno de entrenamiento más allá de la referencia al simulador microduck.

## Capacidades

- Control de locomoción y tracción en el simulador microduck para la tarea "tug of war", produciendo acciones de 14 dimensiones a partir de observaciones de 61 dimensiones.
- Política "perpetual": según la model card, el modelo está pensado para operar de forma continua sin episodios de fin explícito.
- Ejecución de "action tapes" fijas en los cinco rating bouts, con distancias registradas por seed.
- Entrenamiento mediante self-play (solo la red "cup", no las cintas).
- Exportación a ONNX para despliegue en runtimes compatibles.
- No implementa tool calling, function calling, agentes multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No implementa visión, audio ni modos de razonamiento tipo "thinking mode".
- Etiquetas think: no aplica; la model card no las menciona.

## Casos de uso

- Evaluación de políticas en competiciones simuladas de microduck: el checkpoint sirve como candidato en torneos internos del ecosistema, ya que su resultado en la tarea (169,009 cm de distancia agregada) permite compararlo directamente con los checkpoints de otros autores.
- Reproducción de resultados de self-play: la model card documenta la cadena de procedencia de cada cinta de acciones, lo que permite a un investigador reconstruir el linaje de mejoras y verificar qué iteración introdujo cada ganancia.
- Estudio de model averaging como técnica de estabilización: dado que la "cup network" se obtiene promediando checkpoints propios, este modelo puede usarse como caso de estudio de cómo el promediado afecta al rendimiento en control continuo.
- Benchmark de métodos de búsqueda local sobre cintas de acciones: las cinco cintas etiquetadas por seed sirven como referencia para medir la mejora marginal que produce una nueva búsqueda local sobre una cinta dada.
- Despliegue ligero en entornos ONNX: al exportarse a ONNX, el modelo puede integrarse en pipelines de inferencia en tiempo real sobre CPU o GPU para simulaciones de control.
- Comparación entre checkpoints del mismo ecosistema: el identificador del modelo base (`jrubiosainz/microduck-tug-r216-0cfcff12`) permite montar experimentos A/B entre finetunes sobre el mismo punto de partida.
- Docencia y prototipado en robótica simulada: útil para mostrar cómo se combinan redes entrenadas por self-play con cintas de acciones optimizadas por búsqueda, si bien se restringe a simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica que reporta el autor es la distancia alcanzada en la tarea de tug of war (en centímetros), desglosada por seed:

| Seed | Distancia (cm) | Origen de la cinta |
|---|---|---|
| 1 | 169,071436 | jrubiosainz/microduck-tug-r216-0cfcff12 (169,07143 cm), búsqueda local propia |
| 2 | 169,126952 | jrubiosainz/microduck-tug-r187-35f36e4a (169,12693 cm), búsqueda local propia |
| 3 | 168,82381 | jrubiosainz/microduck-tug-r134-d7d8e28d (sin cambios) |
| 4 | 169,469422 | jrubiosainz/microduck-tug-r202-5a75c7a7 (169,46942 cm) sin cambios |
| 5 | 168,55801 | jrubiosainz/microduck-tug-r195-5e76a3d2 (sin cambios) |

No se han publicado métricas estándar como MMLU, HumanEval o GSM8K porque el modelo no es de lenguaje. Tampoco hay datos de recompensa media, tasa de éxito por episodio ni varianza entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB según la ficha de Hugging Face y el formato es ONNX, lo que sugiere un modelo de tamaño reducido, pero no se proporciona el número de parámetros.
- GPU recomendadas: no disponible. Al tratarse de una política de control para un simulador de robot de pequeñas dimensiones, es esperable que quepa en GPU de consumo (RTX 3060, RTX 4090) o incluso en CPU, pero la model card no lo confirma.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del repo y el formato ONNX es plausible, pero sin datos verificables.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, TensorRT) y el framework `microduck` de Pollen Robotics. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card menciona que la política es "perpetual", sin cifras de Hz ni de pasos por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tug of war) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zs-169009 | no disponible | no disponible | 168,56 – 169,47 cm por seed; agregado 169,009 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r216-0cfcff12 | no disponible | no disponible | 169,07143 cm (seed 1) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v58 | no disponible | no disponible | 169,07101 cm (fuente de una cinta) | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r202-5a75c7a7 | no disponible | no disponible | 169,46942 cm (seed 4, cinta heredada) | no disponible | Hugging Face |

Los cuatro modelos comparables pertenecen al mismo ecosistema microduck-tug y comparten la misma cadena de procedencia de cintas de acciones. Las diferencias en rendimiento son del orden de milésimas de centímetro, lo que refleja la naturaleza incremental de la búsqueda local en este torneo. No hay datos de parámetros, contexto ni licencia para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica literalmente "Simulation only, not for a real robot", por lo que no debe transferirse a hardware físico sin validación adicional.
- Licencia no disponible: sin licencia declarada, no se puede asumir permiso de uso comercial ni redistribución; conviene abrir una discusión con el autor antes de cualquier uso productivo.
- Idiomas no disponibles: no aplica, pero la ficha de Hugging Face lo deja vacío.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero sí existe el riesgo de que la política generalice mal fuera de las condiciones del simulador.
- Dependencia de la infraestructura de terceros: la funcionalidad depende del simulador microduck y del framework del mismo nombre, no de librerías estándar.
- Cadena de procedencia compleja: la model card se apoya en una lista muy extensa de checkpoints previos de tres autores; cualquier cambio en los repositorios referenciados puede complicar la reproducción.
- Sin hiperparámetros ni datos de entrenamiento publicados: no se puede auditar el régimen de entrenamiento ni la composición de los datos.
- Sin benchmarks estándar: la única métrica es la distancia en centímetros por seed, lo que dificulta comparar con políticas de control genéricas.
- La model card solicita que "if any author objects, please open a discussion here", lo que indica que la atribución de cintas es objeto de disputa potencial entre autores.
- No se documenta la estabilidad de la política bajo perturbaciones ni su comportamiento en escenarios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r216-0cfcff12
- Checkpoint de referencia de un bout: https://huggingface.co/jrubiosainz/microduck-tug-r202-5a75c7a7
- Checkpoint de referencia de un bout: https://huggingface.co/jrubiosainz/microduck-tug-r195-5e76a3d2
- Cinta heredada de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v58
