# jrubiosainz/microduck-tug-r556-8b42cfbd

## Resumen

`jrubiosainz/microduck-tug-r556-8b42cfbd` es una politica neuronal para el juego Tug of War de la Microduck Arena, un entorno de simulacion robologica basado en MuJoCo desarrollado en el ecosistema de Pollen Robotics. El modelo combina por mezcla (merge) el resultado de busquedas locales sobre politicas previamente publicadas por otros autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y otros), y se distribuye en formato ONNX para su ejecucion con ONNX Runtime.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un controlador de robot real, sino una entrada de competicion en un entorno simulado. Su interes tecnico reside en documentar un caso de trabajo colaborativo de busqueda y fusion de politicas en un espacio de acciones continuas, con verificacion de reproducibilidad (hash SHA-256 de la politica y dos procesos independientes que obtienen los mismos resultados). El autor es jrubiosainz y el repositorio no tiene descargas ni likes registrados en el momento de la consulta.

El modelo reporta una puntuacion media de 169,090401 cm en cinco episodios de rating, partiendo en cada uno de la mejor politica publicada para esa semilla y aplicando una busqueda que ajusta unas pocas acciones cerca del final del episodio. Las primeras 26 acciones de cada episodio no se modifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica neuronal para control en simulacion (sin detalle de capas en la informacion disponible) |
| Parametros totales | no disponible (el nombre del repo sugiere 8B, sin confirmar por el autor) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (el horizonte de acciones del episodio no se especifica; las 26 primeras acciones se dejan intactas) |
| Tipos de cuantizacion | no disponible (formato ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de la politica (numero de capas, tipo de red ni dimensiones). Lo que si se documenta es el proceso de construccion: el modelo es un *merge* de 19 politicas base, entre ellas `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v66`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre` y `alexhegit/microduck-tug-rocm`. El pipeline declarado en Hugging Face es `robotics` y la libreria `microduck`.

El metodo de ajuste consiste en una busqueda local sobre acciones concretas: para cada semilla de rating se parte de la mejor puntuacion publicada y se modifican unas pocas acciones cercanas al final del episodio. Cada cambio se reproduce con el codigo de la propia Arena y se conserva solo si mejora la puntuacion. Las mejoras reportadas por semilla son 0,076240 cm (semilla 1), 0,085908 cm (semilla 2), 0,000083 cm (semilla 3), 0,001121 cm (semilla 4) y 0 cm de ganancia pero 8 valores de accion ajustados (semilla 5). No se documenta si hubo entrenamiento con refuerzo, imitacion u otra tecnica; la evidencia se limita a la busqueda y a la verificacion de repeticion.

La reproducibilidad se respalda con dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que obtuvieron los mismos cinco resultados y la misma traza, documentado en `x86-replay-receipt.json`.

## Capacidades

- Generacion de politicas de accion para el juego Tug of War de la Microduck Arena, en entorno simulado MuJoCo.
- Ejecucion en inferencia con ONNX Runtime sobre Linux x86_64.
- Mejora de puntuacion sobre politicas base mediante busqueda local sobre acciones finales del episodio.
- Reproducibilidad verificada: mismo trace y resultados en dos procesos independientes.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni agentes.
- No es un controlador valido para un robot real, segun la propia model card.

## Casos de uso

- Evaluacion de politicas en la Microduck Arena: usar este modelo como participante en el torneo Tug of War para comparar su puntuacion media (169,090401 cm) frente a otras entradas publicadas.
- Reproduccion experimental: verificar con ONNX Runtime y MuJoCo 3.10.0 que se obtienen las mismas puntuaciones que documenta el autor en cada semilla, sirviendo como caso de estudio de reproducibility en ML colaborativo.
- Baseline para busqueda local: partir de esta politica como referencia y aplicar una nueva busqueda sobre acciones para superar su puntuacion en una semilla concreta.
- Investigacion sobre fusion de politicas: analizar empiricamente el efecto de mezclar 19 politicas distintas y de ajustar solo las acciones finales del episodio, manteniendo intactas las 26 primeras.
- Prototipado de pipelines de evaluacion con ONNX Runtime: integrar el modelo en un harness que ejecute episodios de la Arena y registre trazas de acciones y puntuaciones.
- Docencia en control en simulacion: ilustrar el flujo completo de entrenamiento, merge y verificacion de una politica en un entorno abierto de MuJoCo.

## Benchmarks y rendimiento

| Semilla | Puntuacion (cm) | Politica de partida | Ganancia por busqueda |
|---|---|---|---|
| Seed 1 | 169,26706 | `alinalabaz/tug-rating-v88` (169,19082) | +0,076240 |
| Seed 2 | 169,21842 | `alinalabaz/tug-rating-v66` (169,13251) | +0,085908 |
| Seed 3 | 168,93783 | `alinalabaz/tug-rating-v88` (168,93774) | +0,000083 |
| Seed 4 | 169,47047 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935) | +0,001121 |
| Seed 5 | 168,55823 | `alinalabaz/tug-rating-v90` (168,55823) | 0 (8 acciones ajustadas) |
| **Media** | **169,090401** | — | — |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las puntuaciones de la Arena. Los datos de MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 0.0 GB y el autor indica ejecucion con ONNX Runtime sobre Linux x86_64, lo que sugiere un modelo de tamano reducido o no confirmado.
- GPU recomendadas: no disponibles. El autor documenta ejecucion en CPU sobre el runner de la Arena.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, tal como se especifica en la evidencia de reproduccion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion en Arena (cm) | Estado |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r556-8b42cfbd` | Politica ONNX (rating) | Media 169,090401 | Publicado |
| `alinalabaz/microduck-tug-rating-v88` | Politica de rating | 169,19082 (Seed 1) / 168,93774 (Seed 3) | Base fuente |
| `alinalabaz/microduck-tug-rating-v66` | Politica de rating | 169,13251 (Seed 2) | Base fuente |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Politica de rating | 169,46935 (Seed 4) | Base fuente |
| `alinalabaz/microduck-tug-rating-v90` | Politica de rating | 168,55823 (Seed 5) | Base fuente |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Politica de cup | no disponible | Base fuente |

Los parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada. La comparacion solo es posible por puntuacion reportada en la Arena.

## Limitaciones y advertencias

- Es un modelo de simulacion: no es un controlador valido para un robot real, segun la propia model card.
- Riesgo de alucinacion no aplica (no es un modelo de lenguaje), pero existe riesgo de sobreajuste a las semillas de rating evaluadas: las mejoras en las semillas 3 y 4 son del orden de 0,000083 y 0,001121 cm, lo que sugiere que la busqueda apenas aporta en algunos casos.
- El modelo no modifica las 26 primeras acciones de cada episodio; su comportamiento en fases iniciales depende integramente de las politicas base.
- La licencia de las politicas fuente no esta declarada. Solo `alexhegit` indica Apache-2.0. El autor aclara que no relicencia el trabajo de otros y que no consulto previamente a los autores; cualquier autor puede abrir una discusion en el repositorio.
- Para uso comercial, la ausencia de licencia explicita impide asumir permisos de reutilizacion sobre las politicas base.
- El tamano del repositorio (0.0 GB) y la ausencia de descargas no permiten verificar el acceso actual a los ficheros de pesos.
- El nombre del repo incluye "8b" sin confirmacion por el autor; no debe asumirse que indique 8 billones de parametros.
- El modelo fue publicado el 2026-12-27 y no cuenta con validacion externa documentada.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r556-8b42cfbd)
- [Microduck Arena (Space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- Repositorio de pesos: `jrubiosainz/microduck-tug-r556-8b42cfbd` (formato ONNX)
- Ficheros de evidencia referenciados: `x86-replay-receipt.json`, `NOTICE` y texto de licencia Apache-2.0 de alexhegit (incluidos en el repositorio)
