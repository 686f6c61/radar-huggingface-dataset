# jrubiosainz/microduck-tug-r1500-59f59321

## Resumen

`jrubiosainz/microduck-tug-r1500-59f59321` es una política de control para robótica simulada, concretamente una entrada para la competición Tug of War de la Microduck Arena. Lo publica el usuario `jrubiosainz` y se distribuye como un modelo ONNX asociado a la librería `microduck` y al pipeline `robotics`. El modelo no es un modelo de lenguaje: es una red neuronal de política entrenada para controlar el comportamiento de un robot en un entorno de simulación MuJoCo, por lo que sus capacidades se limitan a la generación de acciones de control motor en ese escenario.

El modelo es un remix construido mediante fusión de pesos (`base_model_relation: merge`) de diecinueve checkpoints publicados por distintos autores en la misma arena. Su rendimiento se mide en centímetros de distancia recorrida durante los "rating bouts": alcanza una media de 169,841213 cm en cinco semillas, con mejoras propias de su búsqueda en dos de ellas (seed 4: de 170,31189 a 170,76561 cm; seed 5: incremento de 0,000006 cm). El autor advierte explícitamente de que se trata de una simulación y no de un controlador para un robot real.

Es relevante en el contexto de la comunidad de robótica open source de Hugging Face como ejemplo de ingeniería evolutiva en arena: búsqueda iterativa sobre políticas existentes, verificación reproducible en dos procesos independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y trazabilidad mediante SHA-256. El repo ocupa 0,0 GB, reflejando que se trata de una política pequeña en comparación con modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para simulación MuJoCo (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; el modelo describe la ejecución con ONNX Runtime 1.24.4, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; el autor indica que las fuentes mezcladas no declaran licencia salvo alexhegit/microduck-tug-rocm, que es Apache-2.0 y cuyo texto se incluye |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión (`merge`) de diecinueve políticas publicadas por autores de la Microduck Arena: checkpoints de `alinalabaz` (tug-rating-v7, v19, v20, v21, v22, v157, v205, v206, tug-cup8), `DenRakEiw` (git-pull-force-v16, v17, rating-v2, songkran-duck-tug14), `rumezhak` (tug-cup7-tug14-search-own), `alexhegit` (tug-rocm) y `jrubiosainz` (tug-cup7-rocm-2c9884b2, tug-cup7-rocm-acf0caaa, tug-cup8-a66-g66-centre, tug-r806-21fea38e). No se publican detalles de la arquitectura interna (número de capas, ancho de red, función de activación) ni de los algoritmos de entrenamiento más allá de la naturaleza evolutiva de la búsqueda.

El proceso de entrenamiento descrito por el autor es una búsqueda sobre políticas existentes: cada "rating bout" parte del mejor bout publicado para esa semilla; la búsqueda modifica unas pocas acciones cerca del final del bout, lo reejecuta con el código de la propia arena y conserva el cambio cuando mejora la puntuación. Las primeras 26 acciones de cada bout no se tocan. Los bouts de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, a su vez un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`. La reproducibilidad se verificó en dos procesos Linux x86_64 independientes en el runner 5 de la arena, con hash SHA-256 `59f59321cd818b79fe846684fb11bdbadc2c60f14c27016621eea13403517709`.

## Capacidades

- Generación de acciones de control para el robot simulado en la tarea Tug of War de la Microduck Arena.
- Ejecución de bouts de competición ("rating bouts" y "cup bouts") en simulación MuJoCo.
- Inferencia sobre ONNX Runtime (versión verificada 1.24.4 en numpy 2.4.1 / MuJoCo 3.10.0).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de pensamiento (thinking mode).
- Comportamiento determinista verificable: dos procesos independientes produjeron los mismos cinco resultados y el mismo trazado (`x86-replay-receipt.json`).

## Casos de uso

- Competición en la Microduck Arena: uso previsto del modelo como entrada en la modalidad Tug of War, donde se evalúa la distancia en centímetros obtenida por el robot simulado.
- Investigación en búsqueda evolutiva sobre políticas: el modelo sirve como ejemplo reproducible de búsqueda local sobre acciones finales de episodio (modifica unas pocas acciones al final del bout y conserva la mejora si puntúa más alto).
- Punto de partida para nuevos remixes: otras entradas pueden partir de esta política como base para fusiones o búsquedas posteriores, dado que el autor publica los resultados por semilla y la procedencia.
- Validación de reproducibilidad en entornos MuJoCo/ONNX: utilizable como caso de prueba de pipelines que despliegan políticas ONNX con ONNX Runtime y verificación de hash de artefactos.
- Estudio de metodologías de experimentación abierta: la model card documenta créditos, revisiones exactas y cadenas de dependencias entre políticas, siendo útil como plantilla de trazabilidad para repositorios de robótica.
- Benchmarking interno de la arena: el rendimiento medio de 169,841213 cm y los valores por semilla (169,77596, 169,23400, 170,02033, 170,76561 y 169,41016 cm) sirven como cifras de referencia para comparar nuevas políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas propias de la arena (distancia en centímetros por "rating bout"). Los valores documentados son:

| Rating bout | cm resultantes | cm de origen | Mejora propia | Fuente de origen |
|---|---|---|---|---|
| Seed 1 | 169,77596 | 169,77596 | 0 | alinalabaz `tug-rating-v206` |
| Seed 2 | 169,23400 | 169,23400 | 0 | jrubiosainz `tug-r806-21fea38e` |
| Seed 3 | 170,02033 | 170,02033 | 0 | alinalabaz `tug-rating-v205` |
| Seed 4 | 170,76561 | 170,31189 | +0,453722 | alinalabaz `tug-rating-v157` |
| Seed 5 | 169,41016 | 169,41016 | +0,000006 | alinalabaz `tug-rating-v206` |
| Media | 169,841213 | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0,0 GB, por lo que se trata de una política pequeña que probablemente cabe en CPU y GPU de consumo, pero no se publican cifras).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el autor documenta únicamente ejecución verificada en dos procesos Linux x86_64 del runner de la arena.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 en las pruebas del autor); el entorno de ejecución requiere además numpy 2.4.1 y MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Todos los modelos comparables son políticas del mismo ecosistema Microduck Arena, con el mismo formato (ONNX) y la misma finalidad (simulación Tug of War):

| Modelo | Parametros | Contexto | Rendimiento en arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1500-59f59321` | no disponible | no disponible | media de 169,841213 cm en 5 rating bouts | no disponible (fuentes mayoritariamente sin licencia declarada; Apache-2.0 en una de ellas) | público en Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v206` | no disponible | no disponible | 169,77596 cm (seed 1) y 169,41016 cm (seed 5) según los datos de origen del remix | no disponible | público en Hugging Face (fuente citada en la model card) |
| `alinalabaz/microduck-tug-rating-v205` | no disponible | no disponible | 170,02033 cm (seed 3) según los datos de origen del remix | no disponible | público en Hugging Face (fuente citada) |
| `alinalabaz/microduck-tug-rating-v157` | no disponible | no disponible | 170,31189 cm (seed 4) según los datos de origen del remix | no disponible | público en Hugging Face (fuente citada) |

La comparativa solo puede hacerse con las cifras correspondientes a las semillas documentadas para cada fuente; no hay datos comparativos de arquitectura, parámetros ni licencias más allá de lo indicado.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Sesgos conocidos: no disponibles. El comportamiento está optimizado para las semillas y el entorno de la Microduck Arena evaluados, no para generalización fuera de ellos.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí riesgo de comportamiento no deseado fuera del entorno simulado de entrenamiento.
- Limitaciones de contexto o idioma: no aplicable (no es un modelo de lenguaje); el modelo no dispone de ventana de contexto.
- Restricciones de licencia para uso comercial: el autor declara que las fuentes, salvo `alexhegit/microduck-tug-rocm` (Apache-2.0), no declaran licencia, que no relicenzan el trabajo ajeno y que no pidieron permiso a los autores antes de publicar; si algún autor objeta, pide abrir una discusión en el repositorio. El uso comercial queda por tanto en una zona legal incierta.
- Caveat de producción: no debe usarse en producción fuera del entorno de competición simulado; el autor documenta la reproducibilidad solo en el runner 5 de la arena con versiones específicas de numpy, MuJoCo y ONNX Runtime.
- El repo no tiene descargas ni likes en el momento de la consulta, lo que limita la evidencia externa de uso.

## Enlaces

- [Hugging Face: jrubiosainz/microduck-tug-r1500-59f59321](https://huggingface.co/jrubiosainz/microduck-tug-r1500-59f59321)
- [Microduck Arena (Space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [Modelo base: jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [Modelo base: alinalabaz/microduck-tug-rating-v206](https://huggingface.co/alinalabaz/microduck-tug-rating-v206)
- [Modelo base: jrubiosainz/microduck-tug-r806-21fea38e](https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e)
- [Modelo base: alinalabaz/microduck-tug-rating-v205](https://huggingface.co/alinalabaz/microduck-tug-rating-v205)
- [Modelo base: alinalabaz/microduck-tug-rating-v157](https://huggingface.co/alinalabaz/microduck-tug-rating-v157)
- [Modelo base: rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [Modelo base: DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [Modelo base: alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
