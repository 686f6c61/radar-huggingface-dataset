# jrubiosainz/microduck-tug-rating-h-27147739

## Resumen

`microduck-tug-rating-h-27147739` es una política de control para robótica publicada en Hugging Face por el usuario jrubiosainz bajo el formato y la librería Microduck. Se trata de una entrada para la Microduck Arena, un espacio de simulación dedicado a la prueba de Tug of War (tirar de la cuerda), desarrollado en el contexto del ecosistema de Pollen Robotics. El modelo no es un modelo de lenguaje: es una política neuronal en formato ONNX que genera acciones de control en un entorno simulado con MuJoCo.

El modelo es un remix: combina cinco "rating bouts" (episodios de evaluación) de los cuales tres provienen sin cambios de políticas publicadas por otros autores (alinalabaz, DenRakEiw) y dos son propios, derivados de `tug-cup8-a66-g66-centre`. El resultado es una política cuyo rendimiento medio en esos cinco episodios es de 169,005356 cm. Su relevancia radica en que documenta de forma reproducible un proceso de mejora iterativa y colaborativa entre múltiples autores dentro de la comunidad Microduck, con verificación de reproducibilidad mediante dos procesos independientes.

No se dispone de información sobre arquitectura interna, número de parámetros, contexto ni idiomas, ya que la model card no los detalla y el tamaño del repositorio es de 0,0 GB (lo que sugiere pesos muy pequeños o no materializados en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (los autores de origen declaran que no relicencian; alexhegit declara Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí se documenta es que la política se ejecuta mediante ONNX Runtime 1.24.4 en un entorno de simulación con MuJoCo 3.10.0 y numpy 2.4.1, sobre Linux x86_64. El modelo es un merge de cinco políticas de rating: tres tomadas sin cambios de otros autores (`tug-rating-v20` de alinalabaz como semilla 1, `git-pull-force-v16-169004` de DenRakEiw como semilla 3, y `tug-cup8` de alinalabaz como semilla 5) y dos propias derivadas de `tug-cup8-a66-g66-centre` (semillas 2 y 4). Los episodios de cup se juegan con la red de `tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un ajuste menor del autor. No se detallan datos de entrenamiento, número de tokens ni técnicas de optimización especiales (RLHF, DPO u otras).

La reproducibilidad está documentada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza sin avisos, lo que queda registrado en `x86-replay-receipt.json`. El hash SHA-256 de la política es `271477392df80509205eb8be57bb8ae03e1e01885afbf07c56ae401a842a622b`.

## Capacidades

- Generación de acciones de control para una política de robótica simulada en la tarea Tug of War de Microduck Arena.
- Ejecución en entorno simulado MuJoCo mediante ONNX Runtime, sin dependencias de hardware específico más allá de las del runner.
- Reproducibilidad verificada: resultados idénticos en dos procesos independientes con el mismo hash de política.
- Composición por merge de políticas: el modelo combina episodios de rating de varios autores en un único artefacto.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.
- No se documentan capacidades multilingües ni de otro tipo.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo actúa como entrada en la clasificación de Tug of War, con un rendimiento medio documentado de 169,005356 cm en cinco episodios, lo que permite comparar con otras políticas publicadas.
- Reproducción de resultados de investigación: al incluir dos episodios propios y tres ajenos sin cambios, sirve como referencia reproducible para validar pipelines de simulación con MuJoCo y ONNX Runtime.
- Bench marking de infraestructura de simulación: el receipt de replay (dos procesos, cero avisos) permite usar el modelo como caso de prueba para verificar la determinación de entornos de ejecución.
- Desarrollo de políticas por merge: como ejemplo de metodología de combinación de políticas de distintos autores, puede servir de base para diseñar experimentos de mezcla de episodios de rating.
- Validación de pipelines de evaluación en runner 5: el conjunto de cinco semillas con valores concretos (168,55677 a 169,46693 cm) ofrece un conjunto de referencia para comprobar que un runner reproduce resultados conocidos.
- Estudio de trazabilidad de licencias en modelos derivados: el modelo documenta explícitamente el origen de cada episodio y las licencias de cada fuente (Apache-2.0 de alexhegit, ausencia de licencia en el resto), lo que lo convierte en un caso práctico de auditoría de procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los cinco episodios de rating de Tug of War, con las siguientes distancias en centímetros:

| Episodio | cm | Origen |
|---|---|---|
| Seed 1 | 169,05335 | alinalabaz, `tug-rating-v20` (sin cambios) |
| Seed 2 | 169,12659 | propio, desde `tug-cup8-a66-g66-centre` |
| Seed 3 | 168,82313 | DenRakEiw, `git-pull-force-v16-169004` (sin cambios) |
| Seed 4 | 169,46693 | propio, desde `tug-cup8-a66-g66-centre` |
| Seed 5 | 168,55677 | alinalabaz, `tug-cup8` (sin cambios) |
| Media | 169,005356 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma).
- GPU recomendadas: no disponibles; la ejecución documentada se realizó en CPU con ONNX Runtime 1.24.4 sobre Linux x86_64.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rendimiento (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-rating-h-27147739` | Política ONNX (merge de 5 episodios) | Media 169,005356 | no disponible | Hugging Face, 0 descargas, 1 like |
| `alinalabaz/microduck-tug-rating-v20` | Política base (seed 1 y 5) | Incluida en el merge | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v16-169004` | Política base (seed 3) | Incluida en el merge | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base (seeds 2 y 4) | Incluida en el merge | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks independientes para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencias: los autores de origen no declaran licencia; el autor no relicencia su trabajo y no pidió permiso antes de publicar la entrada. Solo el trabajo de alexhegit es Apache-2.0, con texto de licencia incluido. Cualquier uso comercial debe revisarse caso por caso.
- Riesgo de reclamación de autoría: si algún autor de origen objeta, el autor pide abrir una discusión en el repositorio.
- Sin arquitectura documentada: no se pueden estimar requisitos de cómputo, latencia ni comportamiento fuera del entorno de la Arena.
- Sin capacidades de lenguaje: no debe usarse como modelo de texto, código ni razonamiento; cualquier evaluación en esos campos carece de sentido.
- Reproducibilidad dependiente del entorno: los resultados se verificaron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en el runner 5; cambios de versión o de runner pueden alterar los resultados.
- Popularidad mínima: 0 descargas y 1 like en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-rating-h-27147739
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v20`: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Modelo base `DenRakEiw/microduck-git-pull-force-v16-169004`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base `alinalabaz/microduck-tug-cup8`: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm` (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
