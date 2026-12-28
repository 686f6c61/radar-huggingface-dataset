# jrubiosainz/microduck-tug-r891-122c9441

## Resumen

`jrubiosainz/microduck-tug-r891-122c9441` es una política neuronal para la modalidad Tug of War de la Microduck Arena, una competición de robótica simulada impulsada por MuJoCo en la que dos agentes compiten por arrastrar un objeto. Lo publica el usuario de Hugging Face jrubiosainz y se distribuye como un modelo de la librería `microduck` con pesos en formato ONNX, etiquetado con el pipeline `robotics`.

Técnicamente es un modelo de mezcla (merge) construido a partir de veinte políticas publicadas previamente por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre las que se aplica una búsqueda local que ajusta unas pocas acciones al final de cada asalto de rating. El resultado son cinco asaltos de rating con una media de 169,639452 cm, que según la model card superan ligeramente a las políticas de origen en cuatro de los cinco casos.

Su relevancia es acotada: no es un modelo de propósito general ni un controlador para robots reales, sino una entrada de competición con evidencia de reproducibilidad (dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produjeron los mismos resultados y la misma traza). La model card advierte explícitamente de que es solo para simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para la tarea Tug of War de Microduck Arena; pesos en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en ONNX) |
| Idiomas soportados | no disponibles (el modelo no procesa lenguaje) |
| Licencia | no disponible (la model card declara que las fuentes no especifican licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

Otros metadatos del repositorio: ID `jrubiosainz/microduck-tug-r891-122c9441`, autor jrubiosainz, pipeline `robotics`, librería `microduck`, tamaño del repositorio 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-28. SHA-256 de la política: `122c94411b951d5c13c030793519e5a4e57c1ee05b3cbfbcf906a4d199dd6990`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: solo indica que se trata de una política neuronal en ONNX que consume el estado de la simulación y produce acciones discretas o continuas (la card habla de «valores de acción») ejecutadas sobre el código de la Arena. No se documentan capas, tamaño del espacio de observación, ni el formato exacto de las acciones.

El proceso de obtención es una mezcla de políticas seguida de búsqueda local. La relación declarada con los modelos base es `merge`, y los veinte modelos listados incluyen `microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v123`, `v136` y `v137` de alinalabaz; `microduck-git-pull-force-rating-v2-169002`, `v16-169004` y `v17-169005` de DenRakEiw; `microduck-songkran-duck-tug14`; `microduck-tug-cup8`; varias variantes ROCm de jrubiosainz; `microduck-tug-cup7-tug14-search-own` de rumezhak; y `microduck-tug-rocm` de alexhegit. Cada asalto de rating parte de la mejor política publicada para esa semilla y el buscador ajusta unos pocos valores de acción cerca del final del asalto, replicando el resultado con el código de la Arena y conservando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada asalto no se tocan. El resto de asaltos, incluidos todos los de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own`, a su vez derivada de `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

## Capacidades

- Control de políticas para la modalidad Tug of War de la Microduck Arena en simulación MuJoCo.
- Generación de acciones por episodio, con resultados medidos en centímetros de arrastre.
- Mejora local de asaltos de rating existentes mediante búsqueda sobre valores de acción.
- Reproducibilidad verificada en dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Inclusión de evidencia de partida (`x86-replay-receipt.json`) y fichero `NOTICE` con la revisión exacta de cada fuente.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo sirve como referencia de puntuación (media de 169,639452 cm en cinco semillas) para calibrar nuevas políticas de la comunidad.
- Reproducción de resultados de investigación en robótica simulada: los receipts y la doble ejecución permiten verificar que una mejora de 0,101489 cm en la semilla 2 es reproducible y no ruido de entorno.
- Línea base para búsqueda local de acciones: el método descrito (ajustar solo valores de acción cercanos al final del episodio y conservar los cambios que mejoran) es reutilizable como técnica de optimización de bajo coste sobre políticas ya entrenadas.
- Análisis de sensibilidad de políticas de arrastre: las diferencias por semilla (de 169,23400 a 170,29476 cm) permiten estudiar la varianza de la tarea Tug of War entre inicializaciones.
- Estudio de trayectorias de mezcla de modelos: la relación `merge` con veinte políticas base documenta un caso de combinación de pesos de distintos autores y de su efecto medido.
- Integración en pipelines de inferencia ONNX: al publicarse en ONNX Runtime, la política puede cargarse en un runner ligero para lanzar asaltos de Arena en entornos de CI x86_64.
- Docencia sobre metodología en robótica simulada: el ejemplo ilustra cómo documentar procedencia, créditos y licencias en modelos derivados de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica publicada es la puntuación de asaltos de rating en centímetros:

| Asalto de rating | Puntuación (cm) | Punto de partida | Ganancia aportada por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `tug-rating-v123` de alinalabaz (169,71912 cm) | 0,000197 cm |
| Seed 2 | 169,23400 | `tug-rating-v66` de alinalabaz (169,13251 cm) | 0,101489 cm |
| Seed 3 | 169,62746 | `tug-rating-v137` de alinalabaz (169,62739 cm) | 0,000077 cm |
| Seed 4 | 170,29476 | `tug-r861-003fe17a` de jrubiosainz (170,29476 cm) | sin cambios |
| Seed 5 | 169,32173 | `tug-rating-v136` de alinalabaz (169,32173 cm) | misma puntuación, 5 valores de acción ajustados |
| Media | 169,639452 | — | — |

## Requisitos de hardware

- No se publica VRAM estimada ni tamaño de parámetros, por lo que el requisito de memoria no puede calcularse a partir de la información disponible; el repositorio ocupa 0,0 GB.
- El entorno de inferencia declarado es CPU: los resultados se reprodujeron en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- No hay GPU recomendadas ni confirmación de soporte en tarjetas concretas (A100, H100, RTX 4090, etc.); la existencia de variantes base etiquetadas «rocm» indica trabajo previo de la comunidad con ese backend, pero no se especifica para esta política.
- Opciones de despliegue: ONNX Runtime sobre Python con MuJoCo para la simulación; el código de la Arena actúa como runner.
- No se informan latencias ni throughput. La única cota práctica es el requisito de reproducir asaltos completos en dos procesos independientes, lo que sugiere episodios de corta duración en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating | Origen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r891-122c9441` | Mezcla de 20 políticas + búsqueda local | Media 169,639452 cm en 5 asaltos; asaltos de copa con `tug-cup8-a66-g66-centre` | jrubiosainz | No disponible (fuentes sin licencia; alexhegit Apache-2.0) | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política de rating (modelo base) | 169,71912 cm en Seed 1 | alinalabaz | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating (modelo base) | 169,13251 cm en Seed 2 | alinalabaz | No declarada | Hugging Face |
| `jrubiosainz/microduck-tug-r861-003fe17a` | Política de rating (modelo base) | 170,29476 cm en Seed 4 | jrubiosainz | No declarada | Hugging Face |

Las diferencias entre estas entradas son mínimas en valor absoluto: la mayor ganancia documentada por la búsqueda es de 0,101489 cm sobre la semilla 2.

## Limitaciones y advertencias

- Solo simulación: la model card declara expresamente que no es un controlador para un robot real.
- Ámbito muy restringido: únicamente la modalidad Tug of War de la Microduck Arena; los asaltos de copa dependen de otra red (`tug-cup8-a66-g66-centre`) y no de esta política.
- Licencias sin resolver: las fuentes de las que deriva no declaran licencia; el autor indica que no relicencia el trabajo ajeno (Hugging Face Terms of Service, «Your Content») y que no pidió permiso a los autores antes de publicar. Se pide abrir una discusión si algún autor objeta.
- Riesgo de sobreajuste a la métrica y al código de la Arena: las mejoras de 0,000077 cm y 0,000197 cm están en el orden del ruido de medida y podrían no generalizar a cambios en la simulación.
- Trazabilidad limitada de la mezcla: la contribución individual de cada una de las veinte políticas base no se documenta en la model card.
- Sin especificaciones de arquitectura, parámetros ni contexto, lo que impide estimar coste computacional a priori.
- Uso comercial sin aclarar: al no haber licencia declarada, no puede asumirse permiso de explotación comercial.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes, por lo que la validación comunitaria de esta entrada es nula en el momento de la consulta.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r891-122c9441)
- [Microduck Arena (Space de Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- Modelos base citados: [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre), [alinalabaz/microduck-tug-rating-v123](https://huggingface.co/alinalabaz/microduck-tug-rating-v123), [alinalabaz/microduck-tug-rating-v66](https://huggingface.co/alinalabaz/microduck-tug-rating-v66), [alinalabaz/microduck-tug-rating-v137](https://huggingface.co/alinalabaz/microduck-tug-rating-v137), [alinalabaz/microduck-tug-rating-v136](https://huggingface.co/alinalabaz/microduck-tug-rating-v136), [jrubiosainz/microduck-tug-r861-003fe17a](https://huggingface.co/jrubiosainz/microduck-tug-r861-003fe17a), [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own), [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14), [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
- Ficheros de evidencia en el repositorio: `NOTICE`, `x86-replay-receipt.json`
