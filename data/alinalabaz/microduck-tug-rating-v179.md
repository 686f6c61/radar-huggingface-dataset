# alinalabaz/microduck-tug-rating-v179

## Resumen

`alinalabaz/microduck-tug-rating-v179` es una política de control para robótica simulación, desarrollada por el usuario de Hugging Face alinalabaz, pensada como entrada para la competición Tug of War de la Microduck Arena (un espacio de Pollen Robotics). No es un modelo de lenguaje: es una red neuronal de política que genera acciones de control para un robot simulado que tira de una cuerda contra otro contrincante, y su tarjeta advierte explícitamente de que no sirve como controlador para un robot real.

El modelo se construye como un *merge* y refinamiento por aprendizaje por refuerzo: parte de la política `microduck-tug-cup7-tug14-search-own` de rumezhak (a su vez derivada de `microduck-songkran-duck-tug14` de DenRakEiw con la última capa reajustada), y encadena búsqueda local sobre las cintas de combates de clasificación publicadas por jrubiosainz. La versión v179 declara una puntuación de clasificación de 169,724495 cm, en el entorno de la v178 (169,724351 cm) y de la referencia líder `tug-r1172 search remix` (169,724491 cm), con una mejora de búsqueda del orden de 0,00000 a 0,0005 cm por combate.

Su relevancia es acotada pero concreta: documenta un bucle de mejora iterativa entre varios autores sobre una arena de simulación compartida, con metadatos de linaje muy extensos (más de 80 modelos base encadenados) y pesos exportados en ONNX, lo que permite reproducir la política en evaluación local o en el espacio de la arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para robótica simulada, librería `microduck`, exportada a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de política, no de secuencia de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (según la etiqueta `onnx`); tamaño del repositorio informado: 0,0 GB |
| Pipeline | `robotics` |
| Librería | `microduck` |
| Relación con modelos base | `merge` sobre el linaje listado en la tarjeta |

## Arquitectura y entrenamiento

La tarjeta describe una política entrenada mediante aprendizaje por refuerzo sobre la tarea de Tug of War de la Microduck Arena. El procedimiento declarado es el siguiente: se parte de `rumezhak/microduck-tug-cup7-tug14-search-own` —que es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada— y se ejecutan siete rondas encadenadas de *fine-tuning* por RL contra el campo de rivales de la copa (*cup7*). Después, la política resultante se refina mediante búsqueda local sobre las cintas de combates de clasificación publicadas por jrubiosainz, iterando en ciclos con las búsquedas de DenRakEiw, cada autor partiendo de las cintas publicadas por el otro.

No se proporcionan detalles sobre número de parámetros, tamaño de la red, observaciones de entrada, espacio de acciones, algoritmo de RL (PPO, evolución u otro) ni volumen de datos de entrenamiento. La única cuantificación disponible es el resultado en la métrica de la arena: 169,724495 cm para v179 frente a 169,724351 cm de v178 y 169,724491 cm de `tug-r1172 search remix`. Las mejoras atribuibles a la búsqueda local son del orden de 0,00000 a 0,0005 cm por combate.

## Capacidades

- Generación de acciones de control para un robot simulado en la tarea Tug of War de la Microduck Arena.
- Participación en combates de la arena (bouts) contra otras políticas del mismo ecosistema.
- Reproducción determinista del comportamiento de `tug-rating-v178` en combates de copa, según declara el autor ("answer for answer", la red subyacente es la misma).
- Exportación en ONNX para inferencia fuera de la librería `microduck`.
- No tiene capacidades de texto, razonamiento, código, matemáticas, visión, audio, ni *tool calling* o uso de agentes.
- No declara capacidades multilingües (el campo de idiomas aparece como no disponible).

## Casos de uso

- Evaluación de políticas en la Microduck Arena: cargar el modelo como participante en el espacio de la arena y compararlo con las políticas rivales del linaje para reproducir la puntuación declarada (169,724495 cm).
- Refinamiento por búsqueda local sobre cintas de combate: usar las cintas exportadas como material de partida para nuevas rondas de búsqueda, tal como describe el autor al encadenar sus iters con las de DenRakEiw y jrubiosainz.
- Experimento de *hill climbing* cooperativo entre autores: servir como punto de partida o referencia para que otro autor ejecute búsqueda local por encima de esta política y publique una versión derivada.
- Integración en bucle de simulación con ONNXRuntime: desplegar los pesos ONNX en un simulador propio de la tarea de tirar de la cuerda para validar comportamiento fuera del espacio de Hugging Face.
- Análisis de linaje y procedencia de pesos: el campo de modelos base (más de 80 entradas) permite estudiar cadenas de merges y herencia de políticas en un entorno colaborativo.
- Referencia de la línea `tug-rating`: usar la métrica y el formato de informe para comparar versiones consecutivas (v178, v179) y medir la ganancia marginal de cada iteración.
- Pruebas de robustez frente al campo de rivales `cup7`: evaluar si el comportamiento de v179 se mantiene estable cuando se sustituyen los contrincantes de los combates de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es de ese tipo. El único indicador es la métrica de la arena:

| Métrica | Valor |
|---|---|
| Puntuación de clasificación (v179) | 169,724495 cm |
| Puntuación de clasificación (v178) | 169,724351 cm |
| Referencia líder (`jrubiosainz/tug-r1172 search remix`) | 169,724491 cm |
| Ganancia de búsqueda local por combate | 0,00000 a 0,0005 cm (rango máximo declarado) |

## Requisitos de hardware

- No se indica tamaño de parámetros ni VRAM estimada en la información disponible.
- El tamaño del repositorio se informa como 0,0 GB, lo que sugiere una política de red muy pequeña; no obstante, no hay confirmación del número real de pesos.
- Al exportarse a ONNX, es razonable esperar inferencia en CPU sin GPU dedicada, aunque no se aportan cifras de latencia ni de *throughput*.
- No se publican GPU recomendadas (A100, H100, RTX 4090, etc.) ni rango de consumo.
- Opciones de despliegue: librería `microduck` (declarada en la tarjeta) y ONNXRuntime (por el formato de pesos). No hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Linaje | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v179` | Política de clasificación Tug of War | Merge y RL sobre `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v178` | Versión anterior de la misma línea | Linaje equivalente con red subyacente compartida | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1172 search remix` | Política de referencia líder en la arena | Cadena de combates de clasificación de jrubiosainz | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Modelo base de la rama de copa | Origen de la cadena `cup7` | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Base directa del RL de este modelo | `songkran-duck-tug14` con última capa reajustada | No disponible | Hugging Face |

No se dispone de modelos comparables fuera de este ecosistema (`microduck`); las alternativas más cercanas son las políticas de la propia arena, listadas arriba.

## Limitaciones y advertencias

- El modelo está destinado exclusivamente a simulación. La propia tarjeta advierte: "Not a controller for a real robot". No debe emplearse para controlar un robot físico.
- La licencia no está indicada, por lo que no se puede confirmar el permiso de uso comercial ni las condiciones de redistribución.
- Las diferencias con las versiones vecinas son mínimas (décimas de milímetro en la métrica): v179 apenas supera a v178 (169,724495 frente a 169,724351 cm) y queda por debajo o en el entorno del líder `tug-r1172 search remix` (169,724491 cm) en la comparación declarada.
- En combates de copa el comportamiento es idéntico al de v178 ("answer for answer"); la mejora solo aparece en la línea de clasificación.
- No se documentan sesgos, riesgos de alucinación ni restricciones de idioma porque el modelo no procesa texto; los campos correspondientes quedan como no disponibles.
- El modelo no incluye información sobre datos de entrenamiento, observaciones ni espacio de acciones, lo que limita la reproducibilidad fuera de la librería `microduck`.
- El campo `base_model` de la tarjeta está truncado por el límite de 100 entradas del Hub; el linaje completo solo es recuperable encadenando las tarjetas de versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v179
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base directo de la rama de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de origen: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Referencia de clasificación de jrubiosainz: repositorios `jrubiosainz/microduck-tug-*` en Hugging Face (entradas `r1172-441178ee`, `r380-85b8adfd`, entre otras)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
