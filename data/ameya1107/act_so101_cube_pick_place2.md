# ameya1107/act_so101_cube_pick_place2

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice fragmentos cortos de acciones en lugar de pasos individuales, pensado para control robotico de precision. Este repositorio concreto, `ameya1107/act_so101_cube_pick_place2`, contiene una politica ACT entrenada con LeRobot sobre un robot `so_follower` (familia SO-101) con dos camaras (`top` y `side`), especializada en la tarea "Pick the cube and place in the blue box".

El modelo consume el estado del robot (vector de 6 dimensiones) y dos imagenes RGB de 480x640, y produce un vector de accion de 6 dimensiones. Se entreno durante 20.000 pasos con un batch de 32 y tasa de aprendizaje de 1e-5 sobre un dataset propio de 60 episodios y 31.014 frames a 30 FPS, lo que equivale a unos 1.034 segundos de demostraciones teleoperadas.

Su relevancia es acotada y practica: es una politica de imitacion lista para reproducir en hardware real mediante `lerobot-rollout`, util como referencia de extremo a extremo del flujo de LeRobot (grabacion de datos, entrenamiento y despliegue) en tareas de pick-and-place con un brazo de bajo coste. No aporta datos de evaluacion ni licencia declarada, por lo que su uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de horizonte de accion fijo, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo de robotica, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Entradas y salidas declaradas por el autor:

| Feature | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | (6,) |
| `observation.images.top` | VISUAL | (3, 480, 640) |
| `observation.images.side` | VISUAL | (3, 480, 640) |
| `action` | ACTION | (6,) |

## Arquitectura y entrenamiento

ACT es una politica de imitacion basada en Transformer que predice un chunk de acciones futuras de una sola pasada, en lugar de una accion por paso. Esto reduce el error de acumulacion y suaviza el control en tareas de manipulacion, con la contrapartida de necesitar datos teleoperados de calidad. El modelo tiene 51,67 millones de parametros y trabaja con dos vistas visuales (`top` y `side`) concatenadas con el estado propioceptivo de 6 dimensiones del `so_follower`.

El entrenamiento se realizo con LeRobot 0.7.1 sobre el dataset `ameya1107/so101_cube_pick_place2_20261229_101753`: 60 episodios, 31.014 frames a 30 FPS, tarea unica "Pick the cube and place in the blue box". Configuracion: 20.000 pasos, batch 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta composicion del dataset mas alla de la tarea, ni si hubo aumentos de datos, ni procesos de RLHF o DPO (no aplicables a este tipo de politica). Tampoco hay evaluacion en robot real reportada.

## Capacidades

- Control robotico por imitacion: genera comandos de accion de 6 dimensiones a partir de estado propioceptivo y dos imagenes.
- Prediccion de chunks de accion, lo que estabiliza trayectorias de pick-and-place.
- Percepcion visual multimodal con dos camaras sincronizadas a 30 FPS.
- Ejecucion de una tarea concreta: coger un cubo y colocarlo en una caja azul.
- Integracion con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, modo thinking, vision generativa o audio: no disponible (no aplica; es una politica de robotica).

## Casos de uso

- Reproduccion de la tarea pick-and-place: ejecutar el modelo con `lerobot-rollout` sobre un SO-101 calibrado con camaras `top` y `side` para validar el flujo completo de LeRobot.
- Linea base para comparar politicas ACT: usar esta politica como referencia cuantitativa (exito, tiempo de ciclo) frente a nuevas entrenadas sobre el mismo dataset o con mas episodios.
- Recoleccion ampliada de datos: identificar fallos de la politica en el robot real y grabar episodios adicionales con configuraciones de objeto, iluminacion o posiciones distintas para reentrenar.
- Prototipado de automatizacion de laboratorio o aula: demostrar manipulacion sencilla de objetos con hardware de bajo coste y un pipeline reproducible.
- Investigacion en aprendizaje por imitacion: fuente de pesos y receta de hiperparametros (20.000 pasos, batch 32, lr 1e-5) para estudiar sensibilidad al numero de episodios y al chunking.
- Integracion en pruebas de regresion robotica: ejecutar el modelo en un banco fijo para detectar degradaciones del entorno (camaras, iluminacion, calibracion) antes de desplegar politicas mas complejas.
- Documentacion de metodologia interna: servir de ejemplo autocontenido del ciclo datos-teleoperacion-entrenamiento-despliegue en equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,67 millones de parametros y pesos en safetensors, la huella de memoria es reducida (del orden de centenares de MB en FP32, menos en FP16/BF16), aunque las dos imagenes de 480x640 y las activaciones del Transformer anaden overhead no cuantificado.
- GPU recomendadas: no disponibles en la documentacion; el entrenamiento se ejecuto con `--policy.device=cuda`. Cualquier GPU consumer moderna es razonablemente suficiente para inferencia dado el tamano.
- Cabe en GPU consumer: previsiblemente si (tamano de pesos inferior a 1 GB), aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=ameya1107/act_so101_cube_pick_place2`), integracion con `so_follower` y camaras OpenCV a 640x480 y 30 FPS. vLLM, llama.cpp, Ollama y TGI no son aplicables a este tipo de politica.
- Latencia y throughput estimados: no disponibles. La unica referencia temporal es la frecuencia de los datos de entrenamiento, 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameya1107/act_so101_cube_pick_place2 | 51,67 M | no disponible | Sin evaluacion publicada | no disponible | Hugging Face (repo 0,2 GB) |
| ACT (metodo original, paper 2304.13705) | no disponible en la informacion | no disponible | Reportado en el paper | no disponible | Paper arXiv |
| Otras politicas ACT para SO-101 en LeRobot | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face (no consultado) |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sin resultados de evaluacion en robot real: no hay tasa de exito, numero de ensayos ni condiciones de prueba.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Entrenada para una unica tarea y un unico tipo de robot (`so_follower`) con dos camaras concretas; cambiar robot, camaras, iluminacion o posiciones de objeto probablemente degrada el rendimiento.
- Dataset pequeno: 60 episodios y 31.014 frames durante unos 17 minutos de datos a 30 FPS, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Dependencia de la calibracion del robot y de los nombres e indices de camara (`observation.images.top`, `observation.images.side`); un desajuste en las claves rompe la inferencia.
- Los pesos son de una politica de control fisico: errores de prediccion se traducen en movimientos reales, por lo que es imprescindible ejecutar con limites de seguridad y supervision.
- No soporta entrada o salida de lenguaje, por lo que no aplica a tareas de texto, razonamiento simbolico ni dialogo.
- Sesgos conocidos: no disponibles; sin documentacion sobre composicion del dataset ni condiciones de recogida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameya1107/act_so101_cube_pick_place2
- Dataset de entrenamiento: https://huggingface.co/datasets/ameya1107/so101_cube_pick_place2_20261229_101753
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ameya1107/so101_cube_pick_place2_20261229_101753
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabar datos y entrenar politica: https://huggingface.co/docs/lerobot/en/il_robots
- CLI cheat-sheet: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
