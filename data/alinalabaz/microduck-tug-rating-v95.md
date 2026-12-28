# alinalabaz/microduck-tug-rating-v95

## Resumen

`alinalabaz/microduck-tug-rating-v95` es una política de control para robótica publicada en Hugging Face por el usuario alinalabaz, empaquetada como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida. Su propósito declarado es participar en la modalidad Tug of War de la Microduck Arena, un entorno de simulación de robots Microduck de Pollen Robotics. La model card es explícita: es un modelo de simulación y no un controlador para un robot real.

El modelo es un remix con una parte propia: los cinco combates de rating parten de cintas de acciones publicadas por jrubiosainz y mejoradas iterativamente por búsqueda local de alinalabaz y DenRakEiw, mientras que el resto de combates (incluidos todos los de copa) ejecutan una red afinada por refuerzo en siete ejecuciones sucesivas a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. La relevancia es acotada pero concreta: documenta un linaje completo de fusión y ajuste por RL sobre un repositorio de políticas de arena, con una métrica de rendimiento de 169,091463 cm en la prueba de rating.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y se creó y actualizó el 27 de diciembre de 2026. No se publican parámetros, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política empaquetada en ONNX, 61 entradas (observaciones) y 14 salidas (acciones); capas exactas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

El modelo es una política de control, no un modelo de lenguaje. La model card describe un único fichero ONNX que recibe 61 observaciones y emite 14 acciones. El comportamiento tiene dos ramas: los cinco combates de rating se resuelven como cintas de acciones en lazo abierto, en las que la política reconoce el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior; todos los demás combates, incluidos los de copa, ejecutan la red afinada desde el primer paso.

El entrenamiento del componente de red consistió en siete ejecuciones sucesivas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`. Esa ejecución es la séptima de la serie iniciada con `tug-rating-v7`. Las cuatro capas se movieron ligeramente (ningún peso se modificó en más de 0,09) y el normalizador de observaciones no se tocó. La habilidad de tracción de partida es de DenRakEiw y rumezhak. Las cintas de los combates de rating provienen de combates publicados por jrubiosainz y fueron refinadas alternativamente por búsqueda local de alinalabaz y de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0001 cm.

## Capacidades

- Política de control robótico en simulación: recibe 61 observaciones y emite 14 acciones discretas o continuas (la model card no especifica la naturaleza de las acciones).
- Reconocimiento de la pose inicial de un combate de rating a partir de los ángulos articulares de las articulaciones.
- Reproducción de cintas de acciones en lazo abierto para los cinco combates de rating.
- Control en lazo cerrado mediante la red afinada para el resto de combates, desde el primer paso.
- Tarea concreta de tracción (Tug of War) en el campo de competición de la Microduck Arena.
- No es un modelo generativo: no hay generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: presentar la política como participante en combates de rating y de copa para medir su distancia de tracción (169,091463 cm en el rating de esta versión) frente a otros participantes.
- Trazado de linajes de fusión (`base_model_relation: merge`): usar el listado de más de 80 modelos base para auditar cómo una política de arena acumula mejoras iterativas sobre cintas de jrubiosainz y DenRakEiw.
- Reproducción de experimentos de rating: los cinco combates de rating quedan determinados por sus cintas y por la detección de la pose inicial, lo que permite repetir un rating de forma determinista en el simulador.
- Referencia para búsqueda local de políticas: la model card documenta ganancias de búsqueda de 0,00000 a 0,0001 cm por ejecución, útil como línea base al ajustar políticas de tracción.
- Integración en simuladores de robótica sobre ONNX: al ser un ONNX de 61 entradas y 14 salidas, puede cargarse en runtimes ONNX estándar dentro de un bucle de simulación, siempre que el entorno Microduck esté disponible.
- Ajuste por RL continuado: la red ha soportado siete ejecuciones sucesivas con desplazamientos de peso inferiores a 0,09, por lo que puede servir como punto de partida documentado para nuevos ciclos de refinamiento contra el campo de la copa.

## Benchmarks y rendimiento

La model card solo publica una métrica de rendimiento: la distancia de tracción en el rating. No hay benchmarks estándar (MMLU, HumanEval, GSM8K ni similares), que son irrelevantes para este tipo de política.

| Metrica | Valor |
|---|---|
| Rating de esta version | 169,091463 cm |
| Rating de `alinalabaz/tug-rating-v94` | 169,090413 cm |
| Rating de `jrubiosainz/tug-r558 search remix` | 169,091451 cm |
| Ganancia de busqueda local sobre cintas base | 0,00000 a 0,0001 cm |
| Desplazamiento maximo por peso tras RL | 0,09 |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño total del repositorio es de 0,0 GB, lo que indica un fichero ONNX muy pequeño, pero no se publica el tamaño exacto del peso.
- GPU recomendadas: no disponible; la model card no indica requisitos de hardware. Al ser un ONNX con 61 entradas y 14 salidas, la inferencia sobre CPU es plausible.
- GPU de consumo: por el tamaño declarado del repositorio, cabe con holgura en cualquier GPU de consumo, pero el dato no está confirmado en la model card.
- Opciones de despliegue: runtime ONNX; la librería declarada es `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo menciona que el rating 169,091463 cm es una distancia de tracción, no una medida temporal.

## Comparativa con modelos similares

| Modelo | Tipo | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v95` | Politica ONNX, remix y RL | 169,091463 cm | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/tug-rating-v94` | Politica ONNX, remix | 169,090413 cm | no disponible | Hugging Face (referenciado en model card) |
| `jrubiosainz/microduck-tug-r558 search remix` | Politica de arena | 169,091451 cm | no disponible | Hugging Face, listado como base_model |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica de cupo, base del RL | no disponible | no disponible | Hugging Face, revision 916771bdb7e9273f943ec581f8b6783e2aa2d125 |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica de arena | no disponible | no disponible | Hugging Face, listado como base_model |

## Limitaciones y advertencias

- Aviso explícito del autor: "Simulation only" y "Not a controller for a real robot". No debe usarse en robots physical.
- Licencia no disponible: no se puede confirmar si el uso comercial o la redistribución están permitidos.
- Diferencia de rating marginal: la mejora sobre `tug-rating-v94` es de aproximadamente 0,001 cm y la respecto de `tug-r558 search remix` es de unos 0,000012 cm; las ganancias quedan dentro de la precisión reportada y no son estadísticamente significativas sin más contexto.
- La red subyacente es idéntica a la de `tug-rating-v94`, según la propia model card; la variación viene de las cintas de los combates de rating y del volumen de combates de copa.
- Capacidad de generalización limitada: la política está especializada en la modalidad Tug of War de la Microduck Arena y en sus poses iniciales concretas. Fuera de ese entorno, sus 61 entradas y 14 salidas carecen de significado.
- Dependencia del entorno de simulación: el reconocimiento de la pose inicial y la clave de indexación por la acción anterior asumen la convención exacta de observaciones y acciones del simulador Microduck.
- Idiomas no aplicables; el modelo no genera texto ni atiende entrada lingüística.
- Linaje de más de 80 modelos base con relación de fusión: la trazabilidad exacta de pesos e hiperparámetros de cada rama no está documentada en la model card.
- Número muy bajo de descargas y ausencia de validación externa: cualquier uso en producción o en competición debería verificarse de forma independiente en el simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v95
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base del ajuste por RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de cintas y rating: https://huggingface.co/jrubiosainz/microduck-tug-r558-2f018cc9 (referenciada en la model card como `tug-r558 search remix`; la URL exacta no está proporcionada en la ficha)
- Base de habilidad de traccion: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14 (listado como base_model; URL no confirmada en la model card)
- Referencia interna de la serie anterior: `alinalabaz/tug-rating-v94` (URL no proporcionada; disponible bajo el perfil del autor)
