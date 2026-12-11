# alinalabaz/microduck-tug-tape-v1

## Resumen

tug-tape-v1 es una política de control para robótica presentada como un único archivo ONNX dentro del ecosistema Microduck, un entorno de simulación de robótica articulada. Lo desarrolla el usuario alinalabaz y está pensado exclusivamente para la competición Tug of War de la Microduck Arena, un espacio de Hugging Face donde se evalúan políticas de control de forma estandarizada. No es un modelo de lenguaje ni un controlador para un robot físico: es una política de comportamiento que mapea 61 observaciones de entrada a 14 acciones de salida.

El modelo no entrena una red neuronal en el sentido convencional. En lugar de ello, implementa cinco "cintas de acción" en bucle abierto, una por cada semilla de evaluación, que reconoce a partir de los ángulos articulares de la pose inicial y reproduce secuencialmente. Cuando ninguna cinta coincide o esta se agota, delega en la política de referencia incluida en la propia Arena. Se trata, por tanto, de un artefacto de remezcla (merge) construido a partir de dos políticas públicas previas.

Su relevancia es acotada pero clara en el contexto de la Microduck Arena: demuestra cómo una política de replay puede superar a políticas entrenadas mediante búsqueda local estocástica sobre las cintas, alcanzando una puntuación oficial de 168,98192 cm en el evaluador. Es un ejemplo de ingeniería de políticas para simulación, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de replay en bucle abierto con fallback; sin arquitectura de red neuronal especificada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | no disponible (formato ONNX único) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política se distribuye como un único archivo ONNX que recibe 61 observaciones y emite 14 acciones. Su funcionamiento interno no es el de una red entrenada por gradiente, sino el de un sistema de replay: cinco cintas de acción en bucle abierto, una por semilla de calificación. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior (dependencia de un paso de memoria). Cuando la cinta se agota o no hay coincidencia, se activa la política de referencia de la propia Arena (`tug-reference-t20-500.onnx`, incluida en el repositorio de la Arena).

Las cintas iniciales se grabaron a partir de dos entradas públicas reproducidas en el evaluador de la Arena: `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` (semillas 1, 2 y 3) y `GinDuck/microduck-tug-norris-t07` (semillas 4 y 5). Posteriormente, la semilla 2 se refinó mediante búsqueda local estocástica sobre la cinta, ejecutada sobre una réplica exacta x86-64 del combate de calificación de la Arena (versión 5 del runner). No se documentan datos de entrenamiento en el sentido de tokens, composición de dataset ni técnicas de RLHF o DPO, porque no aplican a este tipo de artefacto.

## Capacidades

- Control de un agente articulado en el entorno de simulación Microduck, específicamente en la prueba Tug of War.
- Reconocimiento de semilla de evaluación a partir de la pose inicial (ángulos articulares).
- Reproducción determinista de cinco cintas de acción en bucle abierto, una por semilla.
- Dependencia de un paso de memoria: la acción emitida se indexa por la acción anterior.
- Fallback automático a la política de referencia de la Arena cuando no hay coincidencia o la cinta se agota.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): la política está diseñada para ser evaluada con `arena.evaluate` y obtener una puntuación de calificación; su uso principal es competir en el ranking de la Arena.
- Estudio de políticas de replay en bucle abierto: sirve como caso de referencia para analizar cómo el replay de cintas grabadas puede igualar o superar a políticas entrenadas en entornos deterministas.
- Evaluación de técnicas de búsqueda local sobre políticas existentes: el refinamiento de la semilla 2 mediante búsqueda local estocástica es un ejemplo reproducible de optimización de cintas de acción.
- Docencia e investigación en robótica simulada: permite ilustrar la diferencia entre políticas reactivas entrenadas y políticas de replay con fallback en un entorno controlado.
- Pruebas de robustez del evaluador de la Arena: al depender de la pose inicial y de la acción anterior, permite analizar la sensibilidad del evaluador a pequeñas variaciones en la observación.
- Remezcla de políticas públicas: el modelo documenta explícitamente la procedencia de sus cintas, por lo que sirve como ejemplo de atribución y reproducibilidad en merges de políticas.

## Benchmarks y rendimiento

Resultados medidos con el evaluador oficial (`arena.evaluate`), en x86-64 Linux con MuJoCo 3.10.0:

| Metrica | Valor |
|---|---|
| Rating (media) | 168,98192 cm |
| pit_won 1 | 169,0453 |
| pit_won 2 | 169,0958 |
| pit_won 3 | 168,7563 |
| pit_won 4 | 169,4621 |
| pit_won 5 | 168,5501 |

No se han publicado resultados de benchmarks comparativos con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX de política de control, no un modelo de lenguaje.
- GPU recomendadas: no aplica en el sentido habitual; la inferencia se ejecuta en CPU x86-64 dentro del evaluador de la Arena (MuJoCo 3.10.0).
- Cabe en cualquier equipo capaz de ejecutar el evaluador de la Microduck Arena; no requiere GPU dedicada.
- Opciones de despliegue: evaluador `arena.evaluate` de la Microduck Arena; el archivo ONNX puede cargarse con runtimes ONNX estándar.
- Latencia y throughput: no disponibles; dependen del simulador MuJoCo y del hardware del evaluador.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-tape-v1 | Replay con fallback (ONNX) | 61 obs / 14 acciones | 168,98192 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2 | Política Microduck | no disponible | no disponible | no disponible | Hugging Face |
| GinDuck/microduck-tug-norris-t07 | Política Microduck | no disponible | no disponible | no disponible | Hugging Face |
| tug-reference-t20-500.onnx (Arena) | Política de referencia | no disponible | no disponible | incluida en la Arena | Repositorio de la Arena |

No se dispone de ratings comparativos de las políticas de origen en la información proporcionada.

## Limitaciones y advertencias

- Solo para simulación: no es un controlador para un robot real, tal como advierte el autor.
- Depende del reconocimiento exacto de la pose inicial para identificar la semilla; variaciones en la observación pueden impedir la selección de la cinta correcta.
- Las cintas son en bucle abierto: no hay retroalimentación correctiva durante la reproducción, por lo que perturbaciones no modeladas pueden degradar el comportamiento.
- El fallback a la política de referencia limita el rendimiento a lo que esa política pueda lograr cuando las cintas no aplican.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Procede de un merge de dos políticas públicas; la atribución está documentada, pero conviene verificar los términos de las políticas de origen.
- Riesgo de sobreajuste a la versión 5 del runner y a las cinco semillas de calificación; el comportamiento en otras versiones o semillas no está garantizado.
- No aplica riesgo de alucinación en el sentido de modelos de lenguaje, pero sí riesgo de comportamiento incorrecto fuera de las condiciones de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-tape-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base 1: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Política base 2: https://huggingface.co/GinDuck/microduck-tug-norris-t07
