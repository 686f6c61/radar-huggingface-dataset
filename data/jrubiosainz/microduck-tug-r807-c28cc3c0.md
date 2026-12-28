# jrubiosainz/microduck-tug-r807-c28cc3c0

## Resumen

`jrubiosainz/microduck-tug-r807-c28cc3c0` es una política neuronal en formato ONNX para el juego Tug of War de la Microduck Arena, un entorno de simulación de robótica impulsado por MuJoCo y publicado por el equipo de Pollen Robotics en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador para un robot físico: es un artefacto de política que genera acciones de control dentro de una simulación, y la propia model card lo declara explícitamente como "simulation only".

El repositorio es un remix construido mediante búsqueda sobre los mejores bouts publicados por otros autores para cada semilla. La política resultante obtiene una media de 169,337569 cm en los cinco bouts de rating de la Arena, partiendo de políticas de autores como alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit, y añadiendo mejoras locales de búsqueda (hasta 0,763047 cm en la semilla 5 y 0,101489 cm en la semilla 2). Es relevante ahora porque refleja el patrón emergente de competiciones colaborativas de políticas robóticas donde cada participante mejora incrementalmente las contribuciones anteriores y verifica los resultados en el mismo entorno de ejecución.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y su licencia no está declarada por el autor, lo que condiciona su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para simulación robótica (librería `microduck`, librería de inferencia ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible para este repo; los autores de origen declaran en su mayoría sin licencia, salvo alexhegit (Apache-2.0) |
| Formato de pesos | ONNX (Microsoft ONNX Runtime 1.24.4 en la verificación oficial) |

## Arquitectura y entrenamiento

La arquitectura exacta de la red no está detallada en la model card; se describe como una política neuronal empaquetada en ONNX ejecutada por el entorno `microduck` y verificada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64. El SHA-256 de la política es `c28cc3c0faec25bd777081659aec9a4e84a2ab698eb2bfd8ec6d812e53a98d8d`.

El proceso de generación no es un entrenamiento clásico de cero, sino una fusión (merge) de políticas y una búsqueda dirigida. Según la model card, cada bout de rating parte del mejor bout publicado para esa semilla, y la búsqueda del autor modifica "unas pocas acciones cerca del final del bout", las replica sobre el código de la Arena y conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada bout son fijas y no se tocan. El resto de bouts (incluidos todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste del autor.

## Capacidades

- Generación de secuencias de acciones de control para el juego Tug of War en la Microduck Arena.
- Ejecución determinista verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza (recibo en `x86-replay-receipt.json`).
- Política específica para bouts de rating con cinco semillas (Seed 1 a Seed 5), con métricas documentadas por semilla (169,71921; 169,23400; 168,93792; 169,47539; 169,32133 cm).
- Búsqueda de acciones locales sobre el final del episodio para mejorar el rendimiento.
- Compatibilidad con el pipeline de la librería `microduck` (pipeline_tag `robotics`, tags `microduck-policy`, `microduck-arena`, `onnx`).
- No ofrece capacidades de lenguaje, visión, tool calling, agentes, razonamiento multi-paso ni multilingüismo: no es un modelo de propósito general.

## Casos de uso

- Competición en la Microduck Arena (Tug of War): el modelo actúa como política de rating en la categoría de bouts con semillas 1 a 5, donde su media documentada de 169,337569 cm permite compararlo con otras entradas públicas de la Arena.
- Investigación sobre fine-tuning y merges de políticas robóticas: el repositorio documenta explícitamente la cadena de ancestros (base_model) y los incrementos logrados por cada semilla, lo que permite reproducir y auditar el efecto de cada contribución en una fusión incremental.
- Análisis de robustez en simulación: al ejecutarse en dos procesos independientes con los mismos resultados y la misma traza (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), sirve como referencia reproducible para testear variaciones del entorno de ejecución.
- Educación en robótica y simulación: el modelo puede usarse en talleres sobre MuJoCo y ONNX Runtime para mostrar cómo se empaqueta y verifica una política neuronal en un pipeline de simulación.
- Benchmarking de políticas para el juego de Tug of War: la model card detalla las cinco puntuaciones por semilla y la contribución de la búsqueda de cada una (0,101489 cm en la semilla 2 y 0,763047 cm en la semilla 5, con las demás sin cambios), útil como línea base en experimentos comparativos.
- Estudio de procedencia y licencias en modelos colaborativos: el repositorio incluye un fichero `NOTICE` con la revisión exacta de cada fuente y aclara las licencias declaradas (Apache-2.0 solo para alexhegit), lo que puede servir de caso práctico sobre atribución y compatibilidad en merges.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible fuera de las puntuaciones de la propia Arena. A continuación se recogen las métricas del bout de rating reportadas en la model card:

| Rating bout | cm | Origen / contribución de la búsqueda |
|---|---|---|
| Seed 1 | 169,71921 | bout de `jrubiosainz/tug-r790-5947e9f7`; sin cambios |
| Seed 2 | 169,23400 | bout de `alinalabaz/tug-rating-v66` (169,13251 cm); +0,101489 cm |
| Seed 3 | 168,93792 | bout de `jrubiosainz/tug-r613-89c70ab5`; sin cambios |
| Seed 4 | 169,47539 | bout de `alinalabaz/tug-rating-v126`; sin cambios |
| Seed 5 | 169,32133 | bout de `alinalabaz/tug-rating-v94` (168,55829 cm); +0,763047 cm |
| Media | 169,337569 | — |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el formato es ONNX, lo que sugiere que la inferencia no requiere GPU dedicada, aunque la model card no documenta el tamaño exacto de los tensores.
- GPU recomendadas: no disponibles; la verificación oficial se hizo en CPU sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño nulo del repositorio, pero no está confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime 1.24.4 (verificado), librería `microduck`, entorno de la Microduck Arena en Hugging Face Spaces. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo de ejecución de los bouts no se reporta.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica en la Arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r807-c28cc3c0` | Política ONNX para Tug of War (rating) | Media 169,337569 cm en 5 bouts | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r790-5947e9f7` | Política base del Seed 1 | 169,71921 cm (Seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base del Seed 2 | 169,13251 cm (Seed 2) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política usada para bouts de copa | no disponible | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política de origen | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto exclusivamente de simulación: la model card advierte explícitamente de que no es un controlador para un robot real ("Not a controller for a real robot").
- La licencia no está declarada en este repositorio; la mayoría de fuentes tampoco declara licencia y, según la model card, su trabajo no se relicencia aquí ni se pidió permiso previo a los autores. Cualquier uso comercial o redistribución requiere revisar el fichero `NOTICE` y contactar con los autores.
- La búsqueda afecta solo a unas pocas acciones al final de cada bout; las primeras 26 acciones son fijas, lo que limita la mejora estructural de la política.
- Dependencia de cadenas de merge sobre políticas de terceros: la reproducibilidad y la continuidad de los resultados pueden verse afectadas si esas revisiones no están fijadas exactamente como en `NOTICE`.
- Solo se documentan resultados para cinco bouts de rating; no hay datos de generalización a otras semillas o modalidades de la Arena.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de uso ni de comportamiento fuera del runner oficial.
- Las métricas de la Arena no son comparables con benchmarks estándar de IA (MMLU, HumanEval, GSM8K, etc.) y no sustituyen a una evaluación de robótica real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r807-c28cc3c0
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base referenciados: `jrubiosainz/microduck-tug-r790-5947e9f7`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-r613-89c70ab5`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v126`, `alinalabaz/microduck-tug-rating-v94`, `alinalabaz/microduck-tug-cup8`, `alinalabaz/microduck-tug-rating-v22`, `alinalabaz/microduck-tug-rating-v21`, `alinalabaz/microduck-tug-rating-v20`, `alinalabaz/microduck-tug-rating-v19`, `alinalabaz/microduck-tug-rating-v7`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`
- Ficheros de evidencia citados en la model card: `x86-replay-receipt.json` y `NOTICE` (SHA-256 de la política: `c28cc3c0faec25bd777081659aec9a4e84a2ab698eb2bfd8ec6d812e53a98d8d`)
