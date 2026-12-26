# alinalabaz/microduck-tug-rating-v27

## Resumen

`microduck-tug-rating-v27` es una politica de control entrenada para la competicion Tug of War de la Microduck Arena, un entorno de simulacion gestionado por Pollen Robotics en Hugging Face Spaces. El modelo lo publica el usuario alinalabaz y se distribuye como un unico fichero ONNX con 61 observaciones de entrada y 14 acciones de salida, disenado para controlar la articulacion de un robot simulado que tira de un objeto ("duck") contra un oponente.

Tecnicamente no es un modelo de lenguaje: es una red neuronal pequena de cuatro capas con un normalizador de observaciones, afinada mediante aprendizaje por refuerzo en siete ejecuciones sucesivas sobre la politica `rumezhak/microduck-tug-cup7-tug14-search-own`. El fichero combina dos comportamientos: una red afinada que actua desde el primer paso en los combates de copa (que arrancan de una semilla aleatoria secreta) y cinco "cintas" de acciones en bucle abierto que reproducen combates de rating reconocidos por la pose inicial.

Su relevancia es acotada y experimental: sirve como entrada en una arena de simulacion para comparar politicas de control de robots, no como controlador de un robot real. La model card declara explicitamente "Simulation only" y "Not a controller for a real robot". El repositorio ocupa 0,0 GB, no tiene descargas ni "likes", y no se publica informacion sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas (representacion ONNX); no disponible el detalle de capas ocultas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; observacion de 61 valores por paso) |
| Tipos de cuantizacion | no disponible; se distribuye como fichero ONNX |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Libreria | microduck |
| Pipeline | robotics |
| Relacion con modelos base | merge (15 modelos base declarados) |

## Arquitectura y entrenamiento

La politica es una red de cuatro capas cuyo punto de partida es `rumezhak/microduck-tug-cup7-tug14-search-own` (revision `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`: las capas ocultas y la escala de observacion provienen de esa base, mientras que la ultima capa y la media del normalizador fueron reajustadas por rumezhak. Sobre ese punto de partida, alinalabaz ejecuto siete rondas de ajuste fino con aprendizaje por refuerzo contra el campo de la copa; el cambio maximo en cualquier peso fue de 0,088 y el tipico de 0,01. El normalizador de observaciones no se modifico.

El fichero implementa dos modos de actuacion. En los combates de copa (semilla aleatoria secreta, ningun tape se dispara) la red afinada actua desde el primer paso. En los cinco combates de rating, la politica reconoce el inicio a partir de los angulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto indexada por la accion emitida en el paso anterior. Esas cinco cintas provienen de grabaciones de `DenRakEiw/microduck-git-pull-force-v17b-169006`, `DenRakEiw/microduck-git-pull-force-v17c-169006` y `jrubiosainz/microduck-tug-r27-8ad6477d`, refinadas despues con una busqueda local estocastica que modifica unas pocas acciones cerca del final del combate; la ganancia de esa busqueda va de 0,00000 a 0,00069 cm segun la semilla.

## Capacidades

- Control de un robot simulado en la tarea Tug of War de la Microduck Arena (politica de 61 observaciones a 14 acciones).
- Actuacion reactiva paso a paso en combates de copa mediante la red afinada por RL.
- Reproduccion determinista de cinco cintas de acciones en bucle abierto para los combates de rating, activadas por reconocimiento de la pose inicial.
- Ajuste de la trayectoria de tiro optimizado con busqueda local sobre las cintas (incrementos de hasta 0,00069 cm por semilla).
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes; no es un modelo de lenguaje.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Evaluacion comparativa de politicas en la Microduck Arena: el modelo se sube como entrada al Space de la arena y se mide su puntuacion (rating de 169,006552 cm) frente a otras politicas en los mismos combates de rating.
- Investigacion en control por refuerzo de robots simulados: sirve como ejemplo reproducible de ajuste fino de una red de cuatro capas con siete rondas de RL y cambios de peso acotados por debajo de 0,09.
- Estudio de busqueda local sobre trayectorias: la model card documenta el efecto de una busqueda estocastica que altera pocas acciones al final del combate, util para analizar sensibilidad de la recompensa.
- Benchmark de fusion de modelos ("merge") en el ecosistema microduck: el modelo declara 15 modelos base y relacion de merge, lo que permite estudiar como se combinan politicas procedentes de distintos autores.
- Pruebas de integracion de inferencia ONNX en entornos ligeros: al ser un unico fichero ONNX de 61 entradas y 14 salidas, sirve para validar pipelines de inferencia en tiempo real sin GPU dedicada.
- Analisis de comportamiento hibrido red + cinta: util para estudiar como una politica puede ramificar entre control reactivo y reproduccion de trayectorias segun la pose inicial, patron trasladable a tareas de manipulacion.
- Docencia sobre ecosistemas de modelos de Hugging Face: caso real de model cards con procedencia detallada de cada componente (quien aporta capas, normalizador y cintas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el rating de la propia competicion:

| Metrica | Valor |
|---|---|
| Rating en Microduck Arena | 169,006552 cm |
| Rating de `jrubiosainz/microduck-tug-rating-r26` | 169,006428 cm |
| Rating de `DenRakEiw/git-pull-force-v17d-169006` | 169,006485 cm |
| Rating de la cinta, semilla 1 | 169,05675 cm (+0,00069 cm por busqueda local) |
| Rating de la cinta, semilla 2 | 169,12675 cm (+0,00000 cm) |
| Rating de la cinta, semilla 3 | 168,82380 cm (+0,00000 cm) |
| Rating de la cinta, semilla 4 | 169,46796 cm (+0,00005 cm) |
| Rating de la cinta, semilla 5 | 168,55749 cm (+0,00045 cm) |

No hay datos de MMLU, HumanEval, GSM8K ni similares porque el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el modelo es un unico fichero ONNX con 61 entradas y 14 salidas, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles. Por el tamano declarado, no se requiere GPU dedicada; la model card no especifica ninguna.
- GPU de consumo: no hay datos que permitan confirmar el encaje en tarjetas concretas (RTX 4090, etc.); por el formato ONNX y el tamano del repositorio, se espera ejecucion en CPU sin problemas, aunque no esta documentado.
- Opciones de despliegue: runtime ONNX (la libreria declarada es `microduck`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El rating se calcula con pasos discretos en simulacion y la card menciona que la puntuacion se mueve en incrementos de 0,000006 cm, pero no reporta tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rating Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v27` | Politica RL + cintas ONNX | no disponible | no aplica | 169,006552 cm | no disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-tug-rating-r26` | Politica RL | no disponible | no aplica | 169,006428 cm | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17d-169006` | Politica RL | no disponible | no aplica | 169,006485 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Politica RL | no disponible | no aplica | mismos combates de rating que GinDuck "Tug Norris" (5 decimales) | no disponible | Hugging Face |

No hay modelos comparables fuera del ecosistema microduck; las alternativas son otras entradas de la misma competicion con rendimiento muy proximo (diferencias en la cuarta decima de milimetro).

## Limitaciones y advertencias

- Solo simulacion: la model card indica que no es un controlador para un robot real; usarlo fuera de la Microduck Arena no tiene garantia.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni de redistribucion.
- Riesgo de sobreajuste a los combates de rating: las cinco cintas estan optimizadas para semillas concretas y se activan por reconocimiento de pose; en combates de copa con semilla secreta solo actua la red afinada.
- Las mejoras de la busqueda local son marginales (0,00000 a 0,00069 cm), dentro del orden de grano de la puntuacion (0,000006 cm), por lo que pueden no ser significativas estadisticamente.
- Procedencia compartida de las cintas: los tapes se grabaron de ficheros de otros autores (`DenRakEiw` y `jrubiosainz`); la card aclara que solo las cintas de rating se comparten con las entradas `git-pull-force`, pero conviene revisar derechos de reutilizacion.
- Red de base no propia: capas ocultas y normalizador proceden de `DenRakEiw/microduck-songkran-duck-tug14` via `rumezhak`; cualquier limitacion de esos modelos base se hereda.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de la tarea, porque no es un modelo de lenguaje.
- El modelo no reporta numero de parametros ni cuantizaciones; la evaluacion en produccion requeriria inspeccionar el ONNX directamente.
- La model card esta truncada en la seccion "The search"; faltan detalles del procedimiento completo de busqueda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v27
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base original de las capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de cintas de rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006 y https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006
- Fuente de cinta semilla 3: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Entrada previa del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v26 (referenciada en la card)
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
