# jrubiosainz/microduck-tug-r240-2748a5ec

## Resumen

`microduck-tug-r240-2748a5ec` es una política neuronal en formato ONNX publicada por el usuario jrubiosainz para la competición Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es un policy entrenado únicamente en simulación (MuJoCo 3.10.0) para maximizar la distancia de arrastre en un entorno de forcejeo entre microdrones acuáticos simulados. Su métrica principal es la distancia en centímetros obtenida por cada "bout" (combate) de la arena.

El modelo es un remix: parte de las mejores bouts publicadas para cada una de las cinco semillas de evaluación (seed 1 a seed 5), procedentes de políticas de DenRakEiw y alinalabaz, y añade una búsqueda propia del autor que modifica únicamente las acciones finales de cada bout, manteniendo intactas las primeras 26 acciones. El resultado publicado es una media de 169,009987 cm frente a una línea base de 169,07156 cm en seed 1, etc., con mejoras marginales que van de 0,000006 cm a 0,000495 cm por semilla.

Es relevante por su carácter de entrada de arena: documenta de forma trazable el linaje de veinte modelos base (relación `merge`), adjunta un recibo de reproducción en `x86-replay-receipt.json` y un SHA-256 verificable de la política. Para investigadores de robótica evolutiva o RL aplicado a control continuo, es un ejemplo de cómo se versionan y comparan políticas entrenadas en competición abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de control, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (política de control robótico) |
| Licencia | no disponible (el autor declara que las fuentes no declaran licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (librería `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

No hay información pública sobre el número de capas, dimensiones, tipo de red o función de activación de la política en la información proporcionada. Los metadatos indican que el modelo es un *policy* de tipo `microduck-policy` integrado en `microduck-arena`, entrenado mediante optimización iterativa sobre los bouts de la arena: cada uno de los cinco bouts de rating parte de la mejor bout publicada para esa semilla, se replaya con el código propio de la arena y se conserva la modificación si mejora la puntuación. Las primeras 26 acciones de cada bout no se modifican; las mejoras se concentran al final del episodio.

El entrenamiento es puramente en simulación (MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4) en Linux x86_64, y dos procesos independientes en el runner 5 de la arena dieron las mismas cinco puntuaciones y la misma traza. El resto de bouts (incluidas todas las rondas de copa) se juegan con la red del modelo `microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, basado a su vez en `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades

- Control de política en simulación para la tarea Tug of War de Microduck Arena (forcejeo entre microdrones acuáticos simulados).
- Generación de acciones secuenciales de control a partir de observaciones del entorno simulado.
- Evaluación reproducible sobre cinco semillas (seed 1 a seed 5) con trazas verificables.
- Replay determinista mediante ONNX Runtime (los dos procesos han producido trazas idénticas).
- Integración en el flujo de bouts de la arena: ranking de versiones, linaje `merge` de veinte modelos base y contabilidad de créditos.
- NO soporta generación de texto, código, matemáticas, visión, audio, tool calling ni agentes.
- NO es un controlador para robots reales; el propio autor lo declara explícitamente ("Not a controller for a real robot").

## Casos de uso

- Investigación en RL aplicado a control continuo: usar la política como punto de partida (baseline) para nuevas búsquedas que partan de los bouts publicados y comparar mejoras en centímetros con la semilla correspondiente.
- Benchmark reproducible de políticas de control: el recibo `x86-replay-receipt.json` permite replicar los cinco resultados en un entorno fijado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y verificar el SHA-256 de la política.
- Competición comunitaria en Microduck Arena: inscribir esta política en los bouts de rating y en las rondas de copa, donde la red de `microduck-tug-cup8-a66-g66-centre` se encarga del resto de combates.
- Estudio de linajes y atribución de créditos en modelos incrementales: el repositorio documenta fuente y contribución por seed, útil para metodologías de crédito académico en modelos derivados.
- Integración en pipelines de evaluación batch: cargar el ONNX con ONNX Runtime y ejecutar los cinco bouts en paralelo para monitorizar regresiones entre versiones de política.
- Docencia en robótica simulada: ejemplo didáctico de cómo encapsular una política ONNX, un recibo de reproducción y un `NOTICE` de licencias en un único artefacto versionado en Hugging Face.

## Benchmarks y rendimiento

La tabla siguiente recoge las puntuaciones publicadas en la model card (distancia en centímetros por seed; mayor es mejor).

| Seed | Puntuación | Fuente de partida | Mejora de esta búsqueda |
|---|---|---|---|
| Seed 1 | 169,07156 cm | `DenRakEiw/microduck-git-pull-force-v17zs-169009` (169,07144 cm) | +0,000125 cm |
| Seed 2 | 169,12706 cm | `DenRakEiw/microduck-git-pull-force-v17zp-169009` (169,12695 cm) | +0,000113 cm |
| Seed 3 | 168,82381 cm | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,46949 cm | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935 cm) | +0,000137 cm |
| Seed 5 | 168,55801 cm | `alinalabaz/microduck-tug-rating-v49` (168,55801 cm) | +0,000006 cm |
| Media | 169,009987 cm | — | — |

Política SHA-256: `2748a5ec4ce197536a624cd45b04fd6faf516e5b74b7d3f82e9fa014134abcc7`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni equivalentes: no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio en Hugging Face es de 0,0 GB (política ONNX muy pequeña), por lo que la carga en CPU es viable.
- GPU recomendadas: no disponible. Al ser un policy ONNX para MuJoCo, la inferencia puede correr en CPU; las GPU aceleran el replay de bouts si se simula en paralelo.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) y previsiblemente en CPU; el software de referencia (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) funciona en Linux x86_64.
- Opciones de despliegue: ONNX Runtime (probado por el autor), integración con el runner de la Microduck Arena y la librería `microduck`. No hay evidencia de soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: no disponibles; dependen del entorno MuJoCo y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r240-2748a5ec` | no disponible | no aplica | Media 169,009987 cm | no disponible (fuentes mixtas) | ONNX, HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v49` | no disponible | no aplica | 168,55801 cm (seed 5, según card) | no disponible | HF |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | no disponible | no aplica | 169,07144 cm (seed 1, según card) | no disponible | HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no aplica | no disponible | no disponible | HF |

No hay benchmarks MMLU/HumanEval equivalentes en la información proporcionada; la comparación se limita a la métrica de la Microduck Arena.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor declara explícitamente que no es un controlador para un robot real.
- Sobreajuste al entorno de la arena: las mejoras son de 0,000006 cm a 0,000495 cm por seed y solo afectan a acciones finales; las primeras 26 acciones son idénticas a las fuentes, lo que sugiere poca generalización más allá de esos bouts concretos.
- El resto de bouts (incluidas las rondas de copa) no se juegan con esta política, sino con la red de `microduck-tug-cup8-a66-g66-centre`; la política publicada solo cubre cinco bouts de rating.
- Sesgos y alucinación: no aplica como modelo generativo, pero los resultados dependen del código de la arena, de las versiones exactas de numpy/MuJoCo/ONNX Runtime y del runner 5; cambiar de entorno puede alterar las trazas.
- Licencias: veinte modelos base sin licencia declarada más uno Apache-2.0 (alexhegit). El autor no relicencia las fuentes y no pidió permiso a los autores antes de publicar; existe riesgo de reclamación.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia independiente de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r240-2748a5ec
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente principal del seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente principal del seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- Fuente principal del seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente principal del seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente principal del seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Red de la copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Recibo de reproducción del autor: `x86-replay-receipt.json` en el repositorio del modelo
