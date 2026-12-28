# jrubiosainz/microduck-tug-r753-d4ca29c1

## Resumen
`microduck-tug-r753-d4ca29c1` es una política de control entrenada para el juego Tug of War de la Microduck Arena, un entorno de simulación robótica alojado en Hugging Face Spaces por Pollen Robotics. Lo publica el usuario `jrubiosainz` y se distribuye con el pipeline `robotics` y el tag `onnx`, es decir, como política exportada a ONNX para su ejecución en el entorno de evaluación de la arena.

El modelo no es un modelo de lenguaje: es una política de acción que, dada la observación del entorno simulado, produce comandos de control para el robot microduck durante un episodio de tirar de la cuerda. Se construye como un remix (merge) de 19 políticas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), al que se aplica una búsqueda local que ajusta unas pocas acciones al final de cada episodio de rating.

Su relevancia es acotada y experimental: sirve como entrada para la Microduck Arena y como ejemplo de optimización de políticas mediante búsqueda sobre trayectorias simétricas. El autor indica explícitamente que es solo para simulación y que no es un controlador para un robot real. La model card reporta una media de 169,196322 cm en cinco episodios de rating (mejor marca publicada en la arena en el momento de la publicación), verificado con dos procesos Linux x86_64 independientes sobre el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes no declaran licencia salvo el trabajo de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX; hash SHA-256 de la política: `d4ca29c16c1b6c43e5029b70af23f182c3995b7fd3ef2e9d0f750e5382f0a0ee` |

## Arquitectura y entrenamiento
No se detalla la arquitectura de la red en la model card; únicamente se indica que la política se exporta en ONNX y se ejecuta con ONNX Runtime 1.24.4 en el runner de la Microduck Arena, con MuJoCo 3.10.0 como simulador y numpy 2.4.1 como dependencia. El objeto es una política de control para el escenario Tug of War, no un modelo generativo, por lo que no hay contexto, tokenizador ni datos de entrenamiento en el sentido habitual.

El proceso de construcción es un merge de 19 modelos base (`base_model_relation: merge`), entre ellos `microduck-tug-cup8-a66-g66-centre`, `microduck-tug-rating-v88`, `microduck-tug-rating-v116`, `microduck-tug-r613-89c70ab5` y `microduck-git-pull-force-v17-169005`. Sobre cada episodio de rating se parte de la mejor política publicada para esa semilla y se realiza una búsqueda local que modifica unas pocas acciones cerca del final del episodio; el resultado se reproduce con el código de la arena y se conserva solo si la puntuación mejora. Las primeras 26 acciones de cada episodio no se tocan. Los cinco episodios de rating reportan 169,71906; 169,23399; 168,93792; 169,47509 y 168,61554 cm (media 169,196322 cm). Los episodios de tipo cup se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades
- Generación de acciones de control para el escenario Tug of War de la Microduck Arena en simulación.
- Ejecución reproducible: dos procesos Linux x86_64 independientes en el runner 5 de la arena produjeron los mismos cinco resultados y la misma traza (recibo en `x86-replay-receipt.json`).
- Optimización por búsqueda local sobre trayectorias: ajusta un número reducido de valores de acción al final de cada episodio sin alterar las 26 primeras acciones.
- Integración con el ecosistema de la arena: pipeline `robotics`, librería `microduck`, exportación ONNX.
- No dispone de capacidades de lenguaje, visión, audio, tool calling, agentes ni razonamiento multi-paso: no es un modelo de ese tipo.
- No es un controlador válido para un robot físico; la propia model card lo advierte.

## Casos de uso
- Evaluación comparativa en la Microduck Arena: la política se carga como entrada del espacio `pollen-robotics/microduck-arena` y se enfrenta en el escenario Tug of War con otras políticas publicadas, proporcionando una referencia cuantitativa en centímetros.
- Reproducción de resultados experimentales: gracias al hash SHA-256 de la política y al recibo de replay en x86_64, un investigador puede reproducir exactamente los cinco episodios de rating y verificar la media de 169,196322 cm.
- Línea base para búsqueda de políticas: los episodios de este remix sirven como punto de partida para nuevas rondas de búsqueda local, ya que cada episodio parte de la mejor puntuación publicada para su semilla.
- Estudio de métodos de merge de políticas: el modelo documenta el resultado de fusionar 19 políticas distintas y resulta útil para analizar qué combinaciones de fuentes mejoran la puntuación final.
- Análisis de robustez por semilla: las cinco semillas con puntuaciones entre 168,61554 y 169,71906 cm permiten medir la varianza de la política entre condiciones iniciales.
- Docencia y demostración de entornos de simulación robótica: la política se ejecuta con MuJoCo más ONNX Runtime en un entorno controlado, adecuado para prácticas de evaluación de políticas sin hardware.

## Benchmarks y rendimiento
La model card solo publica las puntuaciones del escenario Tug of War en la Microduck Arena (distancia en centímetros por episodio de rating).

| Episodio | Puntuacion (cm) | Fuente de partida | Aportacion de la busqueda |
|---|---|---|---|
| Seed 1 | 169,71906 | alinalabaz/`tug-rating-v88` (169,19082 cm) | +0,528240 cm |
| Seed 2 | 169,23399 | alinalabaz/`tug-rating-v66` (169,13251 cm) | +0,101483 cm |
| Seed 3 | 168,93792 | jrubiosainz/`tug-r613-89c70ab5` (168,93792 cm) | sin cambios |
| Seed 4 | 169,47509 | alinalabaz/`tug-rating-v116` (169,47455 cm) | +0,000542 cm |
| Seed 5 | 168,61554 | alinalabaz/`tug-rating-v116` (168,61554 cm) | misma puntuacion, 4 valores de accion ajustados |
| Media | 169,196322 | — | — |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la red es una política ONNX de tamaño reducido, pero no se publican parámetros ni arquitectura.
- GPU recomendadas: no disponibles. La arena de referencia ejecuta la política en CPU con ONNX Runtime 1.24.4 sobre Linux x86_64 en el runner 5.
- Ejecución en GPU de consumo: no se documenta; por el pipeline ONNX y el tamaño del artefacto es plausible, pero no hay datos verificados en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 dentro del código de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta únicamente la reproducibilidad bit a bit de los cinco episodios entre dos procesos independientes.

## Comparativa con modelos similares
| Modelo | Tipo | Puntuacion en rating (cm) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r753-d4ca29c1 | Politica Microduck (remix de 19) | 169,196322 (media de 5) | no aplica | no disponible | Publica en Hugging Face |
| alinalabaz/microduck-tug-rating-v88 | Politica Microduck | 169,19082 (Seed 1) | no aplica | no disponible | Publica en Hugging Face |
| alinalabaz/microduck-tug-rating-v116 | Politica Microduck | 169,47455 (Seed 4) / 168,61554 (Seed 5) | no aplica | no disponible | Publica en Hugging Face |
| jrubiosainz/microduck-tug-r613-89c70ab5 | Politica Microduck | 168,93792 (Seed 3) | no aplica | no disponible | Publica en Hugging Face |
| alexhegit/microduck-tug-rocm | Politica Microduck | no disponible | no aplica | Apache-2.0 | Publica en Hugging Face |

No hay datos de arquitectura ni de parámetros de los modelos comparados en la información disponible; la comparación se limita a la puntuación publicada y al estado de licencia.

## Limitaciones y advertencias
- Uso exclusivamente en simulación: la model card indica de forma explícita que no es un controlador para un robot real.
- Licencias de las fuentes: alexhegit declara Apache-2.0 (incluido el texto en el repo), pero el resto de fuentes no declara licencia; no se relicencia el trabajo de terceros y el autor no pidió permiso previo a los autores de los modelos base. Si algún autor se opone, hay que abrir una discusión en el repositorio.
- Licencia del propio repositorio no especificada: hay que asumir restricciones de uso comercial y de redistribución hasta que se aclare.
- Resultados frágiles: las ganancias de la búsqueda son muy pequeñas en varios episodios (0,000542 cm en Seed 4 y ningún cambio en Seed 3), por lo que la mejora frente a las políticas base no es significativa en todas las semillas.
- Sin métricas de generalización: las puntuaciones se limitan a cinco semillas de rating y al escenario Tug of War; no se reportan resultados en escenarios cup ni en condiciones distintas.
- Repositorio de 0,0 GB según la interfaz de Hugging Face, por debajo del redondeo habitual; hay que descargar el artefacto ONNX real para inspeccionar su contenido.
- Sesgos de política heredados: al ser un merge de 19 políticas de distintos autores, el comportamiento depende fuertemente de las fuentes elegidas para cada episodio; la model card documenta de dónde parte cada uno, pero no analiza la estabilidad de la combinación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r753-d4ca29c1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v116
  - https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de replay mencionado en la model card: `x86-replay-receipt.json` (archivo del repositorio)
- Archivo de créditos y licencias: `NOTICE` (archivo del repositorio)
