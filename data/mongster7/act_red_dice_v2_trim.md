# mongster7/act_red_dice_v2_trim

## Resumen

`mongster7/act_red_dice_v2_trim` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6 para controlar un brazo robótico SO-101 en una tarea concreta: recoger un dado rojo y depositarlo en una caja. No es un modelo de lenguaje, sino un modelo de robótica que mapea observaciones visuales (una cámara en la muñeca a 640×480 y 25 fps) a secuencias de acciones del manipulador.

El modelo se ha entrenado sobre 24 episodios (13.106 fotogramas) del dataset `so101_act_red_dice_v2_trim`, una versión depurada del dataset original en la que se eliminaron pausas y titubeos del operador (un 8,4 % de los fotogramas). Es la versión mejorada de un proyecto académico de robótica (Part B-2), con 51,6 millones de parámetros y un backbone ResNet18. Su relevancia es acotada: se trata de un experimento de aprendizaje por imitación de un solo brazo y una sola tarea, sin evaluación en robot real todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), backbone ResNet18 |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de acciones chunk_size 100, n_action_steps 100) |
| Tipos de cuantización | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 1,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice bloques de acciones (chunks) a partir de observaciones visuales y de estado. En este caso el backbone visual es ResNet18, con `kl_weight` 10 (componente de autoencoder variacional condicional típico de ACT), `chunk_size` 100 y `n_action_steps` 100. La entrada es una cámara en la muñeca a 640×480 y 25 fps; la salida son las acciones del brazo SO-101.

El entrenamiento se realizó durante 30.000 pasos con batch 8, learning rate 1e-5, semilla 1000 y sin aumento de vídeo, en una RTX 5070 Laptop de 8 GB durante 1 hora 22 minutos y 30 segundos (0,142 s por paso). La pérdida bajó de 6,91 en el paso 200 a 0,104 en el 20.000 y 0,078 en el 30.000, aunque seguía descendiendo entre un 11 % y un 14 % cada 5.000 pasos al final. El repositorio incluye checkpoints cada 5.000 pasos (`checkpoints/005000` a `checkpoints/030000`), siendo la raíz el de 30.000 pasos.

## Capacidades

- Control robótico por imitación de una tarea concreta: recoger un dado rojo y colocarlo en una caja.
- Política visomotora con una única cámara en la muñeca (640×480, 25 fps).
- Predicción de secuencias de acciones en bloque (chunking de 100 pasos).
- Compatible con el ecosistema LeRobot (`lerobot-rollout`) y el robot SO-101 follower.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No dispone de capacidades multilingües ni de modo de pensamiento.

## Casos de uso

- Automatización de una celda de pick-and-place de laboratorio: el modelo ejecuta la secuencia de recogida y depósito del dado rojo sobre un SO-101 real mediante `lerobot-rollout`, útil como banco de pruebas de manipulación de objetos pequeños.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT con datos depurados (v2_trim) para comparar el efecto de eliminar pausas del operador frente al dataset original.
- Docencia en robótica: ejemplo completo y de bajo coste (entrenado en una GPU de portátil de 8 GB) para enseñar el flujo dataset → entrenamiento → despliegue con LeRobot.
- Evaluación de técnicas de limpieza de datos: el contraste entre 14.309 y 13.106 fotogramas permite estudiar cómo afecta el recorte de titubeos a la política resultante.
- Prototipado de pipelines de robótica en simulación o en banco: validar la integración de `lerobot-rollout`, configuración de cámaras OpenCV y parámetros de control (fps, duración) antes de escalar a tareas más complejas.
- Base para fine-tuning en tareas análogas de manipulación con SO-101: los checkpoints intermedios permiten reanudar o adaptar el entrenamiento a nuevos objetos o posiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que este modelo aún no se ha evaluado en robot real; la evaluación mencionada corresponde al modelo previo `mongster7/act_red_dice` (v1), con 9/10 aciertos en posiciones de entrenamiento y 2/6 en posiciones nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una GPU de 8 GB (RTX 5070 Laptop), por lo que la inferencia cabe holgadamente en ese rango.
- GPU recomendadas: cualquier GPU con al menos 8 GB para entrenamiento; para inferencia, GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: sí, el entrenamiento completo se hizo en una RTX 5070 Laptop de 8 GB.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base --device=cuda`; el ecosistema LeRobot 0.6.
- Latencia y throughput: no disponible; el único dato temporal es el coste de entrenamiento (0,142 s por paso de actualización).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mongster7/act_red_dice_v2_trim` | 51,7 M | Pick-and-place dado rojo (SO-101) | chunk 100 | no disponible | Hugging Face |
| `mongster7/act_red_dice` (v1) | no disponible | Pick-and-place dado rojo (SO-101) | no disponible | no disponible | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | Tareas de manipulación SO-101 | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos del mismo autor disponibles en la información; no hay datos de benchmarks ni de licencia para establecer una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- No evaluado todavía en robot real: el rendimiento físico es desconocido y la pérdida de entrenamiento no garantiza éxito en hardware.
- Tarea única y muy específica: solo recoge un dado rojo y lo coloca en una caja; no generaliza a otros objetos ni escenarios.
- Depende de una configuración concreta de cámara (muñeca, 640×480, 25 fps, MJPG) y del robot SO-101 follower.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Dataset pequeño (24 episodios, 13.106 fotogramas) y de un único operador; riesgo de sobreajuste a posiciones y condiciones de iluminación del entorno de grabación.
- La pérdida seguía descendiendo al final del entrenamiento (11-14 % cada 5.000 pasos), lo que sugiere que el modelo no está completamente convergido.
- Sin idiomas ni capacidades lingüísticas: no debe emplearse como modelo de texto.
- Posible sensibilidad a cambios en la cámara o en la calibración del brazo, dado que la política es visomotora y de imitación pura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mongster7/act_red_dice_v2_trim
- Dataset de entrenamiento: https://huggingface.co/datasets/mongster7/so101_act_red_dice_v2_trim
- Dataset original (v2): https://huggingface.co/datasets/mongster7/so101_act_red_dice_v2
- Modelo previo (v1): https://huggingface.co/mongster7/act_red_dice
- LeRobot (librería): https://github.com/huggingface/lerobot
