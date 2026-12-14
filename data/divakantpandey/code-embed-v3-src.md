# divakantpandey/code-embed-v3-src

## Resumen

`divakantpandey/code-embed-v3-src` no es un modelo de lenguaje ni un modelo de embeddings: es un repositorio de artefactos de investigación. Contiene los resultados crudos, configuraciones, logs de entrenamiento, evaluaciones de comportamiento y puntuaciones MTEB(Code, v1) asociados al artículo *Does Execution-Verified Near-Miss Training Teach Code Embeddings to Prefer Working Code? A Negative Result* (preprint, DOI 10.5281/zenodo.24402953), de Divakant Pandey.

El objetivo del trabajo es comprobar si el entrenamiento con pares "near-miss" verificados por ejecución enseña a un modelo de embeddings de código a preferir código que funciona frente a código que falla. El resultado es negativo: según el título y la model card, la receta no logra el efecto buscado. Este repositorio existe para que cualquier número del artículo pueda recalcularse a partir de los ficheros publicados, con código y un registro de investigación (R0-R16) en GitHub.

Es relevante para investigadores en recuperación de código y evaluación de embeddings, no para despliegue en producción. Los modelos reales derivados del estudio viven en repositorios separados: `code-embed-v3-150m-ft-behaviour` (piloto) y `code-embed-v3-150m-ft-control` (control solo-replay). El tamaño del repositorio es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de resultados, no modelo) |
| Parametros totales | no disponible (los modelos asociados son de 150M, segun su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (resultados y logs); Apache-2.0 (snapshots de codigo) |
| Formato de pesos | no aplica (el repo contiene JSON, logs, configuraciones y `code-embed-v3-src.tar.gz`) |

## Arquitectura y entrenamiento

Este repositorio no define arquitectura de red. Documenta experimentos sobre un modelo base de embeddings de código (familia `code-embed-v3`, variante de 150M parametros) comparado con un baseline UniXcoder-base. La estructura recoge: un piloto (`pilot/pilot-1/`) con estados, configuraciones, logs, evaluación de comportamiento y MTEB(Code, v1) del modelo base y del piloto sobre GPU A40; promediado de pesos piloto/base en proporciones 0,4, 0,5 y 0,7 (`pilot/pilot-1-merge/`) con tests pareados; y un control solo-replay (`pilot/pilot-1-control/`) donde base, piloto y control se re-puntúan en una misma máquina, con tests de McNemar y intervalos de confianza por bootstrap.

También incluye rondas de ablación fechadas por hora de lanzamiento en UTC (`ablate/20261031-092215/` para la Tabla 1 del artículo, `ablate/20261031-164208/` para la Tabla 2), ensayos end-to-end (`dryrun/`), el baseline UniXcoder (`baselines/`) y una reevaluación zero-shot del modelo anterior `code-embed-v2` (`v2-zeroshot/`). La model card advierte explícitamente de que las ejecuciones de entrenamiento anteriores al arreglo de pesos maestros en float16 (log R6, 2026-10-30) no son evidencia válida sobre datos o receta.

## Capacidades

- Reproducibilidad de resultados: cada cifra del artículo puede recalcularse desde los ficheros del repositorio.
- Evaluación de embeddings de código mediante MTEB(Code, v1) con puntuaciones por tarea en `results/mteb-*/`.
- Evaluación de comportamiento por consulta en `results/behaviour/*.json`.
- Comparación estadística de modelos: tests pareados, McNemar y bootstrap de intervalos de confianza.
- Trazabilidad experimental: registro de investigación R0-R16 en el repositorio de GitHub.
- Auditoría de receta: snapshots del código ejecutado en las máquinas GPU (`code-embed-v3-src.tar.gz`, `control/code.tar.gz`).
- No ofrece generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Revisión por pares del preprint: un revisor puede descargar los JSON de comportamiento y MTEB y recalcular las tablas del artículo sin contactar al autor.
- Replicación de un resultado negativo: equipos que investiguen entrenamiento con pares near-miss pueden reutilizar configuraciones y logs para evitar repetir errores de receta.
- Auditoría metodológica: los tests pareados con McNemar y bootstrap permiten verificar si las diferencias reportadas son significativas.
- Docencia en evaluación de modelos: el repositorio sirve como ejemplo de estructura de artefactos para un estudio empírico con resultados negativos.
- Trazabilidad de fallos de entrenamiento: el log R6 documenta el arreglo de pesos maestros en float16 y permite distinguir ejecuciones válidas de inválidas.
- Base para comparativas de embeddings de código: el baseline UniXcoder y la reevaluación zero-shot de `code-embed-v2` permiten situar la familia `code-embed-v3` frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones MTEB(Code, v1) y las evaluaciones de comportamiento están en los ficheros del repositorio (`results/mteb-*/`, `results/behaviour/*.json`), pero no reproduce cifras en el texto.

## Requisitos de hardware

- El repositorio en sí no requiere GPU: son ficheros de resultados, logs y configuraciones.
- Los experimentos documentados se ejecutaron en GPU A40, según la ruta `pilot/pilot-1/`.
- Los modelos asociados son de 150M parámetros, por lo que su inferencia cabría en GPU de consumo, aunque no se detallan requisitos de VRAM en la información disponible.
- Opciones de despliegue para los modelos asociados: no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `code-embed-v3-src` (este repo) | Artefactos de investigación | no aplica | no aplica | CC BY 4.0 / Apache-2.0 | Hugging Face |
| `code-embed-v3-150m-ft-behaviour` | Modelo de embeddings (piloto) | 150M (por nombre) | no disponible | no disponible | Hugging Face |
| `code-embed-v3-150m-ft-control` | Modelo de embeddings (control) | 150M (por nombre) | no disponible | no disponible | Hugging Face |
| UniXcoder-base | Modelo de embeddings de código (baseline) | no disponible | no disponible | no disponible | Referenciado en `baselines/` |

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos utilizables para inferencia.
- El resultado central del estudio es negativo; no debe interpretarse como evidencia de mejora en la preferencia por código funcional.
- Las ejecuciones previas al 2026-10-30 (log R6) no son evidencia válida sobre datos o receta, según la propia model card.
- El repositorio no registra descargas ni likes, lo que limita la validación comunitaria externa.
- No se especifican idiomas soportados ni contexto de los modelos asociados.
- La licencia CC BY 4.0 exige atribución; los snapshots de código quedan bajo Apache-2.0, con condiciones distintas.
- Los datos de benchmarks no están reproducidos en la model card; hay que extraerlos de los ficheros para cualquier comparación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divakantpandey/code-embed-v3-src
- Modelo piloto: https://huggingface.co/divakantpandey/code-embed-v3-150m-ft-behaviour
- Modelo control: https://huggingface.co/divakantpandey/code-embed-v3-150m-ft-control
- Código y registro de investigación: https://github.com/divakantpandey/code-embed-v3
- Preprint (DOI): https://doi.org/10.5281/zenodo.24402953
