# anatolicvs/diffusion-pusht

## Resumen

`anatolicvs/diffusion-pusht` es una política de robótica basada en diffusion policy, publicada por el autor anatolicvs dentro del ecosistema LeRobot. Resuelve una tarea concreta de imitación en simulación: un brazo robótico debe empujar un bloque en forma de T hasta una posición objetivo en el entorno PushT. La política recibe como entrada dos imágenes de cámara y dos posiciones del robot, y devuelve como salida las siguientes ocho posiciones objetivo.

El modelo tiene 262.709.044 parámetros y se distribuye en formato safetensors bajo licencia Apache-2.0. Se entrenó durante 20.000 pasos con el conjunto de datos `lerobot/pusht`, que contiene 206 demostraciones, usando LeRobot 0.7.0 con tamaño de lote 64. Su relevancia es más operativa que de investigación: el autor lo utiliza como banco de pruebas para servir políticas robóticas en varios nodos con Kubernetes y actualizar la política en caliente cambiando de tag.

En la evaluación publicada, la versión `v1` completó correctamente 172 de 500 episodios (34,4 %, intervalo de confianza al 95 % entre 30,4 % y 38,7 %) sobre las mismas posiciones iniciales, con 100 pasos de eliminación de ruido por episodio. El repositorio ocupa 1,1 GB. No hay información sobre idiomas soportados ni sobre arquitectura al detalle en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion policy (política de difusión condicionada por observaciones visuales y de estado) |
| Parametros totales | 262.709.044 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; no es un modelo de lenguaje. Entrada: dos imágenes de cámara y dos posiciones del robot. Salida: 8 posiciones objetivo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una diffusion policy: un modelo generativo que produce trayectorias de acción mediante un proceso de eliminación de ruido iterativo, condicionado por las observaciones del entorno. En cada paso de inferencia el modelo recibe dos imágenes de cámara y dos posiciones del robot, y genera las siguientes ocho posiciones objetivo. La model card no detalla la arquitectura interna (backbone visual, número de capas, tipo de red de denoising), por lo que esa información no está disponible.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `lerobot/pusht` (206 demostraciones, licencia MIT), con 20.000 pasos, tamaño de lote 64 y semilla 100000. Los ajustes completos están en `train_config.json`. En la evaluación se usaron 100 pasos de eliminación de ruido por episodio y 500 posiciones iniciales fijas (semillas 100000 a 100499) en `gym-pusht`. El código de entrenamiento se publica bajo Apache-2.0 en un repositorio del autor.

## Capacidades

- Control robótico por imitación en el entorno simulado PushT: empujar un bloque en forma de T hasta un objetivo.
- Política de difusión multimodal: genera trayectorias de acción mediante denoising iterativo.
- Entrada multimodal: dos imágenes de cámara más dos coordenadas de posición del robot.
- Salida de horizonte corto: ocho posiciones objetivo por inferencia.
- Versionado por tags (`v1`) pensado para despliegue en clúster con Kubernetes y actualización en caliente de la política.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en imitation learning: punto de partida reproducible para comparar variantes de diffusion policy sobre PushT con una evaluación estandarizada de 500 episodios.
- Despliegue multi-GPU con Kubernetes: el modelo sirve como ejemplo de cómo distribuir una política robótica entre varios nodos y conmutar versiones cambiando el tag de revisión.
- Actualización en caliente de políticas en producción: el esquema de tags permite entrenar una nueva versión, publicarla como tag nuevo y migrar el clúster sin detener los robots.
- Benchmark de pipelines de inferencia robótica: con 262,7 M de parámetros y 100 pasos de denoising, es útil para medir latencia y throughput de servidores de inferencia en tareas de control.
- Validación de integración con LeRobot: sirve para comprobar el flujo `from_pretrained` con revisión fijada, carga de safetensors y ejecución en `gym-pusht`.
- Docencia y formación en robótica: caso sencillo de imitación visuomotora con dataset público, métricas claras y código de entrenamiento disponible.
- Base para fine-tuning en tareas de empuje: al ser Apache-2.0 y con dataset MIT, puede reentrenarse con demostraciones propias de manipulación.

## Benchmarks y rendimiento

Evaluación publicada por el autor en la model card (mismo conjunto de 500 posiciones iniciales, semillas 100000 a 100499, `gym-pusht`, 100 pasos de denoising):

| Tag | Pasos de entrenamiento | Episodios ganados | Intervalo de confianza al 95 % |
|---|---|---|---|
| `v1` | 20.000 | 172 de 500 (34,4 %) | 30,4 % a 38,7 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otras políticas en el mismo entorno) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 262,7 M de parámetros en safetensors, los pesos en precisión completa ocupan del orden de 1 GB; el resto depende del backend y del tamaño de lote.
- GPU recomendadas: no disponible. El autor menciona servir el modelo en varios nodos con Kubernetes, sin especificar modelos de GPU.
- Cabe en GPU de consumo: no confirmado en la documentación; el tamaño del repositorio (1,1 GB) sugiere que la carga de pesos es viable en GPUs de consumo, pero no hay datos oficiales de pruebas.
- Opciones de despliegue: LeRobot 0.7.0 mediante `DiffusionPolicy.from_pretrained("anatolicvs/diffusion-pusht", revision="v1")`; el autor despliega en clúster Kubernetes con varios nodos.
- Latencia y throughput: no disponible. Cada inferencia requiere 100 pasos de eliminación de ruido en la evaluación publicada, lo que condiciona el coste por acción.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas en la información disponible. Como referencia de categoría, el propio autor cita LeRobot (Apache-2.0) como framework y el dataset `lerobot/pusht` (MIT) como origen de las demostraciones, pero no hay datos de rendimiento de otros modelos comparables.

| Modelo | Parámetros | Contexto / horizonte | Rendimiento en PushT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/diffusion-pusht` (v1) | 262.709.044 | 8 posiciones objetivo por inferencia | 34,4 % de éxito (172/500) | Apache-2.0 | Hugging Face, LeRobot |
| Otras políticas de imitación para PushT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo conoce una tarea en simulación: empujar un bloque en T en PushT. No ha controlado nunca un robot real.
- Tasa de éxito del 34,4 % en la evaluación publicada: dos de cada tres episodios no completan la tarea, con un intervalo de confianza al 95 % entre 30,4 % y 38,7 %.
- El coste de inferencia es alto para control robótico: 100 pasos de eliminación de ruido por acción en la configuración evaluada.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingüismo; los campos de idiomas y contexto no aplican.
- No hay información sobre sesgos, cuantización ni rendimiento fuera del entorno `gym-pusht`.
- Licencia Apache-2.0: permite uso comercial y modificación; el dataset de origen `lerobot/pusht` es MIT y el código de entrenamiento del autor es Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se actualizó el mismo día de su creación: es un artefacto muy reciente y sin validación externa.
- El autor advierte explícitamente de que el esquema de tags está pensado para demostraciones de despliegue; fijar la revisión (`revision="v1"`) es necesario para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht
- Dataset `lerobot/pusht`: https://huggingface.co/datasets/lerobot/pusht
- LeRobot: https://github.com/huggingface/lerobot
- Código de entrenamiento del autor: https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun/lerobot07
