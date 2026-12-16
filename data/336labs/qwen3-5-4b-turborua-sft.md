# 336labs/Qwen3.5-4B-TurboRUA-SFT

## Resumen

Qwen3.5-4B-TurboRUA-SFT es el checkpoint de ajuste fino supervisado (cold start) de TurboRUA, un agente robotico de 4B parametros desarrollado por 336labs que controla un brazo robotico directamente a partir de imagenes de camara, sin pila de percepcion externa ni primitivas de movimiento. El modelo es un vision-language model derivado de Qwen/Qwen3.5-4B que, en cada turno, lee el estado del robot (posicion, orientacion y apertura de pinza en JSON) junto con dos imagenes de camara (`agentview` y `wrist`), razona y emite una unica accion en un bloque JSON vallado.

Su relevancia radica en que demuestra que un modelo de 4B parametros puede competir con agentes de 27B en tareas de manipulacion del benchmark LIBERO, con una latencia media de 11,79 s por accion en una RTX 5090, casi tres veces inferior a la de PEAR (27B, 31,02 s). Este checkpoint es el punto de partida del RL online de TurboRUA; el agente final es Qwen3.5-4B-TurboRUA-RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5 (transformer multimodal image-text-to-text); MTP deshabilitado en la configuracion |
| Parametros totales | 5.174.964.736 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 10,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text, y se ajusta mediante supervisado sobre las configuraciones `teacher_sampling`, `student_sampling`, `expert_libero_official` y `expert_extra` del dataset 336labs/TurboRUA-Data. El checkpoint publicado corresponde al final de la epoca 4. La configuracion desactiva MTP (multi-token prediction) y excluye los pesos MTP y el estado del optimizador del repositorio de inferencia.

La innovacion principal es el formato de interaccion "tool-free": cada episodio es una conversacion multi-turno en la que el sistema define la interfaz del robot y la instruccion de tarea; cada turno de usuario aporta el estado del robot en JSON y las dos imagenes de camara; cada turno del asistente contiene razonamiento seguido de exactamente un bloque `json` con el cambio de cada magnitud (por ejemplo `{"arm": {"x": 18, "y": -1, "z": -8, "roll": 0.0, "pitch": 0.0, "yaw": 0.0}, "gripper": {"width": 1}}`). La plantilla `chat_template.jinja` incluida mantiene el razonamiento de todos los turnos previos del asistente en contexto, tal como durante el entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO en esta fase (el RL se aplica en el checkpoint posterior TurboRUA-RL).

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes de camara y estado numerico del robot.
- Control de un brazo robotico emitiendo acciones incrementales en JSON (posicion x/y/z en cm, roll/pitch/yaw en rad, apertura de pinza en cm).
- Razonamiento multi-turno con memoria del razonamiento de turnos anteriores del asistente.
- Agente sin herramientas externas: no depende de pila de percepcion ni de primitivas de movimiento.
- Capacidad de generalizacion a perturbaciones no vistas (evaluado en LIBERO-Plus) y a parafraseo de objetos (LIBERO-Para).
- Soporte de conversacion en ingles unicamente.
- No se documentan capacidades de tool calling, function calling, audio, thinking mode explicito ni otros idiomas.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el modelo se integra en el bucle de agente del repositorio TurboRUA y genera una accion por turno a partir de las observaciones, alcanzando un 72,3 % de exito en LIBERO con 11,79 s por accion en una RTX 5090.
- Control de brazo robotico sin pila de percepcion: al emitir directamente cambios en posicion, orientacion y pinza, elimina la necesidad de modulos externos de deteccion de objetos o planificacion de movimiento.
- Investigacion en agentes roboticos de bajo coste: sirve como punto de partida para RL online (es el checkpoint previo a TurboRUA-RL) y para estudiar el escalado hacia abajo de agentes de 27B a 4B.
- Evaluacion de robustez ante perturbaciones: el modelo puede ejecutarse sobre el subconjunto LIBERO-Plus (280 episodios con perturbaciones no vistas) para medir generalizacion con un 66,4 % de exito.
- Generacion de datos sinteticos de interaccion robotica: su formato de conversacion multi-turno con razonamiento y accion JSON permite reutilizarlo como generador de trayectorias etiquetadas para entrenar otros agentes.
- Prototipado en estaciones de trabajo con una sola GPU consumer: al caber en una RTX 5090 con latencia de 11,79 s por accion, es adecuado para experimentos iterativos de investigacion sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al benchmark LIBERO (2.000 episodios), LIBERO-Plus (280 episodios con perturbaciones no vistas) y LIBERO-Para (parafraseo de objetos). La latencia es el tiempo medio por accion en una RTX 5090.

| Modelo | Spatial | Object | Goal | Long | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PEAR (27B) | 85,8 | 97,0 | 61,4 | 53,2 | 74,4 | 63,9 | 60,2 | 31,02 |
| TurboRUA-SFT (este modelo) | 87,6 | 95,2 | 63,2 | 43,0 | 72,3 | 66,4 | 58,3 | 11,79 |
| TurboRUA-RL | 86,0 | 95,4 | 66,0 | 51,2 | 74,7 | 68,9 | 63,3 | 8,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 10,4 GB en safetensors (5,17B parametros), lo que sugiere del orden de 11-12 GB en precision completa y menos con cuantizacion, aunque el autor no publica cifras.
- GPU recomendadas: el autor reporta evaluacion en una RTX 5090 con 11,79 s por accion; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, segun la evaluacion publicada en RTX 5090; no se confirma compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: Transformers (validado con la version 5.10.4) mediante `AutoModelForImageTextToText` y `AutoProcessor`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 11,79 s por accion en una RTX 5090 (dato del autor); no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| PEAR | 27B | 74,4 | 63,9 | 60,2 | 31,02 | no disponible |
| TurboRUA-SFT | ~5,17B | 72,3 | 66,4 | 58,3 | 11,79 | apache-2.0 |
| TurboRUA-RL | ~5,17B | 74,7 | 68,9 | 63,3 | 8,62 | no disponible en la informacion disponible |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros agentes roboticos de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en control de un brazo robotico en el entorno LIBERO; su uso fuera de ese dominio no esta validado.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El checkpoint es la fase de cold start SFT, no el agente final: el autor recomienda usar TurboRUA-RL para el rendimiento definitivo (LIBERO 74,7 frente a 72,3).
- El rendimiento en la tarea Long de LIBERO es el mas bajo del conjunto (43,0), por debajo de PEAR (53,2) y de TurboRUA-RL (51,2).
- Riesgo de alucinacion en las acciones JSON: al emitir cambios numericos de posicion y orientacion, errores en el formato o en los valores pueden provocar movimientos invalidos del robot; no se documentan mecanismos de validacion en la model card.
- La evaluacion se realiza con temperatura 1,0 y top-p 0,95; no se publican resultados con decodificacion greedy.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia: el modelo se distribuye bajo Apache 2.0, igual que el modelo base.
- La longitud de contexto no esta publicada, lo que dificulta planificar episodios largos.
- El repositorio excluye pesos MTP y estado del optimizador; MTP esta deshabilitado en la configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint RL: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-RL
- Dataset: https://huggingface.co/datasets/336labs/TurboRUA-Data
- Coleccion TurboRUA: https://huggingface.co/collections/336labs/turborua
- Repositorio GitHub: https://github.com/Littleor/TurboRUA
- Pagina del proyecto: https://littleor.github.io/TurboRUA/
- Paper arXiv: https://arxiv.org/abs/2612.21840
