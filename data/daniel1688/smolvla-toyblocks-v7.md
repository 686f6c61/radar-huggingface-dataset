# daniel1688/smolvla-toyblocks-v7

## Resumen

SmolVLA Toy Blocks v7 es un checkpoint de politica robotica (vision-language-action, VLA) obtenido mediante ajuste fino de `lerobot/smolvla_base` sobre el conjunto de demostraciones `Eric-Hong/toyblocks-collection-act-v6`. Lo desarrolla el usuario `daniel1688` y esta orientado a la tarea simulada de recogida de bloques (Toy Blocks Collection) con un brazo Franka Panda en Isaac Lab. El modelo consume imagenes RGB de muneca y frontales, nueve posiciones articulares y una instruccion textual, y predice 50 pasos de acciones de ocho dimensiones.

El checkpoint corresponde al paso final de 30.000 iteraciones de entrenamiento por imitacion (behavior cloning) con tamano de lote 32, usando 198 demostraciones generadas por maquina de estados de Eric Hong, con instrucciones por nombre y por color asignadas a episodios alternos (99 de cada tipo). Su relevancia es acotada: se trata de un artefacto de investigacion para un entorno de simulacion concreto, no de un modelo de proposito general.

La arquitectura subyacente es SmolVLA, un VLA compacto de aproximadamente 450 millones de parametros (pesos completos segun metadatos del Hub) que combina un codificador visual, un modelo de lenguaje pequeno y un cabezal de acciones. El repositorio ocupa 0,9 GB en formato safetensors y se distribuye a traves de la libreria LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (instrucciones en ingles en el dataset de entrenamiento) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una politica VLA que fusiona observaciones visuales (camara de muneca y camara frontal), estado propioceptivo (nueve posiciones articulares) y una instruccion en lenguaje natural para producir una secuencia de acciones. La salida son 50 pasos de acciones de ocho dimensiones; el controlador reportado replanifica cada 10 pasos y promedia las predicciones correspondientes al mismo instante (ensemble con stride 10).

El entrenamiento es de imitacion supervisada sobre 198 demostraciones del conjunto `Eric-Hong/toyblocks-collection-act-v6`, generadas por una maquina de estados, con 99 episodios con instrucciones por nombre y 99 por color. Se uso tamano de lote 32 y 30.000 pasos. No se reporta uso de RLHF, DPO ni refuerzo; tampoco se detallan el numero de tokens ni la composicion completa del dataset mas alla de las demostraciones citadas.

## Capacidades

- Generacion de acciones roboticas de ocho dimensiones a partir de observaciones multimodales (imagenes RGB de muneca y frontales) y estado articular.
- Condicionamiento por instruccion textual en lenguaje natural (instrucciones por nombre de bloque y por color).
- Prediccion de horizontes de accion de 50 pasos con replanificacion cada 10 pasos y promediado de predicciones.
- Ejecucion en simulacion Isaac Lab sobre el brazo Franka Panda para la tarea Toy Blocks Collection.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modos de pensamiento.

## Casos de uso

- Evaluacion de politicas VLA en simulacion: el checkpoint sirve como referencia para medir el rendimiento de un pipeline LeRobot + Isaac Lab en la tarea Toy Blocks Collection con las semillas publicas 42 y 20261214.
- Reproduccion de resultados academicos: permite replicar la tabla de exito publicada (83/100 global) ejecutando el script de rollout con el flag de ensemble a stride 10.
- Estudio de comportamiento por tipo de instruccion: al separar instrucciones por nombre y por color, sirve para analizar por que las instrucciones por color concentran 16 de los 17 fallos reportados.
- Base para ajuste fino adicional: al ser un checkpoint de `smolvla_base`, puede reentrenarse con nuevas demostraciones del mismo entorno o de tareas cercanas de manipulacion.
- Pruebas de integracion de LeRobot: util para validar la carga de checkpoints safetensors, la configuracion de camaras y el bucle de replanificacion en un entorno controlado.
- Docencia e investigacion en imitation learning: ejemplo concreto de behavior cloning con instrucciones textuales y estado articular en un entorno simulado reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card para el entorno corregido (revision 60e3e6e, damping articular 10, cinco renders al reinicio, 60 segundos por episodio para colocar los tres bloques):

| Semilla | Instrucciones por nombre | Instrucciones por color | Global |
|---|---:|---:|---:|
| 42 | 24/24 | 19/26 | 43/50 |
| 20261214 | 26/27 | 14/23 | 40/50 |
| Combinado | 50/51 | 33/49 | 83/100 |

No se han publicado resultados en leaderboard privado ni en mundo real. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB de repositorio), la inferencia en precision completa cabe holgadamente en GPU consumer de 8-12 GB.
- GPU recomendadas: no se especifican; el ejemplo de ejecucion usa `CUDA_VISIBLE_DEVICES=0` con `--device=cuda`.
- Cabe en GPU consumer: si, por el tamano del modelo; el cuello de botella real es el simulador Isaac Lab, no la politica.
- Opciones de despliegue: LeRobot con el script `scripts/rollout.py` de la rama `smolVLA` del repositorio de curso; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Toy Blocks v7 | 450 M | no disponible | 83/100 en Toy Blocks (2 semillas) | no disponible | Hugging Face (LeRobot) |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea simulada concreta (Toy Blocks Collection con Franka Panda); no generaliza a otras tareas ni a mundo real.
- Las instrucciones por color concentran 16 de los 17 fallos reportados (33/49 de exito frente a 50/51 por nombre), lo que indica una debilidad clara en el condicionamiento por color.
- Resultados basados en solo dos semillas publicas; no hay validacion en leaderboard privado ni en entorno fisico.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no disponibles: las instrucciones del dataset estan en ingles; no hay evidencia de soporte multilingue.
- Riesgo de sobreajuste a la maquina de estados que genero las 198 demostraciones y al entorno de simulacion concreto (revision 60e3e6e, damping 10, cinco renders al reinicio).
- El script de rollout con ensemble requiere la rama `smolVLA` del repositorio de curso; no es un despliegue autonomo estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/daniel1688/smolvla-toyblocks-v7
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/Eric-Hong/toyblocks-collection-act-v6
- Repositorio de curso (rama smolVLA): https://github.com/DerekKO226/physical-ai26-course-project/tree/smolVLA
