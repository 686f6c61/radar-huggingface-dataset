# jrubiosainz/microduck-tug-r1397-6a398781

## Resumen

`microduck-tug-r1397-6a398781` es una política de control para robots simulados publicada por jrubiosainz en el contexto de la Microduck Arena de Pollen Robotics. El modelo resuelve una tarea concreta de robótica simulada: el juego del Tug of War (tirar de la cuerda) sobre el entorno Microduck, que se ejecuta en MuJoCo y se distribuye en formato ONNX. Se trata de un modelo base de tipo policy, no de un modelo de lenguaje: no genera texto ni código, sino acciones de control para un agente.

Técnicamente es un remix construido por fusión (merge) de diecinueve políticas previas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, jrubiosainz). El autor describe un proceso de búsqueda local que modifica unas pocas acciones cerca del final de cada combate de rating y conserva el cambio cuando la puntuación mejora al reproducirlo con el código de la Arena. El resultado declarado es una media de 169,737749 cm en cinco combates de rating, con los primeros 26 acciones de cada combate sin tocar.

Su relevancia es acotada pero clara para quien investiga política robótica simulada o competiciones tipo arena: muestra un patrón de mejora incremental por merging y búsqueda verificable, con trazabilidad de revisiones y hashes. El modelo está marcado explícitamente como solo para simulación y no como controlador para un robot real. El repositorio ocupa 0,0 GB publicados y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para robótica simulada (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la politica | `6a398781788c3964518e6dc3e63f8905c43b15502d09e7a6d799e4d1cf958c4d` |
| Relacion con modelos base | merge |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura interna de la red (número de capas, dimensión de las capas ocultas, tipo de activación ni tamaño en parámetros). Lo que sí documenta el autor es el linaje de la política: el modelo es un merge realizado sobre diecinueve modelos base, entre ellos `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `DenRakEiw/microduck-git-pull-force-v17zw-169727862` y `alinalabaz/microduck-tug-rating-v187`. Para los combates de copa, la red utilizada es la de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

El procedimiento de entrenamiento declarado es una búsqueda sobre acciones concretas: cada combate de rating parte del mejor combate publicado para esa semilla, se proponen cambios en unas pocas acciones cercanas al final del episodio, se reproduce el episodio con el código de la Arena y se mantiene el cambio solo si la puntuación en centímetros mejora. En el seed 1 la búsqueda añade 0,049645 cm sobre los 169,71912 cm de partida; en los seeds 2, 3, 4 y 5 el resultado queda sin cambios respecto a sus fuentes. No se menciona RLHF, DPO ni ningún otro paradigma de ajuste aparte de esta búsqueda y de los fine-tunings heredados de los modelos base.

## Capacidades

- Control de agente en el entorno Microduck para la tarea Tug of War en simulación.
- Producción de secuencias de acciones evaluadas en MuJoCo dentro del código de la Microduck Arena.
- Ejecución mediante el paquete `microduck` y pesos en ONNX.
- Compatibilidad declarada con ONNX Runtime (el autor cita 1.24.4) y numpy 2.4.1 en su entorno de verificación.
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 sobre el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües.
- No es un controlador para un robot real; la propia model card lo restringe a simulación.

## Casos de uso

- Investigación en merging de políticas: el modelo sirve como ejemplo documentado de fusión de diecinueve políticas con linaje completo, útil para estudiar cómo se combinan checkpoints de policy sin reentrenar desde cero.
- Búsqueda local sobre secuencias de acciones: el método descrito (modificar acciones finales y conservar solo si la métrica mejora) es directamente replicable en otras tareas de la Arena con evaluación determinista.
- Competiciones de arena: como entrada publicada para la Tug of War de Microduck Arena, con resultados por seed trazables a sus fuentes.
- Verificación de reproducibilidad de políticas: el repositorio incluye `x86-replay-receipt.json`, lo que permite auditar que dos procesos independientes obtienen los mismos resultados y la misma traza.
- Análisis de atribución de autoría en modelos derivados: la tabla de rating indica qué combate parte de qué autor y cuánto añadió la búsqueda propia (0,049645 cm en el seed 1, 0,0 cm en el resto), lo que facilita atribuir contribuciones.
- Referencia para pipelines de policy en ONNX: la política se ejecuta con ONNX Runtime y numpy sin dependencias de framework de entrenamiento, un patrón útil para desplegar políticas en entornos de evaluación ligera.

## Benchmarks y rendimiento

Se presentan los resultados por seed publicados por el autor en los combates de rating de la Tug of War. La métrica es la distancia en centímetros: a mayor valor, mejor resultado en esta tarea.

| Combate | cm | Punto de partida | Contribucion propia |
|---|---|---|---|
| Seed 1 | 169,76876 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,049645 cm |
| Seed 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02024 | DenRakEiw `git-pull-force-v17zw-169727862` (170,02024 cm) | sin cambios |
| Seed 4 | 170,34390 | DenRakEiw `git-pull-force-v17zw-169727862` (170,34390 cm) | sin cambios |
| Seed 5 | 169,32185 | alinalabaz `tug-rating-v187` (169,32185 cm) | sin cambios |
| Media | 169,737749 | — | +0,049645 cm en un seed |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible; no aplican a un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio declara 0,0 GB publicados y los pesos son ONNX, pero no se indica tamaño en parámetros ni tamaño en disco del fichero de pesos.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no evaluable por falta de datos de tamaño y memoria; por el formato ONNX y las dependencias citadas (ONNX Runtime 1.24.4, numpy 2.4.1), la inferencia puede ejecutarse en CPU en el entorno de la Arena.
- Opciones de despliegue: la librería `microduck` con pesos ONNX y ONNX Runtime; el entorno de verificación del autor es Linux x86_64 (runner 5 de la Arena).
- Latencia y throughput: no disponibles.
- Entorno de simulación: MuJoCo 3.10.0 para la ejecución de los episodios.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado publicado | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1397-6a398781` | Política ONNX, merge de 19 políticas | 169,737749 cm de media en 5 combates de rating | No aplica | no disponible | Pública en HF, 0 descargas |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política usada para los combates de copa | no disponible | No aplica | no disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v123` | Política base del seed 1 | 169,71912 cm en seed 1 | No aplica | no disponible | Pública en HF |
| `DenRakEiw/microduck-git-pull-force-v17zw-169727862` | Política base de los seeds 3 y 4 | 170,02024 cm (seed 3) y 170,34390 cm (seed 4) | No aplica | no disponible | Pública en HF |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | No aplica | Apache-2.0 | Pública en HF |

No se dispone de cifras de parámetros ni de tamaño de pesos para ninguna de las alternativas.

## Limitaciones y advertencias

- Restricción explícita de la model card: es solo para simulación y no es un controlador para un robot real.
- Licencia no disponible para el modelo publicado. La model card indica que las fuentes tienen licencias variadas: la de alexhegit es Apache-2.0 y su texto se incluye en `NOTICE`, mientras que las demás fuentes no declaran licencia y no se relicencian aquí. Antes de un uso comercial debe aclararse la situación legal de cada componente.
- El autor reconoce que no pidió permiso a los autores de los modelos base antes de publicar y ofrece abrir una discusión en el repositorio si algún autor presenta objeción; esto implica riesgo de retirada o reclamación sobre el repositorio.
- La mejora declarada sobre los puntos de partida se limita a 0,049645 cm en un único seed de cinco; en los otros cuatro combates el resultado es idéntico a la fuente.
- Los resultados dependen del entorno concreto (versiones de numpy, MuJoCo y ONNX Runtime citadas) y de las cinco semillas evaluadas; no se reportan intervalos de confianza ni número de episodios por semilla.
- El modelo no conserva las primeras 26 acciones de cada combate: por diseño, esas acciones provienen de las políticas base.
- No hay información sobre sesgos, robustez a perturbaciones ni comportamiento fuera de las condiciones de la Arena. El riesgo de alucinación no aplica al no ser un modelo generativo de texto.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1397-6a398781
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Modelo base `DenRakEiw/microduck-git-pull-force-v17zw-169727862`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zw-169727862
- Modelo base `alinalabaz/microduck-tug-rating-v187`: https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
