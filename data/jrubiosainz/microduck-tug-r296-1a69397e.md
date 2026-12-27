# jrubiosainz/microduck-tug-r296-1a69397e

## Resumen

`microduck-tug-r296-1a69397e` es una política de control entrenada para la tarea Tug of War de la Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. El modelo lo publica el usuario `jrubiosainz` como entrada para dicha arena y combina, mediante un merge de pesos, veinte políticas base de distintos autores del ecosistema Microduck. No es un controlador para un robot físico: su uso está restringido a simulación.

La política se distribuye en formato ONNX con la librería `microduck` y el pipeline tag `robotics`. El repositorio no contiene pesos visibles en la información disponible (tamaño de repo 0.0 GB), y los datos de arquitectura, número de parámetros y contexto no se detallan en la model card. El interés actual radica en que documenta un flujo de trabajo reproducible de búsqueda y merge de políticas en un entorno open source de simulación, con evidencia de reproducción en dos procesos Linux x86_64 independientes y hashes SHA-256 de la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control en formato ONNX; familia `microduck`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la model card; el autor indica que ninguna fuente se relicencia y que alexhegit declara Apache-2.0 |
| Formato de pesos | ONNX (policy SHA-256: `1a69397e8f1f3fff0d55f995da920cdbd71ad00a5896585e28ed7e64063b07a9`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna (tipo de red, capas ni parámetros) en la información disponible. El modelo es un merge (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (DenRakEiw, alinalabaz, jrubiosainz, rumezhak, alexhegit), combinación que en el ecosistema Microduck se usa para obtener redes de control más robustas en la tarea Tug of War. La fuente principal para los "rating bouts" es `DenRakEiw/microduck-git-pull-force-v17zs-169009` y la cadena de fine-tuning documentada es: `DenRakEiw/microduck-songkran-duck-tug14` → `rumezhak/microduck-tug-cup7-tug14-search-own` → `alinalabaz/microduck-tug-cup8` → `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

El entrenamiento documentado es una búsqueda local sobre episodios de evaluación: el autor parte del mejor "rating bout" publicado para cada seed y aplica una búsqueda que modifica únicamente acciones cerca del final del episodio (las primeras 26 acciones de cada bout no se tocan), conservando la variante cuando la simulación produce una puntuación superior. Los valores resultantes por seed son: 169.07224, 169.13191, 168.82381, 169.47000 y 168.55804 cm (media 169.011201 cm). La verificación se hizo en la infraestructura de la Arena (runner 5, Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con dos procesos independientes obteniendo los mismos resultados y el mismo trace (`x86-replay-receipt.json`).

## Capacidades

- Control de políticas para la tarea Tug of War de Microduck Arena (simulación).
- Salida de acciones motrices compatibles con el runner de la Arena (MuJoCo + ONNX Runtime).
- Reproducibilidad verificada: el mismo trace y resultados en dos procesos independientes.
- Merge de políticas y búsqueda local sobre acciones (herramienta de diseño de políticas).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación en Microduck Arena: publicar la política como entrada de la competición Tug of War y medir el rendimiento por seeds en el leaderboard.
- Reproducción de experimentos: usar el `x86-replay-receipt.json` y el hash de política para reproducir los cinco resultados en un entorno Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Base de partida para búsqueda local: cargar el merge como punto de partida y aplicar variaciones de acciones cerca del final del episodio para intentar mejorar la puntuación.
- Estudio de estrategias de merge de políticas: comparar el impacto de combinar 20 fuentes frente a usar solo una de las políticas base por seed.
- Benchmarking de runners de inferencia ONNX: usar la política como carga fija para medir latencia y throughput de ONNX Runtime en el entorno MuJoCo.
- Educación e investigación en control robótico en simulación: analizar cómo una red entrenada en un simulador se comporta al combinar experiencias de múltiples autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la puntuación de Tug of War por seed en Microduck Arena:

| Seed | Puntuación (cm) | Bout de origen |
|---|---|---|
| Seed 1 | 169.07224 | `DenRakEiw/microduck-git-pull-force-v17zs-169009` |
| Seed 2 | 169.13191 | `DenRakEiw/microduck-git-pull-force-v17zp-169009` |
| Seed 3 | 168.82381 | `alinalabaz/microduck-tug-rating-v23` |
| Seed 4 | 169.47000 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` |
| Seed 5 | 168.55804 | `DenRakEiw/microduck-git-pull-force-v17zt-169011` |
| Media | 169.011201 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (pesos no cuantificables en la información; repo de 0.0 GB).
- GPU recomendadas: no disponibles; el entorno de referencia es CPU/GPU Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- Cabeza en GPU de consumo: no disponible; el patrón de despliegue documentado es CPU/runner Linux x86_64.
- Opciones de despliegue: ONNX Runtime (versión usada: 1.24.4) sobre el runner de Microduck Arena; librería `microduck`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Fuente / relación | Licencia | Contexto | Rendimiento reportado |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r296-1a69397e` | Política Microduck (merge) | 20 políticas base | No disponible | No disponible | Media 169.011201 cm |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política Microduck | Base de seed 1 | No disponible | No disponible | 169.07144 cm |
| `alinalabaz/microduck-tug-rating-v23` | Política Microduck | Base de seed 3 | No disponible | No disponible | 168.82331 cm |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política Microduck (fine-tuning) | Base del autor | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Riesgo de sobreajuste a los seeds del entorno de evaluación: la búsqueda solo modifica acciones al final del episodio y parte del mejor bout publicado por seed.
- Licencias: las fuentes del merge declaran ausencia de licencia y el autor no las relicencia; alexhegit declara Apache-2.0. No hay licencia propia visible, por lo que el uso comercial queda sin garantía hasta que los autores originales se pronuncien.
- Contacto y objeciones: el autor pide que cualquier autor que objete abra una discusión en el repositorio.
- Metadatos incompletos: idiomas, arquitectura, parámetros y cuantización no están documentados; no se debe asumir su comportamiento fuera del runner y versiones exactas citadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Trazabilidad: la integridad depende del hash de la política indicado; cualquier re-entrenamiento o cambio de weights invalida los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r296-1a69397e
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio con evidencia de replay: `x86-replay-receipt.json` en el propio repositorio
- Fuentes del merge de políticas: `DenRakEiw/microduck-git-pull-force-*`, `alinalabaz/microduck-tug-rating-*`, `alinalabaz/microduck-tug-cup8`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre` (todos en Hugging Face bajo el mismo ecosistema `microduck`).
