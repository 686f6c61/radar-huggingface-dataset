# 87361Yly/ecm2027-chamber-batch

## Resumen

`ecm2027-chamber-batch` es un paquete de políticas de control robótico publicado por el usuario 87361Yly para la competición ECM 2027 (腔体维护批量复测, "revalidación por lotes de mantenimiento de cavidad"). No contiene pesos de un modelo de lenguaje: incluye dos políticas independientes de visión y control denominadas `bend` y `buoy1`, cada una con su cliente gRPC, URDF para cinemática y código de control, que se ejecutan únicamente en CPU.

El paquete resuelve la necesidad de reproducir y auditar resultados de una competición de robótica simulada: proporciona scripts de prevalidación (`smoke.py`), ejecución por lotes con semillas (`batch.py`), particionado entre máquinas (`--shard`) y registro de resultados en `summary.csv` con trazabilidad de eventos y puntuaciones. El entorno de simulación y los activos de escena no se incluyen y deben instalarse por separado desde el repositorio oficial `rocochallenge/ecm2027_sim_track`.

Es relevante ahora porque documenta resultados verificables de la competición (hasta 260/260 puntos y 20/20 semillas en el grupo D para `bend`) y detalla el procedimiento de replicación multi-máquina, algo poco habitual en paquetes de políticas para benchmarks robóticos. No se dispone de información sobre arquitectura de red, parámetros ni longitud de contexto, al no tratarse de un modelo generativo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (dos políticas de control visual independientes: `bend` y `buoy1`) |
| Parametros totales | no disponible (el paquete no incluye pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible (el paquete conserva `app/LICENSE.ecm` con declaraciones de licencia upstream) |
| Formato de pesos | no disponible (distribución como código Python y cliente gRPC, sin ficheros de pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de redes neuronales de las políticas `bend` y `buoy1`. Lo que el paquete describe es su interfaz de ejecución: cada política expone un cliente gRPC que se conecta a un servicio de evaluación externo (`ECM27_EVAL_ENDPOINT`), junto con un URDF para los cálculos cinemáticos y el código de control asociado. Las políticas se ejecutan íntegramente en CPU, sin necesidad de GPU, pesos de modelo, ficheros de replay ni imágenes antiguas.

El paquete no incluye datos de entrenamiento, tokens procesados, ni información sobre refuerzo por retroalimentación humana o preferencias. La única evidencia de rendimiento proviene de las tablas de resultados que el propio autor adjunta, obtenidas con el entorno de simulación oficial a 50 Hz y con truncado a los 55 segundos de simulación en desarrollo.

## Capacidades

- Control robótico visual de dos políticas independientes (`bend`, `buoy1`) sobre el entorno de simulación ECM 2027.
- Comunicación con el servicio de evaluación mediante gRPC, con gestión externa de multi-entorno y reseteos.
- Ejecución exclusivamente en CPU para las políticas (el entorno de simulación requiere NVIDIA GPU).
- Prevalidación con entradas sintéticas mediante `smoke.py` y `bend/test_center.py` para verificar reseteo independiente de doble entorno y acciones de control.
- Ejecución por lotes con semillas y particionado entre máquinas mediante `batch.py --shard`.
- Registro estructurado de resultados: `score`, `score_55s`, estado de éxito, causa de terminación y rutas a configuración, logs de servicio, logs de cliente y directorio de vídeo oficial.
- Empaquetado en contenedor Docker con selección de política (`--build-arg POLICY=bend|buoy1`).
- Capacidad multilingüe: no disponible (el paquete está orientado a la competición y su documentación está en chino).

## Casos de uso

- Replicación de resultados de competición: ejecutar `batch.py` con los ficheros de semillas (`seeds/D.txt`, `seeds/E.txt`, `seeds/holdout.txt`) para regenerar las puntuaciones de `bend` y `buoy1` en el entorno oficial y contrastarlas con `reference.csv`.
- Auditoría de puntuaciones: comparar `score` (puntuación final del servicio de evaluación) con `score_55s` (eventos disparados en los primeros 55 segundos) para distinguir resultados de desarrollo y detectar truncados o cierres anómalos.
- Evaluación distribuida entre máquinas: usar `--shard i N` con la misma lista de semillas en N máquinas para repartir la carga y consolidar los `summary.csv` parciales por directorio de salida.
- Validación de instalación del entorno: ejecutar `smoke.py` y `test_center.py` como precheck sin arrancar la simulación antes de lanzar campañas de evaluación, evitando costes de cómputo innecesarios.
- Integración con servicio de evaluación propio: conectar directamente `bend/app/policy_entrypoint.py` o el contenedor Docker al endpoint `ECM27_EVAL_ENDPOINT` cuando ya existe un servicio de evaluación con gestión de entornos y reseteos.
- Reproducción controlada de fallos: relanzar semillas concretas cuyas puntuaciones no coincidan con `reference.csv`, sabiendo que el mismo seed puede variar la captura al cambiar de máquina o repetir ejecución.
- Comparación de dos políticas sobre el mismo conjunto de semillas: alternar `--policy bend` y `--policy buoy1` con el mismo fichero de semillas para obtener comparativas controladas.

## Benchmarks y rendimiento

| Estrategia | Grupo | Total | Semillas perfectas | Tiempo medio sim en semillas perfectas | Base de medición |
|---|---|---:|---:|---:|---|
| bend | D | 260/260 | 20/20 | 43,85 s | puntuaciones y eventos por partida |
| bend | E | 239/260 | 16/20 | 43,93 s | puntuaciones y eventos por partida |
| buoy1 | U | 260/260 | 20/20 | 43,40 s | tabla original; 1 partida reiniciada con el mismo seed tras interrupción del servicio |
| buoy1 | primeros 9 seeds de una revalidación independiente | 117/117 | 9/9 | 43,73 s | puntuaciones y eventos por partida; sin cubrir los 20 seeds del grupo |

Notas del autor: en los grupos D, E y en la revalidación independiente solo se evalúa la primera partida en un único entorno por semilla, a 50 Hz, con truncado a 55 segundos de simulación en desarrollo; en E, 4 partidas marcaban 8, 9, 5 y 9 puntos en el truncado. `reference.csv` solo recoge 49 partidas con eventos verificables; el grupo U no incluye semillas y `seeds/holdout.txt` corresponde a otro conjunto de 20 semillas para la revalidación independiente.

## Requisitos de hardware

- Políticas (`bend` y `buoy1`): CPU, sin necesidad de GPU ni de pesos de modelo.
- Entorno de simulación oficial: requiere Linux x86_64, NVIDIA GPU y Python 3.12, según la preparación indicada por el autor.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible (el requisito concreto es «NVIDIA GPU», sin modelo especificado).
- Encaje en GPU de consumo: no disponible.
- Despliegue: cliente local en un entorno virtual (`.venv`) o contenedor Docker; ejecución sin pantalla mediante `xvfb-run -a` o bajo X11.
- Servicio de evaluación: accesible por red en `ECM27_EVAL_ENDPOINT` (ejemplo del autor: `127.0.0.1:50000`).
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo medio de simulación en semillas perfectas, entre 43,40 y 43,93 segundos (a 50 Hz y con truncado a 55 segundos).
- Almacenamiento: el autor advierte de la necesidad de espacio en disco antes de lanzar ejecuciones por lotes, porque se conservan configuración, logs de servicio y cliente, y directorio oficial de vídeo.
- Nota de ejecución: `batch.py` escribe `summary.csv` al terminar cada partida; las repeticiones crean subdirectorio nuevo y añaden registros, por lo que procesos distintos deben usar directorios de salida distintos.

## Comparativa con modelos similares

No se dispone de información sobre políticas alternativas en la documentación proporcionada, por lo que la comparativa con otros modelos o paquetes de la misma categoría no está disponible.

## Limitaciones y advertencias

- No se ha especificado licencia en la ficha de Hugging Face; el paquete conserva `app/LICENSE.ecm` con declaraciones de licencia upstream, pero el autor no indica términos de uso comercial.
- El entorno de simulación y los activos de escena no vienen incluidos: es obligatorio instalar `rocochallenge/ecm2027_sim_track` (con Git LFS ya descargado) antes de cualquier prueba.
- Los resultados de `buoy1` en el grupo U provienen de una tabla original en la que una partida se reinició con el mismo seed tras interrumpirse el servicio, sin que exista la puntuación original.
- La revalidación independiente de `buoy1` solo cubre 9 de los 20 seeds del grupo.
- `reference.csv` contiene únicamente 49 partidas con eventos verificables; no cubre todas las ejecuciones reportadas en las tablas.
- El grupo U no incluye fichero de semillas; `seeds/holdout.txt` corresponde a otro conjunto de 20 seeds.
- El autor advierte de que los resultados pueden variar: cambiar de máquina, repetir una ejecución o el mismo seed puede modificar el resultado de la captura.
- El truncado a 55 segundos de simulación en desarrollo implica que parte de la puntuación se obtiene después; las comparaciones con registros de desarrollo deben hacerse contra `score_55s` y comprobando tiempo de fin y causa de terminación, no contra `score`.
- Los ficheros de vídeo, logs y configuración pueden incluir rutas absolutas de la máquina actual, lo que supone una consideración de privacidad al compartir resultados.
- `status=error` en `summary.csv` indica que no se obtuvo puntuación; en el balance de semillas perfectas se cuentan todas las tentativas, incluidas las fallidas.
- La documentación del paquete está en chino y no se han publicado resultados de benchmarks en el sentido convencional (MMLU, HumanEval, GSM8K); no aplica, pues no es un modelo de lenguaje.
- No se detecta una evaluación de sesgos: al ser un paquete de control robótico, los riesgos se centran en reproducibilidad, licencia y dependencia del entorno oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/87361Yly/ecm2027-chamber-batch
- Repositorio oficial del entorno de simulación: https://github.com/rocochallenge/ecm2027_sim_track
