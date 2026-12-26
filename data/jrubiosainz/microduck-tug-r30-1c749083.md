# jrubiosainz/microduck-tug-r30-1c749083

## Resumen

`microduck-tug-r30-1c749083` es una política de control para robótica entrenada para la competición Tug of War de la Microduck Arena de Pollen Robotics. Lo publica el usuario de Hugging Face jrubiosainz y se distribuye como fichero ONNX bajo la librería `microduck`, con pipeline declarado `robotics`. No es un modelo de lenguaje: es una red neuronal de política (policy network) que genera acciones de control a partir de observaciones de la simulación.

El modelo es un remix construido por fusión (*merge*) de 18 políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y, sobre ese resultado, una búsqueda propia que modifica unas pocas acciones al final de cada combate de clasificación (rating bout). El resultado declarado es una distancia media de agarre de 169,006302 cm en los cinco *rating bouts*, con mejoras marginales respecto a los bouts de partida (del orden de 0,0002 a 0,001 cm).

Su relevancia es acotada y muy específica: sirve como entrada de referencia en un banco de pruebas de simulación (MuJoCo) para comparar políticas de control, y su interés técnico radica en la metodología de fusión de modelos pequeños y búsqueda local verificada por replay. La model card advierte explícitamente de que es solo para simulación y **no** es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico, exportada a ONNX (arquitectura interna no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible (los modelos base no declaran licencia; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

Otros metadatos: SHA-256 de la política `1c749083c513a23600eacab4aa8943f2ab4fb56970ea564bd48b0917fb04edb9`; relación con modelos base `merge`; tamaño del repositorio 0.0 GB; descargas 0; likes 0.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, tipos de capa, dimensión de entrada/salida). Lo que sí documenta es el proceso de construcción: la política resulta de fusionar 18 políticas base con relación `merge`, entre ellas `alinalabaz/microduck-tug-rating-v23` y `v24`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. Se indica que la red usada en todos los bouts de copa (cup bouts) procede de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre la política de rumezhak, a su vez construida sobre `DenRakEiw/microduck-songkran-duck-tug14`.

Sobre esa base se aplica una búsqueda local: se alteran unas pocas acciones cerca del final de cada *rating bout*, se reproduce el combate con el código original de la Arena y se conserva el cambio si la puntuación mejora. Las 26 primeras acciones de cada combate no se tocan. Cada bout parte del mejor bout publicado para su semilla. No hay datos de entrenamiento con tokens, composición de dataset ni RLHF/DPO porque no aplica: no es un modelo de lenguaje.

## Capacidades

- Generación de acciones de control para la tarea de Tug of War en simulación (MuJoCo).
- Ejecución determinista verificable: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Participación en combates de la Microduck Arena, tanto *rating bouts* como *cup bouts*.
- Reproducción mediante *replay* sobre el código de la Arena.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: se usa como entrada de referencia para medir la distancia media (169,006302 cm) frente a otras políticas publicadas, aprovechando que el *replay* es determinista.
- Investigación en fusión de modelos (*model merging*): sirve como caso de estudio de cómo combinar 18 políticas con relación `merge` y cuantificar la ganancia de cada aportación.
- Búsqueda local verificada por replay: el método de modificar acciones finales y conservar solo mejoras es replicable para optimizar cualquier política de control de horizonte corto.
- Validación de pipelines de inferencia ONNX: la política permite comprobar versiones concretas de ONNX Runtime (1.24.4), numpy (2.4.1) y MuJoCo (3.10.0) contra un resultado conocido.
- Benchmarking reproducible en CI: el SHA-256 de la política y la traza permiten montar una prueba de regresión que detecte cambios en dependencias o en el entorno de ejecución.
- Docencia en robótica de simulación: ilustra el ciclo completo de política, simulación y evaluación por puntuación sin requerir hardware real.

## Benchmarks y rendimiento

Resultados declarados en la model card (distancia del *rating bout* en centímetros):

| Rating bout | Resultado (cm) | Origen |
|---|---|---|
| Seed 1 | 169,05606 | Bout de DenRakEiw `git-pull-force-v17b-169006` (sin cambios) |
| Seed 2 | 169,12675 | Bout de DenRakEiw `git-pull-force-v17b-169006` (sin cambios) |
| Seed 3 | 168,82380 | Bout de alinalabaz `tug-rating-v23` (168,82331 cm); mejora de 0,000489 cm |
| Seed 4 | 169,46785 | Bout de jrubiosainz `tug-cup8-a66-g66-centre` (169,46693 cm); mejora de 0,000924 cm |
| Seed 5 | 168,55704 | Bout de alinalabaz `tug-rating-v24` (168,55683 cm); mejora de 0,000209 cm |

Media: 169,006302 cm. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la política es de tamaño reducido (apta para CPU).
- GPU recomendadas: no se especifican; el entorno de referencia declarado es CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumidor: presumiblemente sí por el reducido tamaño, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (1.24.4 en la prueba de referencia), dentro del entorno de simulación MuJoCo de la Microduck Arena.
- Latencia y throughput: no disponibles; se ejecuta en el runner 5 de la Arena con resultados deterministas, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Relación | Resultado declarado | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r30-1c749083` | Política ONNX (remix) | Base de este modelo | Media 169,006302 cm | No disponible |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Política | Base / fuente de bouts | 169,05606 y 169,12675 cm (seeds 1 y 2) | No disponible |
| `alinalabaz/microduck-tug-rating-v23` | Política | Base / fuente de bout | 168,82331 cm (seed 3) | No disponible |
| `alinalabaz/microduck-tug-rating-v24` | Política | Base / fuente de bout | 168,55683 cm (seed 5) | No disponible |

La diferencia entre este remix y sus fuentes es marginal (incrementos de menos de 0,001 cm), por lo que la ventaja depende de la búsqueda local del autor y no de un salto arquitectónico.

## Limitaciones y advertencias

- Es **solo para simulación**; la model card declara explícitamente que no es un controlador para un robot real.
- Las mejoras aportadas por la búsqueda propia son del orden de 0,0002 a 0,001 cm, muy pequeñas y solo en acciones finales; los seeds 1 y 2 no tienen cambios.
- Licencia no disponible: las fuentes distintas de alexhegit no declaran licencia y no se relicencian; el componente de alexhegit es Apache-2.0. Para uso comercial debe verificarse autorización de cada autor.
- No se pidió permiso a los autores de las fuentes; si alguno objeta, se recomienda abrir discusión en el repositorio.
- Sesgos y alucinación: no aplica como modelo de lenguaje; el riesgo es de sobreajuste al escenario de la Arena.
- No hay información sobre arquitectura interna, parámetros, idiomas ni cuantizaciones.
- Reproducibilidad dependiente de versiones concretas de numpy, MuJoCo y ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r30-1c749083
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de bouts: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Fuente de bouts: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente de bouts: https://huggingface.co/alinalabaz/microduck-tug-rating-v24
- Fuente base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente base: https://huggingface.co/alexhegit/microduck-tug-rocm
