# masato-ka/act-omx-red-blocks-in-the-cup-v2

## Resumen

`masato-ka/act-omx-red-blocks-in-the-cup-v2` es una politica de imitacion para robotica entrenada con LeRobot y el metodo ACT (Action Chunking with Transformers), publicado por el usuario masato-ka. El modelo aprende a partir de datos de teleoperacion a predecir "trozos" de acciones (action chunks) en lugar de un unico paso, lo que reduce el error de acumulacion y mejora la estabilidad en tareas manipulativas de contacto.

La politica esta especializada en una unica tarea: introducir bloques rojos en una taza, sobre un robot de tipo `omx_follower` con una camara cenital (`overhead`). Consume el estado del robot (vector de 6 dimensiones) y una imagen RGB de 480x640, y devuelve un vector de accion de 6 dimensiones. El entrenamiento se realizo sobre el dataset `masato-ka/omx-red-blocks-in-the-cup-v2`, con 10 episodios y 16 740 fotogramas a 30 FPS.

Es relevante porque ilustra el flujo completo de imitation learning en robotica real con LeRobot: dataset pequeno, entrenamiento reproducible (20 000 pasos, batch 8, AdamW) y despliegue directo mediante `lerobot-rollout`. No obstante, se trata de un modelo experimental de un solo autor, sin licencia declarada, sin evaluacion publicada y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer encoder-decoder con decodificador de acciones por chunks |
| Parametros totales | 51 668 614 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la "memoria" es el horizonte de observaciones de la politica) |
| Tipos de cuantizacion | No disponible (pesos en FP32/BF16 habituales en LeRobot; no se documenta cuantizacion) |
| Idiomas soportados | No aplica (modelo de robotica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Libreria / pipeline | lerobot / robotics |
| Entradas | `observation.state` (6,), `observation.images.overhead` (3, 480, 640) |
| Salidas | `action` (6,) |
| Robot objetivo | `omx_follower` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un metodo de imitation learning basado en un transformer encoder-decoder. El encoder procesa las observaciones (imagen cenital y estado articular) y el decoder genera un chunk de acciones futuras en lugar de una sola accion, lo que mitiga el problema de la acumulacion de errores en control de imitacion. La arquitectura concreta (numero de capas, dimensiones de atencion, tamano del chunk) no se detalla en la informacion disponible.

El entrenamiento se realizo con LeRobot 0.7.2 durante 20 000 pasos, con batch size 8, optimizador AdamW y learning rate 1e-5, semilla 1000. El dataset de origen contiene 10 episodios y 16 740 fotogramas a 30 FPS de la tarea "Put the red blocks in the cup.". No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo: es imitacion supervisada pura sobre datos de teleoperacion. No hay informacion sobre aumento de datos, regularizacion o tecnicas adicionales.

## Capacidades

- Control robotico de manipulacion: predice acciones de 6 dimensiones (tipicamente posicion/orientacion del efector final o articulaciones, aunque el detalle no se especifica) a partir de imagen cenital y estado.
- Imitation learning por chunks de accion: genera secuencias de acciones coherentes temporalmente en lugar de pasos aislados.
- Percepcion visual desde una camara RGB a 640x480, 30 FPS.
- Ejecucion en bucle cerrado mediante `lerobot-rollout`, con control de duracion (`--duration`).
- Especializacion en una tarea concreta: colocar bloques rojos en una taza.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes conversacionales ni capacidades multilingues.
- No dispone de modo "thinking", vision general, audio ni otras modalidades fuera de la imagen cenital de entrada.

## Casos de uso

- Automatizacion de una celda de pick-and-place en laboratorio: el modelo ejecuta la tarea "Put the red blocks in the cup." en un robot `omx_follower`, util para validar pipelines de imitation learning antes de escalar a tareas mas complejas.
- Prototipado rapido de politicas de robotica: sirve como ejemplo reproducible de entrenamiento ACT con LeRobot (20 000 pasos, batch 8) para equipos que quieran replicar el flujo con sus propios datos.
- Benchmark interno de infraestructura de inferencia robotica: al ser un modelo pequeno (0,2 GB), permite medir latencia y throughput de `lerobot-rollout` en distintas GPUs sin depender de grandes modelos.
- Docencia y formacion en imitation learning: caso practico de dataset pequeno (10 episodios, 16 740 fotogramas) que ilustra el ciclo completo grabar-entrenar-desplegar.
- Base para fine-tuning en tareas relacionadas: puede servir como punto de partida para reentrenar ACT sobre nuevas variantes de la tarea (otros objetos, otras posiciones) con el mismo robot `omx_follower`.
- Validacion de calibracion de camara cenital: la dependencia de una unica vista RGB obliga a verificar encuadre, iluminacion y calibracion, lo que lo convierte en una prueba util de la configuracion del puesto de trabajo.
- Pruebas de integracion de LeRobot en CI: comandos `lerobot-train` y `lerobot-rollout` documentados permiten automatizar tests de carga del modelo y de las formas de entrada/salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet.", por lo que no hay tasas de exito sobre robot real ni metricas de validacion. Tampoco se comparan resultados con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero con 51,7 M de parametros y un presupuesto de pesos en FP32 (~207 MB) mas la imagen de 480x640 y las activaciones del transformer, es previsible que quepa holgadamente en GPUs de consumo (estimacion orientativa, no publicada).
- GPU recomendadas: no se indican en la informacion disponible. Por tamano del modelo, cualquier GPU moderna con CUDA deberia ser suficiente; no se confirma soporte en CPU ni en Apple Silicon.
- GPU de consumo: es razonable esperar que quepa en tarjetas como RTX 3060 o superiores, pero el autor no lo documenta.
- Opciones de despliegue: `lerobot-rollout` (documentado en la model card) y `lerobot-train` para reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. La unica referencia temporal es la tasa de captura del dataset (30 FPS) y la duracion de ejecucion configurable con `--duration`.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se enumeran politicas comparables de LeRobot ni de otros autores con la misma tarea o tamano. Como referencia metodologica, la model card enlaza el paper de ACT (arXiv:2304.13705) y la documentacion de LeRobot, pero sin datos numericos de comparacion.

## Limitaciones y advertencias

- Licencia no disponible: no queda claro si se permite uso comercial, modificacion o redistribucion. Es un bloqueo para produccion hasta que el autor la declare.
- Sin evaluacion publicada: no hay tasa de exito en robot real, por lo que no se conoce su fiabilidad.
- Dataset muy pequeno: 10 episodios y 16 740 fotogramas limitan la generalizacion a nuevas posiciones, iluminacion o distractores.
- Especializacion extrema: la politica esta entrenada para una unica tarea ("Put the red blocks in the cup.") y un unico robot (`omx_follower`); no se espera que funcione en otros objetos, tareas o morfologias sin reentrenamiento.
- Dependencia de una unica camara cenital: cambios de encuadre, oclusiones o calibracion deficiente degradaran el rendimiento.
- Riesgo de sobreajuste a la configuracion de captura: el modelo asume 640x480 a 30 FPS y nombres de camara concretos (`overhead`); los nombres deben coincidir con las claves de observacion del entrenamiento.
- Sin datos de sesgos ni de robustez frente a variaciones de dominio; no se reportan analisis de fallos.
- Repositorio recien creado con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento, codigo, atencion al cliente ni tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/masato-ka/act-omx-red-blocks-in-the-cup-v2
- Dataset: https://huggingface.co/datasets/masato-ka/omx-red-blocks-in-the-cup-v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/omx-red-blocks-in-the-cup-v2
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabar datos y entrenar una politica: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia / rollout: https://huggingface.co/docs/lerobot/main/en/inference
