# jrubiosainz/microduck-tug-r438-fc09f18f

## Resumen
`microduck-tug-r438-fc09f18f` es una política neuronal para la competición Tug of War de la Microduck Arena, un entorno robótico simulado de bajo nivel. Lo publica el usuario jrubiosainz como entrada de tipo "merge" o remezcla: parte de las mejores políticas publicadas por otros participantes y añade ajustes propios en un número reducido de acciones, buscando maximizar la puntuación en cada semilla de rating.

La política se distribuye en formato ONNX y está pensada exclusivamente para simulación con MuJoCo y ONNX Runtime. En las cinco semillas de rating registradas alcanza una puntuación media de 169,046501 cm, con resultados individuales entre 168,55804 cm y 169,47007 cm. El autor declara que la búsqueda solo modifica acciones cercanas al final de cada combate y que las primeras 26 acciones son idénticas a la política de origen.

Por su naturaleza, no es un modelo de lenguaje ni un controlador para robot real: es una política de control de acciones que solo funciona dentro del entorno de la arena. El repositorio ocupa 0,0 GB y la model card indica que no se declara licencia para la mayoría de poluciones de origen.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | política neuronal de control (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no declarada; fuentes parcialmente Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | Microduck Arena - Tug of War |
| Simulador | MuJoCo 3.10.0 |
| Runtime | ONNX Runtime 1.24.4 |
| Tamaño del repositorio | 0,0 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna de la red (número de capas, tipos de capa ni dimensión de las observaciones). Se trata de una política de control entrenada sobre el entorno de simulación de Microduck, orientada a una tarea concreta de tirar de una cuerda. El archivo se exporta a ONNX y se ejecuta con ONNX Runtime en procesos Linux x86_64.

La construcción de esta versión es un proceso de búsqueda sobre políticas ya entrenadas. Para cada semilla de rating, se parte del mejor combate publicado por otro autor y se aplica una búsqueda local que modifica un pequeño número de valores de acción cerca del final del combate, volviendo a simular con el código de la arena y quedándose con la modificación si la puntuación mejora. Los resultados de la búsqueda se registran como incrementos respecto a la puntuación de origen: +0,001824 cm (semilla 1), +0,085872 cm (semilla 2), +0,088906 cm (semilla 3), +0,000721 cm (semilla 4) y 0,000000 cm con 25 valores de acción ajustados (semilla 5). Las primeras 26 acciones de cada combate no se tocan. El resto de combates (los de copa) se ejecutan con la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades
- Control de acciones en la tarea Tug of War del entorno simulado Microduck Arena.
- Ejecución en formato ONNX mediante ONNX Runtime (versión 1.24.4) con numpy 2.4.1 y MuJoCo 3.10.0.
- Reproducibilidad entre procesos: dos procesos Linux x86_64 independientes en el runner 5 de la arena produjeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- Búsqueda local de acciones cercanas al final de un combate para mejorar la puntuación.
- No soporta generación de texto, razonamiento, visión, audio, tool calling ni capacidades multilingües.
- No es capaz de controlar un robot físico; la model card lo declara explícitamente como simulaciones solo.

## Casos de uso
- Participación en la Microduck Arena Tug of War: la política sirve como entrada que se puede ejecutar en la arena para obtener puntuaciones de rating en las cinco semillas documentadas.
- Investigación sobre búsqueda local de acciones en políticas de control: el método de ajuste de acciones al final del combate y su validación por simulación es reutilizable para estudiar optimización local en entornos continuos.
- Reproducción de resultados: con la huella SHA-256 `fc09f18fcc4965741d91bec2246eabd0340f91952ded373a2d2830e8ce20db0f` y `x86-replay-receipt.json` se puede verificar de forma determinista el comportamiento de la política.
- Línea base para fusiones y remezclas: al indicar explícitamente las fuentes y los incrementos, sirve como referencia para construir nuevas variantes sobre las mismas políticas de origen.
- Evaluación comparativa de políticas en un entorno robótico simulado de bajo coste: la política permite medir diferencias muy pequeñas de rendimiento (milímetros) entre variantes.
- Docencia y demostraciones de simulación robótica: resulta útil para ilustrar el ciclo entrenar/exportar a ONNX/simular/medir en un entorno reproducible.

## Benchmarks y rendimiento
Resultados publicados en la model card para las cinco semillas de rating:

| Semilla | Puntuación (cm) | Bout de origen | Incremento por búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,07326 | `git-pull-force-v17zs-169009` (DenRakEiw), 169,07144 | +0,001824 |
| Seed 2 | 169,21838 | `tug-rating-v66` (alinalabaz), 169,13251 | +0,085872 |
| Seed 3 | 168,91275 | `tug-rating-v69` (alinalabaz), 168,82384 | +0,088906 |
| Seed 4 | 169,47007 | `git-pull-force-v17zm-169009` (DenRakEiw), 169,46935 | +0,000721 |
| Seed 5 | 168,55804 | `git-pull-force-v17zt-169011` (DenRakEiw), 168,55804 | 0,000000 (25 acciones ajustadas) |
| Media | 169,046501 | - | - |

No se han publicado resultados de benchmarks en la información disponible más allá de estos resultados de la arena.

## Requisitos de hardware
- No hay datos publicados de VRAM ni requisitos de memoria.
- La ejecución documentada se ha realizado en CPU Linux x86_64 con ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1.
- No se han publicado indicaciones sobre GPU; la naturaleza del modelo (política pequeña en ONNX) permite inferencia en CPU.
- Opciones de despliegue: ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r438-fc09f18f` | Política ONNX (remezcla) | Media 169,046501 cm en 5 semillas | No disponible | Repo Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política de origen | 169,07144 cm (semilla 1) | No declarada | Repo Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política de origen | 169,13251 cm (semilla 2) | No declarada | Repo Hugging Face |
| `alinalabaz/microduck-tug-rating-v69` | Política de origen | 168,82384 cm (semilla 3) | No declarada | Repo Hugging Face |

No se dispone de una comparativa frente a modelos de otras categorías, al ser una política específica de un entorno de competición.

## Limitaciones y advertencias
- La model card indica explícitamente "Simulation only" y "Not a controller for a real robot": no debe usarse para controlar un robot físico.
- La mayoría de políticas de origen no declaran licencia; el autor señala que no se relicencia su trabajo y que no pidió permiso antes de esta entrada. Solo el trabajo de alexhegit es Apache-2.0, con texto de licencia incluido.
- Posible carga conceptual: es una remezcla (merge) con búsqueda de acciones, no un entrenamiento nuevo.
- El autor advierte que la búsqueda modifica solo acciones cercanas al final de los combates, con impacto muy pequeño (hasta +0,088906 cm por semilla) y mejoras nulas en una de las semillas.
- No hay datos de sesgos, alucinación ni rendimiento fuera de las cinco semillas documentadas.
- El marcador de la política debe verificarse mediante el SHA-256 publicado para garantizar la reproducibilidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r438-fc09f18f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política de origen principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política de origen: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Política de origen: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política de origen: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Repositorio de trabajo relacionado: https://huggingface.co/alexhegit/microduck-tug-rocm
