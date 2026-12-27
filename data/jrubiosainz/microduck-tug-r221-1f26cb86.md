# jrubiosainz/microduck-tug-r221-1f26cb86

## Resumen
`microduck-tug-r221-1f26cb86` es una política de control entrenada por el usuario de Hugging Face `jrubiosainz` para la prueba de Tug-of-War de la Microduck Arena, un entorno de simulación robótica publicado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal de política (etiqueta `microduck-policy`, pipeline `robotics`) exportada en formato ONNX que produce acciones de control para el robot simulado Microduck durante los combates de tira y afloja.

Técnicamente es un modelo de fusión (`base_model_relation: merge`) que combina veinte revisiones previas de otros autores —entre ellas las series `git-pull-force` de DenRakEiw, `tug-rating` y `tug-cup8` de alinalabaz, `tug-cup7-tug14-search-own` de rumezhak, `songkran-duck-tug14` de DenRakEiw y `tug-rocm` de alexhegit— y sobre esa base aplica una búsqueda propia que modifica unas pocas acciones al final de cada combate. El resultado son cinco combates de evaluación (rating bouts) con distancias registradas entre 168,55801 cm y 169,46943 cm, con una media de 169,009928 cm.

Su relevancia es acotada pero clara: se trata de un artefacto de investigación para la arena de simulación, con trazabilidad verificada mediante hash SHA-256 de la política (`1f26cb86...6b0a247e`) y un recibo de réplica reproducible en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. El propio autor advierte de forma explícita que es solo simulación y que no constituye un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica simulada; arquitectura interna no disponible (se exporta como grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de la política no documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes de terceros no declaran licencia; el trabajo de alexhegit es Apache-2.0 y su texto se incluye en `NOTICE`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna de la red (capas, dimensión de embeddings, número de parámetros ni función de observación). Lo que sí documenta es el proceso de construcción: un modelo base fusionado a partir de veinte revisiones de políticas publicadas por distintos autores en el seno de la Microduck Arena, con relaciones `base_model` y `base_model:merge` explícitas para cada una.

Sobre esa fusión se aplica un procedimiento de búsqueda propio: cada combate de evaluación parte del mejor combate publicado para su semilla y la búsqueda del autor modifica unas pocas acciones cerca del final del combate, que se reproduce con el código de la Arena y se conserva únicamente si la distancia final mejora. Las primeras 26 acciones de cada combate no se tocan. Las ganancias obtenidas son muy pequeñas y están cuantificadas: 0,000381 cm en la semilla 1, 0,000495 cm en la semilla 3, 0,000083 cm en la semilla 4 y 0,000006 cm en la semilla 5; la semilla 2 no modificada (169,12695 cm). El resto de combates, incluidos todos los de copa, se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio.

La verificación de reproducibilidad se realizó con dos procesos separados en Linux x86_64 sobre el runner 5 de la Arena, obteniendo los mismos cinco resultados y la misma traza (recibo `x86-replay-receipt.json`).

## Capacidades
- Generación de acciones de control (política) para el robot Microduck en el entorno simulado de la Microduck Arena.
- Ejecución de la tarea concreta de Tug-of-War (tira y afloja) en modo simulación.
- Compatibilidad con ONNX Runtime 1.24.4 y con el stack de simulación de la Arena (MuJoCo 3.10.0, numpy 2.4.1).
- Reproducibilidad determinista verificada: mismos resultados y misma traza en dos procesos independientes.
- Soporte de tool calling / function calling: no aplica; no es un modelo de lenguaje.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ninguna declarada más allá de la política de control en sí; no hay modo thinking, visión ni audio.

## Casos de uso
- Experimentación en la Microduck Arena: puede sustituir a la política vehículo en combates de Tug-of-War del espacio de la Arena para medir distancias resultantes en las cinco semillas de evaluación.
- Investigación sobre búsqueda local en políticas robóticas: sirve como ejemplo reproducible de una metodología de búsqueda que edita acciones al final de un episodio y valida la mejora reproduciendo el combate con el código oficial de la Arena.
- Benchmark de fusiones de modelos: los combates de referencia con distancias explícitas (168,55801 a 169,46943 cm) permiten comparar futuras fusiones de las mismas políticas base con una métrica objetiva.
- Validación de pipelines de inferencia ONNX: el modelo permite comprobar el funcionamiento de un pipeline de ONNX Runtime 1.24.4 con MuJoCo 3.10.0 en Linux x86_64 antes de desplegar políticas más grandes.
- Reproducción y auditoría de resultados: el hash SHA-256 de la política y el recibo `x86-replay-receipt.json` permiten a terceros verificar que un resultado de la Arena corresponde exactamente a este artefacto.
- Trazabilidad de créditos en cadenas de fusiones: el fichero `NOTICE` con la revisión exacta de cada fuente y la licencia Apache-2.0 incluida de alexhegit lo convierten en un caso práctico de gestión de atribución en modelos derivados.

## Benchmarks y rendimiento
Los únicos datos de rendimiento publicados son las distancias de los cinco combates de evaluación (rating bouts) del entorno de la Arena:

| Combate | Distancia (cm) | Fuente de partida | Aportación de la búsqueda propia |
|---|---|---|---|
| Semilla 1 | 169,07143 | `DenRakEiw/git-pull-force-v17zn-169009` (169,07105 cm) | +0,000381 cm |
| Semilla 2 | 169,12695 | `DenRakEiw/git-pull-force-v17zp-169009` (169,12695 cm) | sin cambios |
| Semilla 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Semilla 4 | 169,46943 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | +0,000083 cm |
| Semilla 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | +0,000006 cm |
| Media | 169,009928 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un modelo de lenguaje. No se dispone de comparaciones cuantitativas con otras revisiones de la Arena dentro de la información proporcionada, salvo las distancias de partida citadas para cada semilla.

## Requisitos de hardware
- VRAM estimada: no disponible; la model card no publica el tamaño de los pesos ni el número de parámetros. El tamaño del repositorio en Hugging Face figura como 0.0 GB.
- GPU recomendadas: no disponible; no se documentan requisitos ni pruebas en GPU concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante ONNX Runtime 1.24.4 dentro del entorno de la Microduck Arena (MuJoCo 3.10.0, numpy 2.4.1, Linux x86_64). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles.
- Nota de plataforma: la evidencia de réplica se obtuvo en Linux x86_64; la model card relaciona sus bases con un modelo de alexhegit de nombre `microduck-tug-rocm`, pero no se documenta el funcionamiento de esta revisión concreta sobre ROCm.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r221-1f26cb86` | Política (merge + búsqueda) | Media de 169,009928 cm en 5 semillas | no disponible | Hugging Face, ONNX |
| `DenRakEiw/microduck-git-pull-force-v17zn-169009` | Política | 169,07105 cm (semilla 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zp-169009` | Política | 169,12695 cm (semilla 2) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Política | 168,82331 cm (semilla 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política | 168,55801 cm (semilla 5) | no disponible | Hugging Face |

Los parámetros, la longitud de contexto y los benchmarks estándar no son aplicables ni están disponibles para estas políticas. Las diferencias entre la revisión `r221` y sus fuentes directas son pequeñas y están cuantificadas en la tabla de benchmarks.

## Limitaciones y advertencias
- Solo simulación: la model card indica expresamente que no es un controlador para un robot real. Su uso en hardware físico no está validado.
- Alcance muy restringido: la política está entrenada para la tarea de Tug-of-War de la Microduck Arena; fuera de ese entorno y de esa tarea su comportamiento no es predecible.
- Mejoras marginales: la búsqueda propia añade entre 0,000006 cm y 0,000495 cm por semilla, cantidades por debajo del milímetro; la utilidad práctica de la revisión sobre sus fuentes es mínima y debe interpretarse como un ejercicio metodológico.
- Trazabilidad de licencias incompleta: la mayoría de las fuentes de las que deriva no declaran licencia y el autor no las relicencia; recomienda abrir una discusión en el repositorio si algún autor objeta. Solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye en `NOTICE`.
- Licencia propia no declarada: el repositorio no especifica licencia para esta revisión, por lo que el uso comercial queda sin autorización explícita.
- Cero tracción comunitaria: el registro de la búsqueda muestra 0 descargas y 0 likes, sin evidencia de uso o validación por terceros más allá de la réplica del propio autor.
- Datos incompletos: no se publican arquitectura, número de parámetros, requisitos de hardware ni latencia, lo que impide estimar costes de despliegue.
- Riesgo de alucinación: no aplica en el sentido de modelo generativo de texto, pero sí existe riesgo de que los resultados no se generalicen a semillas distintas de las cinco evaluadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r221-1f26cb86
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la familia de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política de DenRakEiw (semilla 1): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009
- Política de DenRakEiw (semilla 2): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- Política de DenRakEiw (semilla 4): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Política de alinalabaz (semilla 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Política de alinalabaz (semilla 5): https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Política de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
