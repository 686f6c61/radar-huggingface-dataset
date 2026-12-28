# jrubiosainz/microduck-tug-r967-b7ba011a

## Resumen

`microduck-tug-r967-b7ba011a` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, dentro del ecosistema Microduck. Concretamente es una entrada para la competición Tug of War de la Microduck Arena, un entorno de simulación física (MuJoCo) donde varias políticas compiten por arrastrar un objeto. El modelo está etiquetado con el pipeline `robotics` y usa la librería `microduck`, y se distribuye como política en formato ONNX lista para su ejecución en el motor de la Arena.

Técnicamente no es un modelo de lenguaje, sino una política de control entrenada mediante fusión y búsqueda iterativa sobre políticas previas publicadas por la comunidad. La model card indica explícitamente que se trata de un "remix" que parte de los mejores resultados publicados por otros autores para cada semilla y añade una búsqueda propia que ajusta unas pocas acciones al final de cada combate. El resultado es una política que alcanza una media de 169,719751 cm en cinco combates de rating.

Su relevancia es acotada pero clara: ilustra el patrón de trabajo colaborativo y competitivo (merges de políticas, búsqueda local sobre acciones, verificación con replay determinista) que se está consolidando en entornos de benchmark robótico simulados. No obstante, el autor advierte de forma explícita que es solo para simulación y que no debe usarse como controlador de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para simulación robótica (red neuronal exportada a ONNX); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes declaran mayoritariamente ausencia de licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

Datos adicionales disponibles: SHA-256 de la política `b7ba011a39f027245ee3f20897a795565b86d09c7b4e538279044eccb25261c1`, tamaño del repositorio 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-28.

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna de la red (capas, número de parámetros, tipo de observación o de acción). Lo que sí se documenta es el procedimiento de construcción: la política es el resultado de un merge sobre una veintena de modelos base listados en las etiquetas `base_model` y `base_model_relation: merge`, procedentes de autores distintos (alinalabaz, DenRakEiw, rumezhak, alexhegit, jrubiosainz). Cada combate de rating parte del mejor combate publicado hasta la fecha para esa semilla y la búsqueda propia del autor modifica unas pocas acciones cerca del final del episodio.

El método de búsqueda descrito consiste en alterar un subconjunto de acciones finales, reproducir el episodio con el código propio de la Arena y conservar el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate quedan intactas. Los combates de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw.

La evidencia de reproducibilidad se documenta con dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, recogida en `x86-replay-receipt.json`. No se mencionan datos de entrenamiento en términos de tokens ni uso de RLHF o DPO.

## Capacidades

- Control de una política robótica simulada en el entorno Tug of War de la Microduck Arena.
- Ejecución en formato ONNX sobre ONNX Runtime, con reproducibilidad verificada en Linux x86_64.
- Comportamiento determinista verificado: dos procesos independientes producen la misma traza.
- Ajuste fino mediante búsqueda local de acciones al final del episodio.
- Resultados de rating documentados por semilla (ver tabla en la sección de benchmarks).
- Fusión de políticas procedentes de múltiples autores (merge de modelos base).
- No dispone de capacidad de generación de texto, visión, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Participación en la Microduck Arena Tug of War: la política está pensada para inscribirse como entrada en la competición y medirse en el ranking con las cinco semillas de rating documentadas.
- Investigación en fusión de políticas: sirve como referencia reproducible de un merge de veinte políticas base con evidencia de replay en dos procesos independientes.
- Experimentación con búsqueda local de acciones: el método descrito (modificar acciones finales, reproducir con el simulador oficial y conservar solo mejoras) es directamente replicable en otros entornos MuJoCo.
- Evaluación comparativa de políticas publicadas: los resultados por semilla (169,71931 / 169,23400 / 170,01628 / 170,30741 / 169,32176 cm) permiten comparar frente a otros autores de la Arena.
- Verificación de reproducibilidad de simuladores: el receipt `x86-replay-receipt.json` y las versiones exactas de numpy, MuJoCo y ONNX Runtime sirven como caso de estudio de determinismo en inferencia ONNX.
- Docencia sobre robótica simulada: ejemplo de cómo políticas comunitarias se combinan por merge en lugar de entrenarse desde cero.

## Benchmarks y rendimiento

Resultados documentados en la model card (combates de rating, métrica en centímetros):

| Semilla | Puntuación (cm) | Origen | Mejora aportada por esta versión |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Seed 3 | 170,01628 | `alinalabaz/tug-rating-v139` (169,62747 cm) | +0,388807 cm |
| Seed 4 | 170,30741 | `jrubiosainz/tug-r958-e057ca1f` (170,30741 cm) | sin cambios |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v145` (169,32176 cm) | misma puntuación, 25 valores de acción ajustados |

Media: 169,719751 cm.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje; la información disponible se limita a las puntuaciones de la Arena.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y se distribuye como política ONNX de pequeño tamaño, pero no se publica el número de parámetros ni la memoria necesaria.
- GPU recomendadas: no disponibles en la información proporcionada. La evidencia de ejecución se obtuvo en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar hardware.
- Ejecución en GPU de consumo: no confirmada explícitamente; por el tipo de política ONNX es plausible, pero no hay dato que lo respalde.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) sobre MuJoCo 3.10.0 y numpy 2.4.1, integrándose en el entorno de la Microduck Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r967-b7ba011a` | Política ONNX (merge + búsqueda) | Media 169,719751 | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Política base usada para Seed 1 | 169,71912 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v139` | Política base usada para Seed 3 | 169,62747 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r958-e057ca1f` | Política base usada para Seed 4 | 170,30741 | no disponible | Hugging Face |

Las alternativas comparables son las propias políticas base listadas por el autor, ya que todas pertenecen a la misma categoría (políticas Microduck para la Arena Tug of War). No hay datos de parámetros ni de otros benchmarks para comparar.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Simulation only" y "Not a controller for a real robot"; no debe transferirse a hardware físico.
- Es un remix construido sobre veinte políticas de otros autores; la mayor parte de las fuentes declara no tener licencia, y el autor indica que no relocaliza ese trabajo ni pidió permiso previo. Cualquier uso más allá de la Arena requiere revisar `NOTICE` y contactar con los autores originales.
- La licencia del propio modelo no está disponible, lo que impide determinar condiciones de uso comercial sin consultar al autor.
- La mejora sobre las políticas base es pequeña en la mayoría de semillas (0,000197 cm en Seed 1; sin cambios en Seed 4), lo que sugiere que el margen de mejora es marginal.
- La búsqueda modifica solo acciones finales y no toca las primeras 26 acciones, por lo que el comportamiento temprano del episodio depende íntegramente de las políticas base.
- No hay información sobre sesgos, robustez fuera de las cinco semillas de rating ni comportamiento en otros entornos.
- El repositorio ocupa 0,0 GB con 0 descargas y 0 likes; no hay evidencia externa de uso más allá de la documentada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r967-b7ba011a
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base destacada: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Política base Seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r958-e057ca1f
- Repositorio de referencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
