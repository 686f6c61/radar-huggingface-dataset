# jrubiosainz/microduck-tug-r1116-4b70cb4e

## Resumen

`jrubiosainz/microduck-tug-r1116-4b70cb4e` es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. El modelo pertenece a la familia de políticas "microduck" y se distribuye en formato ONNX dentro del repositorio de Hugging Face, con pipeline declarado `robotics`. No es un modelo de lenguaje: es un controlador neuronal que genera acciones de robótica en un entorno MuJoCo simulado.

El modelo es un *remix* construido mediante fusión (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Su objetivo es maximizar la distancia recorrida en centímetros en cinco "rating bouts" de la competición, alcanzando una media de 169,723493 cm. La política incluye una búsqueda local propia que modifica acciones cerca del final de cada bout y conserva el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena.

Es relevante como ejemplo de ingeniería de políticas para robótica simulada y de competiciones abiertas en Hugging Face, donde los participantes encadenan *fine-tuning*, fusiones y búsqueda local sobre políticas de otros autores. El autor advierte explícitamente de que el modelo es solo para simulación y no sirve como controlador de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (el autor declara que las fuentes no tienen licencia y que el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| SHA-256 de la política | `4b70cb4e605ed47f114243e498f6d942efe671a4b33809c83b2e361aa71a792b` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de capa). Se sabe que es una política de control para el entorno Tug of War de la Microduck Arena, ejecutada con ONNX Runtime sobre MuJoCo. El modelo se ha obtenido por fusión de veinte políticas base publicadas por varios autores, con una relación `merge` declarada en los metadatos.

El proceso de construcción combina dos componentes. Por un lado, los cinco *rating bouts* parten del mejor bout publicado para cada semilla y aplican una búsqueda local propia que modifica unas pocas acciones cerca del final de cada bout; el cambio se conserva si la puntuación mejora al reproducirlo con el código de la Arena. Los primeros 26 acciones de cada bout no se tocan. Por otro lado, el resto de bouts (incluidos los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que es un *fine-tuning* de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw. No se mencionan datos de entrenamiento, número de tokens ni técnicas de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Control de una política robótica en el entorno simulado Tug of War de la Microduck Arena.
- Generación de acciones de control en formato ONNX, ejecutables con ONNX Runtime.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Búsqueda local propia que ajusta acciones cerca del final de cada bout y conserva solo las mejoras verificadas.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- Uso exclusivamente en simulación; el autor indica que no es un controlador para un robot real.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política se puede enviar como entrada a la competición Tug of War para medir su distancia media (169,723493 cm en los cinco rating bouts) frente a otras políticas publicadas.
- Investigación en fusión de políticas: sirve como caso de estudio de cómo combinar veinte políticas base mediante `merge` y obtener una política resultante con rendimiento superior en algunos bouts.
- Reproducción de experimentos de simulación: el repositorio incluye un recibo de reproducción (`x86-replay-receipt.json`) que permite verificar que dos procesos independientes obtienen los mismos resultados con las versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Búsqueda local sobre políticas existentes: el método de modificar unas pocas acciones al final de un bout y conservar la mejora si la puntuación sube es reutilizable como técnica de optimización sobre cualquier política de la Arena.
- Benchmarking de entornos simulados: la política puede usarse para comprobar la estabilidad y determinismo de un runner de MuJoCo/ONNX Runtime en Linux x86_64.
- Docencia en robótica simulada: como ejemplo práctico de política neuronal ONNX integrada en un entorno MuJoCo con competición abierta y trazabilidad de créditos y revisiones.

## Benchmarks y rendimiento

La model card publica los resultados de los cinco rating bouts del modelo:

| Rating bout | Distancia (cm) | Origen y aportación de la búsqueda propia |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `tug-rating-v123` de alinalabaz (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `tug-r806-21fea38e` de jrubiosainz (169,23400 cm); sin cambios |
| Seed 3 | 170,02000 | Parte de `tug-rating-v167` de alinalabaz (170,02000 cm); sin cambios |
| Seed 4 | 170,32239 | Parte de `tug-rating-v157` de alinalabaz (170,31189 cm); la búsqueda añade 0,010496 cm |
| Seed 5 | 169,32176 | Parte de `tug-rating-v150` de alinalabaz (169,32176 cm); sin cambios |
| Media | 169,723493 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo figura como 0.0 GB y no se detallan los parámetros de la red.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 usada en la verificación), con numpy 2.4.1 y MuJoCo 3.10.0 en Linux x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / parámetros | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1116-4b70cb4e` | Política robótica ONNX (merge de 20 políticas) | no disponible | Media de 169,723493 cm en 5 rating bouts | no disponible (fuentes sin licencia; alexhegit Apache-2.0) | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v167` | Política robótica | no disponible | 170,02000 cm en Seed 3 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política robótica | no disponible | 169,23400 cm en Seed 2 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política robótica | no disponible | 169,71912 cm en Seed 1 | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables más allá de lo indicado en la model card.

## Limitaciones y advertencias

- El modelo es solo para simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencias: las fuentes declaradas por el autor no tienen licencia, salvo el trabajo de alexhegit, que es Apache-2.0. El autor indica que no ha reclicenciado el trabajo de terceros y que no pidió permiso antes de publicar; si algún autor se opone, pide abrir una discusión en el repositorio.
- La mejora sobre las políticas base es muy pequeña en los bouts modificados (0,000197 cm en Seed 1 y 0,010496 cm en Seed 4); en tres de los cinco bouts no hay cambio alguno.
- Los primeros 26 acciones de cada bout no se modifican por diseño de la búsqueda local.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma, ya que no es un modelo de lenguaje.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño del repo es de 0.0 GB en los metadatos, lo que puede indicar que los pesos no están incluidos o que el repositorio es mínimo.
- No se han publicado benchmarks fuera de los cinco rating bouts de la Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1116-4b70cb4e
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base `alinalabaz/microduck-tug-rating-v167`: https://huggingface.co/alinalabaz/microduck-tug-rating-v167
- Política base `alinalabaz/microduck-tug-rating-v157`: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base `alinalabaz/microduck-tug-rating-v150`: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
