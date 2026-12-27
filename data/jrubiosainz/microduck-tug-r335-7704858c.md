# jrubiosainz/microduck-tug-r335-7704858c

## Resumen

`jrubiosainz/microduck-tug-r335-7704858c` es una política neuronal para la prueba de Tug of War (tirar de la cuerda) de Microduck Arena, una simulacion robótica distribuida en formato ONNX y creada por el usuario jrubiosainz. No es un modelo de lenguaje: es un controlador entrenado para una tarea concreta de locomoción y tracción en simulador, y el propio autor advierte de forma explícita que no debe usarse para controlar un robot real.

El repositorio es un "remix" que toma como punto de partida las mejores políticas publicadas para cada una de las cinco semillas de evaluación del torneo (bouts de DenRakEiw, alinalabaz y rumezhak, entre otros) y aplica una búsqueda propia que modifica un pequeño número de acciones al final de cada combate. El resultado declarado es una media de 169,011497 cm en las cinco semillas de rating, con el cuarto puesto mejor situado (169,47002 cm) y un valor mínimo de 168,55804 cm en la semilla 5.

Su relevancia es acotada pero clara dentro de la comunidad Microduck: sirve como entrada reproducible en la Microduck Arena y como demostración de una técnica de refinamiento posterior (búsqueda sobre acciones finales con validación mediante el código oficial de la Arena) que mejora ligeramente políticas existentes sin reentrenar la red desde cero. Todos los bouts restantes, incluidos los de cup, los juega la política de `microduck-tug-cup8-a66-g66-centre`, con una pequeña ajuste propio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada a ONNX; arquitectura interna no especificada (familia "microduck-policy") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de política, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible en la model card; el código de alexhegit es Apache-2.0, el resto de fuentes no declara licencia |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4); tamaño del repo: 0.0 GB |
| SHA-256 de la política | `7704858c7261efd11f3c9408c594525a8b2f84cb7b00956573e9820a4f6f6030` |
| Pipeline | robotics |
| Librería | microduck |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de red (capas, dimensiones de entrada/salida ni mecanismo de decisión). El modelo se declara como `microduck-policy` y se distribuye en ONNX; el pipeline publicado es `robotics`. La model card indica que cada bout de rating parte de la mejor política publicada para esa semilla y que la búsqueda propia modifica únicamente unas pocas acciones cercanas al final del combate, dejando intactas las primeras 26 acciones de cada bout. No se han publicado datos de entrenamiento (número de episodios, composición del dataset, algoritmo de optimización, ni si hay RL, evolutivo u otro método).

El proceso de refinamiento y validación sí está documentado: las acciones ajustadas se reproducen sobre el código propio de la Arena y el cambio se conserva solo si la puntuación mejora. Las cinco semillas se han ejecutado en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos resultados y la misma traza; el repositorio incluye `x86-replay-receipt.json` como evidencia. Los bouts "cup" utilizan la política de `microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construida sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

## Capacidades

- Control de política en simulación MuJoCo para la prueba Tug of War de Microduck Arena.
- Generación de acciones (trayectorias de control) para los bouts de rating, no texto ni razonamiento simbólico.
- Reproducibilidad determinista de las cinco semillas evaluadas: mismo score y misma traza en dos ejecuciones independientes.
- Ejecución sobre ONNX Runtime, sin dependencias de un stack de inferencia de lenguajes.
- Integración con el código de evaluación de la Arena (búsqueda y replay con MuJoCo 3.10.0 y numpy 2.4.1).
- Uso como base o punto de partida para búsquedas posteriores (remix de políticas).
- No soporta tool calling, function calling, agentes, ni capacidades multilingües.
- No soporta visión, audio ni modo de razonamiento explícito (no aplican).

## Casos de uso

- Investigación en optimización de políticas robóticas en simulación: el repositorio documenta un método de búsqueda local sobre acciones finales con validación mediante replay; se puede reutilizar el procedimiento para refinar otras políticas de Microduck.
- Participación en la Microduck Arena: el modelo está formateado como entrada válida en el espacio de la Arena (pipeline `robotics`, formato ONNX) y puede subirse como candidato en los rankings de Tug of War.
- Reproducción de resultados: los receipts incluidos permiten verificar en otro entorno Linux x86_64 que los cinco scores declarados (169,011497 cm de media) son reproducibles con las versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Comparación de políticas en un entorno controlado: al estar basado en políticas de DenRakEiw, alinalabaz y rumezhak, sirve para medir el efecto marginal de aplicar búsqueda posterior sobre una política ya publicada (incrementos declarados de 0,000435 a 0,001204 cm).
- Referencia para el pipeline de "cup bouts": la política `microduck-tug-cup8-a66-g66-centre` que juega los bouts de copa puede usarse como ejemplo de control en los escenarios de la Arena que no corresponden a los cinco seeds de rating.
- Generación de trazas para debugging de simuladores: las trazas de replay registradas por el runner permiten validar que los cambios en las acciones no rompen la lógica de la Arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son los scores de Tug of War por semilla, que se resumen a continuación:

| Bout | Score (cm) | Política de partida | Mejora atribuida al remix |
|---|---|---|---|
| Seed 1 | 169,07264 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,001204 cm |
| Seed 2 | 169,13294 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,000435 cm |
| Seed 3 | 168,82384 | alinalabaz `tug-rating-v69` (168,82384 cm) | sin cambios |
| Seed 4 | 169,47002 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000668 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | 25 valores de acción ajustados, mismo score |
| Media | 169,011497 | - | - |

No se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Tamaño del repositorio: 0.0 GB según la metadata de Hugging Face, por lo que el modelo de pesos ONNX es muy ligero y cabe con holgura en cualquier GPU consumer, en CPU y en entornos embebidos.
- VRAM estimada para inferencia: no disponible de forma numérica; por el tamaño del repo se puede asumir un consumo de decenas de MB en los picos de ONNX Runtime, aunque no está documentado.
- GPUs recomendadas: no se especifican en la model card; las ejecuciones de evidencia se hicieron en CPU Linux x86_64 (runner 5 de la Arena).
- Compatibilidad con GPU consumer: previsiblemente sí en cualquiera (RTX 4090, RTX 3090, RTX 3060, etc.) por el tamaño del artefacto; no hay un listado oficial.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, según las versiones documentadas en los receipts.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La comparación se hace frente a las políticas que el propio autor cita como base o fuente, en la misma categoría (políticas para Tug of War de Microduck Arena):

| Modelo | Relación | Score declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r335-7704858c` | Este modelo (remix) | Media 169,011497 cm (5 seeds) | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Base para Seed 1 | 169,07144 cm en Seed 1 | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Base para Seed 4 | 169,46935 cm en Seed 4 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Base para Seed 2 | 169,13251 cm en Seed 2 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v69` | Base para Seed 3 | 168,82384 cm en Seed 3 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Usado en bouts de cup | no disponible | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Fuente con licencia explícita | no disponible | Apache-2.0 | Hugging Face |

Comparativa adicional: no se dispone de datos suficientes para comparar el modelo con alternativas de otras familias de control robótico (aprendizaje por refuerzo clásico o políticas de locomoción generalistas).

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que el modelo no es un controlador para un robot real y está pensado únicamente para Microduck Arena.
- Licencias: el repositorio no declara una licencia; alexhegit publica su trabajo bajo Apache-2.0 y su texto de licencia se incluye, pero el resto de fuentes no declara licencia y no se relicencia aquí. Según la model card, el autor no contactó con las fuentes antes de publicar; se invita a abrir una discusión si algún autor objeta.
- Atribución obligada a terceros: las fuentes incluidas en los bases models (DenRakEiw, alinalabaz, rumezhak, GinDuck, alexhegit) deben acreditarse según el fichero `NOTICE`.
- Mejora marginal: los incrementos declarados son de fracciones de milímetro (de 0,000435 a 0,001204 cm) y una de las semillas permanece sin cambios; conviene no sobreinterpretar el rendimiento.
- Sin datos de sesgo ni alucinación aplicables: al ser un modelo de control no presenta sesgos de texto ni alucinación semántica, pero no se han evaluado riesgos de simulación a realidad ni robustez fuera de las cinco semillas de rating.
- Sin información sobre idiomas, cuantización ni parámetros totales; no se debe asumir un tamaño de red concreto a partir del tamaño del repo.
- La model card menciona cambios en "25 valores de acción" en la semilla 5 sin mejora de score, lo que reduce la confianza en que los ajustes sean efectivamente útiles.
- Reproducibilidad limitada a versiones concretas: numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se documenta la sensibilidad a otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r335-7704858c
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política de evaluación propia del autor: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente principal para bouts de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente base de bouts de cup: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
