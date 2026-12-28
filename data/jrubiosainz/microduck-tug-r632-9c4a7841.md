# jrubiosainz/microduck-tug-r632-9c4a7841

## Resumen

`jrubiosainz/microduck-tug-r632-9c4a7841` es una política neural de simulación para la prueba de "Tug of War" de Microduck Arena, un entorno de robótica maintenance de código abierto. El modelo no controla un robot real: se trata de una entrada de la competición que utiliza un pipeline de robótica basado en ONNX y la librería `microduck`.

La política es un remix ("merge") construido por `jrubiosainz` a partir de las mejores políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit) y su propio trabajo previo (`microduck-tug-cup8-a66-g66-centre`). El modelo obtiene una media de 169.180068 cm en los cinco semillas de rating, con mejoras marginales mediante búsqueda de acciones en los últimos pasos de cada episodio.

Es relevante como ejemplo de metodología de "búsqueda sobre políticas" en un entorno de competición reproducible, donde se documenta exactamente la procedencia de cada bout y se acompaña de recibos de replay determinista (mismo resultado en dos procesos Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política neural de control en simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica sin texto) |
| Licencia | no disponible (los proyectos fuente declaran "no disponible"; alexhegit Apache-2.0 incluido) |
| Formato de pesos | ONNX (también en repo con librería `microduck`) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna de la política (no se indica número de parámetros, capas, ni si es MLP, transformer o red recurrente). Se trata de una política para el entorno de simulación Microduck Arena en MuJoCo, y el repositorio declara `pipeline_tag: robotics` y `library_name: microduck`.

El entrenamiento y la construcción son un proceso de "merge" (combinación de pesos) de 19 modelos base, entre los que se encuentran `alinalabaz/microduck-tug-rating-v7` a `v94`, `DenRakEiw/microduck-git-pull-force-v*`, `rumezhak/microduck-tug-cup7-tug14-search-own` y el propio `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. Sobre esos pesos base, el autor aplica una búsqueda de acciones que cambia solo las últimas acciones de cada bout (las primeras 26 acciones de cada episodio no se tocan) y conserva la variante si mejora la puntuación en el código del Arena. La mejora respecto a la mejor política publicada por semilla es minúscula: +0.524360 cm en el peor caso (Seed 1) y +0.000012 cm en el mejor (Seed 5).

## Capacidades

- Control de política en simulación de MuJoCo mediante ONNX para la prueba Tug of War.
- Reproducibilidad determinista: mismo resultado y misma traza en dos procesos Linux x86_64 independientes.
- Búsqueda local de acciones sobre los últimos pasos del episodio para mejorar la puntuación.
- No es un controlador para robot real: el autor lo indica explícitamente.
- No disponible: capacidades de lenguaje, visión, tool calling, agentes, generación de código o capacidad multilingüe.

## Casos de uso

- Evaluación de políticas en Microduck Arena: integrar este modelo en el space `pollen-robotics/microduck-arena` para reproducir los resultados documentados en los cinco seeds.
- Desarrollo de métodos de búsqueda sobre políticas: usar el modelo como línea base para comparar técnicas de refinamiento de acciones al final del episodio.
- Estudio de determinismo en inferencia robótica: servir de referencia para validar la reproducibilidad de ONNX Runtime y MuJoCo en entornos Linux x86_64.
- Formación de noveles investigadores: analizar la tabla de procedencia detallada y los cambios marginales para entender cómo se construye un modelo por merge.
- Reproducción de experimentos de competición: verificar los recibos `x86-replay-receipt.json` y la SHA-256 de la política `9c4a78413e7c8ed4edeb74b0b64111c1ea22283af9437c24f9b63e3c4b58a9c0`.
- Comparativa entre seeds: usar los cinco bouts (169.71518, 169.21842, 168.93792, 169.47052 y 168.55830 cm) para estudiar variabilidad del entorno de simulación.

## Benchmarks y rendimiento

Resultados en el rating de Microduck Arena:

| Seed | Distancia (cm) | Origen base | Mejora de búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169.71518 | `alinalabaz/tug-rating-v88` (169.19082) | +0.524360 |
| Seed 2 | 169.21842 | `alinalabaz/tug-rating-v66` (169.13251) | +0.085908 |
| Seed 3 | 168.93792 | `alinalabaz/tug-rating-v88` (168.93774) | +0.000179 |
| Seed 4 | 169.47052 | `DenRakEiw/git-pull-force-v17zm-169009` (169.46935) | +0.001168 |
| Seed 5 | 168.55830 | `alinalabaz/tug-rating-v94` (168.55829) | +0.000012 |
| Media | 169.180068 | — | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible (tamaño de repo 0.0 GB; el modelo es una política pequeña, pero no se especifica huella de memoria).
- GPU recomendadas: no disponible.
- Cabecera en consumer GPU: no disponible, aunque por el tamaño del repositorio (0.0 GB) cabe esperar ejecución en CPU; no hay dato oficial.
- Opciones de despliegue: ONNX Runtime (1.24.4 verificado) sobre MuJoCo 3.10.0 y numpy 2.4.1, ambos en Linux x86_64. Otras alternativas no están documentadas.
- Latencia y throughput: no disponibles.
- Entorno de referencia: "Arena's runner 5" con dos procesos separados validaron el mismo resultado.

## Comparativa con modelos similares

| Modelo | Distancia media | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r632-9c4a7841` | 169.180068 cm | no disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | 168.55829 cm (Seed 5) | no disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | 169.19082 cm (Seed 1) y 168.93774 cm (Seed 3) | no disponible | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | 169.46935 cm (Seed 4) | no disponible | no disponible | Hugging Face |

La comparativa es limitada porque los modelos fuente no publican arquitectura ni licencia; la única diferencia documentada es la distancia alcanzada por seed y la procedencia del bout.

## Limitaciones y advertencias

- Solo apto para simulación: el autor indica que "not a controller for a real robot". No usar en un robot físico.
- Las mejoras de búsqueda son muy pequeñas (mínimo +0.000012 cm, máximo +0.524360 cm); no supone una mejora sustancial sobre las políticas base.
- Licencia no disponible: los autores fuente declaran "no disponible"; solo alexhegit es Apache-2.0. El propio modelo mezcla trabajo sin licencia declarada, lo cual puede complicar el uso comercial.
- El autor reconoce que no solicitó permiso a los autores fuente antes de publicar y ofrece abrir una discusión si alguien objeta.
- No hay información sobre arquitectura, parámetros ni requisitos de cómputo, lo que dificulta su integración en productos.
- Sesgos, alucinaciones y capacidad multilingüe: no disponibles / no aplicables por ser una política numérica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r632-9c4a7841
- Space Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: `jrubiosainz/microduck-tug-cup8-a66-g66-centre`
- Fuentes citadas en `NOTICE`: `alinalabaz/*`, `DenRakEiw/*`, `rumezhak/*`, `alexhegit/microduck-tug-rocm`
- Recibo de replay: `x86-replay-receipt.json` (incluido en el repositorio)
