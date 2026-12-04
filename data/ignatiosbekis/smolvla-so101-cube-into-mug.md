# IgnatiosBekis/smolvla-so101-cube-into-mug

## Resumen

SmolVLA-so101-cube-into-mug es un modelo de politica visuomotora (vision-language-action) obtenido por ajuste fino de `lerobot/smolvla_base` sobre 50 demostraciones teleoperadas de una tarea de pick-and-place con el brazo robotico SO-ARM101. El autor, IgnatiosBekis, lo publica como ejemplo reproducible de entrenamiento de SmolVLA en robot real, con un protocolo de evaluacion detallado y resultados medidos sobre hardware fisico.

El modelo resuelve una tarea muy concreta: coger un cubo y depositarlo dentro de una taza, con cinco posiciones marcadas para el cubo y una taza fija. No es un modelo de proposito general ni un VLA conversacional: es una politica de control que mapea observaciones visuales (camara frontal fija y camara de muneca a 640x480) y el estado articular del robot (6 articulaciones en unidades LeRobot) a una secuencia de acciones articulares.

Su relevancia es practica para la comunidad de robotica de bajo coste: demuestra que un modelo de 450 millones de parametros, con el codificador vision-lenguaje congelado y solo el experto de accion entrenado, alcanza un 90% de exito en la tarea dentro de su distribucion de entrenamiento. Tambien documenta con claridad sus limites: la politica no generaliza fuera de las demostraciones y es muy sensible a la pose de la camara frontal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM con experto de accion; transformer visuomotor) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA combina un codificador vision-lenguaje preentrenado con un experto de accion que genera chunks de acciones. En este ajuste fino el autor congela el VLM y entrena unicamente el experto de accion, lo que reduce el coste de entrenamiento y preserva las representaciones visuales y semanticas del modelo base. La politica produce chunks de 50 acciones ejecutadas a 30 Hz en inferencia sincrona.

Los datos de entrenamiento son 50 demostraciones teleoperadas (10 por cada una de las cinco posiciones del cubo), con dos camaras: una webcam frontal fija (`observation.images.camera1`) y una camara de muneca (`camera2`). El entrenamiento uso batch de 32 y 20.000 pasos. El estado y la accion son las 6 posiciones articulares del SO-ARM101 en unidades LeRobot. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Control visuomotor de pick-and-place: coger un cubo y depositarlo en una taza fija.
- Consumo de observaciones multimodales: dos camaras RGB a 640x480 mas estado articular de 6 dimensiones.
- Generacion de acciones en chunks de 50 pasos a 30 Hz para control sincrono del brazo.
- Operacion en robot real (SO-ARM101) con el stack LeRobot, no solo en simulacion.
- Integracion con `SmolVLAPolicy.from_pretrained` de LeRobot (version fijada en el commit e0d50211).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es una politica de control, no un modelo conversacional.

## Casos de uso

- Reproduccion de experimentos de VLA en robotica de bajo coste: sirve como referencia para validar el pipeline completo de LeRobot (descarga, evaluacion, inferencia) sobre un SO-ARM101 fisico con una tarea sencilla y bien documentada.
- Linea base para ajuste fino de SmolVLA: al estar entrenado sobre `lerobot/smolvla_base` con un protocolo publicado, se puede usar como punto de partida para comparar nuevas tecnicas de entrenamiento o de aumento de datos en la misma tarea.
- Demostracion docente de pick-and-place: util en cursos y talleres de robotica para mostrar el flujo demostracion teleoperada, entrenamiento de experto de accion y evaluacion con puntuacion parcial (0, 0.5, 1).
- Evaluacion de robustez frente a cambios de camara: el propio autor mide el efecto de mover la camara frontal (de 90% a 55% de exito), lo que lo convierte en un caso de estudio para analisis de sensibilidad al punto de vista.
- Pruebas de integracion de hardware: permite validar la comunicacion, calibracion y sincronizacion de un SO-ARM101 con dos camaras antes de abordar tareas mas complejas.
- Benchmark interno de politicas: con 30 ensayos y una metrica de exito parcial definida, se puede usar como referencia cuantitativa para comparar otras politicas en la misma celda robotica.

## Benchmarks y rendimiento

Resultados de evaluacion en robot real SO-ARM101, segun el protocolo del autor (5 posiciones marcadas del cubo visitadas por turnos, taza fija, chunks de 50 acciones a 30 Hz; 0 = fallo, 0.5 = solo agarre, 1 = cubo en la taza):

| Evaluacion | Ensayos | Exito completo | Puntuacion media |
|---|---|---|---|
| Camara frontal como en las demostraciones | 30 | 27/30 (90%) | 0.917 |
| Camara frontal desplazada (sesiones posteriores) | 20 | 11/20 (55%) | 0.675 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (repo de 0,9 GB) la inferencia en precision nativa cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo, cualquier GPU consumer reciente con suficiente VRAM para el stack LeRobot deberia ser viable, y para entrenamiento se recomienda una GPU de gama alta (A100, H100 o similar) si se replica el ajuste fino con batch 32.
- Cabe en GPU consumer: si, por el tamano del modelo (450M parametros), aunque no se detalla el consumo exacto.
- Opciones de despliegue: LeRobot con `SmolVLAPolicy.from_pretrained` (commit e0d50211); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: inferencia sincrona con chunks de 50 acciones a 30 Hz; no se publican cifras de latencia por chunk ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-so101-cube-into-mug | 450M | SmolVLA ajustado | Pick-and-place cubo en taza (SO-ARM101) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | SmolVLA base | Politica VLA generalista preentrenada | no disponible en la informacion | Hugging Face |
| Otras politicas LeRobot (ACT, Diffusion Policy) | no disponible en la informacion | Politicas visuomotoras | Manipulacion | no disponible en la informacion | Hugging Face / repositorio LeRobot |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables en la misma tarea, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Nula generalizacion fuera de las demostraciones: con el cubo fuera de las cinco posiciones, rotado, o con la taza movida, la politica falla casi por completo, segun el propio autor.
- Alta sensibilidad a la pose de la camara frontal: un desplazamiento de 23 pixeles duplica el error de agarre; al mover la camara el exito cae del 90% al 55%.
- Entrenada con solo 50 demostraciones, lo que limita la variedad de condiciones cubiertas (iluminacion, posiciones, orientaciones).
- Dependencia del entorno exacto de LeRobot (commit e0d50211) y de las convenciones de camaras y unidades articulares del proyecto; cambios de version pueden romper la reproducibilidad.
- No es un modelo de lenguaje: no genera texto, no responde a instrucciones verbales ni soporta tool calling; no debe evaluarse con benchmarks de NLP.
- Riesgo de alucinacion en el sentido de acciones plausibles pero incorrectas: al ser una politica, puede generar trayectorias que no completan la tarea sin senal de incertidumbre.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el stack LeRobot deben verificarse por separado; ademas, el uso en produccion exigiria validacion en la celda robotica concreta.
- Sin datos publicados de sesgos, idiomas ni cuantizacion; no aplica el analisis habitual de sesgos de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-so101-cube-into-mug
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/IgnatiosBekis/so101-cube-into-mug
- Repositorio del proyecto (codigo, protocolo de evaluacion y resultados): https://github.com/IgnatiosDalampekis/smolvla-soarm
- LeRobot (libreria): https://github.com/huggingface/lerobot
