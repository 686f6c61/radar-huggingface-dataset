# alinalabaz/microduck-tug-rating-v25

## Resumen

`alinalabaz/microduck-tug-rating-v25` es una política neuronal de control para robótica, empaquetada como un único archivo ONNX, que participa como entrada en la competición Microduck Arena (Tug of War) organizada por Pollen Robotics. El modelo consume 61 observaciones y produce 14 acciones, y combina dos mecanismos: por un lado, cinco cintas de acciones en bucle abierto ("rating tapes") que se reproducen cuando la política detecta una pose inicial de combate de rating; por otro, una red neuronal afinada que actúa desde el primer paso en cualquier otro combate, incluidos todos los combates de copa.

El autor, `alinalabaz`, lo publica como un remix que hereda pesos y cintas de trabajos previos de otros participantes en la arena (`jrubiosainz`, `rumezhak`, `DenRakEiw`). La red subyacente parte de `rumezhak/microduck-tug-cup7-tug14-search-own` y ha sido ajustada mediante aprendizaje por refuerzo (PPO) en siete ejecuciones consecutivas contra el campo de la copa, con cambios máximos por peso de 0,088 y cambios típicos de 0,01. El normalizador de observaciones permanece intacto respecto al punto de partida.

El modelo es relevante en el marco concreto de la Microduck Arena: obtiene una puntuación de rating de 169,005872 cm (frente a 169,005697 cm de su versión anterior `tug-rating-v24` y 169,005706 cm del líder previo `tug-r27 search remix`). No es un modelo de lenguaje ni un controlador para un robot real: la propia tarjeta del autor indica explícitamente "Simulation only" y "Not a controller for a real robot".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP de cuatro capas) exportada a ONNX; 61 entradas de observación, 14 salidas de acción |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control paso a paso) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantización documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política es una red neuronal de cuatro capas que mapea un vector de 61 observaciones a un vector de 14 acciones. Estructuralmente deriva de `DenRakEiw/microduck-songkran-duck-tug14`, que aportó las capas ocultas y la escala de observaciones, y de `rumezhak/microduck-tug-cup7-tug14-search-own`, que reajustó la última capa y la media del normalizador. Sobre ese punto de partida, `alinalabaz` aplicó siete ejecuciones de aprendizaje por refuerzo con PPO contra el campo de la copa (cup7), moviendo las cuatro capas ligeramente: la mayor modificación de un peso individual es 0,088 y la típica es 0,01. El normalizador de observaciones no se modificó.

Además de la red, el archivo incorpora cinco cintas de acciones en bucle abierto correspondientes a los cinco combates de rating. La política reconoce el inicio de un rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta asociada, sincronizando su avance con la acción que emitió un paso antes. Las cintas provienen de grabaciones de las publicaciones de `jrubiosainz` (`microduck-tug-r26-ef18844f` para las semillas 1, 2, 4 y 5; `microduck-tug-r27-8ad6477d` para la semilla 3) y fueron refinadas mediante una búsqueda local estocástica que modifica unas pocas acciones cerca del final del combate y reevalúa con el evaluador propio de la Arena, aceptando cambios solo si mejoran la puntuación. Las ganancias documentadas por semilla van de +0,00000 cm a +0,00096 cm. La puntuación del evaluador es un número de 32 bits, de modo que los resultados avanzan en pasos de 0,000006 cm.

## Capacidades

- Control de política en simulación para la tarea Tug of War de Microduck Arena (61 observaciones de entrada, 14 acciones de salida).
- Reproducción exacta de cinco cintas de rating delimitadas por semilla, activadas por reconocimiento de la pose inicial.
- Política neuronal generalista para combates de copa con semillas aleatorias secretas, donde ninguna cinta se activa y la red actúa desde el primer paso.
- Inferencia en un único archivo ONNX mediante la librería `microduck`.
- Ejecución en el evaluador propio de la Arena y en el espacio `pollen-robotics/microduck-arena` de Hugging Face Spaces.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Participación en la competición Microduck Arena Tug of War: el modelo puede subirse directamente al espacio `pollen-robotics/microduck-arena` como entrada; su puntuación de rating documentada es 169,005872 cm, por encima de 169,005697 cm de `tug-rating-v24` y 169,005706 cm de `tug-r27 search remix`, lo que lo sitúa como candidato competitivo en la clasificación vigente.
- Línea base para experimentos de ajuste fino con RL: con un punto de partida PPO ya entrenado en siete ejecuciones y cambios típicos de 0,01 por peso, sirve como referencia reproducible para medir el efecto de nuevas iteraciones de PPO contra el campo cup7.
- Estudio de políticas híbridas cinta+red: el archivo combina cintas en bucle abierto para escenarios conocidos y red para escenarios aleatorios, lo que permite analizar cómo separar memorización de generalización en tareas de control robótico simulado.
- Evaluación de búsqueda local sobre cintas de acciones: las ganancias por semilla (+0,00096 cm en semilla 1, +0,00001 cm en semilla 5, +0,00000 cm en el resto) documentan la eficacia marginal de la búsqueda local sobre políticas ya afinadas, útil como caso de estudio en optimización de políticas discretas.
- Reproducción y auditoría de remixes en cadenas de modelos: la tarjeta detalla la procedencia de cada cinta y de cada capa, lo que permite trazar contribuciones entre `jrubiosainz`, `rumezhak`, `DenRakEiw` y `alinalabaz`, y verificar qué partes del archivo provienen de cada autor.
- Benchmarking de pipelines ONNX de baja dimensionalidad: con una entrada de 61 valores y una salida de 14, el archivo es un caso mínimo para validar herramientas de despliegue ONNX (carga, inferencia por paso, gestión de estado) en entornos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La única métrica cuantitativa proporcionada es la puntuación del evaluador de la Arena en los combates de rating:

| Metrica | Valor |
|---|---|
| Rating total | 169,005872 cm |
| `tug-rating-v24` (misma red) | 169,005697 cm |
| `jrubiosainz/tug-r27 search remix` (líder previo) | 169,005706 cm |
| Semilla 1 | 169,05503 cm (ganancia de búsqueda local +0,00096 cm) |
| Semilla 2 | 169,12669 cm (+0,00000 cm) |
| Semilla 3 | 168,82380 cm (+0,00000 cm) |
| Semilla 4 | 169,46701 cm (+0,00000 cm) |
| Semilla 5 | 168,55683 cm (+0,00001 cm) |
| Paso mínimo del evaluador | 0,000006 cm (número de 32 bits) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,0 GB y el modelo es un único archivo ONNX pequeño con 61 entradas y 14 salidas, por lo que la inferencia debería ser viable en CPU.
- GPU recomendadas: no disponible. Dado el tamaño mínimo de la red (cuatro capas), no se requiere GPU dedicada.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño declarado del repositorio (0,0 GB) y la dimensionalidad de entrada/salida, aunque no se documenta ningún requisito explícito.
- Opciones de despliegue: librería `microduck` (indicada en `library_name`) y runtime ONNX; el modelo está diseñado para ejecutarse en el espacio `pollen-robotics/microduck-arena` de Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Puntuación de rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v25` | Política ONNX + cintas de rating | 61 / 14 | 169,005872 cm | no disponible | Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v24` | Política ONNX (misma red) | 61 / 14 | 169,005697 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r27-8ad6477d` | Política ONNX (citado como líder previo) | no disponible | 169,005706 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red | no disponible | no disponible | no disponible | Hugging Face (revisión `916771bd`) |
| `DenRakEiw/microduck-songkran-duck-tug14` | Punto de partida de capas ocultas | no disponible | no disponible | no disponible | Hugging Face (revisión `b4d99d68`) |

## Limitaciones y advertencias

- Solo simulación: la tarjeta del autor indica explícitamente "Simulation only" y "Not a controller for a real robot"; no debe usarse como controlador físico.
- Riesgo de sobreajuste a la arena: las cintas de rating están ajustadas para semillas concretas y las ganancias de búsqueda local son marginales (en tres de cinco semillas, +0,00000 cm); la red solo se ha afinado contra el campo cup7, por lo que no hay garantías fuera de ese entorno.
- Ausencia de licencia declarada: el campo de licencia figura como "no disponible", lo que impide asumir permisos de uso comercial o redistribución.
- Idiomas y benchmarks: al no ser un modelo de lenguaje, no aplica evaluación multilingüe ni benchmarks estándar; la única métrica disponible es la puntuación del evaluador de la Arena, en centímetros y con paso de 0,000006 cm.
- Dependencia de terceros: la mayor parte del rendimiento proviene de cintas y pesos de otros autores (`jrubiosainz`, `rumezhak`, `DenRakEiw`); el propio autor documenta ambigüedad sobre la precedencia de algunas cintas compartidas (por ejemplo, con la entrada "Tug Norris" de GinDuck).
- Normalizador heredado: el normalizador de observaciones no se modificó durante el ajuste fino, lo que limita la adaptación de la política a distribuciones de observación distintas a las del punto de partida.
- Estado de la publicación: 0 descargas y 0 likes en el momento de la consulta; el modelo acaba de publicarse (creado y actualizado el 2026-12-26) y no hay validación externa más allá del evaluador de la Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v25
- Microduck Arena (Hugging Face Spaces): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de cintas (semillas 1, 2, 4 y 5): https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f
- Fuente de cinta (semilla 3): https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Otros modelos base citados: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
