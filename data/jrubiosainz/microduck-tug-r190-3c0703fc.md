# jrubiosainz/microduck-tug-r190-3c0703fc

## Resumen

`jrubiosainz/microduck-tug-r190-3c0703fc` es una politica de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulacion robotica distribuido como espacio de Hugging Face por Pollen Robotics. Desarrollada por el usuario jrubiosainz, la politica se presenta como un "search remix": cada episodio de evaluacion (bout) parte de la mejor politica publicada para esa semilla y anade una busqueda local propia que modifica unas pocas acciones al final del episodio, conservando el cambio solo si mejora la puntuacion en el propio codigo de la Arena.

El modelo se distribuye en formato ONNX y se ejecuta con la libreria `microduck` dentro de MuJoCo (entorno de simulacion fisica). No es un modelo de lenguaje ni un controlador para un robot real: la model card indica explicitamente que es "simulation only" y "not a controller for a real robot". Su relevancia es acotada al ecosistema de la Arena, donde sirve como referencia de rendimiento en la tarea de Tug of War, con una media de 169,009805 cm en las cinco semillas de rating.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia propia y no incluye datos de arquitectura ni de parametros en la informacion disponible. La politica tiene un SHA-256 documentado (`3c0703fc...`) y se ha verificado con dos procesos independientes en Linux x86_64 sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron los mismos cinco resultados y la misma traza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (formato ONNX, libreria `microduck`); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor no declara licencia; el codigo de alexhegit incluido es Apache-2.0) |
| Formato de pesos | ONNX |
| SHA-256 de la politica | `3c0703fc4c1b069aa61c1c0d6bc95f491240371cb5da97e5d883be3938a17c67` |
| Tamano del repositorio | 0,0 GB |
| Entorno de ejecucion | MuJoCo 3.10.0 + ONNX Runtime 1.24.4 + numpy 2.4.1 (Linux x86_64) |
| Pipeline | robotics |
| Tarea | Tug of War en Microduck Arena |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensiones, tipo de red) ni los datos de entrenamiento. Lo que si documenta es el procedimiento de construccion: se trata de un merge horizontal de politicas (`base_model_relation: merge`) que combina veinte modelos base de autores como alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz. Cada uno de los cinco bouts de rating parte del mejor bout publicado para esa semilla y aplica una busqueda local que ajusta unas pocas acciones cerca del final del episodio; la modificacion se conserva si la puntuacion mejora en el codigo de la Arena. Las primeras 26 acciones de cada bout no se tocan.

Los bouts de cup se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un pequeno ajuste propio. No se documenta el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, conceptos que no aplican a este tipo de politica.

## Capacidades

- Generacion de acciones de control para la tarea de Tug of War en la Microduck Arena.
- Ejecucion en simulacion MuJoCo con ONNX Runtime, con trazabilidad de resultados por semilla.
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 obtienen los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- Cierre de bouts de rating con puntuaciones superiores a las politicas base (mejoras de entre 0,000006 cm y 0,000495 cm en cuatro de los cinco seeds).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento (no es un modelo generativo de texto).
- No es un controlador para robot fisico: la model card lo restringe explicitamente a simulacion.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: usar la politica como entrada en el espacio `pollen-robotics/microduck-arena` para obtener la puntuacion de Tug of War en cada semilla y contrastarla con las politicas base (media de 169,009805 cm).
- Reproduccion de experimentos de control en simulacion: ejecutar la politica en MuJoCo con ONNX Runtime para validar la traza documentada en `x86-replay-receipt.json` antes de integrarla en una comparativa.
- Punto de partida para busqueda local: el procedimiento documentado (modificar unas pocas acciones finales y conservar solo mejoras) sirve como plantilla para que otros autores entren politicas sucesivas sobre este bout.
- Benchmark interno de pipelines de simulacion: usar la evaluacion de los cinco seeds como prueba de humo de un entorno MuJoCo + ONNX Runtime, comprobando que se obtienen los mismos resultados que el runner 5 de la Arena.
- Estudio de merges de politicas: analizar como el merge horizontal de veinte modelos base con busqueda local acotada produce mejoras marginales medibles en cada semilla.
- Docencia sobre control por aprendizaje en simulacion: ilustrar el flujo completo de una politica publicada (revision, SHA-256, ejecucion y verificacion) sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

| Bout de rating | Semilla | Puntuacion (cm) | Politica de partida | Mejora de la busqueda propia |
|---|---|---|---|---|
| Rating 1 | Seed 1 | 169,07093 | `alinalabaz/tug-rating-v56` | Sin cambios |
| Rating 2 | Seed 2 | 169,12693 | `DenRakEiw/git-pull-force-v17zj-169009` (169,12692 cm) | +0,000012 cm |
| Rating 3 | Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` sobre `git-pull-force-v16-169004` (168,82331 cm) | +0,000495 cm |
| Rating 4 | Seed 4 | 169,46934 | `alinalabaz/tug-rating-v50` (169,46933 cm) | +0,000012 cm |
| Rating 5 | Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | +0,000006 cm |
| Media | - | 169,009805 | - | - |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la politica no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: la model card documenta la ejecucion sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en CPU.
- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB y se ejecuta con ONNX Runtime sobre CPU).
- GPU recomendadas: no disponible; no se documenta el uso de GPU. La ejecucion de referencia se hizo en el runner 5 de la Arena.
- Cabe en cualquier maquina capaz de ejecutar MuJoCo y ONNX Runtime; no hay requisitos de GPU de consumo documentados.
- Opciones de despliegue: ONNX Runtime como backend de inferencia y la libreria `microduck` para cargar la politica; el entorno de simulacion es MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Puntuacion Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r190-3c0703fc` | Politica ONNX (merge con busqueda local) | no disponible | no disponible | Media 169,009805 cm en 5 seeds | no declarada | Publica en Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v56` | Politica ONNX | no disponible | no disponible | 169,07093 cm en Seed 1 | no declarada | Publica en Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Politica ONNX | no disponible | no disponible | 168,82331 cm en Seed 3 | no declarada | Publica en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zj-169009` | Politica ONNX | no disponible | no disponible | 169,12692 cm en Seed 2 | no declarada | Publica en Hugging Face |

No se dispone de datos de arquitectura ni de parametros de las politicas comparadas en la informacion proporcionada; la comparativa se limita a las puntuaciones documentadas en la model card de este repositorio.

## Limitaciones y advertencias

- Restriccion de uso: la model card indica "Simulation only" y "Not a controller for a real robot". No debe emplearse como controlador de un robot fisico.
- Sin licencia declarada: el autor no declara licencia propia y los veinte modelos base (salvo alexhegit, que usa Apache-2.0) tampoco la declaran. No se relicencia el trabajo de terceros; el autor pide que cualquier autor que se oponga abra una discusion en el repositorio. No esta garantizado el uso comercial.
- Dependencias de terceros: la politica incorpora trabajo de alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit, listados en el archivo `NOTICE` con su revision exacta.
- Mejoras marginales: la busqueda local anade entre 0,000006 cm y 0,000495 cm en cuatro de los cinco seeds y nada en el Seed 1; la mejora sobre los modelos base es muy pequena.
- Riesgo de sobreajuste al entorno: el procedimiento de busqueda evalua sobre el codigo de la Arena y las cinco semillas de rating; no hay datos de generalizacion a otras condiciones o semillas.
- Riesgo de alucinacion: no aplica (no es un modelo generativo de texto).
- Reproducibilidad condicionada al entorno: los resultados documentados se obtuvieron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones podrian dar trazas distintas.
- Sin informacion sobre sesgos, idiomas o contexto: no disponible porque la politica no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r190-3c0703fc
- Microduck Arena (espacio de Hugging Face): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `alinalabaz/microduck-tug-rating-v56`: https://huggingface.co/alinalabaz/microduck-tug-rating-v56
- Modelo base `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base `DenRakEiw/microduck-git-pull-force-v17zj-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
