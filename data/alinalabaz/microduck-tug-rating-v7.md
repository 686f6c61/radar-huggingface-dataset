# alinalabaz/microduck-tug-rating-v7

## Resumen

`alinalabaz/microduck-tug-rating-v7` es una política de control para robótica simulada, publicada en Hugging Face por el usuario alinalabaz, pensada exclusivamente como entrada para el concurso Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot físico: es un fichero ONNX de una red neuronal pequeña que mapea 61 observaciones a 14 acciones, con la etiqueta de pipeline `robotics` y la librería `microduck`.

El modelo es un remix construido sobre cuatro políticas publicadas por otros participantes: `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `DenRakEiw/microduck-songkran-duck-tug14`. Combina dos mecanismos: cinco "cintas" de acciones en bucle abierto que se reproducen en las cinco rondas de rating, y una red de cuatro capas afinada mediante aprendizaje por refuerzo (PPO) que actúa en el resto de combates, incluidos los de tipo copa.

Su relevancia es acotada pero clara en el contexto de la arena: alcanza una puntuación oficial de rating de 169.00005 cm en el evaluador de la organización y mejora a su punto de partida en combates de copa con semillas aleatorias, lo que lo convierte en un ejemplo documentado de cómo se compone y evalúa una política de robótica simulada de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (perceptrón multicapa) exportada a ONNX, más cinco cintas de acciones en bucle abierto para las rondas de rating |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; 61 observaciones de entrada, 14 acciones de salida |
| Tipos de cuantizacion | no disponible (fichero ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Tamano del repositorio | 0.0 GB |
| Modelo base | jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, rumezhak/microduck-tug-cup7-tug14-search-own, DenRakEiw/microduck-songkran-duck-tug14 |
| Relacion con el modelo base | merge |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-19 |

## Arquitectura y entrenamiento

La política tiene dos componentes. El primero son cinco cintas de acciones en bucle abierto: la política reconoce el inicio de una ronda de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Dos de esas cintas se copian sin cambios de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `rocm-5a2c67fd`; las otras tres se mejoraron con una búsqueda local estocástica que modifica algunas acciones cerca del final de la ronda y conserva los cambios que suben la puntuación en el evaluador de la Arena. Las mejoras reportadas van de 0.00002 a 0.00060 cm, coherentes con la resolución de 0.000006 cm del marcador de 32 bits.

El segundo componente es la red que actúa en cualquier otro combate, incluidos todos los de copa. Parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bd`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida se aplicó PPO en el entorno de entrenamiento `microduck_challenges.tug_of_war`, con una modificación: en lugar de entrenar contra el pato de referencia, cada uno de los 4096 combates simulados en paralelo se libra contra una entrada publicada de copa congelada, redibujada en cada reinicio. La ponderación de oponentes es 3 para `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; 1 para siete entradas más; y 0.5 para `greecree/tug-of-war-tug-super-v11` y el pato de referencia. Durante las primeras 40 iteraciones solo aprendió el crítico. La recompensa se basa principalmente en ganar o perder el combate, con los términos de estilo del entorno al 0.3 de su peso, sin penalización por caída ni aleatorización del robot. El fichero publicado corresponde a la iteración 575 (56 millones de pasos de control, 26 minutos en una GPU), elegida entre 25 checkpoints evaluando cada uno en un combate de la propia Arena. El mayor cambio aplicado a cualquier peso es de 0.014; el normalizador de observaciones queda intacto.

## Capacidades

- Control de un agente simulado en el entorno Tug of War de Microduck Arena: 61 entradas de observación y 14 salidas de acción.
- Reproducción determinista de cinco rondas de rating mediante cintas de acciones en bucle abierto.
- Política reactiva en combates de copa con semillas aleatorias, donde ninguna cinta llega a dispararse.
- Comportamiento de tracción aprendido por refuerzo contra un conjunto de políticas rivales publicadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.
- No es un controlador válido para un robot físico: la propia model card indica que es solo simulación.

## Casos de uso

- Participación en la Microduck Arena: el fichero se sube como entrada del concurso Tug of War y compite en las rondas de rating y en los combates de copa del evaluador oficial.
- Evaluación comparativa de políticas de robótica simulada: sirve como referencia para medir el efecto de afinar con PPO una política existente frente a su punto de partida en un entorno MuJoCo.
- Estudio de búsqueda local sobre cintas de acciones: las cinco cintas documentadas ilustran una técnica de optimización de trayectorias en bucle abierto con validación sobre el evaluador de la organización.
- Entrenamiento de políticas adversarias: al ser una entrada pública con resultados medidos, puede usarse como oponente congelado en el entrenamiento de otras políticas de tracción.
- Análisis de robustez ante oponentes no vistos: la model card advierte que el modelo puede no superar a su punto de partida frente a políticas que no vio durante el entrenamiento, lo que lo convierte en un caso de estudio de generalización en RL.
- Integración en pipelines de evaluación automatizada: el formato ONNX y la librería `microduck` permiten cargarlo en scripts que ejecuten `arena.evaluate` o `arena.tug.run_bout` sobre semillas fijas.
- Reproducción de experimentos de mezcla de modelos: documenta un flujo de merge de cuatro políticas con atribución explícita de cada componente.

## Benchmarks y rendimiento

Evaluador oficial (`arena.evaluate`), x86-64 Linux, MuJoCo 3.10.0, runner versión 5:

| Metrica | Valor |
|---|---|
| Rating | 169.00005 cm (169.000053) |
| Rondas `pit_won` | 5 |
| Rating de referencia de `jrubiosainz/rocm-5a2c67fd` | 168.999879 cm |

Combates de copa con semillas aleatorias nuevas (40 combates por emparejamiento, lados intercambiados; victorias-derrotas; el resto terminó en reinicio del solver):

| Oponente | Esta entrada | Su punto de partida (rumezhak) |
|---|---|---|
| rumezhak `tug-cup7-tug14-search-own` | 22-8 | no disponible |
| jrubiosainz `tug-c7-lastre008` | 32-4 | 19-12 |
| DenRakEiw `songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Cintas de rating y su origen:

| Semilla | Puntuación | Origen |
|---|---|---|
| 1 | 169.04531 cm | `rocm-2c9884b2@214749ed` (169.04529 cm) + búsqueda local (+0.00002 cm) |
| 2 | 169.12528 cm | `rocm-2c9884b2`, sin cambios |
| 3 | 168.81401 cm | `rocm-2c9884b2` (168.81341 cm) + búsqueda local (+0.00060 cm) |
| 4 | 169.46223 cm | `rocm-5a2c67fd@a3b5dcff`, sin cambios |
| 5 | 168.55343 cm | `rocm-2c9884b2` (168.55318 cm) + búsqueda local (+0.00025 cm) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo es un único fichero ONNX de una red de cuatro capas, por lo que la huella es mínima.
- GPU recomendadas: no disponible. El entrenamiento reportado se ejecutó en una sola GPU durante 26 minutos, sin especificar modelo.
- Cabe en cualquier GPU de consumo y previsiblemente en CPU, dado el tamaño del fichero y la dimensión de la red.
- Opciones de despliegue: carga mediante la librería `microduck` y ejecución en el evaluador de Microduck Arena (`arena.evaluate`, `arena.tug.run_bout`); el formato ONNX permite además inferencia con ONNX Runtime.
- Latencia y throughput: no disponibles. El entrenamiento cubrió 56 millones de pasos de control en 26 minutos en una GPU, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Rating | Combates de copa (muestra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v7 | Política ONNX, merge + PPO | 169.00005 cm | 318-12 frente a nueve entradas | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política ONNX (punto de partida) | no disponible | 301-26 frente a nueve entradas; 19-12 y 14-12 frente a dos rivales | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd | Política ONNX (fuente de cintas) | 168.999879 cm | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | Política ONNX (fuente de capas ocultas) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que no es un controlador para un robot real.
- Sesgo de entrenamiento hacia oponentes concretos: el PPO se entrenó contra ficheros públicos específicos; frente a políticas que no vio, puede no ser mejor que su punto de partida.
- Los resultados de combates son muestras finitas tomadas con los ficheros tal como estaban el 2026-12-18 y dejarán de ser válidos cuando esas entradas cambien.
- Licencia no disponible: no se especifica licencia para el repositorio, lo que impide confirmar condiciones de uso comercial o de redistribución.
- Atribución y permisos: el autor reconoce que reutiliza políticas de jrubiosainz, GinDuck, rumezhak y DenRakEiw sin haber pedido permiso previo y que no relicencia el trabajo ajeno; pide que se abra una discusión en el repositorio si algún autor objeta.
- Ambigüedad de autoría en las cintas: las cinco rondas de rating puntúan igual que la entrada "Tug Norris" de GinDuck del 2026-12-13 hasta cinco decimales, y el autor no sabe cuál de las dos se grabó primero.
- Sin datos de idiomas, cuantización ni parámetros totales, por lo que no se puede dimensionar el modelo con precisión más allá del tamaño del repositorio.
- Las mejoras de la búsqueda local son del orden de 0.00002 a 0.00060 cm, dentro del margen de resolución del marcador; no deben interpretarse como ganancias de rendimiento sustanciales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base (cintas de rating): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base (cintas de rating): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base (capas ocultas): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
