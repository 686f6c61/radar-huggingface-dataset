# jrubiosainz/microduck-tug-r596-38a5c34e

## Resumen

`jrubiosainz/microduck-tug-r596-38a5c34e` es una política de control entrenada para el entorno de simulación Microduck Arena, en la modalidad Tug of War (tira y afloja). El modelo ha sido publicado por el usuario jrubiosainz y se distribuye como un artefacto ONNX para la librería `microduck`, con pipeline declarado como `robotics`. No se trata de un modelo de lenguaje: es una red neuronal de política que genera acciones de control para un robot simulado que debe tirar de una cuerda dentro del simulador MuJoCo de la Arena.

El modelo es un "search remix" que parte de las mejores políticas publicadas por otros autores en la Arena (alinalabaz, DenRakEiw, rumezhak y alexhegit) y aplica una búsqueda propia que ajusta un número reducido de acciones al final de cada combate. La puntuación media declarada es de 169,178907 cm en las cinco semillas de competición de "rating". Las capacidades multilingües, el contexto o el tamaño en parámetros no están documentados en la información disponible.

Su relevancia actual es acotada: es una entrada de competición para la Microduck Arena, no un controlador para un robot físico. La model card indica explícitamente que es un modelo de simulación y que no debe usarse como controlador de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX para la librería microduck) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (biblioteca microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tamaño, tipo de entrada/salida). Se sabe que el modelo es un artefacto ONNX que se ejecuta con ONNX Runtime 1.24.4 sobre un entorno de simulación MuJoCo 3.10.0 y numpy 2.4.1. El pipeline declarado es `robotics` y la librería asociada es `microduck`.

En cuanto al entrenamiento, el modelo es un merge de 19 modelos base publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit). El proceso de "search" descrito en la card funciona así: cada combate de rating parte de la mejor política publicada para esa semilla y se ajusta un pequeño número de acciones cercanas al final del combate; después se reproduce el combate con el código de la Arena y se conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. La card menciona aumentos de entre 0,000173 cm y 0,518620 cm respecto a las políticas base en las cinco semillas.

El resto de combates (incluidos todos los de la modalidad "cup") usan la política del modelo `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades

- Control de política para el entorno simulado Microduck Tug of War en Microduck Arena.
- Ejecución de combates en modo "rating" con cinco semillas: puntuaciones declaradas de 169,70944 cm (semilla 1), 169,21842 cm (semilla 2), 168,93792 cm (semilla 3), 169,47047 cm (semilla 4) y 168,55829 cm (semilla 5), con media de 169,178907 cm.
- Ejecución de combates en modo "cup" mediante la política `microduck-tug-cup8-a66-g66-centre`.
- Reproducibilidad verificada: el autor declara que dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza, con un recibo de reproducción (`x86-replay-receipt.json`).
- Identificación criptográfica de la política: SHA-256 `38a5c34eab4158319a541653a046b126ebbedc550b761d28fa8de976082a7925`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al tratarse de una política de control.

## Casos de uso

- Competición en Microduck Arena (rating): el modelo se inscribe como entrada para los combates de rating de la modalidad Tug of War, donde compite con otras políticas publicadas. Es adecuado porque su puntuación está optimizada específicamente para las cinco semillas del modo rating.
- Competición en Microduck Arena (cup): el modelo usa la política `microduck-tug-cup8-a66-g66-centre` para los combates de copa, lo que permite presentar una única entrada que cubre ambas modalidades.
- Investigación en búsqueda de políticas: la técnica descrita (ajuste de un subconjunto pequeño de acciones al final del combate con validación sobre el simulador) sirve como caso de estudio para métodos de optimización de política negra en entornos de control simulado.
- Replicación de resultados: el hash SHA-256 y el recibo `x86-replay-receipt.json` permiten a terceros verificar que una ejecución determinada corresponde exactamente a esta política, algo útil en experimentos de reproducibilidad en robótica simulada.
- Evaluación de merges de modelos: dado que el modelo fusiona 19 políticas base, sirve como referencia para estudiar cómo se comportan los merges de políticas en entornos de control con recompensa medible en centímetros.
- Línea base para búsquedas futuras: las puntuaciones por semilla están documentadas con la fuente y la ganancia respecto a la política base, lo que permite a otros autores partir de este resultado en lugar de las políticas originales.

## Benchmarks y rendimiento

Los únicos resultados de rendimiento publicados son las puntuaciones de los combates de rating en la Microduck Arena, expresadas en centímetros de cuerda recuperada:

| Semilla | Resultado (cm) | Política base | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,70944 | alinalabaz/microduck-tug-rating-v88 (169,19082) | 0,518620 |
| Seed 2 | 169,21842 | alinalabaz/microduck-tug-rating-v66 (169,13251) | 0,085908 |
| Seed 3 | 168,93792 | alinalabaz/microduck-tug-rating-v88 (168,93774) | 0,000173 |
| Seed 4 | 169,47047 | DenRakEiw/microduck-git-pull-force-v17zm-169009 (169,46935) | 0,001121 |
| Seed 5 | 168,55829 | alinalabaz/microduck-tug-rating-v94 (168,55829) | 0,000000 (12 valores de acción ajustados) |

Media de las cinco semillas: 169,178907 cm.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) porque el modelo no es de lenguaje.

## Requisitos de hardware

- No se dispone de datos de VRAM, tamaño de pesos ni número de parámetros en la información disponible.
- El repositorio ocupa 0,0 GB según la ficha de Hugging Face, lo que sugiere un artefacto de tamaño reducido; no obstante, el tamaño exacto no está documentado.
- El entorno de ejecución verificado por el autor es Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, ejecutado en el runner 5 de la Arena. No se especifica si se usó GPU ni cuál.
- No hay datos sobre despliegue con vLLM, llama.cpp, Ollama o TGI; el modelo se ejecuta con la librería `microduck` y ONNX Runtime.
- No se documentan latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Relación | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r596-38a5c34e | Este modelo (merge de 19 bases con búsqueda) | 169,178907 cm (media de 5 semillas) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v88 | Política base de las semillas 1 y 3 | 169,19082 cm (seed 1); 168,93774 cm (seed 3) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v66 | Política base de la semilla 2 | 169,13251 cm (seed 2) | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | Política base de la semilla 4 | 169,46935 cm (seed 4) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v94 | Política base de la semilla 5 | 168,55829 cm (seed 5) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo exclusivamente de simulación: la model card advierte que no es un controlador para un robot real.
- La licencia del modelo no está disponible. La card señala que la mayoría de las fuentes base (alinalabaz, DenRakEiw, rumezhak, GinDuck) no declaran licencia y que su trabajo no se relicencia aquí; solo el trabajo de alexhegit es Apache-2.0 y su texto de licencia está incluido. Esto implica incertidumbre legal para cualquier uso distinto de la competición, especialmente el comercial.
- El autor reconoce que no pidió permiso a los autores de las políticas base antes de publicar la entrada, y ofrece abrir una discusión si algún autor objeta.
- Las ganancias de la búsqueda sobre las políticas base son mínimas en tres de las cinco semillas (0,000173 cm, 0,001121 cm y 0,000000 cm), por lo que el margen de mejora es muy pequeño y puede caer dentro del ruido de simulación.
- El resultado de la semilla 5 es idéntico al de la política base pese a haber ajustado 12 valores de acción; no se documenta por qué.
- No existen datos sobre sesgos, riesgo de alucinación, idiomas ni contexto aplicables, al no ser un modelo de lenguaje.
- La reproducibilidad se ha verificado únicamente en dos procesos Linux x86_64 en el runner 5 de la Arena; no hay evidencia de comportamiento en otras plataformas (por ejemplo, ARM o Windows) ni con otras versiones de ONNX Runtime o MuJoCo.
- La model card no documenta el tamaño de la red ni los requisitos de cómputo, lo que dificulta estimar el coste de ejecución en entornos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r596-38a5c34e
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
