# jasminemo/GeoAAC-pi05-LIBERO

## Resumen

GeoAAC-pi05-LIBERO es un checkpoint de inferencia para el modelo de politica vision-lenguaje-accion (VLA) pi0.5, empaquetado como material de reproduccion del articulo "GeoAAC: Geometry-Based Adaptive Action Chunking from Denoising Trajectories in VLA Policies". No se trata de un modelo entrenado de forma independiente: es un espejo sin modificaciones del checkpoint oficial de OpenPI `pi05_libero`, verificado byte a byte contra el objeto publico de Google Cloud Storage. GeoAAC no introduce pesos aprendidos nuevos; es un algoritmo que selecciona el horizonte de ejecucion a partir de una unica generacion de la politica, por lo que los mismos pesos sirven tanto para ejecucion de horizonte fijo como para ejecucion adaptativa GeoAAC.

El checkpoint esta pensado para el benchmark de manipulacion robotica LIBERO y LIBERO-Pro, y emplea la arquitectura pi0.5 de Physical Intelligence, basada en flow matching sobre acciones con un backbone de tipo Gemma. El repositorio ocupa 12,4 GB distribuidos en 16 ficheros, incluye los parametros originales en formato JAX/Orbax y los assets de normalizacion de LIBERO, y no ha sido convertido a PyTorch.

Su relevancia es acotada pero clara: sirve como artefacto reproducible y verificable para investigadores que quieran evaluar el enrutado adaptativo de horizontes de accion en politicas VLA sin depender de la infraestructura interna de OpenPI. La licencia combina los terminos de OpenPI y Gemma, por lo que el uso comercial queda sujeto a dichos terminos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (flow matching para acciones, backbone tipo Gemma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precision original JAX/Orbax, sin conversiones) |
| Idiomas soportados | en |
| Licencia | other (openpi-and-gemma-terms) |
| Formato de pesos | JAX/Orbax (`params/` y `assets/`), sin conversion a PyTorch ni GGUF/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es pi0.5, una politica vision-lenguaje-accion que genera secuencias de acciones mediante flow matching condicionado por observaciones visuales e instrucciones en lenguaje natural. El checkpoint exportado contiene exclusivamente los pesos de inferencia y los assets de normalizacion de LIBERO (`assets/physical-intelligence/libero/norm_stats.json`), preservando todos los bytes de los pesos originales. Se excluyen el estado del optimizador, los registros de entrenamiento y las cache especificas de maquina.

GeoAAC, la contribucion del articulo, opera en tiempo de inferencia: a partir de las trayectorias de denoising de una unica generacion de la politica, selecciona un horizonte de ejecucion adaptativo. El articulo define una ponderacion de progreso por punto medio `s * (1-s)**2`, normalizada a media uno (ecuacion 4), y senala que las implementaciones historicas V3 que usaban `1-s` no corresponden al valor por defecto del paper. Este release no modifica ningun parametro del modelo: el horizonte de prediccion y el numero de pasos de denoising son configuracion de ejecucion, no pesos nuevos. No se dispone de informacion sobre el volumen de datos de entrenamiento ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de acciones roboticas condicionadas por instrucciones en lenguaje natural y observaciones visuales, en el dominio de manipulacion de LIBERO.
- Flow matching para la sintesis de trayectorias de accion.
- Seleccion adaptativa del horizonte de ejecucion mediante GeoAAC a partir de las trayectorias de denoising.
- Compatibilidad con ejecucion de horizonte fijo usando exactamente los mismos pesos.
- Soporte de tareas de LIBERO y adaptacion a LIBERO-Pro conservando los assets de normalizacion correspondientes.
- Carga mediante `snapshot_download` de Hugging Face y `create_trained_policy` de OpenPI con la configuracion `pi05_libero`.
- Capacidades multilingues: limitadas a ingles segun los metadatos del repositorio.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de resultados de investigacion: descargar el checkpoint verificado y ejecutar la configuracion `pi05_libero` de OpenPI para replicar experimentos de manipulacion sobre LIBERO con trazabilidad de digests.
- Evaluacion comparativa de horizontes de accion: ejecutar la misma politica con horizonte fijo y con GeoAAC para medir el efecto del enrutado adaptativo sin reentrenar.
- Adaptacion a LIBERO-Pro: reutilizar los pesos y los assets de normalizacion de LIBERO ajustando el entorno y las tareas del benchmark.
- Desarrollo de pipelines de inferencia robotica: integrar el checkpoint en un bucle de control que consulte la politica y aplique el horizonte seleccionado por GeoAAC en cada generacion.
- Auditoria de artefactos: usar `artifact_manifest.json` y la comparacion de MD5/CRC32C para validar la integridad de un checkpoint antes de desplegarlo en un cluster de evaluacion.
- Investigacion sobre denoising en politicas VLA: analizar las trayectorias intermedias de flow matching para estudiar como la geometria del denoising informa la seleccion de horizonte.
- Base para experimentos de chunking de acciones: punto de partida para comparar estrategias de ejecucion sobre el mismo conjunto de pesos sin coste de entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que no es una nueva ejecucion de entrenamiento ni una nueva evaluacion de benchmark, y que la vinculacion con la ejecucion final del paper sigue en verificacion contra los registros de experimentos archivados; no se reclama que una reevaluacion haya reproducido la tasa de exito del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 12,4 GB en pesos JAX/Orbax en precision original, por lo que se requiere al menos esa cantidad de memoria para cargar los parametros, mas el overhead del runtime.
- GPU recomendadas: no disponible; el checkpoint esta pensado para el stack JAX de OpenPI, lo que en la practica apunta a aceleradores con soporte JAX/CUDA.
- Cabe en GPU de consumo: no disponible; no se documenta ninguna cuantizacion ni conversion que reduzca el footprint.
- Opciones de despliegue: OpenPI (`create_trained_policy` con configuracion `pi05_libero`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoAAC-pi05-LIBERO | no disponible | no disponible | LIBERO / LIBERO-Pro (sin resultados publicados en este repo) | openpi-and-gemma-terms | Hugging Face (espejo verificado) |
| pi05_libero (OpenPI oficial) | no disponible | no disponible | LIBERO | terminos OpenPI/Gemma | GCS `gs://openpi-assets/checkpoints/pi05_libero` |
| Alternativas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el checkpoint oficial de OpenPI del que deriva: GeoAAC-pi05-LIBERO es un espejo sin cambios de bytes, por lo que su comportamiento de politica es identico y la diferencia reside unicamente en el algoritmo de seleccion de horizonte en tiempo de inferencia.

## Limitaciones y advertencias

- El repositorio no es un modelo GeoAAC entrenado: contiene los assets de inferencia de la politica base; cualquier mejora atribuida a GeoAAC proviene del codigo de inferencia, no de los pesos.
- No se han publicado resultados de benchmarks ni se reclama la reproduccion de la tasa de exito del paper; la vinculacion con la ejecucion final del articulo sigue en verificacion.
- El checkpoint esta en formato JAX/Orbax sin conversion a PyTorch, lo que limita su uso a entornos compatibles con OpenPI y JAX.
- Idioma soportado unicamente ingles, segun los metadatos.
- Dominio restringido a manipulacion robotica en LIBERO/LIBERO-Pro; no es un modelo de proposito general.
- Licencia `other` con terminos de OpenPI y Gemma: el uso comercial queda sujeto a los terminos de terceros aplicables, que prevalecen independientemente de cualquier licencia del codigo GeoAAC. El espejo no relicencia activos de NVIDIA, OpenPI, Gemma ni del benchmark.
- Riesgo de confusion entre implementaciones de la ponderacion de progreso: el paper usa `s * (1-s)**2` normalizado a media uno, mientras que implementaciones historicas V3 usan `1-s`; emplear la variante incorrecta altera el comportamiento de seleccion de horizonte.
- Alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; al tratarse de una politica de acciones, el riesgo se manifiesta como ejecuciones incorrectas en el entorno fisico o simulado.
- Sin cuantizaciones publicadas, el despliegue en hardware limitado no esta soportado de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jasminemo/GeoAAC-pi05-LIBERO
- Articulo arXiv: https://arxiv.org/abs/2609.20776
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- Avisos de terceros y licencia: https://huggingface.co/jasminemo/GeoAAC-pi05-LIBERO/blob/main/THIRD_PARTY_NOTICES.md
- Checkpoint oficial en GCS: gs://openpi-assets/checkpoints/pi05_libero
