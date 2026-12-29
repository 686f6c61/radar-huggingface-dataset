# dardan-robotics/gasvid-onset-experiment

## Resumen

GasVid onset-experiment es un checkpoint de evaluacion experimental publicado por dardan-robotics dentro de su linea de trabajo GasVid, orientada a la deteccion de emisiones de gas mediante imagen optica de gas (optical gas imaging, OGI) sobre video temporal. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un especialista de vision por computador que puntua ventanas de video para identificar el inicio (onset) de una emision, y que se distribuye como candidato de investigacion, no como modelo de produccion.

El repositorio contiene un ensemble raiz con nuevos checkpoints especialistas entrenados sobre 3.239 intervalos, mientras que los submodelos "wide" y "local" permanecen congelados. El autor mantiene como linea base el modelo anterior `gasvid-stationary-queue`, ya que el nuevo especialista mejora el recuento de validacion pero empeora sobre metraje de camara sin alterar. La interfaz en vivo soporta inferencia en CPU y requiere un punto de salida (outlet point) como entrada.

Su relevancia es acotada pero clara: documenta de forma reproducible un experimento de deteccion temporal con auditoria de etiquetas, reloj y controles contrafactuales, e incluye scripts de verificacion, reconstruccion y reentrenamiento. El tamano del repositorio es de 0,0 GB, lo que sugiere que los pesos publicados son ligeros o que el repo solo contiene artefactos parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (especialista de vision sobre video temporal; submodelos wide, local y motion specialist; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de video de 5 segundos y decisiones consecutivas de 1 segundo con buffer deslizante de 3 decisiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (checkpoints `seed-*.safetensors` en la raiz; tambien artefactos PyArrow/parquet para auditoria) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de backbone, numero de capas, resolucion de entrada mas alla de los 320 x 240 del metraje OGI). Lo que si se documenta es la organizacion del sistema: un ensemble raiz con tres semillas de un especialista ("expanded specialist"), submodelos wide y local congelados, y un especialista de movimiento previo (`baseline/`) que se conserva para los experimentos de temporizacion y control de camara. Se aplican reglas activas de calidad de fotograma y de discrepancia, y se exige un punto de salida como entrada obligatoria.

El entrenamiento se realizo sobre 3.239 intervalos, ampliados con 936 intervalos reales no solapados (78 minutos) procedentes de doce grabaciones de entrenamiento, incluyendo 132 ventanas adicionales de clase 1 programada. La asignacion de splits se hace por familia de grabacion, de modo que ninguna grabacion de test contribuyo al ajuste. La validacion usa 1.152 intervalos de seis grabaciones en seis configuraciones (6.912 filas puntuadas con vistas repetidas). Cada semilla entrena 26 epocas y la seleccion emplea seis variantes de cada clip de validacion. El pipeline incluye cache de vistas completas, de regiones y de deriva (drift), calibracion en desarrollo mediante `freeze.py`, y un modo `--replay-validation` para reproducir la seleccion publicada sin reentrenar. No se menciona RLHF, DPO ni datos sinteticos.

## Capacidades

- Puntuacion de ventanas de video OGI para detectar el inicio de una emision de gas.
- Procesamiento temporal con ventanas de 5 segundos y decisiones consecutivas de 1 segundo con solapamiento de 4 segundos.
- Inferencia en CPU con tres hilos, ademas de ejecucion en CUDA para el replay del baseline.
- Interfaz en vivo (`station.py`) con casos abiertos en memoria que requieren reconocimiento explicito y persistencia externa de decisiones.
- Verificacion de puntuaciones con PyArrow y biblioteca estandar, sin dependencias de deep learning.
- Replay de baseline congelado, controles sobre vistas CSU y pruebas contrafactuales sobre recortes alterados.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Auditoria de deteccion de emisiones en planta: el modelo puntua ventanas de 5 segundos de metraje OGI y permite revisar que intervalos superan el corte de 0,762 con suelo de revision de tres puntuaciones en 0,107, facilitando la priorizacion manual de alertas.
- Investigacion reproducible en vision temporal: los scripts `verify.py`, `test_queue.py`, `prepare_fit.py`, `cache_views.py`, `cache_regions.py`, `cache_drift.py`, `train_local.py` y `freeze.py` permiten reconstruir manifiestos, caches y calibracion desde cero en una copia limpia.
- Validacion de pipelines de captura: el replay con `stride.py` sobre CUDA reproduce el baseline congelado y genera `dense.jsonl`, util para comprobar que la cadencia de captura y el reloj del sistema son coherentes.
- Estudios contrafactuales de robustez: `counterfactual.py` reevalua puntuaciones originales frente a cuatro recortes alterados congelando el cambio temporal en su media redondeada, lo que sirve para diagnosticar dependencia de artefactos de camara.
- Control de calidad de datos de entrenamiento: la auditoria de etiquetas y reloj (`audit/paired.parquet`, `audit/clock.parquet`, `audit/runtime.json`) permite verificar correspondencia entre intervalos, clases y tiempos antes de reentrenar.
- Evaluacion comparativa de especialistas: la tabla de validacion (corte 0,768 del modelo previo frente a 0,762 del expandido, con 18 frente a 14 vistas por encima del corte sobre 6.048) sirve como referencia para decidir que checkpoint desplegar en revision.
- Prototipado en CPU sin GPU: la inferencia en CPU con tres hilos y la verificacion con PyArrow permiten integrar el scoring en entornos sin acelerador, siempre que se disponga de metraje autorizado de 320 x 240.

## Benchmarks y rendimiento

Los unicos datos comparativos publicados en la model card son de validacion interna, no benchmarks estandar:

| Metrica | Especialista previo | Especialista expandido |
|---|---:|---:|
| Corte (cutoff) | 0,768 | 0,762 |
| Vistas de validacion por encima del corte / 6.048 | 18 | 14 |

Datos adicionales de evaluacion: la tabla emparejada contiene 3.640 ventanas primarias nativas, 78 ventanas de borde finales y 11.232 copias perturbadas. El diagnostico de salida reprodujo las 130 salidas emparejadas byte a byte en una ejecucion limpia en AWS. El estudio de control sobre dos vistas no tiene replicacion independiente de eventos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica que la inferencia en vivo funciona en CPU con tres hilos, lo que sugiere requisitos muy bajos.
- GPU recomendadas: no disponibles; se menciona CUDA para el replay del baseline (`stride.py`) y para el entrenamiento, sin modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el soporte de CPU y el tamano de repo de 0,0 GB, aunque no se confirma con medidas.
- Opciones de despliegue: scripts propios (`station.py`, `verify.py`, `test_queue.py`, `stride.py`, `controls.py`, `counterfactual.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El entrenamiento se ejecuto una vez en AWS; `audit/runtime.json` recoge el tiempo de ejecucion, pero su contenido no se detalla en la informacion proporcionada.
- Almacenamiento: la decodificacion en gris de 31 grabaciones autorizadas ocupa aproximadamente 26 GB; el reentrenamiento requiere espacio para tres caches simultaneas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gasvid-onset-experiment | Especialista de vision temporal (OGI) | no disponible | Ventanas de 5 s, decisiones de 1 s | 14 vistas sobre corte / 6.048 | cc-by-4.0 | Hugging Face, repo de 0,0 GB |
| gasvid-stationary-queue | Especialista de vision temporal (OGI), baseline | no disponible | no disponible | 18 vistas sobre corte / 6.048 | no disponible | Hugging Face (referenciado por el autor) |
| gasvid-outlet-challenge | Dataset de etiquetas y auditoria de reloj | no aplica | no aplica | no aplica | no disponible | Hugging Face Datasets |

No se conocen otros modelos comparables en la informacion disponible; el propio autor recomienda mantener el modelo previo como linea base para revision.

## Limitaciones y advertencias

- Es un candidato de investigacion, no un modelo de produccion: el autor indica explicitamente que el especialista previo sigue en uso para revision.
- Regresion sobre metraje de camara sin alterar: el nuevo especialista mejora el recuento de validacion pero empeora en footage no modificado.
- Evaluacion retrospectiva: las mismas 13 grabaciones de evaluacion se han examinado durante el desarrollo, por lo que las cifras no son una medida independiente.
- Vistas repetidas en validacion: las 6.912 filas puntuadas incluyen vistas repetidas de 1.152 intervalos, lo que infla el recuento aparente.
- Sin estimacion de concentracion ni de caudal: el modelo solo puntua clases y no ofrece estimaciones fisicas de la emision; la clase de puntuacion inferior es una referencia de bajo flujo.
- Dependencia de un punto de salida obligatorio y de metraje autorizado de 320 x 240; sin ese punto de salida o sin permisos de captura, el pipeline no es operativo.
- Los datos de GasVid y CSU no son etiquetas intercambiables; las filas de transferencia entre camaras estan indexadas por metraje fuente con etiquetas desconocidas.
- El estudio de control sobre dos vistas carece de replicacion independiente de eventos.
- Los casos abiertos de la interfaz en vivo residen en memoria y requieren reconocimiento explicito; las decisiones deben guardarse externamente para revision tras un reinicio.
- La reproduccion en AWS valida los pesos suministrados mediante replay, pero no garantiza un entrenamiento independiente bit a bit.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el estado experimental y las regresiones documentadas desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-onset-experiment
- Modelo previo (baseline recomendado): https://huggingface.co/dardan-robotics/gasvid-stationary-queue
- Dataset de etiquetas y auditoria de reloj: https://huggingface.co/datasets/dardan-robotics/gasvid-outlet-challenge
- Puntuaciones emparejadas (referenciado en la model card): `audit/paired.parquet` dentro del repositorio del modelo
- Auditoria de reloj (referenciado en la model card): `audit/clock.parquet` dentro del repositorio del modelo
- Tiempo de ejecucion en AWS (referenciado en la model card): `audit/runtime.json` dentro del repositorio del modelo
