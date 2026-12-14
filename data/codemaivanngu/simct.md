# codemaivanngu/simct

## Resumen

SimCT no es un modelo de lenguaje entrenado, sino una distribución de código fuente publicada en Hugging Face bajo el identificador `codemaivanngu/simct`. El repositorio contiene un *Git bundle* del proyecto SimCT / KDFlow, orientado a experimentos de destilación de conocimiento (*knowledge distillation*), junto con un manifiesto de verificación SHA-256. El autor lo publica como transporte de solo lectura para preservar el historial completo de commits, ya que el servidor Git de Hugging Face rechaza determinados blobs históricos de imágenes.

El contenido corresponde a la rama `vdt/ops/b200-portable`, en el commit `4b9d70a58df4aa77d2bc35228207b959fdf6bee5`, con el repositorio origen en GitHub (`sontungkieu/SimCT`). La model card indica explícitamente que se excluyen el runtime, los checkpoints, los datasets y los artefactos remotos no versionados, por lo que el repositorio no permite por sí solo ejecutar inferencia ni reproducir resultados de entrenamiento.

Por tanto, esta ficha documenta un artefacto de ingeniería y no un modelo con pesos. No hay parámetros, contexto, tokenizador ni licencia declarada; cualquier evaluación de capacidades, benchmarks o requisitos de hardware queda fuera del alcance de la información disponible. Es relevante para equipos que necesiten auditar o reproducir el pipeline de destilación de SimCT/KDFlow en infraestructura propia, no para desplegar un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene código de experimentos de destilación de conocimiento, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el artefacto es un Git bundle: `simct-b200-portable.bundle` más `source-manifest.json`) |
| Tamano del repositorio | 1,1 GB |
| Rama publicada | `vdt/ops/b200-portable` |
| Commit | `4b9d70a58df4aa77d2bc35228207b959fdf6bee5` |
| Repositorio origen | https://github.com/sontungkieu/SimCT |
| Fecha de creacion | 2026-09-09 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal en la información proporcionada. El contenido es una instantánea del código de SimCT / KDFlow, un marco de experimentos de destilación de conocimiento, con la rama orientada a un *port* para hardware B200 (`vdt/ops/b200-portable`). El bundle conserva el commit original y el historial Git completo, pero excluye checkpoints, datasets y artefactos remotos, de modo que no es posible reconstruir el entrenamiento a partir de este repositorio.

La documentación menciona varios componentes del pipeline: un lanzador MP-OPD con microbatch 4, un ejecutor de evaluación con perfiles explícitos de código de autor y de especificación de paper, un descargador fijado de LCB-v6 (`download_lcb_v6-323216b.py`) y archivos de evaluación independientes (`simct-eval-94114c1.zip`, con instrucciones en `scripts/evaluation/CONTRACT_README.md`). También se indica que los lanzadores de servidor y las correcciones de puerto están integrados en `experiments/runai`, y que existe una corrección de conflictos de referencia que excluye grupos de prompts ambiguos en la preparación de mecánica.

El estado de validación declarado es parcial: 38 tests de CPU superados y 1 omitido en el conjunto MP-OPD A/B/C, con adaptador de datos reales y controles, pero sin diagnóstico en GPU real; el *canary* combinado de GPU queda pendiente; la evaluación con GPU no se ha ejecutado; y la verificación matemática del paper requiere `math-verify`, además de comprobaciones de *preflight* de empresa y de dataset aún pendientes.

## Capacidades

- Distribución de código fuente reproducible mediante Git bundle con historial completo y verificación SHA-256 contra manifiesto.
- Checkout y actualización con `git clone --branch` y `git pull --ff-only` sobre el bundle.
- Inclusión de lanzadores de servidor y correcciones de puerto para el *port* a B200 en `experiments/runai`.
- Pipeline MP-OPD con microbatch 4 y perfiles de evaluación separados (código de autor frente a especificación de paper).
- Utilidades de descarga de datasets fijadas por revisión (LCB-v6) para ejecución en almacenamiento corporativo.
- Conjunto de pruebas de CPU para el adaptador de datos reales y controles (38 superados, 1 omitido).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, porque no hay modelo con pesos en el repositorio.

## Casos de uso

- Auditoría de código de investigación: clonar el bundle en un directorio nuevo y verificar el commit `4b9d70a5` frente al manifiesto para certificar la procedencia del código antes de integrarlo en un pipeline interno.
- Reproducción de experimentos de destilación: usar los perfiles de evaluación de `scripts/evaluation` para distinguir resultados obtenidos con el código del autor de los que siguen la especificación del paper.
- Portabilidad a hardware B200: desplegar los lanzadores de `experiments/runai` para adaptar el entorno de ejecución al nuevo acelerador, con las correcciones de puerto ya integradas.
- Preparación de datos de evaluación: emplear el descargador fijado de LCB-v6 en almacenamiento corporativo para garantizar que las revisiones del dataset coinciden entre ejecuciones.
- Integración en CI de investigación: ejecutar los tests de CPU del conjunto MP-OPD A/B/C como comprobación de regresión antes de lanzar trabajos en GPU.
- Archivado a largo plazo: conservar el bundle y el manifiesto como instantánea inmutable del estado del proyecto, útil cuando el repositorio Git original cambie o desaparezca.
- Revisión de paridad de resultados: usar el perfil de importación MB4 protegido, que mantiene los nombres de ejecución originales y separa la paridad corregida del *bypass* heredado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estado de pruebas: 38 tests de CPU superados y 1 omitido en MP-OPD A/B/C, sin evaluación en GPU y con el *canary* combinado de GPU pendiente.

## Requisitos de hardware

- No aplica VRAM de inferencia: el repositorio no contiene pesos de modelo.
- Espacio en disco: aproximadamente 1,1 GB para el repositorio completo, más el espacio del checkout y de los datasets descargados por separado.
- GPU: el código apunta a un *port* para B200, pero no se ha ejecutado ningún diagnóstico en GPU real ni *canary* combinado, según la propia documentación.
- Despliegue: Git estándar para el bundle; los lanzadores de servidor se encuentran en `experiments/runai` dentro del checkout.
- Frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no existir artefacto de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto es una distribución de código de investigación, no un modelo de lenguaje, por lo que no existe una categoría de modelos comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni configuración de inferencia: no se puede usar como modelo.
- Excluye runtime, checkpoints, datasets y artefactos remotos no versionados, lo que impide reproducir resultados de entrenamiento solo con este bundle.
- La licencia no está declarada en la información disponible; debe consultarse el repositorio origen antes de cualquier uso comercial o redistribución.
- El bundle es un transporte de solo lectura; cualquier edición desde el servidor requiere un flujo de publicación autorizado por separado.
- La compatibilidad de proxy y descarga del servidor no ha sido verificada por la carga local, según la model card.
- El estado de validación es incompleto: sin evaluación en GPU, sin *canary* combinado y con verificaciones de matemáticas, *preflight* corporativo y dataset pendientes.
- El bundle conserva blobs históricos que el servidor Git de Hugging Face rechaza; no debe intentarse un *mirror* directo de ramas.
- La evaluación independiente debe extraerse en un directorio nuevo y no actualizar el checkout de entrenamiento activo, para evitar contaminar el entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/codemaivanngu/simct
- Repositorio origen en GitHub: https://github.com/sontungkieu/SimCT
- Artefacto principal: `simct-b200-portable.bundle` (misma revisión fijada en Hugging Face)
- Manifiesto de verificación: `source-manifest.json`
- Archivo de evaluación independiente: `simct-eval-94114c1.zip`
- Contrato de evaluación: `scripts/evaluation/CONTRACT_README.md` (dentro del checkout)
- Instrucciones de lanzadores: `experiments/runai/README.md` (dentro del checkout)
- Descargador fijado de LCB-v6: `download_lcb_v6-323216b.py`
- Guía y script de MP-OPD A/B/C: `MP-OPD-ABC-HUONG-DAN.md` y `pull-mp-opd-abc.sh`
