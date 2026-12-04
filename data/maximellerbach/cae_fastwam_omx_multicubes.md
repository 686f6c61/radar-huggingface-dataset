# maximellerbach/cae_fastwam_omx_multicubes

## Resumen

CAE-FastWAM es un modelo de accion-mundo (world-action model) desarrollado por AMD, del que esta ficha concreta es un ajuste fino realizado por el usuario maximellerbach sobre el checkpoint base `amd/CAE-FastWAM-lerobot`. El modelo combina un experto de video basado en Wan2.2 con un "Compact Action Expert" de anchura 32 que desruidifica tokens de accion latentes; un decodificador de acciones condicionado por la tarea transforma esos tokens en un chunk de acciones. El resultado es una politica de imitacion para robotica que combina prediccion de video y generacion de acciones.

Este checkpoint concreto esta especializado en una unica tarea de manipulacion con un robot `omx_follower` equipado con dos camaras (wrist y top): "pick all the cubes and place them one by one in the blue square". Se ha entrenado con LeRobot 0.7.1 sobre un dataset de 171 episodios y 136.369 fotogramas a 30 FPS, durante 40.000 pasos con batch size 2 y learning rate 1e-4.

Con 5.025.442.454 parametros totales (unos 5.000 millones) y un repositorio de 120,6 GB, es un modelo pesado pensado para inferencia en GPU, no para despliegue en hardware de consumo. Su relevancia radica en ser un ejemplo practico de world-action model aplicado a imitacion robotica con el ecosistema LeRobot, y en servir como punto de partida para ajustes finos sobre la misma base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model FastWAM: experto de video Wan2.2 + Compact Action Expert (anchura 32) + decodificador de acciones condicionado por tarea |
| Parametros totales | 5.025.442.454 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastWAM descrita en el paper arXiv:2603.16666. Sobre el experto de video Wan2.2 se anade un Compact Action Expert de anchura 32 que desruidifica tokens de accion latentes; un decodificador de acciones condicionado por la tarea convierte esos tokens en el chunk de acciones final. La politica consume dos imagenes de 224x224 píxeles (camaras wrist y top) y un vector de estado de 6 dimensiones, y produce una accion de 6 dimensiones por paso.

El ajuste fino se realizo con LeRobot 0.7.1 sobre el dataset `maximellerbach/omx_multicubes_annotated` (171 episodios, 136.369 fotogramas a 30 FPS). La configuracion de entrenamiento fue de 40.000 pasos, batch size 2, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de la tarea, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de robot: produce chunks de accion de 6 dimensiones a partir de observaciones visuales y de estado.
- Manipulacion visual guiada: usa dos camaras (wrist y top) para percibir el entorno y ejecutar la tarea de recoger cubos y colocarlos en una zona azul.
- Modelado de mundo: al integrar un experto de video Wan2.2, el modelo aprende dinamicas visuales del entorno ademas de la politica de accion.
- Imitacion de una tarea concreta: especializado en la tarea "pick all the cubes and place them one by one in the blue square".
- Integracion con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train` para ejecucion y ajuste fino.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje; el modelo opera como politica de robot.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Capacidades especiales: no se documentan modos de pensamiento, vision general o audio mas alla de las camaras de robot.

## Casos de uso

- Manipulacion de cubos en laboratorio: el modelo ejecuta la tarea de recoger cubos y depositarlos uno a uno en una zona azul, usando las camaras wrist y top para localizar cada cubo y planificar la secuencia de agarre.
- Base para ajuste fino en nuevas tareas de pick-and-place: partiendo de `amd/CAE-FastWAM-lerobot`, se puede reentrenar con un dataset propio de episodios para adaptar la politica a otras tareas de manipulacion con el mismo robot `omx_follower`.
- Investigacion en world-action models: sirve como referencia practica para estudiar como un experto de video Wan2.2 y un Compact Action Expert colaboran en la generacion de acciones.
- Evaluacion de politicas de imitacion con LeRobot: se puede desplegar con `lerobot-rollout` para medir la tasa de exito en la tarea y comparar configuraciones de camaras o iluminacion.
- Prototipado de pipelines de robotica en entornos controlados: util para validar la integracion de un modelo de 5.000 millones de parametros en un flujo de inferencia con GPU antes de escalar a produccion.
- Generacion de datos sinteticos o aumentados: el componente de video puede emplearse para estudiar dinamicas visuales del entorno y complementar la recoleccion de episodios reales.
- Docencia y demostraciones de imitacion robotica: al estar disponible en el Hub con licencia Apache 2.0, permite reproducir el flujo completo de entrenamiento y despliegue en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.025 millones de parametros, en precision completa (fp32) se necesitarian aproximadamente 20 GB solo para pesos, y en fp16/bf16 unos 10 GB, mas el coste del experto de video y de las activaciones.
- GPU recomendadas: no disponible en la informacion; por tamano, se orienta a GPU de datacenter como A100 o H100, y posiblemente a RTX 4090 con cuantizacion o precision reducida.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio (120,6 GB) sugiere que el checkpoint completo no cabe en GPU de consumo sin cuantizacion.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para entrenamiento); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cae_fastwam_omx_multicubes | 5.025.442.454 | no disponible | Politica de manipulacion (pick-and-place) | apache-2.0 | Hugging Face |
| amd/CAE-FastWAM-lerobot | no disponible | no disponible | World-action model base | no disponible | Hugging Face |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea ("pick all the cubes and place them one by one in the blue square") y un unico tipo de robot (`omx_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion: la model card no reporta tasas de exito ni pruebas en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dependencia de la configuracion de camaras: las camaras deben coincidir con los nombres y la resolucion usados en el entrenamiento (`wrist`, `top`, 224x224); cambios en la iluminacion, posiciones de objetos o distracciones pueden degradar el rendimiento.
- Riesgo de alucinacion visual: al integrar un experto de video, el modelo puede generar predicciones de dinamica incorrectas en escenarios fuera de distribucion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; no se documentan capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `amd/CAE-FastWAM-lerobot` debe verificarse por separado; ademas, el uso en robots reales conlleva riesgos fisicos que requieren supervision.
- Caveat de produccion: el repositorio ocupa 120,6 GB y el modelo tiene 5.000 millones de parametros, lo que exige infraestructura de GPU considerable y no es apto para despliegue en hardware de consumo sin cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximellerbach/cae_fastwam_omx_multicubes
- Modelo base: https://huggingface.co/amd/CAE-FastWAM-lerobot
- Modelo base alternativo: https://huggingface.co/amd/CAE-FastWAM
- Dataset de entrenamiento: https://huggingface.co/datasets/maximellerbach/omx_multicubes_annotated
- Paper FastWAM: https://arxiv.org/abs/2603.16666
- LeRobot: https://github.com/huggingface/lerobot
- Guia LeRobot cae_fastwam: https://huggingface.co/docs/lerobot/main/en/cae_fastwam
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=maximellerbach/omx_multicubes_annotated
