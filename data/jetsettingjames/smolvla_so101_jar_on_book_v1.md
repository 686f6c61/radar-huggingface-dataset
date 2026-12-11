# JetsettingJames/smolvla_so101_jar_on_book_v1

## Resumen

SmolVLA SO-101 jar on book v1 es un fine-tune del modelo base `lerobot/smolvla_base` (a su vez construido sobre SmolVLM2-500M-Video-Instruct) para controlar un brazo roboticos SO-101 en una tarea concreta de manipulacion: coger un tarro de tapa verde y colocarlo sobre un libro naranja. Lo publica el usuario JetsettingJames en Hugging Face bajo licencia Apache 2.0 y esta pensado para usarse con la libreria LeRobot de Hugging Face.

El modelo es un policy de vision-lenguaje-accion (VLA) de aproximadamente 450 millones de parametros que recibe una imagen frontal, seis posiciones articulares y una instruccion en texto, y produce seis objetivos articulares en un chunk de 50 pasos. Se entreno por imitacion supervisada con 50 episodios (20.364 frames a 30 fps) capturados en un unico escenario y con una sola camara.

Es relevante como ejemplo de fine-tuning de bajo coste de un VLA pequeno: se entreno en una sola GPU A10G durante 5,1 horas y el repositorio ocupa 0,9 GB. Conviene subrayar que el autor indica explicitamente que el modelo esta entrenado pero no probado en el brazo real, por lo que no existe tasa de exito medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLM2-500M-Video-Instruct (transformer vision-lenguaje-accion con experto de accion) |
| Parametros totales | 450.046.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible (la instruccion de tarea se proporciona en texto; el modelo base es multilingue, pero no se documenta para este fine-tune) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SmolVLA: un backbone de vision-lenguaje (SmolVLM2-500M-Video-Instruct) que procesa la imagen frontal y el texto de la tarea, combinado con un experto de accion que genera secuencias de acciones. En este fine-tune se entrenaron unicamente el experto de accion y la proyeccion del estado; el codificador de vision se mantuvo congelado. La salida es un chunk de 50 pasos de seis objetivos articulares.

El entrenamiento uso el dataset `JetsettingJames/so101_jar_on_book_n50`, con 50 episodios y 20.364 frames a 30 fps, capturados con una sola camara frontal mapeada a `camera1`. Se realizaron 20.000 pasos con batch de 32, learning rate de 1e-4 y semilla 1000, en una A10G durante 5,1 horas. Es aprendizaje por imitacion supervisado; la model card no menciona RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Control de un brazo roboticos SO-101 mediante imitacion: predice seis objetivos articulares a partir de imagen, estado y texto.
- Generacion de chunks de accion de 50 pasos, lo que permite ejecutar secuencias de movimiento sin replanificar en cada paso.
- Condicionamiento por instruccion en lenguaje natural: la tarea se especifica como texto ("Pick up the green-lidded jar and place it on the orange book").
- Fusion de entrada visual (imagen frontal) y estado propioceptivo (seis posiciones articulares).
- Integracion con la libreria LeRobot mediante `SmolVLAPolicy`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de manipulacion robotica en laboratorio: permite validar rapidamente un pipeline VLA completo (captura, inferencia, ejecucion) sobre un SO-101 antes de invertir en datasets mayores.
- Tarea pick-and-place de referencia: sirve como caso base reproducible para comparar con ACT u otras policies sobre el mismo brazo y dataset.
- Docencia y formacion: ejemplo didactico de fine-tuning de un VLA pequeno con LeRobot, entrenable en una sola GPU y con un dataset de 50 episodios.
- Investigacion en imitation learning: punto de partida para estudiar el efecto del numero de demostraciones, la congelacion del encoder visual o el tamano del chunk de accion.
- Automatizacion de tareas repetitivas de recogida y colocacion en entornos controlados, siempre que el escenario coincida con el del entrenamiento.
- Base para fine-tunes derivados: al estar bajo Apache 2.0 y ser ligero (0,9 GB), es adecuado para reentrenar sobre nuevas tareas o brazos con coste bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo esta entrenado pero no probado en el brazo real y que no existe tasa de exito, ni comparacion con el modelo ACT sobre el mismo brazo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en fp32 los pesos ocupan aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste del encoder visual y las activaciones.
- GPU de entrenamiento documentada: una NVIDIA A10G (5,1 horas para 20.000 pasos).
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM deberia ser suficiente para inferencia; para reentrenamiento se recomienda al menos una A10G o equivalente.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090, aunque no hay mediciones publicadas.
- Opciones de despliegue: libreria LeRobot (`SmolVLAPolicy.from_pretrained`), con los pre y post-procesadores guardados en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para este tipo de policy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA SO-101 jar on book v1 | 450 M | no disponible | Manipulacion SO-101 (pick-and-place) | Apache 2.0 | Hugging Face (8 descargas) |
| lerobot/smolvla_base | ~450 M (no confirmado) | no disponible | VLA general base para fine-tuning | no disponible en la informacion | Hugging Face |
| ACT (Action Chunking Transformer) | no disponible | no disponible | Imitation learning para manipulacion | no disponible en la informacion | Referenciado en la model card como comparacion pendiente |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Un unico escenario, una unica camara y solo 50 demostraciones: la generalizacion fuera de ese entorno es muy limitada.
- Entrenado pero no probado en el brazo real; no hay tasa de exito medida.
- No se ha comparado con el modelo ACT sobre el mismo brazo, por lo que no hay evidencia de que sea la mejor opcion para esta tarea.
- Riesgo de sobreajuste a la posicion inicial, iluminacion y disposicion de objetos del dataset.
- El codificador de vision esta congelado, lo que limita la adaptacion a dominios visuales distintos.
- Riesgo de alucinacion de acciones: como policy generativa, puede producir trayectorias no validas fisicamente si la entrada se aleja de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue de la instruccion de tarea en este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JetsettingJames/smolvla_so101_jar_on_book_v1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/JetsettingJames/so101_jar_on_book_n50
- Libreria LeRobot: https://github.com/huggingface/lerobot
- SmolVLM2-500M-Video-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
