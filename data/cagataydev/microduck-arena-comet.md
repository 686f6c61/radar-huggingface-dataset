# cagataydev/microduck-arena-comet

## Resumen

Comet es una política de control robótico para el MicroDuck Arena, un entorno de simulación de robótica centrado en una carrera de esprint de 2 metros. Lo desarrolla el usuario de Hugging Face `cagataydev` y se distribuye como un grafo ONNX que se ejecuta en el bucle de control del simulador, no como un modelo generativo de texto. Su propósito es completar las cinco salidas de puntuación del circuito en el menor tiempo posible y, en concreto, ha sido entrenado para cruzar la línea lo antes posible.

La ficha técnica oficial reporta un resultado de 0,812 s con 5/5 finalizaciones sobre las cinco salidas estándar, verificado en Linux con el runner 5 de la Arena. El modelo es un merge de `jrubiosainz/microduck-sprint-d18` bajo licencia Apache 2.0 y se apoya en un controlador PPO separado para estados no familiares. La relevancia actual reside en que permite reproducir y comparar políticas de locomoción de bajo nivel (control a 50 Hz, 14 objetivos por paso) en un entorno estandarizado, con artefactos de evaluación, checksums y scripts de reconstrucción del grafo ONNX incluidos en el repositorio.

No se trata de un modelo de lenguaje: no tiene parámetros en el sentido habitual de un LLM ni ventana de contexto textual. Las filas de la tabla de especificaciones que no aplican se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica simulada; grafo ONNX compuesto por controlador de realimentación, claves de observación y acciones entrenadas (PPO) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el controlador opera a 50 Hz con 14 objetivos por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), con manifiesto `manifest.json` y checksums `SHA256SUMS` |
| Modelo base | `jrubiosainz/microduck-sprint-d18` (relación: merge) |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El artefacto desplegado es un grafo ONNX que encapsula un controlador de realimentación, las claves de observación y las acciones aprendidas. El entrenamiento se realizó con PPO sobre las cinco salidas de puntuación del circuito, buscando cruces anteriores, mejor actitud del tronco y más holgura en MuJoCo, ejecutando la búsqueda en Hugging Face Jobs con perturbaciones locales. Las trayectorias iniciales provienen de `jrubiosainz/microduck-sprint-d18` (revisión `5ed54445...`) bajo Apache 2.0, y el modelo resultante es un merge de esa base. El controlador opera a 50 Hz y fija 14 objetivos por paso.

El repositorio incluye un script `source/rebuild.py` que reconstruye el grafo ONNX a partir del controlador de realimentación, las claves de observación y las acciones entrenadas, verifica su SHA-256 contra la evaluación y escribe `rebuilt.onnx`. La reconstrucción requiere NumPy 2.4.1 y ONNX 1.23.0. El autor documenta además un controlador PPO separado que se activa en estados no familiares, y advierte de que la política puede volcar el robot inmediatamente después de cruzar la línea, ya que el circuito estándar prima la velocidad.

## Capacidades

- Control de locomoción para una carrera de esprint de 2 m en simulación (MicroDuck Arena), con cinco salidas de puntuación.
- Ejecución de una política de control de bajo nivel a 50 Hz con 14 objetivos por paso.
- Controlador PPO separado para estados no familiares (fuera de las salidas de entrenamiento).
- Evaluación reproducible mediante manifiesto, checksums, ficheros de evaluación y comandos documentados.
- Reconstrucción determinista del grafo ONNX a partir de los ficheros fuente incluidos.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes; no es un modelo de lenguaje.
- No dispone de capacidades multilingües ni de razonamiento simbólico.

## Casos de uso

- Benchmark de políticas de locomoción: usar Comet como referencia de rendimiento (0,812 s, 5/5 finalizaciones) para comparar nuevas políticas en las mismas cinco salidas del MicroDuck Arena.
- Validación de robustez fuera de distribución: ejecutar las 1.024 salidas "fresh" y contabilizar finalizaciones y tiempo medio (1,0408 s en el conjunto nuevo) antes de promover una política a competición.
- Reproducción de resultados de competición: descargar el repositorio, ejecutar `source/rebuild.py` y verificar el SHA-256 del grafo contra la evaluación oficial para auditar el envío.
- Investigación de transferencia sim-a-real en robótica cuadrúpeda de pequeño tamaño: emplear el bucle de control (50 Hz, 14 objetivos) como caso de estudio de controladores PPO en MuJoCo.
- Control de referencia en bucles de control de un simulador propio: integrar el grafo ONNX como política de política-onnx en un runner compatible con el entorno microduck.
- Auditoría de artefactos de IA para robótica: revisar `manifest.json`, `SHA256SUMS` y los ficheros de evaluación para estudiar buenas prácticas de trazabilidad de modelos entrenados en la nube (Hugging Face Jobs).
- Estudio de compromisos velocidad-seguridad: analizar el caso documentado en que la política prima la velocidad y puede volcar tras cruzar la línea, útil para diseñar funciones de recompensa alternativas.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren a la Arena y a conjuntos de salidas estandarizados (menor es mejor; un fallo penaliza con 50 s):

| Política | Oficial (s) | Media conjunto anterior (s) | Finalizaciones | Media conjunto nuevo (s) | Finalizaciones |
|:---|---:|---:|---:|---:|---:|
| Comet | 0,812 | 1,1370 | 1.022 | 1,0408 | 1.024 |
| GinDuck | 0,812 | 1,1748 | 1.024 | 1,1748 | 1.024 |
| jrubiosainz | 0,811 | 1,2825 | 1.019 | 1,3790 | 1.017 |
| bp-tsuji | 0,813 | 2,1823 | 998 | 2,4702 | 992 |
| rumezhak | 0,813 | 2,1823 | 998 | 2,4702 | 992 |
| alinalabaz | 0,812 | 50,0000 | 0 | 50,0000 | 0 |
| Redline (versión previa) | 0,813 | 1,0548 | 1.024 | 1,0555 | 1.024 |

Notas de la comparación publicada por el autor:
- En el conjunto de salidas "fresh", Comet quedó 1 de 6 por puntuación media con penalizaciones, en una comparación no oficial frente a otros cinco participantes.
- Diferencia frente al mejor competidor en el conjunto anterior: +0,0378 s, con intervalo pareado del 95 % de -0,1067 a +0,1341 s (el intervalo cruza cero, por lo que el orden no es concluyente).
- Diferencia frente al mejor competidor en el conjunto nuevo: +0,1340 s, con intervalo pareado del 95 % de +0,1325 a +0,1356 s.
- Evaluación en Linux antes del envío: 0,812 s en las cinco salidas estándar, todas con finalización. El comando de avance seleccionado es 1,20 m/s.
- Validación separada: 256/256 finalizaciones con una media de 1,039 s.

Tabla de movimientos por salida (política inicial frente a reentrenada):

| Salida | Política inicial (s) | Reentrenada (s) | Pasos de control actualizados | Objetivos actualizados |
|---:|---:|---:|---:|---:|
| 1 | 0,810 | 0,815 | 34 | 136 |
| 2 | 0,810 | 0,810 | 49 | 401 |
| 3 | 0,815 | 0,815 | 56 | 262 |
| 4 | 0,810 | 0,810 | 60 | 414 |
| 5 | 0,810 | 0,810 | 53 | 245 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- El modelo es un grafo ONNX de control de bajo nivel; no requiere GPU dedicada para inferencia en el bucle de simulación.
- El clip de vista previa se grabó en un ensayo sobre Apple silicon, lo que indica que la inferencia es viable en hardware consumer con ejecución en CPU mediante ONNX Runtime.
- Las medias de referencia se obtuvieron en Linux (cinco ejecuciones en la Arena y una validación de 256/256); no se detalla el hardware exacto en la información disponible.
- Despliegue: ONNX Runtime en el runner de la Arena (runner 5) o en un runner compatible con el entorno microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: el controlador opera a 50 Hz con 14 objetivos por paso; no se publican medidas de latencia por inferencia.

## Comparativa con modelos similares

| Política | Resultado oficial (s) | Media conjunto nuevo (s) | Finalizaciones (nuevo) | Licencia | Disponibilidad |
|:---|---:|---:|---:|---|---|
| Comet (este modelo) | 0,812 | 1,0408 | 1.024 | Apache 2.0 | ONNX en Hugging Face |
| GinDuck | 0,812 | 1,1748 | 1.024 | no disponible | Enlace en la Arena |
| jrubiosainz (`microduck-sprint-d18`) | 0,811 | 1,3790 | 1.017 | Apache 2.0 | Repositorio en Hugging Face |
| bp-tsuji | 0,813 | 2,4702 | 992 | no disponible | Enlace en la Arena |
| rumezhak | 0,813 | 2,4702 | 992 | no disponible | Enlace en la Arena |
| alinalabaz | 0,812 | 50,0000 | 0 | no disponible | Enlace en la Arena |
| Redline (versión previa) | 0,813 | 1,0555 | 1.024 | no disponible | Enlace en la Arena |

Comet y GinDuck empatan en el resultado oficial (0,812 s). Comet mejora a GinDuck en la media del conjunto nuevo (+0,1340 s con intervalo pareado del 95 % de +0,1325 a +0,1356 s), pero pierde frente a su propia versión previa Redline en ambos conjuntos.

## Limitaciones y advertencias

- Sesgo de entrenamiento hacia las cinco salidas de puntuación: el propio autor advierte de que la política puede volcar inmediatamente después de cruzar la línea porque el circuito estándar prima la velocidad.
- Rendimiento en estados no familiares: depende de un controlador PPO separado; el autor documenta que los resultados "fresh" son una comparación no oficial con cinco participantes y que la Arena ordena primero las cinco salidas familiares.
- Comparación estadística no concluyente en el conjunto anterior: el intervalo pareado del 95 % de -0,1067 a +0,1341 s cruza cero y no ajusta por selección del mejor competidor entre cinco.
- Solo simulación: el autor etiqueta el modelo como "simulation only"; no hay evidencia de transferencia al robot físico ni de validación fuera de MuJoCo y de los runners documentados.
- Penalización severa por fallo: cualquier miss cuesta 50 s, de modo que la media puede estar dominada por un único fallo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y atribución; el repositorio incluye `NOTICE` con la atribución completa y los cambios realizados respecto del modelo base.
- Metadatos incompletos: no se publican parámetros totales, cuantizaciones, ni hardware de referencia detallado; el tamaño del repositorio figura como 0,0 GB en Hugging Face.
- No es aplicable a tareas de lenguaje, visión, audición ni agentes; cualquier uso en esos dominios no está respaldado por el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-comet
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d18 (revisión https://huggingface.co/jrubiosainz/microduck-sprint-d18/tree/5ed54445e78df60c68aec133e4ae4982ff3c796d)
- Demo en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNQ63M3QWAD7RSSDAJ
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-comet/tree/f14761b1febd89ba7eb060ceeceb995ec9b4d76e
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/manifest.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/SHA256SUMS
- Evaluación: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/evaluation.json
- Resultado oficial por salidas: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/official.json
- Comparación conjunto anterior: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/field-check.json
- Replicación conjunto nuevo: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/replication.json
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/media/preview.mp4
- Reproducción en la Arena: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/replay.mp4
- Rebuild: https://huggingface.co/cagataydev/microduck-arena-comet/tree/main/source
- Licencia: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/LICENSE
- Atribución y cambios: https://huggingface.co/cagataydev/microduck-arena-comet/blob/main/NOTICE
