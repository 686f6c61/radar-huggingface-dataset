# alinalabaz/microduck-tug-rating-v79

## Resumen

`alinalabaz/microduck-tug-rating-v79` es una política de control para robótica de simulación, publicada por el usuario alinalabaz en Hugging Face, destinada al desafío Tug of War de la Microduck Arena. No es un modelo de lenguaje: es una red neuronal de tamaño reducido en formato ONNX que mapea 61 observaciones (ángulos articulares y estado del entorno) a 14 acciones, usada únicamente en simulación y no como controlador de un robot real.

La política combina dos mecanismos: una red neuronal afinada por aprendizaje por refuerzo contra el campo de la copa, que actúa desde el primer paso, y cinco "tapes" de acciones en lazo abierto que reproducen las trayectorias de las contrapartidas de rating, reconocidas a partir de la pose inicial. El modelo es un remix de trabajos previos de jrubiosainz, DenRakEiw y rumezhak, con un buscador local propio que añade entre 0,00000 y 0,0115 cm sobre las fuentes.

El resultado de rating declarado es de 169,027895 cm (frente a 169,025613 de su versión anterior `tug-rating-v78` y 169,025953 del líder `tug-r413 search remix` en el momento del entrenamiento). Su relevancia radica en que documenta de forma trazable la cadena de mejoras incrementales de un benchmark de control robótico, con solo un archivo ONNX de tamaño muy reducido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña en ONNX (observaciones de 61 dimensiones, salida de 14 acciones); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (formato ONNX sin cuantización declarada) |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidad de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`megatron/microduck` como librería, archivo único) |
| Entrada / salida | 61 observaciones -> 14 acciones |
| Tarea (pipeline) | robotics |
| Comportamiento | 5 tapes de rating en lazo abierto + red afinada para el resto de bouts |

## Arquitectura y entrenamiento

La política es un archivo ONNX único con 61 entradas y 14 salidas. Para los cinco bouts de rating, el modelo reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, indexada por la acción emitida en el paso anterior. Para cualquier otro bout (todos los de copa), actúa la red afinada desde el primer paso; como los bouts de copa parten de una semilla aleatoria secreta, ningún tape llega a activarse.

El entrenamiento consistió en siete ejecuciones sucesivas de RL contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. La red de `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas siete ejecuciones; esta versión es la séptima. El afinado movió las cuatro capas ligeramente (ningún peso más de 0,09) y no modificó el normalizador de observaciones. Las cinco cintas de rating provienen de bouts publicados de jrubiosainz (`r406-eb429a59@8cb73a36` para la semilla 1, con 169,07289 cm; `r409-e53bb619@58b8a8c3` para la semilla 2, con 169,21441 cm) mejorados después con búsqueda local propia.

## Capacidades

- Política de control para el entorno de simulación Microduck Tug of War (14 acciones sobre 61 observaciones).
- Reproducción determinista de cinco trayectorias de rating en lazo abierto, reconocidas por pose inicial.
- Control continuo con red neuronal afinada por RL desde el primer paso en bouts de copa con semilla aleatoria.
- Remezcla trazable de políticas previas de jrubiosainz, DenRakEiw y rumezhak.
- Sin capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Evaluación en la Microduck Arena (Tug of War): el modelo sirve como entrada de rating que compite en la tabla de clasificación con 169,027895 cm, útil para medir mejoras incrementales entre remixes.
- Investigación en optimización de políticas: permite reproducir la cadena de RL y búsqueda local (de `tug-rating-v7` a `v19`) y estudiar el efecto de ajustes pequeños en pesos (hasta 0,09).
- Benchmark de comparación de remixes: al compartir exactamente la red de `tug-rating-v78`, permite aislar la contribución de los cinco tapes de rating (diferencia de 0,002282 cm).
- Experimentos de control en simulación robótica: sirve como política de referencia para el entorno de simulación Microduck en entornos de prueba.
- Docencia sobre pipelines de RL para robótica: el modelo documenta de forma explícita quién aporta cada parte, útil como ejemplo de trazabilidad en un proyecto colaborativo.
- Validación de despliegue ONNX: por ser un archivo único de tamaño reducido (repo de 0,0 GB), es adecuado para probar inferencia ligera en tiempo real en el propio simulador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating en Microduck Tug of War (semilla 1) | 169,07289 cm |
| Rating en Microduck Tug of War (semilla 2) | 169,21441 cm |
| Rating agregado | 169,027895 cm |
| Mejora sobre `tug-rating-v78` | +0,002282 cm |
| Mejora sobre `jrubiosainz/tug-r413 search remix` | +0,001942 cm |
| Ganancia del buscador local | entre 0,00000 y 0,0115 cm |

En bouts de copa, el modelo juega exactamente como su versión base `tug-rating-v78`, ya que la red neuronal es idéntica. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: muy reducida; el repositorio ocupa 0,0 GB y es un archivo ONNX único, por lo que cabe en memoria CPU.
- GPU recomendadas: no disponible; al ser una red pequeña de 61 entradas y 14 salidas, funciona sin GPU dedicada.
- Cabida en GPU de consumo: sí, con cualquier GPU de consumo e incluso en CPU por su tamaño.
- Opciones de despliegue: inferencia ONNX Runtime dentro del simulador Microduck (librería `microduck`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI por no ser un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Tipo | Red neuronal | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v79` | 169,027895 | Política ONNX + tapes | Igual que `tug-rating-v78` | no disponible |
| `alinalabaz/microduck-tug-rating-v78` | 169,025613 | Política ONNX | Misma red | no disponible |
| `jrubiosainz/microduck-tug-r413 search remix` | 169,025953 | Política ONNX | no disponible | no disponible |
| `jrubiosainz/microduck-tug-r406-eb429a59` | 169,07288 (semilla 1) | Política ONNX | no disponible | no disponible |

Los cuatro compiten en la misma categoría (Microduck Arena Tug of War) y todos los datos de rating provienen de la model card del modelo. No se dispone de comparativas con modelos de otras tareas.

## Limitaciones y advertencias

- Aviso explícito del autor: solo simulación; no es un controlador para un robot real.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento ni multilingüismo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en generación de texto; el riesgo está en la transferencia simulación-real, que el autor descarta explícitamente.
- Licencia no declarada: el uso comercial requiere verificar los términos con el autor antes de producción.
- La red de bouts de copa tiene la forma exacta de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión indicada; desde el primer paso depende de la semilla de cada bout.
- El tamaño del repositorio aparece como 0,0 GB, sin detalle de archivos; conviene comprobar qué artefactos contiene realmente.
- La cadena de dependencias (más de 70 modelos base) implica que cualquier cambio de revisión en un modelo base posterior puede alterar la reproducibilidad del rating.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v79
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de cup (versión): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own/tree/916771bdb7e9273f943ec581f8b6783e2aa2d125
- Fuentes de tapes de rating 1 y 2: https://huggingface.co/jrubiosainz/microduck-tug-r406-eb429a59 y https://huggingface.co/jrubiosainz/microduck-tug-r409-e53bb619
- No se encontraron papers, blogs ni demos adicionales en la información disponible.
