# jrubiosainz/microduck-tug-r654-356bfb64

## Resumen

`jrubiosainz/microduck-tug-r654-356bfb64` es una política neuronal para robótica publicada por el usuario jrubiosainz, pensada exclusivamente para simulación dentro de la competición Tug of War de Microduck Arena (Hugging Face Spaces de Pollen Robotics). El modelo resuelve una tarea concreta de control: arrastrar un objeto ("tug") la mayor distancia posible en cm durante combates simulados en MuJoCo, y se distribuye como política ONNX consumible con la librería `microduck`.

Se trata de un modelo híbrido o "remix" construido mediante mezcla (`base_model_relation: merge`) de diecinueve políticas base publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). La versión `r654` añade una búsqueda propia sobre cinco combates de rating, mejorando ligeramente los mejores resultados publicados para cada semilla. Su relevancia actual es acotada: es un artefacto de investigación y competición de robótica simulada, no un modelo de lenguaje ni un controlador para robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no disponible el detalle: sin confirmar si es MLP, transformer u otra); formato de inferencia ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política de control robótico, no modelo de lenguaje) |
| Licencia | no disponible (copyright de terceros sin relicenciar; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (librería `microduck`); el repo ocupa 0.0 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. Se sabe que la política se ejecuta sobre ONNX Runtime (versión 1.24.4 en el runner) y que produce acciones en cada paso de simulación MuJoCo (3.10.0). El modelo base declarado, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, es a su vez un ajuste fino de `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste propio.

El proceso de entrenamiento declarado no es un entrenamiento desde cero, sino una mezcla de diecinueve políticas base seguida de una búsqueda local: para cada uno de los cinco combates de rating, se parte del mejor combate publicado para esa semilla y se modifican algunas acciones cerca del final del combate (las 26 primeras acciones de cada combate quedan intactas). Las modificaciones se reproducen con el código de la Arena y se conservan solo si la puntuación (distancia en cm) mejora. No se indica el número de tokens, el tamaño del dataset ni el uso de RLHF o DPO, que no proceden en este dominio.

## Capacidades

- Generación de acciones de control para la tarea Tug of War en el entorno simulado de Microduck Arena.
- Ejecución determinista: dos procesos separados en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) reprodujeron los mismos cinco resultados y la misma traza.
- Mejora incremental sobre políticas de referencia: incrementos de entre 0.000179 cm y 0.525767 cm según la semilla.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- El resto de combates (todos los de categoría "cup") se juegan con la red de `microduck-tug-cup8-a66-g66-centre`.

## Casos de uso

- Investigación en control robótico simulado: uso como línea base cuantificada (media de 169.19 cm en cinco semillas) para comparar algoritmos de búsqueda o políticas nuevas en Tug of War.
- Competición en Microduck Arena: entrada preparada para participar en la liga de rating de la Arena, con resultados verificables por semilla.
- Reproducción de experimentos: la política con SHA-256 `356bfb64377c491cac1bbdc100113b234ad8e2a45d288ab8125cb34e14a91875` permite replicar trazas exactas en el runner.
- Metodología de "search remix": sirve como ejemplo documentado de cómo refinar acciones finales de una política existente sin reentrenar la red.
- Evaluación de mezcla de políticas: estudiar cómo la combinación de diecinueve modelos base y búsqueda local afecta al rendimiento por semilla.
- Análisis de robustez entre semillas: comparar la dispersión de resultados (de 168.59 cm a 169.72 cm) para estudiar sensibilidad del controlador.

## Benchmarks y rendimiento

| Combate (semilla) | Distancia (cm) | Origen base | Aportación propia |
|---|---|---|---|
| Seed 1 | 169.71659 | `alinalabaz/tug-rating-v88` (169.19082) | +0.525767 |
| Seed 2 | 169.21842 | `alinalabaz/tug-rating-v66` (169.13251) | +0.085908 |
| Seed 3 | 168.93792 | `alinalabaz/tug-rating-v88` (168.93774) | +0.000179 |
| Seed 4 | 169.47224 | `DenRakEiw/git-pull-force-v17zm-169009` (169.46935) | +0.002891 |
| Seed 5 | 168.59060 | `alinalabaz/tug-rating-v94` (168.55829) | +0.032312 |
| Media | 169.187154 | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la inferencia se ejecuta con ONNX Runtime en CPU.
- GPU recomendadas: no especificadas; el runner de referencia corresponde a Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en CPU y en GPU de consumo por el tamaño declarado del repo, aunque no se publican requisitos mínimos.
- Despliegue: ONNX Runtime, con la librería `microduck` y el entorno MuJoCo de la Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Notas |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r654-356bfb64` | Remix ONNX | Media 169.187154 cm | Mejora combinada sobre cinco semillas |
| `alinalabaz/microduck-tug-rating-v88` | Política base | Seed 1: 169.19082 cm; Seed 3: 168.93774 cm | Mejor referencia en dos semillas |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base | Seed 4: 16946935 µm → 169.46935 cm | Mejor referencia en Seed 4 |
| `alinalabaz/microduck-tug-rating-v94` | Política base | Seed 5: 168.55829 cm | Mejor referencia en Seed 5 |
| `alinalabaz/microduck-tug-rating-v66` | Política base | Seed 2: 169.13251 cm | Mejor referencia en Seed 2 |

## Limitaciones y advertencias

- Solo simulación: no es un controlador válido para un robot real; la model card lo advierte explícitamente.
- Licencia no disponible: los componentes de terceros no declaran licencia y no se relicencian; el trabajo de alexhegit es Apache-2.0. El uso comercial o la redistribución requieren revisar `NOTICE` y contactar con los autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit), que no fueron consultados antes de la publicación.
- Mejoras marginales en varias semillas (hasta 0.000179 cm en Seed 3), por lo que el beneficio real es pequeño.
- El alcance queda restringido a la arena: no cubre otros entornos, tareas o evaluaciones.
- Sin datos de parámetros, arquitectura interna ni idioma; no es un modelo de propósito general.
- Riesgo de sobreajuste a las cinco semillas concretas del rating; no hay evidencia de generalización a semillas nuevas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r654-356bfb64
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
