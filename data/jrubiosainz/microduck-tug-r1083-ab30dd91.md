# jrubiosainz/microduck-tug-r1083-ab30dd91

## Resumen

`jrubiosainz/microduck-tug-r1083-ab30dd91` es una política de control para el entorno de simulación Tug of War de la plataforma Microduck Arena, desarrollada por el usuario de Hugging Face jrubiosainz. No es un modelo de lenguaje ni un sistema de propósito general: es una red neuronal exportada a ONNX que genera acciones de control para un robot simulado en MuJoCo, evaluada según la distancia en centímetros que logra en cada "bout" o combate de la competición.

El modelo es un "remix" construido por fusión (`merge`) de veinte políticas previas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Su aportación propia es una búsqueda local que modifica unas pocas acciones cerca del final de cada bout y conserva el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena. El resultado son cinco bouts de rating con una media de 169,72 cm.

Es relevante ahora como ejemplo de ingeniería colaborativa y evaluación reproducible en robótica simulada: la model card documenta el hash SHA-256 de la política, un recibo de repetición en dos procesos Linux x86_64 independientes y la trazabilidad exacta de cada fuente. No obstante, el autor advierte explícitamente de que se trata de un modelo solo para simulación y no de un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal exportada a ONNX; librería `microduck`, pipeline `robotics`) |
| Parametros totales | No disponible (el tamaño del repositorio es de 0,0 GB según Hugging Face) |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible (política de control por pasos de simulación; la model card indica que las primeras 26 acciones de cada bout no se modifican) |
| Tipos de cuantizacion | No disponible (pesos en ONNX) |
| Idiomas soportados | No aplica (modelo de control robótico; no disponible como modelo lingüístico) |
| Licencia | No disponible (los orígenes declaran mayoritariamente ausencia de licencia; alexhegit publica bajo Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de bloque). Lo que sí se documenta es el proceso de construcción y evaluación: la política es el resultado de una fusión de veinte modelos base, entre ellos `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v163`, `v157`, `v150`, `v22`, `v21`, `v20`, `v19`, `v7`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `v16-169004`, `rating-v2-169002`, `songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `acf0caaa`.

Sobre esa base, el autor aplica una búsqueda local que altera un pequeño número de acciones al final de cada bout. Cada modificación se reproduce con el código propio de la Arena (entorno MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4) y se mantiene solo si la puntuación mejora. La evidencia de repetibilidad se aporta mediante dos procesos Linux x86_64 independientes en el runner 5 de la Arena, que produjeron los mismos cinco resultados y la misma traza, junto con el archivo `x86-replay-receipt.json`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de acciones de control para el robot simulado en el entorno Tug of War de Microduck Arena.
- Evaluación por bout con semillas (seeds) concretas: la model card reporta resultados para los seeds 1 a 5.
- Fusión de políticas (`base_model_relation: merge`) a partir de veinte modelos de la comunidad.
- Exportación a ONNX para inferencia con ONNX Runtime.
- Reproducibilidad verificable: hash SHA-256 de la política (`ab30dd91d4f17935f6897a4079dc65ba2118eba2e088e591d4b870359a469c35`) y recibo de repetición en dos procesos independientes.
- Trazabilidad de fuentes: archivo `NOTICE` con la revisión exacta de cada origen.
- No dispone de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Competición en Microduck Arena: la política se sube como entrada al space oficial de la Arena para competir en la categoría Tug of War, donde se compara con otras políticas por distancia alcanzada.
- Investigación en optimización de políticas por búsqueda local: sirve como referencia metodológica de cómo modificar acciones terminales de un bout y validar la mejora con el simulador oficial.
- Reproducción de resultados en robótica simulada: el hash y el recibo de repetición permiten auditar que los 169,72 cm de media se obtienen de forma determinista en el entorno MuJoCo documentado.
- Benchmarking de políticas de control: los cinco resultados por seed (169,72; 169,23; 170,02; 170,32; 169,32 cm) pueden usarse como línea base para comparar nuevas políticas de la comunidad.
- Estudio de fusiones de modelos en robótica: permite analizar el efecto de combinar veinte políticas previas de distintos autores en un único punto de operación.
- Docencia y divulgación sobre evaluación reproducible en IA: el formato de model card con evidencia de repetición y créditos detallados es un ejemplo práctico de buenas prácticas de trazabilidad.

## Benchmarks y rendimiento

La model card reporta los resultados de los cinco bouts de rating del modelo (distancia en centímetros):

| Bout | Resultado (cm) | Origen y aportación del remix |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `alinalabaz/tug-rating-v123` (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `jrubiosainz/tug-r806-21fea38e` (169,23400 cm); sin cambios |
| Seed 3 | 170,01994 | Parte de `alinalabaz/tug-rating-v163` (170,01994 cm); sin cambios |
| Seed 4 | 170,31975 | Parte de `alinalabaz/tug-rating-v157` (170,31189 cm); la búsqueda añade 0,007862 cm |
| Seed 5 | 169,32176 | Parte de `alinalabaz/tug-rating-v150` (169,32176 cm); sin cambios |
| Media | 169,722953 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje. Tampoco se proporcionan datos de comparación numérica con políticas distintas de las citadas como origen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se publica el número de parámetros, aunque por el formato ONNX y el tipo de tarea se trata presumiblemente de una red pequeña.
- GPU recomendadas: no disponibles; la model card no especifica hardware de referencia. La evaluación se realizó en CPU dentro de un runner Linux x86_64.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras consumer GPU; el despliegue está orientado a CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Python con numpy 2.4.1 y MuJoCo 3.10.0, según el entorno de evaluación documentado.
- Latencia y throughput estimados: no disponibles. La model card solo indica que cada bout se reproduce en el runner de la Arena y que se verificó la coincidencia de resultados y trazas en dos procesos independientes.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado documentado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1083-ab30dd91` (este) | Política ONNX, fusión de 20 modelos | Media 169,72 cm en 5 bouts | No disponible | Hugging Face, 0 descargas, 0 likes (28-12-2026) |
| `alinalabaz/microduck-tug-rating-v123` | Política base del seed 1 | 169,71912 cm en ese bout | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v163` | Política base del seed 3 | 170,01994 cm en ese bout | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política base del seed 4 | 170,31189 cm en ese bout | No disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política de la comunidad | No disponible | Apache-2.0 | Hugging Face |

La comparación solo puede hacerse bout a bout, ya que cada fuente de este remix es mejor en un seed concreto y la model card no publica las medias de las políticas base.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencias: la mayoría de las fuentes declaran no tener licencia; solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye. La model card indica que ninguno de los trabajos se relicencia y que no se pidió permiso a los autores antes de publicar la entrada.
- Reclamaciones de autoría: el autor invita a abrir una discusión en el repositorio si algún autor original objeta el uso de su política.
- Mejora marginal: en tres de los cinco bouts el resultado no cambia respecto a la fuente; en otros dos, la ganancia es de 0,000197 cm y 0,007862 cm, es decir, del orden de micrómetros a centésimas de milímetro en el simulador.
- Alcance restringido: la puntuación de un seed concreto depende del bout de partida; la política no se ha evaluado fuera de los semillas documentadas.
- Sin datos de sesgo, alucinación o idioma aplicables al no ser un modelo de lenguaje.
- Reproducibilidad condicionada al entorno: los resultados se verifican con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones podrían alterar la traza.
- Repositorio sin señales de validación social: 0 descargas y 0 likes en el momento de la consulta; la información de la model card es la única evidencia disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1083-ab30dd91
- Space de Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base del seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base del seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base del seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v163
- Política base del seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base del seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política de referencia para los bouts de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
