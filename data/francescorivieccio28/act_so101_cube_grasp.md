# FrancescoRivieccio28/act_so101_cube_grasp

## Resumen

`act_so101_cube_grasp` es una politica de aprendizaje por imitacion basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para el robot SO-101. No es un modelo de lenguaje: es un controlador visomotor que recibe el estado articular de 6 dimensiones y una imagen RGB de 480x640, y emite un vector de accion de 6 dimensiones. Lo publica el usuario FrancescoRivieccio28 y resuelve una tarea concreta de manipulacion: coger un cubo y dejarlo sobre un objetivo naranja.

El modelo tiene 51.668.614 parametros y se distribuye en formato safetensors dentro de un repositorio de 311 GB (el peso corresponde mayoritariamente a checkpoints de entrenamiento, no a los pesos finales). La arquitectura es un transformer con codificador visual y decodificador de acciones que predice trozos de accion (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y produce trayectorias mas suaves.

Su relevancia es practica: sirve como referencia reproducible de un pipeline completo de imitacion con hardware de bajo coste (SO-101), con dataset, configuracion de entrenamiento y comandos de despliegue documentados. La licencia Apache 2.0 permite reutilizacion comercial, aunque el alcance real del modelo esta limitado a la tarea y al robot con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): codificador visual ResNet + transformer con codificador de observaciones y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la "ventana" es el chunk de acciones y el historial de observaciones configurado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se pasa como cadena fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

Especificaciones de entrada y salida:

| Elemento | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | (6,) |
| `observation.images.camera` | VISUAL | (3, 480, 640) |
| `action` | ACTION | (6,) |

## Arquitectura y entrenamiento

ACT combina un backbone visual convolucional que extrae caracteristicas de la imagen de la camara con un transformer que fusiona esas caracteristicas con el estado articular y genera un chunk de acciones futuras. La prediccion por chunks, frente a la prediccion paso a paso, mitiga el problema de la ambiguedad en datos teleoperados (varias acciones validas para el mismo estado) y estabiliza la ejecucion en tiempo real. El modelo esta condicionado por una instruccion de tarea en texto, pero no la interpreta semanticamente: la usa como etiqueta de condicionamiento.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `FrancescoRivieccio28/lerobot_so101_cube_grasp_fixed`: 64 episodios, 25.938 frames a 30 FPS, tarea "Pick up the cube and place it on the orange target". Configuracion: 68.100 pasos, batch de 20, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta el numero total de tokens ni el uso de RLHF o DPO, algo esperable en un metodo de imitacion supervisada. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Control visomotor de manipulacion: genera comandos de 6 grados de libertad a partir de imagen y estado articular.
- Prediccion de chunks de accion, lo que permite ejecutar trayectorias continuas sin recalcular a cada frame.
- Condicionamiento por tarea mediante cadena de texto fija (una sola tarea entrenada).
- Aprendizaje por imitacion a partir de demostraciones teleoperadas, sin recompensas ni entorno simulado.
- Integracion nativa con el ecosistema LeRobot: entrenamiento, evaluacion y despliegue con comandos CLI.
- No soporta tool calling, function calling, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Recogida y colocacion de objetos en linea de montaje: el modelo ejecuta la secuencia de aproximacion, agarre y deposito sobre una diana marcada, adecuado para tareas repetitivas de pick-and-place con objetos de geometria similar al cubo entrenado.
- Banco de pruebas para investigacion en imitacion: sirve como linea base reproducible con 64 episodios y configuracion conocida para comparar variantes de ACT, aumentos de datos o cambios de backbone visual.
- Prototipado rapido de robots de bajo coste: el SO-101 y una unica camara RGB permiten montar un demostrador funcional sin sensores de fuerza ni camaras de profundidad.
- Docencia y formacion: el flujo completo (grabar dataset, entrenar, desplegar con `lerobot-rollout`) es un ejercicio cerrado y verificable de aprendizaje por imitacion.
- Automatizacion de tareas de clasificacion simple: con reentrenamiento sobre un dataset propio, el mismo pipeline sirve para separar piezas por posicion o color.
- Evaluacion de robustez ante cambios de iluminacion y posicion: util para medir la degradacion de una politica visomotora cuando se alteran las condiciones respecto al dataset original.
- Base para fine-tuning en tareas de mayor complejidad: al estar en Apache 2.0 y en formato LeRobot, se puede reentrenar y adaptar sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota explicita de que no se han proporcionado resultados en robot real (ni numero de ensayos, ni tasa de exito).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros, los pesos en FP32 ocupan aproximadamente 207 MB y en FP16 unos 103 MB, a lo que se suma el backbone visual y los buffers de activacion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la practica; se ha entrenado con `--policy.device=cuda`, por lo que se espera una GPU NVIDIA.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares; tambien es viable en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integracion directa en Python con la libreria `lerobot`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo de texto.
- Latencia y throughput: no disponibles. El bucle de control debe sostener los 30 FPS del dataset, pero no se publican mediciones de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_cube_grasp (este) | 51,7 M | estado (6,) + imagen 480x640 | pick-and-place de un cubo | Apache 2.0 | Hugging Face, 56 descargas |
| ACT original (paper 2304.13705) | no disponible en la informacion | estado + imagenes multi-camara | manipulacion tipo ALOHA | no disponible en la informacion | publicacion academica |
| Diffusion Policy | no disponible en la informacion | estado + imagen | manipulacion por difusion de acciones | no disponible en la informacion | implementaciones en LeRobot |
| Otros checkpoints ACT de LeRobot | variable | estado + imagen | tareas diversas segun dataset | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no es posible: no hay tasas de exito publicadas para este checkpoint ni cifras homogeneas de los alternativos en la informacion disponible.

## Limitaciones y advertencias

- Sobreajuste a la tarea: entrenado unicamente para "Pick up the cube and place it on the orange target"; fuera de esa instruccion y ese objeto el comportamiento no esta garantizado.
- Dependencia del hardware exacto: el espacio de acciones y observaciones esta calibrado para el robot SO-101 y una camara concreta; cambios de montaje, calibracion o indice de camara degradan el resultado.
- Sin evaluacion en robot real: no hay tasa de exito reportada, por lo que el rendimiento en produccion es desconocido.
- Dataset pequeno: 64 episodios y 25.938 frames limitan la diversidad de posiciones, iluminacion y distractores cubiertos.
- Riesgo de fallo silencioso: al ser una politica visomotora, puede ejecutar acciones plausibles pero incorrectas sin senal de error; requiere supervision y parada de emergencia.
- Sin capacidades de lenguaje: no interpreta instrucciones nuevas, no razona y no admite tool calling.
- Sesgos: no documentados por el autor; cabe esperar sesgo hacia las condiciones visuales y posiciones presentes en el dataset.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre seguridad fisica del robot recae en el integrador.
- Repositorio de 311 GB: el peso del repo incluye checkpoints de entrenamiento; conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrancescoRivieccio28/act_so101_cube_grasp
- Dataset de entrenamiento: https://huggingface.co/datasets/FrancescoRivieccio28/lerobot_so101_cube_grasp_fixed
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=FrancescoRivieccio28/lerobot_so101_cube_grasp_fixed
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
