# jrubiosainz/microduck-tug-r204-d02eddc6

## Resumen

`jrubiosainz/microduck-tug-r204-d02eddc6` es una política neuronal de simulación publicada por el usuario jrubiosainz para el torneo Tug of War de la Microduck Arena, un entorno de robótica simulada impulsado por MuJoCo y gestionado por el equipo de Pollen Robotics en Hugging Face Spaces. El modelo no es un LLM ni un sistema multimodal: es un controlador entrenado para una tarea concreta de tracción ("tug of war") en un entorno simulado de bajo coste computacional, exportado en formato ONNX y empaquetado con la librería `microduck`.

El repositorio es un "search remix": cada una de las cinco rondas de rating (una por semilla) parte de la mejor política publicada para esa semilla —de autores como DenRakEiw, alinalabaz, rumezhak, GinDuck y alexhegit— y aplica una búsqueda propia que modifica unas pocas acciones al final de cada combate, manteniendo el cambio solo si el score mejora al reproducirlo con el código oficial de la Arena. Las primeras 26 acciones de cada ronda no se tocan.

El resultado es una mejora marginal pero medible: la media de las cinco rondas es de 169,009851 cm, con incrementos de entre 0,000006 cm y 0,000495 cm respecto a las políticas de origen. Es relevante como ejemplo de competición colaborativa en robótica simulada y de trazabilidad experimental (se publica un recibo de replay reproducible en dos procesos Linux x86_64 independientes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico simulado (ONNX); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible (los modelos base no declaran licencia; el trabajo de alexhegit es Apache-2.0 y su texto se incluye en `NOTICE`) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| SHA-256 de la politica | `d02eddc6eb55746b5588a120475dac16cd7f4c8eaad999dba28d68230adaddb9` |
| Modelo base (merge) | 20 politicas de jrubiosainz, DenRakEiw, alinalabaz, rumezhak, alexhegit (relacion: merge) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, dimensionalidad, tipo de observaciones o acciones). Se sabe que es una política de control entrenada para el entorno Tug of War de Microduck Arena y exportada a ONNX, ejecutable con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1. Tampoco se documentan el número de tokens, episodios, ni si hubo fases de RLHF/DPO (no aplican en este dominio).

El método de construcción es un *merge* de 20 políticas base seguido de una búsqueda local sobre las acciones finales de cada ronda. Cada una de las cinco rondas de rating parte de la mejor política publicada para su semilla (por ejemplo, `git-pull-force-v17zn-169009` de DenRakEiw para la semilla 1, o `tug-rating-v23` de alinalabaz para la semilla 3) y aplica cambios puntuales que se validan mediante replay con el código oficial de la Arena. Las rondas de copa (cup bouts) usan la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

## Capacidades

- Control de política para la tarea Tug of War en el simulador Microduck Arena (robótica simulada).
- Ejecución en formato ONNX con ONNX Runtime, reproducible en Linux x86_64.
- Reproducibilidad verificada: dos procesos independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión ni de audio.
- Solo simulación: el propio autor advierte explícitamente que no es un controlador para un robot real.

## Casos de uso

- Competición en Microduck Arena: el modelo está diseñado como entrada para el torneo Tug of War del Space oficial, donde se evalúa el score en centímetros de tracción por semilla.
- Investigación sobre búsqueda local en políticas: sirve como ejemplo reproducible de cómo modificar unas pocas acciones al final de un episodio y validar la mejora mediante replay con el código de la Arena.
- Estudio de merges de políticas: al combinar 20 modelos base de cinco autores distintos, es un caso práctico para analizar cómo se comporta un merge de políticas de control en una tarea continua.
- Benchmarking de robustez entre semillas: las cinco rondas de rating con seeds distintas permiten estudiar la varianza de la política frente a condiciones iniciales.
- Reproducción experimental en entornos aislados: el recibo de replay en Linux x86_64 con versiones fijadas de numpy, MuJoCo y ONNX Runtime facilita validar pipelines de evaluación deterministas.
- Docencia en robótica simulada: útil para ilustrar el ciclo entrenamiento–evaluación–mejora iterativa en un entorno de bajo coste computacional.

## Benchmarks y rendimiento

| Ronda de rating | Resultado (cm) | Politica de origen | Mejora de la busqueda (cm) |
|---|---|---|---|
| Semilla 1 | 169,07108 | `git-pull-force-v17zn-169009` (DenRakEiw) | 0,000036 |
| Semilla 2 | 169,12693 | `git-pull-force-v17zj-169009` (DenRakEiw) | 0,000012 |
| Semilla 3 | 168,82381 | `tug-rating-v23` (alinalabaz) | 0,000495 |
| Semilla 4 | 169,46942 | `git-pull-force-v17zm-169009` (DenRakEiw) | 0,000072 |
| Semilla 5 | 168,55801 | `tug-rating-v49` (alinalabaz) | 0,000006 |
| Media | 169,009851 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0,0 GB y la política es de tamaño muy reducido; muy probablemente CPU es suficiente).
- GPUs recomendadas: no disponibles; no se ha documentado ninguna.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño del artefacto ONNX; no se especifica modelo concreto.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Linux x86_64 con MuJoCo 3.10.0 y numpy 2.4.1, según el entorno de evaluación de la Arena (runner 5).
- Latencia y throughput estimados: no disponibles.
- Nota: el SHA-256 de la política es `d02eddc6eb55746b5588a120475dac16cd7f4c8eaad999dba28d68230adaddb9` para verificar integridad en el despliegue.

## Comparativa con modelos similares

| Modelo | Resultado en rating (cm) | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r204-d02eddc6` | Media 169,009851 | Política ONNX (search remix) | No disponible | Hugging Face (0 descargas) |
| `DenRakEiw/microduck-git-pull-force-v17zn-169009` | 169,07105 | Política base | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | 168,82331 | Política base | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | 168,55801 | Política base | No disponible | Hugging Face |

Las diferencias entre modelos son del orden de centésimas o milésimas de centímetro; el remix mejora cada base entre 0,000006 y 0,000495 cm.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que no es un controlador para un robot real.
- Mejora marginal: los incrementos respecto a las políticas base son del orden de 0,000006 a 0,000495 cm, lo que limita su relevancia práctica fuera de la competición.
- Licencias: los modelos base no declaran licencia; el reparto se hace según los Términos de Servicio de Hugging Face ("Your Content"), sin relicenciar el trabajo ajeno. Solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye en `NOTICE`. El autor no pidió permiso a los autores base antes de publicar; si alguno objeta, se indica abrir una discusión en el repositorio.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo de lenguaje), pero sí existe el riesgo de que la política se comporte de forma impredecible fuera de las condiciones de simulación del torneo.
- Idiomas: no aplica.
- Contexto: no aplica (política de control sin ventana de contexto).
- Trazabilidad: el autor incluye `NOTICE` con las revisiones exactas de cada fuente y un recibo de replay, pero la reproducibilidad queda condicionada a las versiones exactas de numpy, MuJoCo y ONNX Runtime.
- Descargas y difusión: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validación externa más allá del replay del propio autor.

## Enlaces

- [Hugging Face: jrubiosainz/microduck-tug-r204-d02eddc6](https://huggingface.co/jrubiosainz/microduck-tug-r204-d02eddc6)
- [Microduck Arena (Space de Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- Modelos base citados (entre otros):
  - [DenRakEiw/microduck-git-pull-force-v17zn-169009](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009)
  - [alinalabaz/microduck-tug-rating-v23](https://huggingface.co/alinalabaz/microduck-tug-rating-v23)
  - [alinalabaz/microduck-tug-rating-v49](https://huggingface.co/alinalabaz/microduck-tug-rating-v49)
  - [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
  - [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
  - [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
