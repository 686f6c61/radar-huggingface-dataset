# IgnatiosBekis/smolvla-so101-cube-into-mug-10demos

## Resumen

SmolVLA fine-tuneado sobre el brazo robotico real SO-ARM101 para la tarea de colocar un cubo dentro de una taza. El modelo parte de `lerobot/smolvla_base` y ha sido ajustado por IgnatiosBekis con solo 10 demostraciones teleoperadas del dataset `IgnatiosBekis/so101-cube-into-mug` (2 por cada una de las 5 posiciones de cubo marcadas). Es la variante de arranque de las ejecuciones de RL en tiempo real del proyecto EXPO-FT, y sirve como linea base de baja muestra para comparar recetas de fine-tuning.

Tecnicamente es una politica vision-language-action (VLA) compacta de 450 millones de parametros, disenada para control robotico en tiempo real con inferencia sincrona por chunks de 50 acciones a 30 Hz. La entrada combina dos camaras (frontal fija y de muneca a 640x480) con el estado articular de 6 ejes del SO-ARM101, y la salida es la accion articular en unidades de LeRobot.

Su relevancia actual esta en demostrar que un VLA pequeno puede aprender una tarea de pick-and-place con un puñado de demostraciones y un protocolo de evaluacion reproducible en hardware real, lo que abarata la experimentacion en robotica de escritorio frente a modelos VLA de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA, familia LeRobot) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (modelo de accion robotica, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `lerobot/smolvla_base`, una politica VLA de 450 millones de parametros que combina un codificador visual con un modelo de lenguaje pequeno y un cabezal de acciones. La entrada se compone de dos flujos de imagen (`observation.images.camera1`, camara frontal fija, y `camera2`, camara de muneca, ambas a 640x480) mas el estado de 6 articulaciones del SO-ARM101 en unidades de LeRobot; la salida es la accion articular correspondiente. La inferencia se realiza de forma sincrona en chunks de 50 acciones a 30 Hz.

El entrenamiento se limita a las primeras 10 demostraciones del dataset `IgnatiosBekis/so101-cube-into-mug`, es decir, 2 demostraciones por cada una de las 5 posiciones de cubo marcadas, con una taza fija. No se documenta en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO; el autor indica que esta variante es el punto de partida de las ejecuciones de RL en tiempo real del proyecto EXPO-FT. El checkpoint publicado corresponde al paso 20000 de entrenamiento (segun la ruta `smolvla_cube_into_mug_10_b32_s20000`).

## Capacidades

- Control robotico de pick-and-place: colocar un cubo dentro de una taza con el brazo SO-ARM101.
- Percepcion visual multi-camara: procesa simultaneamente camara frontal fija y camara de muneca a 640x480.
- Control articular de 6 grados de libertad: recibe el estado de 6 articulaciones y emite acciones en unidades de LeRobot.
- Inferencia en tiempo real: generacion de chunks de 50 acciones a 30 Hz en modo sincrono.
- Generalizacion limitada a 5 posiciones de cubo: el entrenamiento cubre 2 demostraciones por posicion.
- Integracion con LeRobot: carga directa mediante `SmolVLAPolicy.from_pretrained` con LeRobot fijado en el commit e0d50211.
- No soporta tool calling, agentes multi-paso ni capacidades conversacionales o multilingues: es un modelo de accion, no un LLM de proposito general.

## Casos de uso

- Linea base de fine-tuning con pocas muestras: sirve para medir cuanto aprende un VLA de 450 M de parametros con solo 10 demostraciones antes de escalar el dataset, comparando contra la variante entrenada con el dataset completo.
- Arranque de experimentos de RL en tiempo real: el autor lo usa como modelo inicial de las ejecuciones EXPO-FT, de modo que el agente parte de una politica que ya agarra el cubo en parte de los intentos.
- Validacion de protocolos de evaluacion en hardware real: con 20 ensayos y una metrica de tres niveles (fallo, agarre, exito) permite contrastar la reproducibilidad del protocolo entre checkpoints.
- Investigacion en robotica de escritorio de bajo coste: el SO-ARM101 es un brazo de bajo presupuesto y el modelo cabe en GPUs de consumo, lo que facilita replicar el montaje en laboratorios pequenos.
- Estudio de robustez ante variacion de posicion: las 5 posiciones marcadas permiten analizar la degradacion del exito fuera de la distribucion de entrenamiento.
- Docencia y demostraciones de VLA: el pipeline completo (descarga del checkpoint, script `evaluate.sh`, camaras y estado articular) es reproducible y sirve para ilustrar el ciclo entrenamiento-evaluacion en robotica.
- Punto de partida para tareas de recogida y deposito: la receta es reutilizable para otras tareas de pick-and-place cambiando el dataset y manteniendo el mismo esquema de observaciones y acciones.

## Benchmarks y rendimiento

Evaluacion en el SO-ARM101 real con el protocolo del proyecto: 5 posiciones de cubo marcadas visitadas por turno, taza fija, inferencia sincrona con chunks de 50 acciones a 30 Hz. Puntuacion: 0 = fallo, 0.5 = solo agarre, 1 = cubo dentro de la taza.

| Evaluacion | Exito completo | Puntuacion media |
|---|---|---|
| 20 ensayos | 7/20 (35 %) | 0.375 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible, ya que no aplican a un modelo de accion robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors el peso ronda los 0,9 GB, por lo que en fp32 serian unos 1,8 GB y en fp16 unos 0,9 GB, mas el coste de las dos camaras a 640x480.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU de consumo moderna con al menos 4-6 GB de VRAM deberia poder alojar el modelo; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, aunque el autor no lo confirma.
- Opciones de despliegue: LeRobot (commit e0d50211) mediante `SmolVLAPolicy.from_pretrained`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: inferencia sincrona con chunks de 50 acciones a 30 Hz segun el protocolo del autor; no se publican latencias por paso ni throughput medido.
- Almacenamiento: repositorio de 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-so101-cube-into-mug-10demos | 450 M | no disponible | 35 % exito completo, 0,375 de media (20 ensayos) | Apache 2.0 | Hugging Face |
| smolvla-so101-cube-into-mug (dataset completo) | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible (modelo base sin fine-tune para esta tarea) | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros VLA comparables (por ejemplo, variantes de OpenVLA o pi0) en la informacion proporcionada, por lo que la comparativa se limita a los modelos de la misma familia y proyecto.

## Limitaciones y advertencias

- Rendimiento bajo: solo 7 de 20 ensayos completan la tarea (35 %), con una puntuacion media de 0,375; no es adecuado para produccion sin entrenamiento adicional.
- Entrenado con 10 demostraciones: la cobertura se limita a 5 posiciones de cubo marcadas y una taza fija; se espera un fallo alto ante cambios de posicion, iluminacion u objetos.
- Dependencia del montaje: requiere la configuracion exacta de camaras (`camera1` frontal fija, `camera2` de muneca a 640x480) y las unidades de LeRobot para estado y accion.
- Version de LeRobot fijada: el autor indica el commit e0d50211; otras versiones pueden romper la carga o el comportamiento.
- Sin datos de sesgos, alucinacion o limitaciones de idioma: al ser un modelo de accion no genera texto, pero puede ejecutar movimientos erroneos ante entradas fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- Sin cuantizaciones publicadas ni soporte documentado de motores de inferencia alternativos.
- Modelo de nicho con 22 descargas y 0 likes: poca validacion externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-so101-cube-into-mug-10demos
- Variante con el dataset completo: https://huggingface.co/IgnatiosBekis/smolvla-so101-cube-into-mug
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/IgnatiosBekis/so101-cube-into-mug
- Repositorio del proyecto (codigo, protocolo de evaluacion y resultados): https://github.com/IgnatiosDalampekis/smolvla-soarm
