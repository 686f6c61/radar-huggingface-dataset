# jrubiosainz/microduck-tug-r944-cd03ca56

## Resumen

`jrubiosainz/microduck-tug-r944-cd03ca56` es una política neuronal en formato ONNX, publicada por el usuario jrubiosainz en la librería `microduck`, pensada exclusivamente como participante en la prueba de "Tug of War" de la Microduck Arena (un espacio de Hugging Face asociado a Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot físico: es un remix de políticas previas cuyo único objetivo es maximizar la distancia en centímetros registrada en una simulación de MuJoCo.

Técnicamente es un modelo de tipo *merge* (fusión de checkpoints) que combina veinte políticas base de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con una búsqueda posterior que ajusta unas pocas acciones al final de cada combate. El resultado se evalúa sobre cinco semillas de la Arena y alcanza una media de 169,716637 cm, con un SHA-256 de política verificado en dos procesos Linux x86_64 independientes.

Su relevancia es limitada fuera del ámbito de la competición: sirve como ejemplo de *policy search* aplicado a un benchmark de robótica simulado y de reproducibilidad en artefactos de arena. El repositorio ocupa 0,0 GB y no declara licencia, idiomas ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, que es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una política neuronal exportada a ONNX y distribuida mediante la librería `microduck`, con `pipeline_tag: robotics`. La model card no detalla la arquitectura de red (capas, dimensiones ni tipo de encoder/decoder); únicamente indica el formato de exportación. El flujo de construcción es una fusión jerárquica: se parte de los mejores *bouts* publicados para cada semilla y se combinan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, a su vez construida sobre `alinalabaz/microduck-tug-cup8`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `DenRakEiw/microduck-songkran-duck-tug14`.

No hay información sobre número de tokens, dataset de entrenamiento ni técnicas de RLHF/DPO o refuerzo. La única "optimización" documentada es una búsqueda local sobre las acciones finales de cada *bout*: se reejecuta la simulación con el código oficial de la Arena y se conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada *bout* permanecen intactas. La evidencia de reproducibilidad es el hash `cd03ca56...` de la política y dos ejecuciones independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

## Capacidades

- Ejecución de una política de control en la simulación de Tug of War de la Microduck Arena.
- Fusión de checkpoints (*merge*) de políticas heterogéneas de distintos autores.
- Reejecución determinista verificada en dos procesos x86_64 con resultados idénticos.
- Búsqueda local de acciones finales por *bout*.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo *thinking* ni de entradas multimodales.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como participante en el espacio `pollen-robotics/microduck-arena` para competir en la prueba Tug of War.
- Reproducción de *bouts* con MuJoCo 3.10.0 y ONNX Runtime 1.24.4: sirve como referencia de resultados deterministas (SHA-256 `cd03ca56...`) para validar cambios en el código de la Arena.
- Estudio de *policy search* de bajo coste: demuestra que ajustar un número reducido de acciones finales puede mejorar la puntuación en centímetros sin reentrenar la red.
- Investigación sobre fusión de modelos (*merge*) en robótica: la ficha y el `NOTICE` documentan veinte fuentes con revisión exacta, útil para trazar linaje de artefactos.
- Experimentos educativos de competición multiagente simulada: el modelo se puede enfrentar a otros *bouts* publicados para medir diferencias de 0,1-0,8 cm.
- Análisis de reproducibilidad y trazabilidad: el `x86-replay-receipt.json` permite auditar igualdad de trazas entre máquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son puntuaciones de la Arena:

| Rating bout | Puntuacion (cm) | Mejora aportada por este remix |
|---|---|---|
| Seed 1 | 169,71931 | +0,000197 cm sobre 169,71912 |
| Seed 2 | 169,23400 | +0,101489 cm sobre 169,13251 |
| Seed 3 | 170,00076 | +0,373286 cm sobre 169,62747 |
| Seed 4 | 170,30736 | +0,832814 cm sobre 169,47455 |
| Seed 5 | 169,32176 | mismo score, 1 valor de accion ajustado |
| **Media** | **169,716637** | — |

## Requisitos de hardware

- El modelo se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 en CPU; la model card no reporta requisitos de VRAM.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 ni otras).
- Al ser una política exportada a ONNX y ejecutada en CPU durante la reejecución documentada, cabe en hardware de consumo, sin que se indique el modelo concreto de GPU.
- Opciones de despliegue documentadas: ONNX Runtime; la librería `microduck` y el espacio de la Microduck Arena.
- No se han publicado cifras de latencia ni *throughput*.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion media | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r944-cd03ca56` | merge + busqueda | 169,716637 cm | no disponible | HF |
| `alinalabaz/microduck-tug-r123` (fuente seed 1) | fuente base | 169,71912 cm | no disponible | HF |
| `alinalabaz/microduck-tug-r66` (fuente seed 2) | fuente base | 169,13251 cm | no disponible | HF |
| `alinalabaz/microduck-tug-r139` (fuente seed 3) | fuente base | 169,62747 cm | no disponible | HF |
| `alinalabaz/microduck-tug-r116` (fuente seed 4) | fuente base | 169,47455 cm | no disponible | HF |

No se conocen alternativas equivalentes fuera del espacio de la Microduck Arena; el resto de modelos comparables son las propias fuentes del *merge*.

## Limitaciones y advertencias

- Uso exclusivamente simulado: la model card indica explícitamente que no es un controlador para un robot real.
- Licencias sin declarar en la mayoría de fuentes: solo alexhegit publica bajo Apache-2.0; el resto no declara licencia, por lo que el uso comercial no está claro.
- El autor no pidió permiso a los autores de las fuentes; ofrece el hilo de discusión para objeciones.
- La puntuación depende de la versión del runner y del entorno (MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios en la Arena pueden alterar la reproducibilidad.
- No hay información sobre sesgos, porque no hay datos sobre datos de entrenamiento ni sobre la arquitectura interna.
- No hay datos de contexto, idioma ni cuantización: el modelo no se puede emplear en tareas fuera de la simulación.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r944-cd03ca56
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red de *cup*: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Fuente seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Fuente seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Política Apache-2.0 de referencia: https://huggingface.co/alexhegit/microduck-tug-rocm
