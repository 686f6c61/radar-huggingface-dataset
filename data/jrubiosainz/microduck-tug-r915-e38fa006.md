# jrubiosainz/microduck-tug-r915-e38fa006

## Resumen

`jrubiosainz/microduck-tug-r915-e38fa006` es una política neuronal para el modo Tug of War de la Microduck Arena, un espacio de competición de robótica simulada alojado en Hugging Face Spaces y mantenido por Pollen Robotics. El modelo no es un LLM ni un sistema de propósito general: es un controlador entrenado para una tarea concreta de locomoción en simulación (tirar de una cuerda en MuJoCo) y se publica como entrada de una competición, no como controlador de un robot real.

Lo desarrolla el usuario `jrubiosainz` y se distribuye en formato ONNX dentro de la librería `microduck`. Su interés radica en que es un ejemplo de "remix" de políticas: fusiona y afina el trabajo de una cadena de autores anteriores (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck) y luego aplica una búsqueda propia sobre los últimos pasos de cada episodio para mejorar la distancia recorrida. El autor documenta un identificador SHA-256 de la política y una verificación de reproducibilidad en dos procesos Linux x86_64 independientes.

El modelo reporta una distancia media de 169,641771 cm en los cinco bouts de rating de la Arena, con mejoras propias que van desde 0,000018 cm hasta 0,831783 cm según el seed. No es relevante por sus capacidades lingüísticas —no las tiene— sino como caso de estudio de ensamblaje iterativo de políticas, evaluación reproducible y licenciamiento encadenado en un espacio comunitario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no disponible); exportada a ONNX |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; cada bout se juega con una secuencia fija de acciones (al menos 95 valores de acción modificados en el seed 5) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (política de control robótico) |
| Licencia | No disponible; el autor indica que las fuentes no declaran licencia, salvo alexhegit (Apache-2.0), y que no se relicencia trabajo ajeno |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Identificador SHA-256 de la política | `e38fa0068c5bc7d7bce04207c812b40a98d656423e812792db6f51806d588bde` |
| Tamaño del repositorio | 0,0 GB (según la ficha de HF) |
| Fecha de creación | 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura interna no está documentada en la ficha; el modelo se publica como política ONNX adaptable a la librería `microduck` y al entorno de la Microduck Arena. El proceso de construcción es explícitamente de fusión y refinamiento: parte de veinte revisiones base (`base_model_relation: merge`) que abarcan trabajos de alinalabaz (`tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v116`, `v123`, `v136`, `v139`, `tug-cup8`), DenRakEiw (`git-pull-force-rating-v2-169002`, `git-pull-force-v16-169004`, `git-pull-force-v17-169005`, `songkran-duck-tug14`), jrubiosainz (`tug-cup8-a66-g66-centre`, `tug-cup7-rocm-2c9884b2`, `tug-cup7-rocm-acf0caaa`), rumezhak (`tug-cup7-tug14-search-own`) y alexhegit (`tug-rocm`).

Sobre esa base, el autor aplica una búsqueda propia que "cambia unas pocas acciones cerca del final de un bout, las reproduce con el código de la Arena y conserva el cambio cuando mejora la puntuación". Los primeros 26 pasos de acción de cada bout quedan intactos. En el seed 5 el resultado no cambia de puntuación pero se ajustan 95 valores de acción. Todos los bouts que no son de rating (es decir, los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`.

No se especifican datos de entrenamiento (tokens, datasets, refuerzo o DPO); el modelo se ha obtenido por fusión de revisiones y ajuste de acciones guiado por evaluación en el simulador.

## Capacidades

- Control de políticas para la tarea de Tug of War en la Microduck Arena (simulación MuJoCo).
- Ejecución como política ONNX en ONNX Runtime 1.24.4 (entorno documentado: numpy 2.4.1, MuJoCo 3.10.0, runner 5 de la Arena, Linux x86_64).
- Rejuego determinista: el autor verificó que dos procesos separados producen los mismos cinco resultados y la misma traza.
- Optimización por búsqueda post-entrenamiento sobre los últimos pasos de acción de cada episodio.
- Sin capacidades de generación de texto, razonamiento lingüístico, visión, tool calling, agentes, matemáticas ni multilingüismo: la ficha no las declara.

## Casos de uso

- Entrada de competición en la Microduck Arena: la política se carga en el espacio de Pollen Robotics para disputar los bouts de Tug of War y compararse con otras políticas comunitarias.
- Investigación sobre fusión de políticas: sirve como ejemplo reproducible de cómo combinar veinte revisiones base y refinar acciones finales para mejorar una métrica concreta.
- Reproducibilidad de resultados en simulación: el identificador SHA-256 y la verificación en dos procesos permiten auditar que un resultado de la Arena corresponde exactamente a esta política.
- Benchmarking de técnicas de "search over actions": el método de rejugar bout con cambios y conservar solo si sube la puntuación es aplicable a otras políticas de la misma familia.
- Análisis de licenciamiento encadenado: permite estudiar cómo se documentan y agregan licencias (Apache-2.0 de alexhegit más fuentes sin licencia declarada) en un modelo derivado comunitario.
- Estudio comparativo de semillas: con resultados como 169,71931 cm (seed 1), 169,23400 cm (seed 2), 169,62749 cm (seed 3), 170,30633 cm (seed 4) y 169,32173 cm (seed 5), la política sirve para analizar la varianza entre seeds en una misma tarea de control.

## Benchmarks y rendimiento

No hay benchmarks generales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a una política robótica. El autor sí publica los resultados de los cinco bouts de rating:

| Bajo | Distancia (cm) | Fuente base | Mejora propia |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Seed 3 | 169,62749 | alinalabaz `tug-rating-v139` (169,62747 cm) | +0,000018 cm |
| Seed 4 | 170,30633 | alinalabaz `tug-rating-v116` (169,47455 cm) | +0,831783 cm |
| Seed 5 | 169,32173 | alinalabaz `tug-rating-v136` (169,32173 cm) | Misma puntuación; 95 valores de acción ajustados |

Media de los cinco bouts: 169,641771 cm. Los resultados se obtienen replays con el código de la Arena sobre runner 5 de Pollen Robotics (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, Linux x86_64).

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB según Hugging Face y la política es ONNX de tamaño no declarado; en la práctica, una política de este tipo suele ejecutarse en CPU, pero no hay cifra oficial.
- GPU recomendadas: no disponibles. El autor verificó la inferencia en Linux x86_64 sin especificar acelerador.
- Encaje en GPU de consumo: no confirmado; los bouts se validaron en CPU con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- Opciones de despliegue: ONNX Runtime (versión documentada 1.24.4) dentro del entorno de la Microduck Arena; la librería `microduck` es la indicada en Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Distancia / resultado | Estado |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | Base, seed 1 | 169,71912 cm | Público; licencia no declarada |
| `alinalabaz/microduck-tug-rating-v66` | Base, seed 2 | 169,13251 cm | Público; licencia no declarada |
| `alinalabaz/microduck-tug-rating-v139` | Base, seed 3 | 169,62747 cm | Público; licencia no declarada |
| `alinalabaz/microduck-tug-rating-v116` | Base, seed 4 | 169,47455 cm | Público; licencia no declarada |
| `alinalabaz/microduck-tug-rating-v136` | Base, seed 5 | 169,32173 cm | Público; licencia no declarada |
| `jrubiosainz/microduck-tug-r915-e38fa006` | Este modelo | Media 169,641771 cm | Público; licencia no declarada |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Ancestro de cup | No disponible | Público |
| `DenRakEiw/microduck-songkran-duck-tug14` | Ancestro de cup | No disponible | Público |
| `alexhegit/microduck-tug-rocm` | Ancestro | No disponible | Apache-2.0 |

La comparativa relevante es con las revisiones base: el modelo supera ligeramente a `v123` en el seed 1 (+0,000197 cm), a `v66` en el seed 2 (+0,101489 cm), a `v139` en el seed 3 (+0,000018 cm), a `v116` en el seed 4 (+0,831783 cm) y empata con `v136` en el seed 5.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only", "no es un controlador para un robot real".
- Es una entrada de competición; su rendimiento solo está medido en el entorno de la Arena (runner 5, dependencias fijadas). Fuera de ese entorno no hay garantías.
- Las mejoras sobre las bases son muy pequeñas en varios seeds (0,000018 cm y 0,000197 cm), lo que sugiere que la contribución propia es marginal en esos casos.
- Licencia no disponible: las fuentes declaran mayoritariamente que no tienen licencia, salvo alexhegit (Apache-2.0). El autor indica que no relicencia trabajo ajeno y que no pidió permiso previo; la reutilización comercial de la política no está aclarada y queda pendiente de la reclamación de los autores originales.
- No hay datos de sesgos, alucinación, idiomas, contexto ni cuantización porque el modelo no es lingüístico.
- El repositorio pesa 0,0 GB en HF y el autor incluye un fichero `NOTICE` con las revisiones exactas de cada fuente; sin ese fichero no se puede reconstruir la cadena de autoría.
- No es un MoE ni un LLM; cualquier comparación con modelos de lenguaje o de visión es inadecuada.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r915-e38fa006
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Bases de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v139, https://huggingface.co/alinalabaz/microduck-tug-rating-v116, https://huggingface.co/alinalabaz/microduck-tug-rating-v136
- Bases de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros de evidencia citados en la model card: `x86-replay-receipt.json`, `NOTICE` (disponibles en el repositorio, no se proporciona URL directa)
