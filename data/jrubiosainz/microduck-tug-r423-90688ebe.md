# jrubiosainz/microduck-tug-r423-90688ebe

## Resumen

`microduck-tug-r423-90688ebe` es una política de control para la competición **Microduck Arena: Tug of War**, un entorno de robótica simulado alojado en Hugging Face Spaces (pollen-robotics/microduck-arena). Lo publica el usuario `jrubiosainz` y no es un modelo de lenguaje, sino una política neuronal exportada en ONNX que genera secuencias de acciones para un robot bípedo tipo Microduck que debe tirar de una cuerda en un entorno MuJoCo.

El modelo es un **merge/remix** de 20 políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Cada uno de los cinco "rating bouts" parte de la mejor política publicada para esa semilla y aplica una búsqueda local sobre los valores de acción, conservando el cambio solo si la puntuación en el código del Arena mejora. La media de los cinco bouts es de 169,043268 cm.

Es relevante en el contexto de la Microduck Arena como ejemplo de **evolución competitiva de políticas de control de bajo nivel**: modelos minúsculos, sin licencia clara en muchos casos, entrenados o ajustados por la comunidad y evaluados con benchmarks reproducibles (replays en Linux x86_64 con MuJoCo y ONNX Runtime). Su tamaño real y arquitectura no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control neuronal; red descrita en la model card como "the network", sin capas ni dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por episodio; se menciona que las primeras 26 acciones de cada bout no se modifican) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplicable (modelo de control robótico, no de texto) |
| Licencia | no disponible en la ficha; la model card indica que las fuentes de terceros no declaran licencia salvo el trabajo de alexhegit (Apache-2.0) |
| Formato de pesos | ONNX (exportado; el README referencia un fichero SHA-256 del policy y un `x86-replay-receipt.json`) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura de la red. La model card indica que la política se exporta a ONNX y se ejecuta con ONNX Runtime 1.24.4 bajo MuJoCo 3.10.0 y numpy 2.4.1. El modelo deriva de un merge de 20 políticas base (`base_model_relation: merge`), entre ellas `microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v7…v69`, `DenRakEiw/microduck-git-pull-force-v16/v17/…`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y `DenRakEiw/microduck-songkran-duck-tug14`.

El proceso de entrenamiento documentado es de **búsqueda local post-hoc**: para cada bout de rating se toma la mejor política publicada para esa semilla y se ajustan unos pocos valores de acción al final del episodio; la modificación se acepta solo si la puntuación aumenta al reproducirla con el código del Arena. En el seed 5 se ajustaron 25 valores de acción sin mejora en la puntuación (168,55804 cm igual). Los bouts de cup se ejecutan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/songkran-duck-tug14`. No se documentan datos de entrenamiento, número de tokens ni uso de RLHF/DPO (no aplicable).

## Capacidades

- Control de un robot simulado Microduck para la tarea Tug of War (tirar de una cuerda en MuJoCo).
- Generación de secuencias de acciones reproducibles: dos procesos independientes en Linux x86_64 (runner 5 del Arena) produjeron los mismos cinco resultados y la misma traza.
- Puntuación media en los cinco bouts de rating: **169,043268 cm** (ver tabla de benchmarks).
- Ejecución mediante ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0.
- Sin capacidades de lenguaje, visión, tool calling, agentes ni multilingüe (no aplicable).
- Restricción explícita: **solo simulación, no es un controlador para un robot real**.

## Casos de uso

- **Evaluación comparativa en la Microduck Arena**: subir la política al Space `pollen-robotics/microduck-arena` y medir su puntuación en los bouts de Tug of War frente a las políticas publicadas; sirve para verificar mejoras marginales de búsqueda local sobre políticas base.
- **Reproducción de resultados**: usar el `x86-replay-receipt.json` y el SHA-256 del policy (`90688ebe…`) para replicar los cinco bouts en un entorno Linux x86_64 y confirmar la trazabilidad de la puntuación media.
- **Punto de partida para nueva búsqueda local**: las políticas base identificadas en la model card (alinalabaz, DenRakEiw, rumezhak) actúan como semillas para experimentos de ajuste de acciones al final del episodio.
- **Investigación sobre merging de políticas de control**: el modelo es un caso documentado de merge de 20 políticas sin arquitectura publicada, útil para estudiar cómo combinar pesos de políticas pequeñas de la comunidad.
- **Validación de pipelines MuJoCo + ONNX Runtime**: la ficha documenta versiones exactas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1), por lo que puede servir como referencia reproducible de ese stack.
- **Docencia sobre benchmarking reproducible**: permite discutir la diferencia entre mejora real y ajuste de unos pocos valores de acción finales (0,000721 cm a 0,085580 cm de ganancia según el seed).

## Benchmarks y rendimiento

Datos aportados por la model card (puntuación en cm de los bouts de rating de Tug of War):

| Rating bout | Puntuación (cm) | Fuente base | Mejora añadida por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,07293 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,001496 cm |
| Seed 2 | 169,21809 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,085580 cm |
| Seed 3 | 168,89721 | alinalabaz `tug-rating-v69` (168,82384 cm) | +0,073361 cm |
| Seed 4 | 169,47007 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000721 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | 0 cm; 25 valores de acción ajustados |
| **Media** | **169,043268** | — | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a una política de control robótico.

## Requisitos de hardware

- **VRAM estimada**: no disponible (tamaño del repositorio: 0,0 GB; el modelo es una política pequeña, pero el número exacto de parámetros no se publica).
- **GPU recomendadas**: no disponible. El autor informa de ejecución en CPU Linux x86_64 (runner 5 del Arena) con ONNX Runtime 1.24.4, sin GPU.
- **Consumer GPU**: previsiblemente cabe en cualquier GPU consumer, pero no hay especificación publicada.
- **Despliegue**: ONNX Runtime (versión verificada 1.24.4) sobre MuJoCo 3.10.0 y numpy 2.4.1; el Space `pollen-robotics/microduck-arena` ejecuta la política.
- **Latencia y throughput**: no disponibles; solo se reporta que dos procesos independientes generaron los mismos cinco resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / episodio | Puntuación ratings (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r423-90688ebe` | Política ONNX para Tug of War | 5 bouts de rating + bouts de cup | 169,043268 (media) | no disponible (fuentes sin licencia salvo Apache-2.0 parcial) | Hugging Face, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX (fuente del cup) | bouts de cup y resto de bouts | no publicado en esta ficha | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base de rating | — | 169,13251 (seed 2) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política base de rating | — | 169,07144 (seed 1) | no disponible | Hugging Face |

## Limitaciones y advertencias

- **Solo simulación**: la propia model card advierte de que **no es un controlador para un robot real**. No debe desplegarse en hardware físico.
- **Mejoras marginales**: las ganancias de la búsqueda sobre las políticas base van de 0,000721 cm a 0,085580 cm; en el seed 5 no hay mejora de puntuación. El ranking depende fuertemente de la semilla.
- **Sesgo de sobreajuste a los seeds**: los resultados se evalúan sobre cinco semillas de rating; no hay datos de generalización a otros escenarios o condiciones.
- **Licencia ambigua**: las fuentes de terceros no declaran licencia (salvo `alexhegit/microduck-tug-rocm`, Apache-2.0). El autor indica que no pidió permiso antes de publicar el merge y que no relicencia el trabajo de otros; el uso comercial queda sin garantías.
- **Trazabilidad parcial**: se aporta el SHA-256 del policy y un `x86-replay-receipt.json`, pero no la arquitectura ni el recuento de parámetros.
- **Repositorio vacío en apariencia**: tamaño del repo 0,0 GB, 0 descargas y 0 likes en el momento de la consulta; disponibilidad en producción no verificada.
- **Sin idiomas ni capacidades de texto**: no aplicable a tareas de NLP; no confundir con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r423-90688ebe
- Space de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base del cup: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Fuente seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente seed 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Fuente cup7: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente songkran: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
