# kiteml/v2-tray-pick-place-pi05

## Resumen

`kiteml/v2-tray-pick-place-pi05` es un checkpoint de politica robotica (policy) basado en π0.5, el modelo vision-language-action (VLA) de Physical Intelligence publicado en el paper arXiv 2504.16054. Lo ha entrenado el usuario kiteml mediante la plataforma Kite, partiendo del modelo base `lerobot/pi05_base`, y esta especializado en una tarea concreta de pick and place sobre una bandeja con un brazo robotico SO-101.

El modelo no es un LLM de proposito general, sino un modelo de accion: recibe observaciones del robot (estado articular de 6 dimensiones y dos camaras de 480x640) y produce comandos de accion tambien de 6 dimensiones. Se ha ajustado durante 5.000 pasos con batch size 2 sobre el dataset `kiteml2/so101-pickup-tray`, y se distribuye en formato safetensors bajo la libreria LeRobot.

Su relevancia es practica: muestra el flujo completo de fine-tuning de un VLA fundacional (π0.5) a una tarea de manipulacion concreta con hardware de bajo coste (SO-101), lo que permite a desarrolladores e investigadores replicar el pipeline en sus propios bancos de trabajo. El checkpoint concreto es de nicho y con muy poca traccion en el Hub (6 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5), derivada de `lerobot/pi05_base` |
| Parametros totales | 4.143.404.816 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje general) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |
| Tamano del repositorio | 9,4 GB |
| Entradas | `observation.state` (6), `observation.images.top` (3x480x640), `observation.images.gripper` (3x480x640) |
| Salida | `action` (6) |
| Dataset de entrenamiento | `kiteml2/so101-pickup-tray` |
| Pasos de entrenamiento | 5.000 |
| Batch size | 2 |
| Modelo base | `lerobot/pi05_base` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π0.5, un modelo vision-language-action que combina un backbone de vision-lenguaje con un modulo de accion que genera comandos motores continuos a partir de observaciones multimodales (imagenes de camara y estado del robot). La model card no detalla la configuracion interna del backbone ni el numero de capas o dimensiones; solo indica que se parte de `lerobot/pi05_base` y que el pipeline es de tipo `robotics`.

El ajuste se realizo con Kite sobre el dataset `kiteml2/so101-pickup-tray`, con 5.000 pasos y batch size 2. No se documenta en la informacion disponible la composicion del dataset, el numero de episodios, si hubo aumento de datos, ni si se aplicaron tecnicas de RL o DPO. Tampoco se publica la tasa de exito del checkpoint resultante, lo que impide evaluar objetivamente la calidad del ajuste.

## Capacidades

- Generacion de acciones roboticas de 6 dimensiones a partir de observaciones multimodales (estado articular + dos vistas de camara).
- Manipulacion pick and place especifica sobre bandeja con el brazo SO-101.
- Procesamiento de imagenes de entrada a resolucion 480x640 en dos camaras simultaneas.
- Integracion nativa con el ecosistema LeRobot (carga via `get_policy_class("pi05")`).
- No dispone de capacidades de generacion de texto, codigo, matematicas ni razonamiento conversacional: es un modelo de accion, no un LLM.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de pick and place en laboratorio: el modelo puede controlar un SO-101 para recoger objetos y colocarlos en una bandeja, usando las dos camaras como entrada visual y el estado articular como contexto.
- Replicacion de pipelines de fine-tuning de VLA: sirve como ejemplo reproducible de como adaptar `lerobot/pi05_base` a una tarea concreta con 5.000 pasos y batch size 2, util para investigadores que quieran validar su propio flujo de entrenamiento.
- Prototipado rapido de politicas en robotica de bajo coste: al estar entrenado sobre un brazo SO-101 (hardware accesible), permite montar una celda de manipulacion sin GPUs de gran formato ni robots industriales.
- Generacion de datos sinteticos o aumentados: la politica puede ejecutarse en simulacion o en banco real para recoger trayectorias adicionales que alimenten futuros ciclos de entrenamiento.
- Evaluacion comparativa de checkpoints: al compartir modelo base con otros fine-tunes de π0.5, permite comparar el efecto de distintos datasets y presupuestos de entrenamiento sobre la misma arquitectura.
- Demostraciones educativas de VLA: util en cursos y talleres para mostrar el ciclo completo observacion-accion en un modelo fundacional de robotica sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay tasa de exito publicada para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.143 millones de parametros en safetensors (aproximadamente 8,3 GB en fp16/bf16), se necesita del orden de 9-12 GB de VRAM en precision completa, mas el overhead de las dos imagenes de entrada a 480x640.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia en fp16; A100/H100 si se quiere entrenar o hacer fine-tuning adicional.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con cuantizacion o en 24 GB en fp16. No se documentan formatos de cuantizacion especificos para este checkpoint.
- Opciones de despliegue: LeRobot (libreria oficial, con `get_policy_class("pi05")` y `make_pre_post_processors`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/v2-tray-pick-place-pi05` | 4.143 M | no disponible | no publicado | no disponible | Hub (6 descargas) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hub |
| Otros fine-tunes de π0.5 | no disponible | no disponible | no disponible | no disponible | Hub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La comparacion mas directa es con el modelo base `lerobot/pi05_base`, del que este checkpoint es un fine-tune, pero no se publican metricas de ninguno de los dos.

## Limitaciones y advertencias

- No se publica tasa de exito ni evaluacion cuantitativa del checkpoint; no hay evidencia objetiva de su rendimiento en la tarea.
- Especializacion muy estrecha: entrenado para una tarea concreta (pick and place en bandeja con SO-101) y un dataset concreto; no se espera generalizacion a otras tareas o morfologias.
- Licencia no disponible: no se puede confirmar si se permite uso comercial. Conviene consultar con el autor antes de cualquier despliegue productivo.
- Sin informacion sobre sesgos, composicion del dataset ni condiciones de captura; el modelo puede fallar ante variaciones de iluminacion, objetos no vistos o cambios en la configuracion de camaras.
- Entradas y salidas fijas (estado 6D, dos imagenes 480x640, accion 6D): cualquier cambio en la morfologia del robot o en la resolucion de camaras requiere reentrenamiento.
- El modelo base π0.5 y la plataforma Kite pueden tener sus propias restricciones de uso no reflejadas en esta ficha.
- Repositorio con muy poca traccion (6 descargas, 0 likes), lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kiteml/v2-tray-pick-place-pi05
- Dataset: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper π0.5: https://huggingface.co/papers/2504.16054
- LeRobot: https://github.com/huggingface/lerobot
- Kite: https://kiteml.com
- Documentacion de Kite (fine-tuning): https://docs.kiteml.com/platform-api/training-runs
