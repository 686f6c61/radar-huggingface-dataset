# masato-ka/act-merged-omx-red-blocks-in-the-cup-v2

## Resumen

`act-merged-omx-red-blocks-in-the-cup-v2` es una politica de aprendizaje por imitacion basada en Action Chunking with Transformers (ACT) para robotica, publicada en Hugging Face Hub con la libreria LeRobot. La desarrolla y entrena el usuario masato-ka, y resuelve una tarea concreta de manipulacion: colocar bloques rojos dentro de una taza ("Put the red blocks in the cup"). En lugar de predecir una accion por paso, el modelo genera fragmentos cortos de acciones futuras (chunks), lo que reduce el error compuesto y produce trayectorias mas estables que el control paso a paso.

El modelo consta de 51.668.614 parametros y se distribuye en formato safetensors con un tamano de repositorio de 0,2 GB. Consume el estado del robot (`observation.state`, vector de dimension 6) y una sola camara cenital (`observation.images.overhead`, 640x480 a 30 FPS), y produce acciones con 3 componentes espaciales y 3 de orientacion. Esta pensado para un robot concreto, el `omx_follower`, y se ha entrenado sobre un dataset propio de 44 episodios y 25.351 fotogramas.

Su relevancia es practica mas que de frontera: sirve como ejemplo reproducible de un pipeline completo de imitacion en LeRobot (grabacion, entrenamiento y despliegue en robot real), con una configuracion de entrenamiento documentada (60.000 pasos, batch 8, AdamW, learning rate 1e-5). No dispone de licencia declarada, de resultados de evaluacion en robot real ni de datos de rendimiento en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): transformer con encoder de observaciones (vision + estado) y salida de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observaciones de un frame y horizonte de prediccion de acciones no documentado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (libreria `lerobot`) |

Datos adicionales del Hub: tipo de pipeline `robotics`, dataset asociado `masato-ka/merged-omx-red-blocks-in-the-cup-v2`, 0 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion supervisado que predice un chunk de acciones corto en lugar de una sola accion. El modelo procesa una imagen cenital de 3x480x640 junto con el vector de estado articular de dimension 6, y emite una accion de dimension 6 (posicion y orientacion del efector final o de la articulacion, segun la convencion del robot `omx_follower`). El chunking divide la tarea en segmentos temporales y permite al politica planificar varios pasos por inferencia, lo que amortigua el problema de distribucion de error tipico de las politicas paso a paso. ACT es un transformer con atencion, aunque la model card no detalla la configuracion exacta de capas, dimension de modelo ni dimension de embedding; el recuento de parametros publicado (51,7 millones) corresponde al checkpoint completo.

El entrenamiento se realizo con LeRobot 0.7.2 sobre 60.000 pasos, batch size de 8, optimizador AdamW y learning rate de 1e-5 con semilla 1000. El dataset de origen contiene 44 episodios, 25.351 fotogramas a 30 FPS y fue generado mediante teleoperacion para la tarea "Put the red blocks in the cup". No se documenta composicion del dataset mas alla de la tarea, ni uso de RLHF, DPO u otros ajustes de preferencias, ni tecnicas adicionales como decodificacion especulativa o atencion lineal. El nombre del repositorio indica que es una version "merged v2" del entrenamiento, pero la model card no explica que se fusiono.

## Capacidades

- Control de robot por manipulacion de imitacion: predice chunks de acciones de 6 dimensiones (posicion y orientacion) a partir de una unica camara cenital y el estado del robot.
- Percepcion visual basica: codifica una imagen RGB de 640x480 del brazo y los objetos desde arriba.
- Ejecucion de una tarea concreta: recoger bloques rojos y depositarlos en una taza.
- Operacion a 30 FPS mediante las herramientas de rollout de LeRobot (`lerobot-rollout`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), vision multimodal generica, audio ni capacidades de conversacion.

## Casos de uso

- Recogida automatica de piezas en laboratorio: el modelo ejecuta la tarea "Put the red blocks in the cup" sobre el robot `omx_follower` en bucle de 30 FPS, adecuado para demostrar una linea base de manipulacion con una sola camara.
- Generacion de datos etiquetados para experimentos de imitacion: se puede usar en modo teleoperado comparativo para medir la distancia entre trayectorias del modelo y las humanas, ya que consume y produce vectores de 6 dimensiones alineados con el estado articular.
- Evaluacion de pipelines de entrenamiento en LeRobot: el repositorio sirve como plantilla de referencia para verificar que un flujo completo (dataset, entrenamiento a 60.000 pasos, rollout) funciona en el hardware disponible.
- Prototipado de politiques en educacion y robotica aplicada: permite a equipos con un `omx_follower` y una camara cenital reproducir un caso de estudio sin requerir GPU de gran tamano (0,2 GB de pesos).
- Aprendizaje por imitacion en entornos controlados de laboratorio: util como punto de partida para tareas de clasificacion de objetos de un solo color y contenedor fijo, con la ventaja de que la prediccion de chunks reduce la frecuencia de correccion.
- Pruebas de registro de camara y calibracion: al depender de una sola vista cenital a 640x480, se puede usar para validar la calibracion y la sincronizacion de camaras antes de pasar a modelos mas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real (sin tabla de exitos por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 51,7 millones de parametros en safetensors (0,2 GB de repositorio), la inferencia cabe con holgura en cualquier GPU de consumo; en fp16 el peso ocupa aproximadamente 0,1 GB y en float32 aproximadamente 0,2 GB, mas la activacion de un frame de 3x480x640.
- GPU recomendadas: no hay recomendaciones publicadas para este checkpoint. LeRobot permite entrenar con `--policy.device=cuda`; el entrenamiento de 60.000 pasos con batch 8 es viable en GPU de consumo de gama media-alta (por ejemplo, RTX 3060/4070) y mas rapido en A100 o H100, aunque el autor no publica tiempos.
- Cabe en GPU de consumo: si, por el reducido tamano de pesos; se recomienda al menos 8 GB de VRAM para entrenamiento y 4-6 GB para inferencia, valores estimados no confirmados por el autor.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` (estrategia `base`) y entrenamiento con `lerobot-train`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles; la inferencia se ejecuta a la frecuencia de control del robot, y la model card configura 30 FPS para las camaras.

## Comparativa con modelos similares

No disponible. No se encontraron en la informacion proporcionada modelos comparables de la misma categoria (ACT entrenados para la misma tarea o el mismo robot `omx_follower`) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sin licencia declarada: la model card marca la licencia como "[More Information Needed]", por lo que no se puede asumir permiso de uso comercial ni redistribucion.
- Sin evaluacion en robot real: no hay tasa de exito documentada, lo que impide estimar fiabilidad en produccion.
- Entrenamiento de baja diversidad: 44 episodios y una unica tarea ("Put the red blocks in the cup") implican una generalizacion muy limitada a nuevas posiciones de objetos, colores, contenedores o iluminacion.
- Dependencia de una sola camara cenital y de una resolucion fija (640x480): cualquier cambio de encuadre, altura de montaje o camara invalida las observaciones.
- Dependencia del robot especifico `omx_follower`: el vector de estado y accion de dimension 6 asume esa cinematica y calibracion.
- No es un modelo de lenguaje: no admite peticiones en lenguaje natural, razonamiento, tool calling ni conversacion; el parametro `--task` solo etiqueta la instruccion en el rollout.
- Riesgo de alucinacion en sentido figurado: aunque no genera texto, puede producir acciones fisicamente invalidas o incoherentes cuando la escena se aleja de la distribucion de entrenamiento, con riesgo de colisiones o dano en el brazo.
- Sin informacion sobre cuantizacion: no se documenta si los pesos admiten reduccion a fp16/bf16/int8 ni el impacto en la precision de las acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masato-ka/act-merged-omx-red-blocks-in-the-cup-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/masato-ka/merged-omx-red-blocks-in-the-cup-v2
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/merged-omx-red-blocks-in-the-cup-v2
- Paper de ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitacion en LeRobot: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos (cheat-sheet): https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
