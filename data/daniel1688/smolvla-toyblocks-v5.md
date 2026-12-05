# daniel1688/smolvla-toyblocks-v5

## Resumen

SmolVLA Toy Blocks Collection (v5) es un ajuste fino del modelo base `lerobot/smolvla_base`, un modelo de vision-lenguaje-accion (VLA) de tipo SmolVLA desarrollado por Hugging Face dentro del ecosistema LeRobot. Lo publica el usuario daniel1688 como parte de un proyecto de curso de IA fisica, y su proposito es controlar un brazo robotico Franka Panda simulado para recoger tres bloques de juguete (verde, azul y rojo) y depositarlos en una caja de almacenamiento siguiendo instrucciones en lenguaje natural que identifican los bloques por forma ("bridge", "cylinder", "triangle") o por color.

El modelo resuelve una tarea concreta de manipulacion robotica mediante aprendizaje por imitacion: parte de un VLM congelado y entrena un experto de acciones sobre 310 demostraciones exitosas capturadas a 60 Hz. Con 450 millones de parametros y un repositorio de 0,9 GB en formato safetensors, es un modelo pequeno y ligero pensado para experimentacion en simulacion (Isaac Lab) mas que para despliegue industrial.

Es relevante ahora porque ilustra el flujo tipico de ajuste fino de un VLA open source sobre una tarea especifica, con resultados medidos de forma transparente (48% de exito en 50 episodios) y codigo de evaluacion reproducible. Resulta util como referencia practica para quien quiera adaptar SmolVLA a sus propias tareas de manipulacion, aunque sus prestaciones actuales son limitadas y su uso esta restringido al entorno simulado para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con VLM congelado y experto de acciones entrenado |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base (revision d9f33c94) |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,9 GB |
| Entradas | camara de muneca y camara frontal (480x640), estado de 9 dimensiones |
| Salidas | accion de 8 dimensiones |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA del ecosistema LeRobot: un modelo de vision-lenguaje congelado que procesa las imagenes de las camaras y la instruccion en lenguaje natural, acoplado a un experto de acciones que se entrena especificamente para la tarea. En este ajuste fino se sustituyeron las caracteristicas de entrada y salida del modelo base para que coincidieran con el formato de los datos recogidos (dos camaras a 480x640, estado de 9 dimensiones y accion de 8 dimensiones). El VLM permanece congelado y solo se entrena el experto de acciones, lo que reduce el coste computacional del ajuste.

Los datos de entrenamiento consisten en 310 demostraciones exitosas a 60 Hz, equivalentes a 609.416 fotogramas. De ellas, 116 se generaron con una maquina de estados de cinematica inversa (IK) programada y 194 incorporan movimientos de transito planificados con cuRobo. El entrenamiento se realizo durante 30.000 pasos con tamano de lote 32, tasa de aprendizaje 1e-4, 1.000 pasos de calentamiento y decaimiento coseno. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Control de un brazo robotico Franka Panda simulado para tareas de recogida y colocacion de objetos.
- Seguimiento de instrucciones en lenguaje natural que identifican objetos por forma ("bridge", "cylinder", "triangle") o por color (verde, azul, rojo).
- Percepcion visual multimodal a partir de dos camaras (muneca y frontal) a resolucion 480x640.
- Aprendizaje por imitacion: reproduce politicas derivadas de demostraciones humanas o scriptadas.
- Manipulacion de multiples objetos en secuencia (hasta tres bloques por episodio).
- Integracion con el entorno de simulacion Isaac Lab y con la libreria LeRobot para evaluacion y despliegue.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, thinking mode, audio ni capacidades multilingues generales.

## Casos de uso

- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible para estudiar como un VLA pequeno se adapta a una tarea de manipulacion concreta con pocas demostraciones (310 episodios).
- Docencia y proyectos academicos: el modelo y su codigo de evaluacion (rama `smolVLA` del repositorio del curso) permiten a estudiantes reproducir el pipeline completo de recogida de datos, entrenamiento y evaluacion en Isaac Lab.
- Benchmark interno de VLAs: sus resultados medidos (48% de exito, 2,02 bloques de media en la caja) ofrecen una linea base contra la que comparar variantes de datos, hiperparametros o arquitecturas.
- Pruebas de generalizacion a instrucciones: al aceptar referencias por forma o por color, permite experimentar con la robustez del modelo ante distintas formulaciones de la misma orden.
- Prototipado de politicas de pick-and-place: la tarea de recoger bloques y depositarlos en una caja es un caso minimo representativo de tareas de ensamblaje y clasificacion que se pueden extrapolar a escenarios mas complejos.
- Evaluacion de tecnicas de planificacion de movimiento: la mezcla de datos con movimientos planificados por cuRobo y con IK scriptada permite analizar el impacto de la composicion del dataset en el exito de la politica.

## Benchmarks y rendimiento

Evaluacion de la tarea `eval/toy_blocks_collection_eval.py` con 1 entorno, semilla 42, 50 episodios de 60 segundos por episodio:

| Metrica | Resultado |
|---|---|
| Exito | 24/50 (48%, IC 95% aprox. 34-62%) |
| Media de bloques en la caja | 2,02 / 3 (error estandar 0,16) |
| Exito con `--num_envs=3` (30 episodios) | 33% |

Los fallos mas frecuentes consisten en dejar el ultimo bloque sin tocar, habitualmente el rojo (19 episodios), o en dejar caer el bloque azul de camino a la caja (16 episodios). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo de robotica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB), la inferencia en precision completa requiere del orden de 2 GB de VRAM, mas el coste de las dos camaras y del simulador.
- El despliegue documentado se realiza con `scripts/rollout.py` sobre Isaac Lab con `--device=cuda`, lo que exige una GPU compatible con el simulador.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo cabe en GPUs de consumo, aunque el simulador Isaac Lab puede requerir mas recursos que el propio modelo.
- Opciones de despliegue: LeRobot (`lerobot-smolvla`), Isaac Lab para simulacion con `--enable_cameras --headless`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daniel1688/smolvla-toyblocks-v5 | 450 M | no disponible | 48% exito en tarea de bloques (50 episodios) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA open source (p. ej. OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base `lerobot/smolvla_base`, del que no se detallan parametros ni resultados. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente en simulacion (Isaac Lab) con un Franka Panda; no hay evidencia de transferencia a un robot real.
- Tasa de exito moderada (48% en 1 entorno) y sensible a la configuracion: baja al 33% con `--num_envs=3`, por lo que los resultados deben interpretarse en las condiciones reportadas.
- Fallos sistematicos: deja sin tocar el ultimo bloque (especialmente el rojo) o deja caer el bloque azul durante el transporte.
- Entrenado solo con 310 demostraciones de una tarea concreta; es probable que no generalice a otros objetos, disposiciones o instrucciones fuera del vocabulario de formas y colores usado.
- No se documentan sesgos, riesgos de alucinacion en lenguaje ni limitaciones de idioma porque el modelo no es un modelo de lenguaje general.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base puede tener condiciones adicionales que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion externa de los resultados.
- No se documentan tecnicas de cuantizacion ni formatos alternativos de pesos, lo que limita las opciones de despliegue fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daniel1688/smolvla-toyblocks-v5
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio del proyecto (rama `smolVLA`): https://github.com/DerekKO226/physical-ai26-course-project/tree/smolVLA
- Documentacion de la tarea: `docs/smolvla_toyblocks.md` dentro del repositorio anterior
