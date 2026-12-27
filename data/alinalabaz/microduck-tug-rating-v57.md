# alinalabaz/microduck-tug-rating-v57

## Resumen

`microduck-tug-rating-v57` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. El autor la describe explícitamente como una entrada para la competición Tug of War de la Microduck Arena y advierte que no es un controlador para un robot real: es un artefacto de simulación.

El modelo es un fichero ONNX que recibe 61 observaciones y produce 14 acciones. Su comportamiento es híbrido: en los cinco combates de rating (seed 1 a seed 5) reproduce cintas de acciones en lazo abierto grabadas de otras entradas de la arena, mientras que en cualquier otro combate, incluidos todos los de copa, actúa una red neuronal afinada mediante aprendizaje por refuerzo contra el campo de la copa a lo largo de siete ejecuciones encadenadas.

Es relevante ahora porque documenta un mecanismo de fork-and-merge en cadena típico del ecosistema Microduck: decenas de modelos base declarados, mezcla de pesos, búsqueda local sobre cintas de acciones y reajuste de la última capa entre autores. Su rating de referencia es 169,009806 cm el 2026-12-27, prácticamente idéntico al de la versión v56 (169,009804 cm) y al de la entrada líder de la que parte (169,009805 cm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña exportada a ONNX, con un selector de cintas en lazo abierto para los inicios de rating; arquitectura interna (capas, tipo de capa) no disponible |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; la model card menciona «all four layers» y perturbaciones de peso de hasta 0,09, sin recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones, salida de 14 acciones por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (política de control robótico; no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto es un único fichero ONNX con 61 dimensiones de observación y 14 de acción. El autor describe dos componentes algebraicos: (a) cinco cintas de acciones en lazo abierto para los combates de rating, que se activan reconociendo la pose articular inicial y se reproducen indexadas por la acción emitida en el paso anterior; (b) una red neuronal que actúa desde el primer paso en cualquier otro combate, como los de copa, que arrancan desde una semilla aleatoria secreta y por tanto nunca disparan una cinta.

La red de la Copa parte de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. El autor afinó esa red con aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas; la red de `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas ejecuciones y esta versión a la séptima. Las cuatro capas se movieron ligeramente (ningún peso en más de 0,09) y el normalizador de observaciones no se modificó. No se indica el algoritmo de RL, el número de pasos de entrenamiento ni la composición de los datos más allá de los combates simulados.

Además, las cinco cintas de rating provienen de entradas publicadas por `jrubiosainz` (`r179-645fe756@013b05e2`, `r187-35f36e4a@7c92220f`, `r134-d7d8e28d@7791fff0` y `r190-3c0703fc@77664dc7`), con mejoras de búsqueda local sobre la cinta de seed 1 de +0,00026 cm y de +0,00000 cm en las demás. El combo de evaluación se declara idéntico, «answer for answer», al de `tug-rating-v56`.

## Capacidades

- Control robótico en simulación para la tarea de tirar de una cuerda (Tug of War) en la Microduck Arena.
- Política de observación continua: 61 entradas por paso, 14 acciones de articulación por paso.
- Reproducción determinista de cintas de acciones en lazo abierto, activadas por reconocimiento de pose inicial y encadenadas por acción previa.
- Generalización teórica de la red a combates de copa con arranque en semilla aleatoria; el autor indica que en esos combates se comporta exactamente igual que `tug-rating-v56`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe: es un modelo de política motora.

## Casos de uso

- Evaluación en Microduck Arena (Tug of War): la política se carga como participante de la competición en el Space `pollen-robotics/microduck-arena`, donde compite contra las entradas del campo en combates de copa con semilla aleatoria.
- Reproducción de combates de rating: las cinco cintas permiten repetir exactamente las trayectorias de rating de las seeds 1 a 5, útil para validar y comparar la métrica en centímetros (valores entre 168,55801 cm y 169,46934 cm) de forma determinista.
- Estudio de fusión tipo tree-merge: el modelo sirve como caso práctico para analizar cómo se acumulan decenas de bases declaradas (más de 40, con relación `merge`) y cómo se propaga el rendimiento a lo largo de una cadena de autores.
- Banco de pruebas de robustez de políticas: al haber combates de rating en lazo abierto y combates de copa en lazo cerrado, permite comparar el rendimiento de una red entrenada por RL frente a cintas fijas bajo la misma métrica.
- Investigación en aprendizaje por refuerzo aplicado a control motor de baja dimensión: 61 observaciones y 14 acciones, con siete ejecuciones encadenadas documentadas, es un entorno medible para estudiar cuánto mejora el refinamiento sobre una base heredada.
- Análisis del efecto de la inicialización entre autores: el modelo aísla el efecto de partir de `rumezhak/microduck-tug-cup7-tug14-search-own` con normalizador fijo y pesos movidos menos de 0,09, útil para discutir cuánto crédito corresponde a cada contribución previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u similares) en la información disponible. La única métrica reportada es la de rating del entorno Microduck, en centímetros de tirón:

| Metrica | Valor |
|---|---|
| Rating global | 169,009806 cm |
| Cinta seed 1 (169,07094 cm tras búsqueda local) | procedente de `jrubiosainz/microduck-tug-r179-645fe756@013b05e2`, mejora +0,00026 cm |
| Cinta seed 2 | 169,12693 cm, mejora +0,00000 cm |
| Cinta seed 3 | 168,82381 cm, mejora +0,00000 cm |
| Cinta seed 4 | 169,46934 cm, mejora +0,00000 cm |
| Cinta seed 5 | 168,55801 cm, mejora +0,00000 cm |
| Comparacion con `tug-rating-v56` | 169,009804 cm (+0,000002 cm) |
| Comparacion con `jrubiosainz/microduck-tug-r190 search remix` | 169,009805 cm (+0,000001 cm) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,0 GB y el fichero es un único ONNX de 61 entradas y 14 acciones, por lo que el requisito esperable es mínimo (del orden de megabytes), aunque no se publica cifra.
- GPU recomendadas: no disponible; el autor no especifica plataforma de ejecución y el entorno es una competición en un Space de Hugging Face.
- Ejecución en GPU de consumo: no hay confirmación explícita, pero por tamaño declarado (0,0 GB de repo) es compatible con ejecución en CPU y GPU de gama baja; falta verificación en la información disponible.
- Opciones de despliegue: carga directa del fichero ONNX mediante la librería `microduck`; no se listan soportes para vLLM, llama.cpp, Ollama o TGI, que no aplican a una política de control motora.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Rating (cm) | Relacion con este modelo | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v57` (este) | Politica ONNX, 61 obs -> 14 acciones | 169,009806 | — | No disponible |
| `alinalabaz/microduck-tug-r56` | Politica ONNX, misma red subyacente | 169,009804 | Version previa del mismo autor; la v57 solo remezcla las cintas | No disponible |
| `jrubiosainz/microduck-tug-r190 search remix` | Politica ONNX de la arena | 169,009805 | Fuente de la cinta seed 5; lider en el momento de construir la v57 | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica ONNX de la arena | No disponible | Punto de partida de la red de copa en la revision `916771bd` | No disponible |

Las diferencias de rating entre estas entradas son del orden de 0,000001 a 0,000002 cm, es decir, ruido de medida en la práctica: la distinción entre ellas depende casi por completo de las cintas heredadas y de la búsqueda local sobre acciones.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card afirma literalmente que no es un controlador para un robot real; no debe desplegarse en hardware físico.
- Licencia no disponible: no se puede verificar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso profesional.
- Dependencia muy alta de artefactos heredados: las cinco cintas de rating provienen de entradas de `jrubiosainz` y la red de copa de `rumezhak` y `DenRakEiw`; el crédito de rendimiento es compartido y la trazabilidad de licencias de toda la cadena de bases no está resuelta.
- Número elevado de bases declaradas (más de 40 con relación `merge`), lo que dificulta la auditoría de procedencia de los pesos y de las condiciones de cada artefacto heredado.
- En combates de rating el comportamiento es en lazo abierto y dependiente de reconocimiento de pose inicial: cualquier cambio de pose, de normalizador o de versión del entorno puede invalidar las cintas.
- La mejora efectiva del autor sobre la base es mínima en la métrica global (del orden de 0,000001-0,000002 cm frente a entradas previas) y las ganancias de búsqueda local se anulan en cuatro de las cinco cintas (+0,00000 cm).
- Sin datos publicados de arquitectura interna, número de parámetros, cuantizaciones soportadas, idiomas ni latencia; la evaluación reproductible fuera del entorno de la Microduck Arena no está documentada.
- Riesgo de sobreajuste al campo de la copa: la red se afinó específicamente contra el conjunto de oponentes de la copa, por lo que su generalización a escenarios distintos no está respaldada por evidencia publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v57
- Microduck Arena (Space de la competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entrada base de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revision `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Cinta seed 1 y seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r179-645fe756 (revision `013b05e2`)
- Cinta seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r187-35f36e4a (revision `7c92220f`)
- Cinta seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d (revision `7791fff0`)
- Cinta seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r190-3c0703fc (revision `77664dc7`)
- Base del linaje de la red: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
