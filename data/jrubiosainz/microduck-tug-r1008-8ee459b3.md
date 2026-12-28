# jrubiosainz/microduck-tug-r1008-8ee459b3

## Resumen

`microduck-tug-r1008-8ee459b3` es una política de control para robótica publicada por el usuario jrubiosainz dentro del ecosistema Microduck, un conjunto de modelos y competiciones en simulación organizado en torno a la Microduck Arena de Pollen Robotics. El modelo está etiquetado con el pipeline `robotics` y la librería `microduck`, y su propósito es resolver la prueba de "Tug of War" (tirar de la cuerda) en simulación. No es un modelo de lenguaje: es una política que produce acciones de control en un entorno MuJoCo.

Técnicamente, el repositorio se presenta como un *merge* o *remix* de hasta 20 modelos base publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con un post-procesado propio denominado "search remix". La política se distribuye en formato ONNX y se evalúa sobre cinco semillas de la competición, obteniendo una media de 169,720145 cm. El repositorio tiene un tamaño declarado de 0,0 GB, no incluye licencia explícita y no declara idiomas, lo que encaja con un artefacto de simulación de nicho y no con un modelo de propósito general.

Su relevancia es acotada pero clara para la comunidad de robótica simulada: documenta de forma trazable la cadena de ascendencia de una política ganadora, incluye un hash SHA-256 verificable y un recibo de replicación en dos procesos Linux x86_64 independientes, lo que permite auditar los resultados. Es, en la práctica, un ejemplo de ingeniería reproducible aplicada a un benchmark de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; se distribuye como grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que las fuentes declaran licencias dispares: Apache-2.0 para el trabajo de alexhegit y sin licencia para el resto) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí documenta es el procedimiento de construcción: el modelo es un *merge* con relación `merge` respecto a veinte modelos base, entre ellos `alinalabaz/microduck-tug-rating-v123`, `v66`, `v153`, `v116`, `v150`, `v22`, `v21`, `v20`, `v19`, `v7` y `cup8`; `DenRakEiw/microduck-git-pull-force-v17-169005`, `v16-169004`, `rating-v2-169002` y `songkran-duck-tug14`; `rumezhak/microduck-tug-cup7-tug14-search-own`; `alexhegit/microduck-tug-rocm`; y `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `acf0caaa` y `cup8-a66-g66-centre`.

El entrenamiento declarado consiste en una búsqueda local sobre los últimos pasos de cada episodio: el autor parte del mejor episodio publicado para cada semilla, modifica un pequeño número de acciones cerca del final del combate, lo reproduce con el código propio de la Arena y conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada episodio no se tocan. Para el resto de episodios (todos los de copa) se emplea la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un *fine-tuning* de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/songkran-duck-tug14`. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF o DPO, lo cual es esperable en una política de control y no en un modelo generativo.

## Capacidades

- Control de una política de "Tug of War" en simulación MuJoCo, no de un robot real (el autor lo advierte explícitamente).
- Generación de secuencias de acciones de control a partir de observaciones del entorno simulado.
- Evaluación reproducible sobre cinco semillas de la competición con resultados numéricos declarados.
- Búsqueda local de acciones con reproducción en el código de la Arena para validar mejoras.
- Distribución en ONNX para ejecución con ONNX Runtime (versión 1.24.4 en la evidencia declarada).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga en el espacio de la Arena y se ejecuta en las cinco semillas de rating para reproducir la media de 169,720145 cm.
- Auditoría de cadenas de ascendencia en modelosfusionados: el repositorio permite reconstruir qué política aporta cada tramo del episodio, útil para estudiar cómo se acumulan mejoras en un benchmark de control.
- Reproducción de resultados en CI: con el hash SHA-256 de la política y el recibo `x86-replay-receipt.json` es posible montar una verificación automática en dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Investigación en búsqueda local sobre políticas de control: el método de modificar solo las acciones finales y conservar el cambio si mejora la puntuación sirve como línea base para experimentos de optimización de trayectorias.
- Benchmarking de infraestructura de simulación: al ser un artefacto ONNX pequeño y determinista, es adecuado para medir latencia y consistencia de runners de MuJoCo en distintas plataformas.
- Docencia en robótica simulada: la cadena de *merges* y la tabla de puntuaciones por semilla ofrecen un caso práctico de trazabilidad y atribución en modelos compuestos.
- Comparación de estrategias de *fine-tuning* frente a *merging*: las ganancias declaradas (por ejemplo, 0,834751 cm en la semilla 4 frente a 169,47455 cm de partida) permiten contrastar ambos enfoques con números concretos.

## Benchmarks y rendimiento

Resultados declarados en la model card para la prueba de rating (distancia en centímetros):

| Semilla | Resultado (cm) | Punto de partida | Ganancia de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | 0,000197 cm |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | 0,101489 cm |
| Seed 3 | 170,01635 | `alinalabaz/tug-rating-v153` (170,01635 cm) | sin cambios |
| Seed 4 | 170,30930 | `alinalabaz/tug-rating-v116` (169,47455 cm) | 0,834751 cm |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,720145 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio se declara como 0,0 GB y el artefacto es un grafo ONNX, por lo que la huella debería ser mínima, pero no se publica una cifra.
- GPU recomendadas: no disponible. La evidencia de ejecución se refiere a procesos Linux x86_64 con ONNX Runtime, sin especificar acelerador.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el formato y el tamaño declarado es razonable esperar ejecución en CPU, pero no hay confirmación en la documentación.
- Opciones de despliegue: ONNX Runtime 1.24.4 (versión usada en la evidencia), MuJoCo 3.10.0 y numpy 2.4.1 sobre el runner de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado declarado | Licencia | Relación con este modelo |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | Política ONNX para Microduck Arena | 169,71912 cm (Seed 1) | no disponible | Fuente directa de la semilla 1; este modelo la mejora en 0,000197 cm |
| `alinalabaz/microduck-tug-rating-v116` | Política ONNX para Microduck Arena | 169,47455 cm (Seed 4) | no disponible | Fuente directa de la semilla 4; este modelo la mejora en 0,834751 cm |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX para Microduck Arena | no disponible | no disponible | Ancestro de la red que juega los episodios de copa |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX para Microduck Arena | no disponible | no disponible | Red usada por este modelo en todos los episodios de copa |

Los parámetros, la longitud de contexto y el rendimiento en tareas generales no son comparables porque estos modelos no son modelos de lenguaje; la única métrica compartida es la distancia obtenida en la Arena.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es solo para simulación y no es un controlador válido para un robot real.
- La evaluación se limita a cinco semillas de la prueba de rating y a episodios de copa; no hay resultados fuera de ese conjunto.
- La licencia no está declarada y las fuentes presentan situaciones dispares: alexhegit publica bajo Apache-2.0 (texto incluido en el repositorio), pero el resto no declara licencia y el autor indica que no las relicencia ni pidió permiso previo a esos autores. Para uso comercial o redistribución esto es un riesgo legal relevante.
- La cadena de *merges* es larga (veinte modelos base) y la atribución de cada mejora depende de las tarjetas de los modelos intermedios, no verificables desde este repositorio.
- El autor no documenta arquitectura, número de parámetros ni procedimiento de entrenamiento más allá de la búsqueda local descrita, lo que limita la reproducibilidad del método.
- No se declaran sesgos, idiomas ni riesgos de alucinación porque el modelo no es generativo; esas categorías no aplican.
- El hash SHA-256 (`8ee459b34c82004acc73bac4bab1e9f72c62db9416dfee5ba7979565ccd04a84`) y el recibo de replicación son la única garantía de integridad; conviene verificarlos antes de usar el artefacto en cualquier flujo automatizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1008-8ee459b3
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base directo principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
