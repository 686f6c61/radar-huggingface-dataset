# larsbackup/MUST_navsim_metric_caches

## Resumen

MUST_navsim_metric_caches no es un modelo de lenguaje, sino un conjunto de cuatro cachés de métricas de NAVSIM publicadas por el usuario larsbackup para el proyecto MUST (cuyo nombre de paper es GEAR). Estos ficheros contienen lo necesario para puntuar trayectorias con el PDM score (v1) o con su versión extendida EPDMS (v2) sin necesidad de disponer de los mapas y logs originales de nuPlan, lo que simplifica la evaluación y el cálculo de recompensas en pipelines de planificación de movimiento para conducción autónoma.

El repositorio ocupa 84,8 GB y agrupa las cachés correspondientes a `navtrain` (v1 y v2, 103.288 escenas cada una), `navtest` v2 (12.146 escenas) y un subconjunto de 1.000 escenas de `navtest` v2 para comprobaciones rápidas de EPDMS. Cada caché se distribuye en ficheros tar de aproximadamente 4,5 GiB que preservan las rutas relativas originales del proyecto MUST, junto con un manifiesto de ficheros y sumas SHA256 para verificación de integridad.

Su relevancia es práctica: permite reproducir la señal de recompensa (PDMS o factores EPDMS) empleada en el entrenamiento por refuerzo y en la evaluación del planificador, sin tener que regenerar las cachés desde el devkit de NAVSIM. La licencia es "other" y los términos de nuPlan (uso no comercial para investigación) y de OpenScene/NAVSIM se aplican en su totalidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; son cachés de métricas `MetricCache` serializadas como pickles xz) |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other (sujeta a términos de nuPlan no comerciales para investigación y a las licencias de OpenScene/NAVSIM) |
| Formato de pesos | pickles `.pkl` comprimidos con xz, empaquetados en ficheros tar de ~4,5 GiB; metadatos en CSV y configuraciones hydra |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de artefactos de datos generados con `navsim/planning/script/run_metric_caching.py`. Para las cachés v1 se usó el fork ReCogDrive de NAVSIM (`xiaomi-research/recogdrive`, commit `8a20007`); para las v2, el devkit de NAVSIM v2. Las configuraciones hydra resueltas se conservan en `metadata/code/hydra/`.

Cada pickle contiene un objeto `MetricCache` con estado del ego, trayectoria futura humana, objetos rastreados, línea central, carriles de la ruta y área transitable; no incluye datos de cámara ni LiDAR. El contenido interno no fue modificado respecto al original: solo se convirtieron las rutas de los CSV de metadatos a relativas y se eliminaron los logs de ejecución. Un muestreo de 150 pickles por caché no reveló credenciales ni nombres de host internos con dominio.

## Capacidades

- Proporciona la señal de recompensa PDMS (v1) sobre las 103.288 escenas de `navtrain`, útil para RL.
- Proporciona los factores EPDMS (v2) sobre `navtrain` y evaluación EPDMS sobre `navtest` (12.146 escenas).
- Incluye un subconjunto de 1.000 escenas de `navtest` v2 para comprobaciones rápidas de EPDMS.
- Permite puntuar trayectorias sin disponer de los mapas y logs originales de nuPlan.
- Incluye listas de escenas en CSV y configuraciones hydra resueltas en `metadata/`.
- Proporciona `manifest.tsv.gz` (ruta, bytes, tar) y `SHA256SUMS.txt` para verificación de integridad.
- Incluye `fix_csv.sh` para convertir las rutas relativas de los CSV en absolutas en la máquina destino.

## Casos de uso

- Entrenamiento por refuerzo sobre `navtrain`: usar la caché v1 o v2 como fuente de recompensa PDMS/EPDMS durante el ajuste del planificador, evitando recalcular métricas en cada paso.
- Evaluación EPDMS sobre `navtest`: cargar la caché v2 y obtener la puntuación del modelo sin depender de los mapas y logs de nuPlan.
- Iteración rápida en desarrollo: emplear el subconjunto de 1.000 escenas de `navtest` v2 para validar cambios antes de lanzar la evaluación completa.
- Reproducibilidad de experimentos: fijar la versión de la caché mediante `SHA256SUMS.txt` para garantizar que la señal de recompensa es idéntica entre ejecuciones.
- Comparación de planificadores: usar la misma caché para evaluar varias políticas bajo idénticas condiciones de escenas y métricas.
- Integración en pipelines de CI: descargar solo la caché necesaria con `--include` y verificar la integridad antes de ejecutar tests de regresión del planificador.
- Auditoría de datos: inspeccionar los pickles con `navsim` y `nuplan-devkit` para analizar la composición de escenas y las anotaciones de objetos rastreados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Espacio en disco: 84,8 GB para el repositorio completo; conviene reservar adicional para la descompresión de los tar (las cachés descomprimidas pueden ocupar bastante más).
- VRAM: no aplica (no es un modelo de inferencia); el consumo depende de la carga de pickles en memoria durante la evaluación.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: no aplica como modelo servible; se usa junto con el paquete `navsim` y `nuplan-devkit` para deserializar los pickles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Contenido | Escenas | Uso | Licencia |
|---|---|---|---|---|
| MUST_navsim_metric_caches (este repo) | Cachés v1 y v2 de `navtrain` y `navtest` | 103.288 + 12.146 + 1.000 | RL y evaluación PDMS/EPDMS | other (nuPlan no comercial) |
| `larsbackup/navsim_v1_navtest_metric_cache` | Caché v1 de `navtest` | no disponible | Evaluación PDMS v1 en `navtest` | other |
| Caché generada localmente con NAVSIM | Regenerada desde nuPlan | Según configuración | Cualquiera | Según nuPlan/NAVSIM |

No se dispone de información sobre otros repositorios de cachés NAVSIM comparables en la búsqueda realizada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, código ni predicciones; solo contiene cachés de métricas.
- Los pickles conservan rutas absolutas del servidor original en `MetricCache.file_path` y, en v2, en la raíz de datos NAVSIM; NAVSIM no las usa al puntuar, pero pueden confundir en inspecciones manuales.
- La deserialización requiere la versión correspondiente de `navsim` y `nuplan-devkit`; versiones distintas pueden fallar.
- Las rutas de los CSV son relativas; es obligatorio ejecutar `fix_csv.sh` antes de usar el `MetricCacheLoader`.
- Cada carpeta `metadata/` debe contener exactamente un fichero `.csv`; el loader toma el primero cuyo nombre contenga `.csv`.
- Licencia restrictiva: uso no comercial para investigación según los términos de nuPlan, con las licencias de OpenScene/NAVSIM aplicables; no se conceden derechos adicionales.
- Derivado de nuPlan vía OpenScene/NAVSIM; no incluye datos de sensores (cámara ni LiDAR).
- No se ha verificado de forma exhaustiva la ausencia de información sensible en todos los pickles, solo en una muestra de 150 por caché.
- El repositorio se publica "as is", sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/larsbackup/MUST_navsim_metric_caches
- Caché v1 de `navtest` (repo separado): https://huggingface.co/larsbackup/navsim_v1_navtest_metric_cache
- Fork ReCogDrive de NAVSIM: https://github.com/xiaomi-research/recogdrive
- NAVSIM: no disponible en la información proporcionada
- nuPlan devkit: no disponible en la información proporcionada
