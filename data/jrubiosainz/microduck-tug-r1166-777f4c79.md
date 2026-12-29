# jrubiosainz/microduck-tug-r1166-777f4c79

## Resumen

`microduck-tug-r1166-777f4c79` es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. El modelo lo publica el usuario de Hugging Face `jrubiosainz` y se distribuye en formato ONNX dentro del ecosistema `microduck` (pipeline `robotics`). No es un modelo de lenguaje: es una política de acción que, en cada paso de simulación, decide el movimiento del agente en el juego de tirar de la cuerda.

El repositorio es un "remix" construido mediante fusión (`base_model_relation: merge`) de veinte políticas publicadas por otros participantes de la arena (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). La contribución declarada es una búsqueda local que modifica unas pocas acciones al final de cada combate de rating y conserva el cambio solo si mejora la puntuación al reproducirlo con el código de la Arena. El resultado en los cinco combates de rating es una media de 169,724344 cm, con un máximo de 170,32661 cm.

Su relevancia es acotada pero clara para quien sigue la Microduck Arena: documenta una mejora reproducible y verificable (hash SHA-256 de la política y recibo de repetición en dos procesos Linux x86_64 independientes) sobre políticas previas, y muestra cómo se encadenan fusiones de políticas en un entorno competitivo de robótica simulada. El modelo es exclusivamente para simulación y no sirve como controlador de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica simulada; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el repositorio no declara licencia; las fuentes de terceros conservan la suya, y el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (biblioteca `microduck`) |
| Pipeline | robotics (Microduck Arena, Tug of War) |
| Relacion con modelos base | merge sobre 20 políticas |
| SHA-256 de la política | `777f4c7954fd4f236441089bddaaf710f6ebd554535afb86620316ba00758d62` |
| Tamano del repositorio | 0,0 GB |
| Entorno de ejecucion verificado | numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, dimensiones, función de activación ni objetivo de entrenamiento). Lo que sí se documenta es el proceso de construcción: el modelo es una fusión de veinte políticas previas de la arena, entre ellas `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v171`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v150`, `jrubiosainz/microduck-tug-r806-21fea38e`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` y `alexhegit/microduck-tug-rocm`, entre otras.

Sobre esa base, el autor aplica una búsqueda local que altera unas pocas acciones cerca del final de cada combate de rating, reproduce el combate con el código de la Arena y mantiene la modificación únicamente si la distancia final mejora. Las primeras 26 acciones de cada combate quedan intactas. Los combates fuera del rating (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez parte de `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste adicional del autor. No se documenta número de tokens, composición de datos, RLHF ni DPO, por lo que no son aplicables.

## Capacidades

- Generación de acciones de control en el entorno simulado Tug of War de la Microduck Arena.
- Ejecución de combates de rating y de copa con redes distintas según el tipo de combate.
- Reproducibilidad verificada: misma traza y mismos cinco resultados en dos procesos Linux x86_64 independientes.
- Integración con ONNX Runtime (1.24.4) sobre MuJoCo 3.10.0 y numpy 2.4.1.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Participación en la Microduck Arena: el modelo se envía como entrada al espacio `microduck-arena` para competir en la modalidad Tug of War, donde su política ejecuta las acciones del agente en cada paso de simulación.
- Reproducción de resultados de la arena: gracias al hash SHA-256 y al recibo `x86-replay-receipt.json`, un tercero puede ejecutar el mismo combate con las versiones fijadas de numpy, MuJoCo y ONNX Runtime y comprobar la distancia final.
- Línea base para búsqueda local de políticas: otros participantes pueden partir de este modelo y aplicar su propia búsqueda sobre las acciones finales de cada combate, comparando contra la media de 169,724344 cm.
- Estudio de fusiones de políticas: el repositorio documenta la cadena completa de veinte modelos base, lo que permite analizar cómo se propaga la mejora a través de fusiones sucesivas en un entorno competitivo.
- Validación de infraestructura de inferencia ONNX: sirve para comprobar que un pipeline de ONNX Runtime más MuJoCo produce resultados deterministas entre procesos y máquinas x86_64.
- Docencia sobre evaluación reproducible en robótica simulada: el caso ilustra cómo separar la contribución propia (0,000197 cm en el seed 1 y 0,014722 cm en el seed 4) de la heredada de las políticas base.

## Benchmarks y rendimiento

Resultados declarados en los cinco combates de rating (distancia en centímetros):

| Combate | Resultado (cm) | Origen | Contribución de esta búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` | sin cambios |
| Seed 3 | 170,02003 | `alinalabaz/tug-rating-v171` | sin cambios |
| Seed 4 | 170,32661 | `alinalabaz/tug-rating-v157` (170,31189 cm) | +0,014722 cm |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v150` | sin cambios |
| Media | 169,724344 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con políticas de otros autores más allá de las cifras de origen citadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se sirve en ONNX, pero no se publica el número de parámetros ni el tamaño del grafo.
- GPU recomendadas: no disponible. La verificación documentada se hizo en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0.
- Ejecución en GPU de consumo: no confirmada en la información disponible; el autor cita políticas base con sufijo `rocm`, lo que sugiere ejecución en GPU AMD en algunos eslabones de la cadena, pero no se detalla el hardware de esta política.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) con el entorno de simulación MuJoCo 3.10.0; la biblioteca `microduck` y el espacio `microduck-arena` de Pollen Robotics.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1166-777f4c79` | Fusión de 20 políticas + búsqueda local | Media 169,724344 cm | ONNX | no disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base (seed 1) | 169,71912 cm | no disponible | no disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política base (seed 4) | 170,31189 cm | no disponible | no disponible | Público en Hugging Face |
| `alinalababaz/microduck-tug-rating-v171` | Política base (seed 3) | 170,02003 cm | no disponible | no disponible | Público en Hugging Face |

La comparativa se limita a las cifras de origen citadas en la model card; no hay datos de parámetros, contexto ni arquitectura para el resto de políticas que permitan una comparación más profunda.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el propio autor indica que no es un controlador para un robot real y que solo está destinado a la Microduck Arena.
- La mejora aportada es pequeña (0,000197 cm en el seed 1 y 0,014722 cm en el seed 4) y las primeras 26 acciones de cada combate no se modifican; la ganancia depende de los combates concretos evaluados.
- Licencia no declarada en este repositorio; las fuentes de terceros conservan sus propias licencias, el trabajo de alexhegit es Apache-2.0 y el autor reconoce que no pidió permiso a los demás autores. Para uso comercial o redistribución hay que revisar el archivo `NOTICE` y las condiciones de cada modelo base.
- La reproducibilidad depende de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión podrían alterar los resultados.
- No hay información sobre sesgos, alucinación, idiomas ni contexto porque el modelo no es lingüístico.
- El autor pide que cualquier autor de los modelos base que se oponga abra una discusión en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1166-777f4c79
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (copa): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (seed 2): https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Modelo base (seed 1): https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base (seed 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v171
- Modelo base (seed 4): https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Modelo base (seed 5): https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Cadena de origen de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
