# jrubiosainz/microduck-tug-r773-44abdc88

## Resumen

`jrubiosainz/microduck-tug-r773-44abdc88` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face. Se trata de un modelo de tipo "remix" orientado a la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. El modelo no está pensado para controlar un robot físico, sino únicamente para competir en simulación dentro de dicha arena.

El modelo se construye como un merge que parte de 19 políticas base publicadas por otros autores (principalmente alinalabaz, DenRakEiw, rumezhak y el propio jrubiosainz), sobre las que se aplica una búsqueda propia que modifica unas pocas acciones al final de cada combate (bout) y conserva el cambio solo si mejora la puntuación en el código de la Arena. La consecuencia práctica es una mejora marginal sobre los bout base: por ejemplo, en el seed 1 el resultado pasa de 169.71912 cm a 169.72512 cm (mejora de 0.000006 cm), mientras que la media de los cinco seeds es de 169.323611 cm. El repositorio no declara parámetros, arquitectura interna ni longitud de contexto, y su tamaño es de 0.0 GB.

El modelo se publica en formato ONNX, con licencia no declarada, y su único pipeline es `robotics`. Su interés para desarrolladores es limitado fuera del contexto concreto de la Microduck Arena: sirve como ejemplo de metodología de búsqueda de políticas por evaluación en simulador (MuJoCo) y de agregación por merge de modelos origen, pero no como un modelo base para aplicaciones generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada; se distribuye en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0.0 GB |
| Modelos base (merge) | 19 políticas (ver enlaces) |
| SHA-256 de la política | 44abdc884e3dbf82590d5175a99096c6594330021ac3f960c737daf1af2a7824 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red neuronal ni sobre el número de parámetros. El autor describe el modelo como un merge de 19 políticas base (`base_model_relation: merge`), que a su vez son políticas entrenadas mediante evaluación en el simulador de la Microduck Arena. No se proporcionan detalles sobre el proceso de entrenamiento original (algoritmo de RL, número de episodios, recompensas ni composición de datos), más allá de la descripción del procedimiento de búsqueda local sobre las trayectorias.

La innovación técnica descrita consiste en un procedimiento de búsqueda de acciones: para cada uno de los cinco combates (seeds), se parte del mejor bout publicado para ese seed y se modifican unas pocas acciones cerca del final del combate. El cambio se reproduce con el código de la Arena y se conserva únicamente si la puntuación mejora. Las primeras 26 acciones de cada bout no se modifican. Los resultados se verificaron con dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron los mismos cinco resultados y la misma traza, tal como se recoge en `x86-replay-receipt.json`.

## Capacidades

- Control de políticas en simulación robótica para la prueba Tug of War de la Microduck Arena.
- Generación de acciones secuenciales de control (primeras 26 acciones heredadas sin cambios; resto de la trayectoria heredada o ajustada por la búsqueda).
- Capacidad de ser agregado por merge con otras políticas de la familia microduck.
- Ejecución reproducible mediante ONNX Runtime.
- Capacidades de visión, lenguaje, tool calling, agentes o multilingüismo: no disponibles, al ser un modelo de robótica distinto de un LLM.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo sirve como entrada competidora en la prueba Tug of War, con resultados verificables por seeds (169.71912, 169.23399, 168.93792, 169.47523 y 169.25179 cm).
- Reproducción de experimentos de búsqueda local de acciones: dado que el autor documenta el procedimiento (modificación de las últimas acciones, evaluación en el código de la Arena), el modelo puede usarse como caso de estudio de optimización iterativa de trayectorias.
- Comparativa de políticas por merge: permite evaluar el efecto de combinar 19 políticas base y medir la ganancia obtenida (en concreto, 0.101483 cm en el seed 2).
- Verificación de reproducibilidad en entornos de simulación: la ficha incluye la semilla, el SHA-256 de la política y los resultados de dos procesos independientes en MuJoCo 3.10.0, lo que permite replicar la validación en un entorno controlado.
- Estudio de técnicas de agregación de modelos (merge) en el ámbito de la robótica simulada, comparando el rendimiento medio (169.323611 cm) frente a las políticas base.
- Referencia metodológica para investigadores que quieran aplicar búsqueda local sobre trayectorias preexistentes en entornos de evaluación deterministas.

## Benchmarks y rendimiento

Los resultados publicados corresponden exclusivamente a la puntuación en la prueba Tug of War de la Microduck Arena, medida en centímetros.

| Rating bout | Resultado (cm) | Origen del mejor bout base | Mejora añadida por la búsqueda |
|---|---|---|---|
| Seed 1 | 169.71912 | alinalabaz `tug-rating-v123` (169.71912) | 0.000006 |
| Seed 2 | 169.23399 | alinalabaz `tug-rating-v66` (169.13251) | 0.101483 |
| Seed 3 | 168.93792 | jrubiosainz `tug-r613-89c70ab5` (168.93792) | sin cambios |
| Seed 4 | 169.47523 | alinalabaz `tug-rating-v123` (169.47523) | sin cambios |
| Seed 5 | 169.25179 | jrubiosainz `tug-r770-ddd65b00` (169.25179) | sin cambios |

| Metrica agregada | Valor |
|---|---|
| Media de los cinco bouts | 169.323611 cm |
| Bouts no de rating (cups) | Ejecutados por la red de `microduck-tug-cup8-a66-g66-centre` |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no declara parámetros de la red).
- GPU recomendadas: no disponibles; las pruebas documentadas se ejecutaron en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin GPU especificada.
- Compatibilidad con GPU de consumo: no disponible; por el tipo de modelo (política de robótica en ONNX, repositorio de 0.0 GB), es esperable que quepa en CPU y GPU consumer, pero el autor no lo confirma.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) dentro del código de la Microduck Arena; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media Tug of War) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r773-44abdc88` | no disponible | no disponible | 169.323611 cm | no disponible | Hugging Face (repo de 0.0 GB) |
| `alinalabaz/microduck-tug-rating-v123` | no disponible | no disponible | 169.71912 cm en seed 1; 169.47523 cm en seed 4 (mejor bout base referenciado para seeds 1 y 4) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | no disponible | no disponible | 169.13251 cm en seed 2 (mejor bout base referenciado) | no declarada | Hugging Face |
| `jrubiosainz/microduck-tug-r613-89c70ab5` | no disponible | no disponible | 168.93792 cm en seed 3 (mejor bout base referenciado) | no declarada | Hugging Face |
| `jrubiosainz/microduck-tug-r770-ddd65b00` | no disponible | no disponible | 169.25179 cm en seed 5 (mejor bout base referenciado) | no declarada | Hugging Face |

No se dispone de datos comparativos de arquitectura, parámetros o contexto para ninguno de los modelos listados.

## Limitaciones y advertencias

- Uso restringido: el propio autor indica explícitamente que el modelo es "Simulation only" y que no es un controlador para un robot real.
- Licencia no disponible: el modelo no declara licencia. El autor advierte que las fuentes base distintas de alexhegit (Apache-2.0) no declaran licencia, que no se han relicenciado y que no se ha pedido permiso previo a sus autores; si algún autor presenta una objeción, se remite a abrir una discusión en el repositorio. Esto puede afectar a cualquier uso comercial o redistribución.
- Mejoras marginales: en tres de los cinco seeds el resultado no cambia respecto al bout base, y en el seed 1 la mejora es de 0.000006 cm, por lo que la ganancia sobre las políticas base es muy limitada.
- Dependencia del código de la Arena: el modelo está diseñado y validado para ejecutarse en el entorno de la Microduck Arena (versiones concretas de numpy, MuJoCo y ONNX Runtime citadas), por lo que cambios en esas dependencias podrían romper la reproducibilidad.
- Riesgo de alucinación: no aplicable a modelos generativos, pero conviene tener en cuenta que el modelo no generaliza fuera del dominio del simulador.
- Sin datos de sesgos, idiomas ni contexto: la ficha del repositorio no proporciona esta información, por lo que no es posible evaluar su comportamiento fuera del benchmark.
- Fecha de publicación reciente (2026-12-28) y sin descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r773-44abdc88
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base `jrubiosainz/microduck-tug-r613-89c70ab5`: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Modelo base `jrubiosainz/microduck-tug-r770-ddd65b00`: https://huggingface.co/jrubiosainz/microduck-tug-r770-ddd65b00
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-cup8`: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm` (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Modelo base `DenRakEiw/microduck-git-pull-force-v16-169004`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base `DenRakEiw/microduck-git-pull-force-v17-169005`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Modelo base `alinalabaz/microduck-tug-rating-v20`: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Modelo base `alinalabaz/microduck-tug-rating-v21`: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Modelo base `alinalabaz/microduck-tug-rating-v22`: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Modelo base `alinalabaz/microduck-tug-rating-v19`: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Modelo base `alinalabaz/microduck-tug-rating-v7`: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Modelo base `DenRakEiw/microduck-git-pull-force-rating-v2-169002`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
