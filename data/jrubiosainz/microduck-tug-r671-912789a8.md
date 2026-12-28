# jrubiosainz/microduck-tug-r671-912789a8

## Resumen

`jrubiosainz/microduck-tug-r671-912789a8` es una política neuronal publicada en el Hub para la competición **Tug of War** de la Microduck Arena, un entorno de simulación de robótica gestionado por Pollen Robotics. No es un modelo de lenguaje ni un controlador de robot real: es un archivo de red en formato ONNX (librería `microduck`, pipeline `robotics`) que genera acciones de control para un agente simulado durante un combate de "tira y afloja". El modelo lo firma el usuario `jrubiosainz` y se distribuye como un *remix* construido sobre una fusión masiva de 19 políticas base.

El interés técnico está en cómo se ha construido: cada uno de los cinco *bouts* de «rating» parte de la mejor ejecución publicada para esa semilla (de `alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y otros), y encima se aplica una búsqueda propia que solo modifica acciones cerca del final del combate (las 26 primeras acciones siempre se dejan intactas). El resultado se valida reproduciéndolo con el código oficial de la Arena y se acepta únicamente si mejora la puntuación previa.

La métrica principal es la distancia recorrida en centímetros. La media declarada de los cinco *bouts* es de **169,193116 cm**, con mejor resultado de 169,71753 cm en la semilla 1. El repositorio tiene un tamaño declarado de 0,0 GB, no declara licencia y no registra descargas ni *likes* en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal empaquetada como ONNX; la model card no describe capas ni módulos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (política de control en simulación, no modelo secuencial de texto) |
| Tipos de cuantizacion | No disponible (formato ONNX; se ejecuta con ONNX Runtime 1.24.4) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Relacion con modelos base | merge (fusión de 19 políticas) |
| Hash SHA-256 de la política | 912789a8d36473a83cd28b6764a0350f39c4c871a5eadd5edb64db42f89a4129 |
| Tamano del repositorio | 0,0 GB (declarado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna: no se especifica el número de capas, el tipo de red (el pipeline `robotics` y el formato ONNX sugieren una política neuronal de control, pero no se confirma ni la topología ni la función de activación). Tampoco hay información sobre datos de entrenamiento, número de tokens, composición de *dataset* ni uso de RLHF o DPO, lo cual es esperable en este tipo de política.

Lo que sí se documenta es el proceso de construcción, que es un esquema de fusión y búsqueda local: cada uno de los cinco *bouts* del rating arranca del mejor resultado publicado para esa semilla y añade una búsqueda propia que solo ajusta acciones próximas al final del combate. Las 26 primeras acciones de cada *bout* se mantienen sin cambios respecto al origen. Los incrementos de puntuación conseguidos por esa búsqueda son variables y van desde 0,000179 cm (semilla 3) hasta 0,526702 cm (semilla 1). Los *bouts* de copa, por el contrario, se ejecutan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez deriva de `rumezhak/microduck-tug-cup7-tug14-search-own`, construida sobre `DenRakEiw/microduck-songkran-duck-tug14`, más un ajuste propio.

La evidencia de reproducibilidad se apoya en dos procesos Linux x86_64 independientes ejecutados en el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron los mismos cinco resultados y la misma traza. Se adjunta el archivo `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para un agente de la competición Tug of War de Microduck Arena, en entorno simulado.
- Ejecución determinista verificada: dos procesos independientes reproducen los mismos cinco resultados y la misma traza.
- Formato ONNX, ejecutable con ONNX Runtime sobre CPU x86_64 sin dependencias específicas de GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta *tool calling*, *function calling* ni flujos de agentes multi-paso.
- No es un controlador de robot real: la propia ficha indica "Not a controller for a real robot".

## Casos de uso

- Competición de rating en Microduck Arena: el modelo se envía como *entry* a la Arena y se evalúa en los cinco *bouts* de rating, obteniendo una media de 169,193116 cm; es adecuado porque su puntuación está reproducida y validada con el código oficial de la competición.
- *Benchmarking* de políticas de control en simulación: sirve como referencia de partida para otros participantes que quieran superar los resultados publicados por semilla, ya que la model card expone el resultado exacto y el origen de cada uno.
- Reproducción de experimentos de robótica simulada: el par de procesos Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 permite replicar la traza completa para auditar un resultado de competición.
- Estudio de búsqueda local sobre políticas neuronales: el esquema de conservar las 26 primeras acciones y modificar solo el final del *bout* es un caso concreto de optimización post-hoc de políticas que se puede trasladar a otros entornos de control.
- FusiÃ³n y mezcla de checkpoints como técnica de ensamblado: la relación `merge` sobre 19 políticas base documenta cómo se combinan múltiples fuentes y puede servir de ejemplo a la hora de construir una política agregada.
- Línea base de la familia *tug* de Microduck: sus *bouts* de copa usan la red de `microduck-tug-cup8-a66-g66-centre`, por lo que el modelo es un punto de referencia concreto dentro de la genealogía de esta familia para comparar futuras variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible. Los únicos datos cuantitativos son las puntuaciones por semilla de la competición Tug of War:

| Bout | Distancia (cm) | Origen | Contribución de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,71753 | `alinalabaz/microduck-tug-rating-v88` (169,19082 cm) | +0,526702 cm |
| Seed 2 | 169,22755 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,095046 cm |
| Seed 3 | 168,93792 | `alinalabaz/microduck-tug-rating-v88` (168,93774 cm) | +0,000179 cm |
| Seed 4 | 169,47244 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935 cm) | +0,003088 cm |
| Seed 5 | 168,61014 | `alinalabaz/microduck-tug-rating-v94` (168,55829 cm) | +0,051856 cm |
| **Media** | **169,193116** | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio declara 0,0 GB y el formato ONNX de una política de control se ejecuta habitualmente en CPU).
- GPU recomendadas: no se especifican; la evidencia de ejecución se ha obtenido en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- Encaje en GPU de consumo: no disponible; no hay datos que indiquen requisitos de VRAM.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 en la traza de referencia) con el código de la Microduck Arena; el entorno de simulación requiere MuJoCo 3.10.0 y numpy 2.4.1.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r671-912789a8` | No disponible | No aplica (control en simulación) | 169,193116 cm de media en rating | No disponible | Hugging Face, repo de 0,0 GB |
| `alinalabaz/microduck-tug-rating-v88` | No disponible | No aplica | 169,19082 cm en Seed 1 y 168,93774 cm en Seed 3 (según la model card) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | No disponible | No aplica | 168,55829 cm en Seed 5 (según la model card) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | No disponible | No aplica | 169,46935 cm en Seed 4 (según la model card) | No disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | No disponible | No aplica | No disponible | Apache-2.0 (según la model card) | Hugging Face |

Comparativa complementaria: los modelos anteriores son el origen de los resultados de este *remix*, y este último solo añade entre 0,000179 cm y 0,526702 cm por semilla. El trabajo de `alexhegit` es el único de la lista con licencia declarada (Apache-2.0).

## Limitaciones y advertencias

- Ámbito estrictamente simulado: la ficha indica explícitamente que es "Simulation only" y que no es un controlador para un robot real.
- Licencia no disponible: la model card señala que las fuentes base no declaran licencia; solo el trabajo de `alexhegit` es Apache-2.0, y sus fuentes no se reetiquetan. El uso comercial queda sin marco claro.
- Atribución y consentimiento: el autor reconoce que no pidió permiso a los autores de las fuentes antes de publicar esta entrada y ofrece abrir una discusión si alguno se opone.
- Mejoras marginales: en Seed 3 la ganancia de la búsqueda es de 0,000179 cm, prácticamente indistinguible del resultado de partida; el valor añadido del *remix* se concentra en Seed 1 y Seed 2.
- Sin documentación de arquitectura ni de entrenamiento: no se puede evaluar la robustez fuera de los cinco *bouts* de rating publicados.
- Dependencia de la versión del entorno: la reproducibilidad está ligada a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar la traza.
- Adopción nula registrada: 0 descargas y 0 *likes* en el momento de la publicación, sin señales de uso comunitario.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r671-912789a8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados en la ficha:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v94
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Archivo de evidencia mencionado: `x86-replay-receipt.json` (en el repositorio del modelo)
- Archivo de créditos mencionado: `NOTICE` (en el repositorio del modelo)
