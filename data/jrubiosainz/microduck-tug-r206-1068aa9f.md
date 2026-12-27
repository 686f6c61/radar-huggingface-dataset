# jrubiosainz/microduck-tug-r206-1068aa9f

## Resumen

`microduck-tug-r206-1068aa9f` es una política neuronal en formato ONNX desarrollada por el usuario de Hugging Face `jrubiosainz` para la competición "Tug of War" de la Microduck Arena, un entorno de simulación robótica con MuJoCo construido sobre la librería `microduck` de Pollen Robotics. No es un modelo de lenguaje: es un controlador de política que decide las acciones de un robot simulado en una tarea de arrastre ("tug"), y el autor advierte explícitamente de que se trata de una entrada de simulación y no de un controlador para un robot real.

El modelo es un remix construido mediante fusión (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (DenRakEiw, alinalabaz, rumezhak, alexhegit y jrubiosainz). Sobre la política base de su propio `microduck-tug-cup8-a66-g66-centre`, el autor aplica una búsqueda local que modifica unas pocas acciones al final de cada "bout" y conserva el cambio solo si mejora la puntuación al reproducirlo con el código de la Arena. El resultado son cinco bouts de rating con una media de 169,009867 cm.

Su relevancia es acotada pero concreta: es un ejemplo de optimización incremental reproducible (con traza y SHA-256 de la política verificados en dos procesos Linux independientes) en un entorno de arena competitiva de robótica simulada. La ficha no dispone de datos de arquitectura de red, parámetros ni licencia clara para uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica simulada (MuJoCo); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (las fuentes declaran ausencia de licencia; solo alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria / pipeline | `microduck` / `robotics` |
| SHA-256 de la política | `1068aa9fda90e81c938e1f6d20c5da15d114eeb1546f2b7dbddd84925a844835` |
| Tamano del repositorio | 0.0 GB (según Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la red neuronal (capas, dimensiones, función de activación ni número de parámetros). Lo que sí se documenta es el procedimiento de construcción: el modelo parte de políticas publicadas en la Microduck Arena y se obtiene por fusión de veinte modelos base, entre ellos `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `DenRakEiw/microduck-git-pull-force-v17zn-169009`, `alinalabaz/microduck-tug-rating-v49` y `rumezhak/microduck-tug-cup7-tug14-search-own`.

El entrenamiento adicional consiste en una búsqueda local por bout: cada bout de rating parte del mejor bout publicado para esa semilla y se aplica una búsqueda que altera unas pocas acciones cerca del final del episodio. El cambio se acepta únicamente si, al reproducirlo con el código propio de la Arena, la puntuación aumenta. Las primeras 26 acciones de cada bout no se tocan. El autor reporta validación de reproducibilidad en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con resultados y traza idénticos.

## Capacidades

- Generación de acciones de control para un robot simulado en la tarea de arrastre ("tug") de la Microduck Arena.
- Ejecución de políticas en ONNX Runtime sobre MuJoCo (entorno de simulación).
- Reproducibilidad determinista verificada: misma traza y mismos cinco resultados en dos procesos independientes.
- Aportación cuantificada de la búsqueda propia por semilla: +0,000089 cm (semilla 1), sin cambios (semilla 2), +0,000495 cm (semilla 3), +0,000072 cm (semilla 4), +0,000006 cm (semilla 5).
- No soporta tool calling, ni agentes, ni capacidades multilingües, ni visión o audio: no es un modelo de lenguaje.

## Casos de uso

- Participación en la Microduck Arena Tug of War: la política se carga directamente en la Arena (Space de Pollen Robotics) para competir en los bouts de rating con las cinco semillas documentadas.
- Investigación sobre búsqueda local en políticas robóticas: el modelo sirve como caso reproducible de optimización por búsqueda de acciones al final de episodio con validación por replay.
- Estudio de fusiones de modelos en robótica: permite analizar cómo la combinación de veinte políticas base con `base_model_relation: merge` afecta al rendimiento en una tarea concreta.
- Benchmarking de infraestructura de simulación: la verificación en dos procesos Linux x86_64 con versiones concretas de numpy, MuJoCo y ONNX Runtime lo convierte en un test de determinismo de la pila de ejecución.
- Docencia en robótica simulada: sirve para ilustrar el ciclo completo de publicación, evaluación y mejora incremental de una política en una arena competitiva.
- Reproducción de resultados: la traza y el SHA-256 de la política permiten auditar y replicar los cinco bouts publicados.

## Benchmarks y rendimiento

El autor publica resultados de los bouts de rating en la Microduck Arena (unidad: centímetros). No son benchmarks estándar de LLM ni de visión.

| Bout | Resultado (cm) | Origen del bout | Aportación del autor |
|---|---|---|---|
| Seed 1 | 169,07114 | DenRakEiw `git-pull-force-v17zn-169009` (169,07105 cm) | +0,000089 cm |
| Seed 2 | 169,12695 | DenRakEiw `git-pull-force-v17zp-169009` (169,12695 cm) | sin cambios |
| Seed 3 | 168,82381 | alinalabaz `tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,46942 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000072 cm |
| Seed 5 | 168,55801 | alinalabaz `tug-rating-v49` (168,55801 cm) | +0,000006 cm |
| Media | 169,009867 | — | — |

No hay resultados de MMLU, HumanEval, GSM8K ni equivalentes, ya que no es un modelo de lenguaje. Tampoco se han publicado mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB según Hugging Face y la política se distribuye en ONNX, pero el tamaño real del grafo no se detalla.
- GPU recomendadas: no disponibles en la información del autor.
- Compatibilidad con GPU de consumo: no confirmada; el autor solo documenta ejecución en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en el runner de la Arena.
- Opciones de despliegue: ONNX Runtime sobre MuJoCo dentro del entorno `microduck`; el Space `pollen-robotics/microduck-arena` soporta la ejecución de la política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Política | Media de rating (cm) | Relación con este modelo | Licencia |
|---|---|---|---|
| `microduck-tug-r206-1068aa9f` | 169,009867 | Esta ficha (bouts de rating con búsqueda local) | no disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | Política usada para el resto de bouts (cup) | no disponible |
| `alinalabaz/microduck-tug-rating-v49` | 168,55801 (semilla 5) | Fuente del bout de la semilla 5 | no disponible |
| `alinalabaz/microduck-tug-rating-v23` | 168,82331 (semilla 3) | Fuente del bout de la semilla 3 | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17zn-169009` | 169,07105 (semilla 1) | Fuente del bout de la semilla 1 | no disponible |
| `alexhegit/microduck-tug-rocm` | no disponible | Uno de los veinte modelos base | Apache-2.0 |

La comparación se limita a las métricas de arena publicadas por el autor; no hay datos de arquitectura ni parámetros de ninguno de los modelos.

## Limitaciones y advertencias

- Simulación únicamente: el autor declara explícitamente que no es un controlador para un robot real.
- Licencias: solo el trabajo de alexhegit es Apache-2.0; el resto de fuentes no declara licencia y el autor indica que no las ha relicenciado y que no pidió permiso a los autores antes de publicar esta entrada.
- Repositorio sin descargas ni likes, con tamaño reportado de 0.0 GB: no hay datos de uso en producción.
- Mejora marginal muy pequeña sobre los bouts de origen (del orden de 0,000006 a 0,000495 cm) y nula en la semilla 2.
- Solo se han publicado resultados para cinco semillas de rating; el comportamiento fuera de esas condiciones no está documentado.
- Riesgo de alucinación no aplicable: no es un modelo generativo de lenguaje ni de visión.
- No se documentan sesgos, limitaciones de idioma ni restricciones de contexto al no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r206-1068aa9f
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base para bouts de cup: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (DenRakEiw, semilla 1): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009
- Modelo base (DenRakEiw, semilla 2): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- Modelo base (DenRakEiw, semilla 4): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base (alinalabaz, semilla 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base (alinalabaz, semilla 5): https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Modelo base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
