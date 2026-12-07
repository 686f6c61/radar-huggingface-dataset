# Jcox925/smolvla_amar420_ring

## Resumen

SmolVLA policy: SO-101 ring on peg es un modelo de vision-lenguaje-accion (VLA) afinado para una tarea robotica concreta: coger un anillo verde y colocarlo sobre una clavija amarilla con un brazo seguidor SO-101. Lo desarrolla Jcox925 como parte del curso AMAR 420 (Robotics for Advanced Manufacturing) de Chico State y parte del modelo base lerobot/smolvla_base, sobre el que se ha hecho un ajuste fino supervisado con 42 episodios de demostracion recogidos con un brazo lider.

El modelo resuelve un problema de imitacion robotica de horizonte corto: dada una observacion multimodal (dos camaras, una cenital y otra en la muneca) y una instruccion en lenguaje natural, genera las acciones del brazo para completar la tarea. Es relevante como ejemplo de VLA pequeno (450 millones de parametros) desplegable en hardware modesto y entrenable en pocas horas con un unico A100, lo que lo hace util para prototipado rapido en entornos de fabricacion y docencia.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; muchos datos tecnicos (licencia, idiomas, cuantizaciones) no estan disponibles y se indican como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA; transformer multimodal con codificador visual y politica de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de lerobot/smolvla_base, un VLA de tipo SmolVLA que combina un codificador visual con un modelo de lenguaje y un cabezal de prediccion de acciones. La politica consume dos flujos de imagen (camara cenital Logitech C930e a 640x480 y camara de muneca Innomaker U20CAM a 480x640, esta ultima rotada 90 grados) junto con la instruccion textual de la tarea, y produce las acciones del brazo SO-101. Las camaras se mapean a los nombres del modelo base: overhead a camera1 y wrist a camera2.

El entrenamiento se realizo con LeRobot sobre el dataset Jcox925/amar420_cox_ring_train, compuesto por 42 episodios (7 por cada una de las 6 posiciones de inicio del anillo) y 18.931 fotogramas a 30 fps, grabados con un brazo lider. Se ejecutaron 20.000 pasos con tamano de lote 64 en una unica A100 mediante Hugging Face Jobs, con una duracion de 2 horas y 41 minutos y una perdida que bajo de 0,57 a aproximadamente 0,02. No se menciona uso de RLHF ni DPO, sino aprendizaje por imitacion supervisado.

## Capacidades

- Control robotico de imitacion para la tarea especifica de coger un anillo verde y colocarlo en una clavija amarilla con un SO-101.
- Percepcion multimodal a partir de dos camaras (cenital y de muneca) y de una instruccion en lenguaje natural.
- Recuperacion autonoma tras fallos parciales: segun el autor, reengancha el anillo caido y se recupera de agarres fallidos durante ejecuciones de 90 segundos.
- Mayor robustez frente a pequenos cambios en la posicion de la clavija que un modelo ACT entrenado con los mismos datos.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de ensamblaje en fabricacion: el modelo sirve como punto de partida para tareas de pick-and-place de piezas pequenas sobre soportes, aprovechando su tolerancia a variaciones de posicion del objetivo.
- Docencia y practicas de robotica: al entrenarse en menos de tres horas en una A100 y con 42 episodios, es adecuado para asignaturas donde los alumnos deben capturar datos, afinar y desplegar una politica VLA completa.
- Pruebas de concepto de automatizacion con SO-101: permite validar rapidamente una celula robotica de bajo coste con dos camaras USB antes de invertir en hardware industrial.
- Benchmark interno de politicas de imitacion: sirve para comparar SmolVLA frente a ACT u otras politicas sobre el mismo dataset y robot.
- Manipulacion de objetos con tolerancia a errores: la capacidad de reenganchar objetos caidos lo hace util en escenarios donde un fallo puntual no debe detener el ciclo.
- Base para ajuste fino en tareas similares: al derivar de lerobot/smolvla_base y usar LeRobot, se puede reutilizar como inicializacion para nuevas tareas de anillo y clavija con otras geometrias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta resultados cualitativos en el brazo real: exito en 5 de las 6 posiciones de entrenamiento (posiciones 1, 2, 3, 4 y 6; la posicion 5 tuvo exito en 1 de 3 intentos), con recuperacion autonoma tras agarres fallidos y menor sensibilidad a cambios de posicion de la clavija que ACT con los mismos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en precision completa (fp32) serian aproximadamente 1,8 GB de pesos, y en fp16/bf16 unos 0,9 GB, a lo que hay que sumar el coste del codificador visual y los buffers de las dos camaras.
- GPU recomendadas: el entrenamiento se realizo en una A100; para inferencia, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente segun el tamano de pesos, aunque no se confirma en la model card.
- Cabe en GPU de consumo: previsiblemente si en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas, aunque no esta verificado por el autor.
- Opciones de despliegue: LeRobot mediante el comando `lerobot-rollout` con `--strategy.type=base` y `--policy.path=Jcox925/smolvla_amar420_ring`; requiere robot SO-101 follower, dos camaras OpenCV y el mapeo de nombres de camara indicado.
- Latencia y throughput: no disponibles; la model card solo indica ejecuciones de 25 a 90 segundos y una tasa de captura de 30 fps.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jcox925/smolvla_amar420_ring | 450 M | no disponible | Exito en 5 de 6 posiciones; recuperacion tras fallos | no disponible | Hugging Face (2 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | Modelo base generalista, no afinado para esta tarea | no disponible | Hugging Face (modelo base) |
| ACT entrenado con los mismos datos | no disponible | no disponible | Mas sensible a cambios de posicion de la clavija segun el autor | no disponible | No publicada como modelo en la informacion disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para una tarea, un robot (SO-101) y una configuracion de camaras concretas; no generaliza a otras tareas sin reentrenamiento.
- Resultados limitados a 6 posiciones de inicio: la posicion 5 fallo en 2 de 3 intentos, lo que indica cobertura desigual.
- Dataset pequeno: 42 episodios y 18.931 fotogramas, lo que limita la robustez ante condiciones de iluminacion, fondo o geometria distintas.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de usarlo en produccion.
- Idiomas no disponibles: la instruccion de tarea esta en ingles y no se documenta soporte multilingue.
- Riesgo de sobreajuste a las condiciones de captura (camaras Logitech C930e e Innomaker U20CAM, resoluciones y rotaciones especificas); cambiar el montaje puede degradar el rendimiento.
- Sin benchmarks estandar ni evaluacion independiente; las cifras de exito son autoinformadas por el autor.
- No se documentan sesgos, pero al ser un modelo de control robotico no aplican las metricas habituales de sesgo linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jcox925/smolvla_amar420_ring
- Dataset de entrenamiento: https://huggingface.co/datasets/Jcox925/amar420_cox_ring_train
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- LeRobot (libreria): https://github.com/huggingface/lerobot
