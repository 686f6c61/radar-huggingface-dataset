# harpertoken/mark

## Resumen

`harpertoken/mark` es un detector de anomalias basado en IsolationForest, no un modelo de lenguaje. Lo desarrolla el usuario de Hugging Face harpertoken y se publica bajo licencia MIT. Aprende el comportamiento normal de un Mac a partir de contadores por segundo de CPU, memoria, disco y red, y marca como anómalas las muestras que no encajan con ese patrón. No hay PyTorch ni transformer en la ruta de inferencia: el bundle es un StandardScaler más un bosque de 200 árboles sobre ocho características, de unos 1,9 MB.

El interés practico esta en su empaquetado: los pesos se serializan como arrays planos en `model.safetensors` con hiperparámetros en `config.json`, y `predict.py` reproduce el scoring de scikit-learn usando solo numpy, con una concordancia del 99,9 al 100 por ciento frente al estimador original. Esto permite desplegar el detector sin arrastrar scikit-learn ni pickle.

El alcance es muy acotado: se entrena con una única sesión de 1 hora y 44 minutos de una sola maquina (4.951 filas de entrenamiento y 1.238 de validación temporal). Es una prueba de concepto de monitorización de sistemas, no una herramienta generalizable sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IsolationForest (200 arboles) + StandardScaler sobre 8 caracteristicas tabulares |
| Parametros totales | 104.906 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (solo metadatos; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (arrays planos) + config.json; inferencia con numpy via predict.py |

## Arquitectura y entrenamiento

El modelo es un IsolationForest de 200 árboles con `contamination` fijado en 0,01, precedido de un StandardScaler. Las ocho características de entrada, en orden, son `cpu_mean`, `cpu_max`, `memory_used_mb`, `battery_status`, `disk_read_delta`, `disk_write_delta`, `net_sent_delta` y `net_recv_delta`. Las columnas de disco y red del dataset `stat` son contadores acumulados desde el arranque, por lo que se introducen como diferencias por intervalo. La columna `cpu_temp` se descarta por estar vacía en todo el dataset, y el uso de CPU por núcleo se resume en su media y su máximo.

El entrenamiento usa el primer 80 por ciento de la sesión en orden temporal (4.951 filas) y reserva el último 20 por ciento (1.238 filas) como validación temporal. No hay RLHF, DPO ni ajuste supervisado: es aprendizaje no supervisado sobre datos de telemetría. La innovación relevante es de empaquetado, no algorítmica: la exportación a safetensors con un scorer en numpy que replica el comportamiento del estimador de scikit-learn (concordancia del 99,9 al 100 por ciento y puntuaciones con desviación inferior a 0,003).

## Capacidades

- Detección de anomalías en telemetría de sistema (CPU, memoria, disco, red) en formato tabular.
- Salida binaria: 1 para normal, -1 para marcado como anómalo.
- Funciona exclusivamente en CPU; dependencias de `numpy` y `safetensors`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Sin capacidades multilingües, de visión ni de audio.
- Sin modo de razonamiento extendido ni etiquetas think.
- Reproducción fiel del scoring de scikit-learn sin necesidad de la librería en producción.

## Casos de uso

- Monitorización de salud de un host macOS: ejecutar el scorer cada segundo sobre los contadores del sistema y alertar cuando la salida sea -1, aprovechando que solo requiere numpy en el host monitorizado.
- Detección de episodios de estrés de CPU, memoria y disco simultáneos: el modelo marca el 91,7 por ciento de los incidentes sintéticos de este tipo, por lo que sirve como alerta temprana de saturación en una maquina concreta.
- Despliegue en entornos sin PyTorch ni scikit-learn: al empaquetarse en safetensors y puntuarse con numpy, encaja en contenedores mínimos o dispositivos con dependencias restringidas.
- Base para un pipeline de reentrenamiento por host: el mismo esquema (scaler más bosque) puede reajustarse con la telemetría de cada maquina y exportarse de nuevo a safetensors.
- Filtro previo en la recogida de datos: marcar muestras anómalas antes de enviarlas a un sistema de observabilidad, reduciendo volumen y ruido en el almacenamiento.
- Prototipo educativo o de investigación sobre IsolationForest: el bundle permite estudiar el scoring y el umbral de decisión (-0,6266) sin montar el stack de scikit-learn.
- Detección de tormentas de red: con una tasa de marcado del 24,5 por ciento en incidentes sintéticos de red, útil como señal complementaria, no como detector principal.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre la validación temporal y sobre incidentes sintéticos construidos a partir de filas de esa validación:

| Caso | Tasa de marcado |
|---|---|
| Validación limpia (falsas alarmas) | 0,027 |
| Maquina estresada (CPU, memoria y disco subiendo juntos) | 0,917 |
| Caida en reposo (CPU y memoria bajando juntos) | 0,372 |
| Tormenta de red (envio y recepcion subiendo juntos) | 0,245 |

Umbral de decisión: -0,6266. La tasa de falsas alarmas del 2,7 por ciento se atribuye a la región de recarga de batería presente en la validación, que la ventana de entrenamiento no cubrió. No se han publicado comparaciones con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es de CPU y ocupa unos 1,9 MB en disco.
- GPU: no requiere ninguna; funciona en cualquier CPU.
- Cabe en cualquier maquina, incluidos dispositivos de recursos muy limitados.
- Despliegue: `predict.py` con `numpy` y `safetensors`; no necesita vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harpertoken/mark | IsolationForest tabular | 104.906 | no aplica | MIT | Hugging Face |
| PyOD (IsolationForest, referencia) | Libreria de deteccion de anomalias | configurable | no aplica | BSD-2-Clause | PyPI |
| scikit-learn IsolationForest | Implementacion de referencia | configurable | no aplica | BSD-3-Clause | PyPI |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modela una sola maquina durante una única sesión de 1 hora y 44 minutos; no hay razón para esperar que transfiera a otro host, otra carga de trabajo o una escala temporal mayor.
- Los incidentes sintéticos son ilustrativos, no un benchmark.
- Los extremos en una sola característica se detectan mal por construcción del algoritmo: IsolationForest separa por cortes aleatorios y un punto extremo en una de ocho dimensiones tarda varios cortes en ser aislado. La estandarización no corrige esto.
- La unidad física de los deltas de disco y red nunca se confirmó, por lo que los umbrales aprendidos están en unidades crudas del contador.
- El parámetro `contamination` de 0,01 implica que cerca del 1 por ciento de las filas de entrenamiento se marcan como anómalas por diseño.
- Sesgos conocidos: no documentados en la información disponible; el riesgo de alucinación no aplica al no ser un modelo generativo.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no incluye garantías y su validez queda limitada al contexto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harpertoken/mark
- Dataset de entrenamiento: https://huggingface.co/datasets/harpertoken/stat
