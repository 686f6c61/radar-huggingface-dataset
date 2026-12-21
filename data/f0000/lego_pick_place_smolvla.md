# f0000/lego_pick_place_smolvla

## Resumen

`f0000/lego_pick_place_smolvla` es un ajuste fino (fine-tuning) de SmolVLA, el modelo de vision-lenguaje-accion (VLA) ligero desarrollado por Hugging Face dentro del ecosistema LeRobot, especializado en controlar un brazo robotico LEGO Mindstorms Robot Inventor de 4 motores. El modelo recibe una imagen de camara frontal de 640x360 y las cuatro articulaciones del brazo en grados (`base_pan.pos`, `shoulder_tilt.pos`, `wrist_roll.pos`, `gripper.pos`), y produce bloques de 50 acciones a 20 fps para ejecutar tareas de pick-and-place guiadas por instrucciones en lenguaje natural del tipo "Put the block on the left stand", con tres posiciones destino (`left`, `front`, `right`).

El ajuste se realizo sobre el dataset `f0000/lego_pick_place_instruct_v2` (108 episodios), partiendo de `lerobot/smolvla_base`. El checkpoint recomendado es `checkpoints/v2_006000`, obtenido tras 6.000 pasos adicionales a partir del checkpoint `008000` de una primera ronda de entrenamiento (60 episodios, batch 64, 8.000 pasos en una Colab A100, unos 90 minutos). El repositorio ocupa 6,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que demuestra un flujo completo de fine-tuning de un VLA pequeno sobre hardware robotico de bajo coste (LEGO Mindstorms) usando exclusivamente herramientas open source del ecosistema LeRobot, lo que lo convierte en una referencia practica para prototipado de robotica de escritorio y educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion, base `lerobot/smolvla_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: imagen 640x360 + 4 angulos de articulacion; salida: chunks de 50 acciones a 20 fps) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (instrucciones en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA de `lerobot/smolvla_base`, un modelo VLA compacto disenado para control robotico en tiempo real dentro del framework LeRobot. La entrada combina observaciones visuales (una camara frontal de 640x360 mapeada a `observation.images.camera1`, con `--policy.empty_cameras=2` para las camaras no usadas) y el estado propioceptivo del brazo (cuatro angulos articulares en grados). La salida es una politica de accion que genera chunks de 50 acciones a 20 fps, es decir, 2,5 segundos de trayectoria por inferencia.

El entrenamiento se estructura en dos fases documentadas. La primera ronda partio de `lerobot/smolvla_base` y se entreno sobre los primeros 60 episodios del dataset `f0000/lego_pick_place_instruct_v2`, con batch 64 y 8.000 pasos en una A100 de Colab (aproximadamente 90 minutos), produciendo los checkpoints `002000` a `008000`. La segunda ronda, que da lugar al checkpoint recomendado `v2_006000`, partio del checkpoint `008000` y se entreno sobre los 108 episodios completos del dataset durante 6.000 pasos adicionales. No se detalla en la informacion disponible la composicion interna del dataset, el numero total de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en sentido estricto a un modelo de accion robotica).

## Capacidades

- Generacion de acciones roboticas: produce chunks de 50 acciones a 20 fps para controlar un brazo de 4 motores.
- Seguimiento de instrucciones en lenguaje natural: interpreta ordenes como "Put the block on the left stand" con tres destinos (`left`, `front`, `right`).
- Percepcion visual: procesa una imagen de camara frontal de 640x360 como observacion principal.
- Control propioceptivo: integra los cuatro angulos articulares (`base_pan.pos`, `shoulder_tilt.pos`, `wrist_roll.pos`, `gripper.pos`) en grados.
- Ejecucion de tareas pick-and-place: mueve un bloque entre tres soportes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multimodales adicionales (audio, video, etc.).

## Casos de uso

- Prototipado de robotica de escritorio: el modelo permite controlar un brazo LEGO Mindstorms Robot Inventor con instrucciones en lenguaje natural, sirviendo como punto de partida para experimentos de VLA en hardware de bajo coste.
- Educacion y formacion en robotica: al estar bajo Apache 2.0 y apoyarse en LeRobot, puede usarse en cursos para ensenar fine-tuning de politicas VLA sobre datasets propios.
- Automatizacion de tareas de manipulacion simples: clasificacion de un bloque entre tres posiciones fijas, aplicable a demos de laboratorio o vitrinas interactivas.
- Base para fine-tuning adicional: el checkpoint `v2_006000` puede servir como inicializacion para nuevas tareas pick-and-place con otros objetos o posiciones, reutilizando el flujo de entrenamiento documentado.
- Investigacion en chunking de acciones: el modelo ejemplifica la generacion de chunks de 50 acciones a 20 fps, util para estudiar latencia y frecuencia de control en politicas VLA.
- Integracion con `scripts/robot_session.py`: el codigo del repositorio `mindstorms-robot-inventor-4-motor-arm-deep-learning` anade correcciones (mover el brazo sobre el soporte antes de soltar y centrar el bloque con la camara), lo que permite desplegar el modelo en una sesion robotica real.
- Referencia para reproducibilidad: la model card documenta hiperparametros, tiempos de entrenamiento y hardware (Colab A100, 90 minutos), lo que facilita replicar el experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,3 GB en safetensors, por lo que la carga completa en precision nativa requiere al menos ese orden de magnitud de memoria.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una A100 de Colab.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `lerobot` (pipeline `robotics`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo de accion.
- Latencia: aproximadamente 1,9 segundos por chunk de 50 acciones en un MacBook Air con chip M1, segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `f0000/lego_pick_place_smolvla` | no disponible | imagen 640x360 + 4 angulos; chunks de 50 acciones a 20 fps | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible | no disponible | sin benchmarks en la informacion disponible | no disponible en la informacion | Hugging Face |
| Otros VLA (p. ej. OpenVLA, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base `lerobot/smolvla_base`, del que este checkpoint es un fine-tuning; no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con una unica posicion de camara y un unico bloque; no generaliza a otras configuraciones sin reentrenamiento.
- Los episodios de entrenamiento siempre comenzaban con el brazo por encima del bloque, por lo que la politica espera esa posicion inicial.
- El modelo se detiene unos grados antes de completar la colocacion; el codigo externo (`scripts/robot_session.py`) corrige este comportamiento moviendo el brazo sobre el soporte y centrando el bloque con la camara antes de soltar.
- Latencia de aproximadamente 1,9 segundos por chunk en un M1 MacBook Air, lo que limita el control reactivo de alta frecuencia.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez; al ser un modelo de accion robotica, los fallos se manifiestan como movimientos incorrectos del brazo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset de origen pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No se especifican idiomas soportados; los ejemplos de instrucciones estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f0000/lego_pick_place_smolvla
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/f0000/lego_pick_place_instruct_v2
- Codigo del brazo robotico: https://github.com/DustinAlandzes/mindstorms-robot-inventor-4-motor-arm-deep-learning
