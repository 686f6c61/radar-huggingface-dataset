# DeepCybo/PhysBrain-1.5-VLA-3B-RoboDojo

## Resumen

PhysBrain-1.5-VLA-3B-RoboDojo es un modelo de vision-lenguaje-accion (VLA) para manipulacion bimanual, desarrollado por DeepCybo y publicado el 30 de noviembre de 2026. Se construye sobre PhysBrain-1.5-2B, un modelo fundacional encarnado basado en Qwen3-VL, y anade la prediccion de acciones motrices: a partir de la instruccion de tarea, las imagenes de camara y el estado del robot, el modelo genera posiciones articulares para ambos brazos y la apertura de cada pinza.

El repositorio contiene dos checkpoints ajustados con datos de RoboDojo: `model.pt` (evaluado por el equipo de RoboDojo) y `model-1214.pt` (evaluado por DeepCybo con el protocolo oficial). Ambos se han evaluado sobre las 42 tareas de RoboDojo-Sim con tres semillas, un total de 6.300 episodios por checkpoint; `model-1214.pt` alcanza una puntuacion media de 53,21 y una tasa de exito del 48,17 %, frente a 50,47 y 45,78 % de `model.pt`.

Es relevante ahora porque demuestra que un modelo VLA de 3B parametros puede competir en un benchmark de simulacion de manipulacion bimanual con un coste de inferencia y un requisito de VRAM moderados, y porque la evaluacion usa un protocolo publico reproducible en el simulador oficial de RoboDojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en Qwen3-VL; detalle interno no disponible |
| Parametros totales | 3B (segun la nomenclatura del nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato `pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `model-1214.pt`), acompanados de configuracion, estadisticas de normalizacion y ficheros de procesador |

## Arquitectura y entrenamiento

PhysBrain 1.5 es un modelo fundacional encarnado construido sobre Qwen3-VL que interpreta escenas fisicas, genera acciones hacia un objetivo y predice como puede cambiar la escena. La variante VLA extiende PhysBrain-1.5-2B con la capacidad de modelado vision-lenguaje-accion para manipulacion bimanual: la salida son posiciones articulares de los dos brazos y la apertura de cada pinza, condicionadas por la instruccion de tarea, las imagenes de camara y el estado del robot.

El ajuste se ha realizado sobre datos de RoboDojo. La informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica el esquema de atencion ni si se emplean tecnicas como decodificacion especulativa. El informe tecnico asociado (arXiv 2609.14973) es la referencia para los detalles de arquitectura y entrenamiento.

## Capacidades

- Generacion de acciones de manipulacion bimanual: posiciones articulares de ambos brazos y apertura de pinzas.
- Interpretacion de escenas fisicas a partir de imagenes de camara (cabezal y muneca, segun los videos de rollout publicados).
- Comprension de instrucciones de tarea en lenguaje natural.
- Prediccion del cambio en la escena y de acciones orientadas a un objetivo.
- Condicionamiento por estado del robot ademas de vision y lenguaje.
- Evaluacion en las 42 tareas de RoboDojo-Sim, incluyendo tareas como `stack_blocks`.
- No hay informacion disponible sobre tool calling, funcionamiento como agente multi-paso, capacidades multilingues, modo de razonamiento explicito, vision generativa o audio.

## Casos de uso

- Apilado y manipulacion de bloques en simulacion: el modelo genera trayectorias bimanuales para tareas como `stack_blocks`, evaluables directamente con el simulador oficial de RoboDojo.
- Generacion de datos sinteticos para robotica: los rollouts en RoboDojo-Sim sirven para producir demostraciones y episodios de entrenamiento con etiquetas de accion y exito.
- Investigacion en modelos fundacionales encarnados: base ajustable para estudiar generalizacion entre las 42 tareas de RoboDojo y comparar con otros VLA bajo un protocolo comun.
- Linea base reproducible para nuevos metodos VLA: el protocolo de 42 tareas y tres semillas (6.300 episodios por checkpoint) permite comparar cambios de arquitectura o datos sin ambiguedad.
- Ajuste fino sobre datos propios de manipulacion bimanual: el repositorio de GitHub incluye codigo de inferencia, evaluacion y fine-tuning, y el checkpoint parte de un modelo base de 2B.
- Pruebas de politica de control en simulacion antes de transferir a hardware: los checkpoints y las estadisticas de normalizacion permiten ejecutar la politica en el simulador sin entrenamiento adicional.
- Analisis de fallos con videos de rollout: los archivos `videos/<task>/seed_<n>.tar` incluyen grabaciones de camara de cabeza y de muneca para depurar episodios concretos.

## Benchmarks y rendimiento

Evaluacion sobre las 42 tareas de RoboDojo-Sim, tres semillas, 6.300 episodios por checkpoint:

| Checkpoint | Puntuacion media | Tasa de exito media | Puntuacion (sin Open) | Tasa de exito (sin Open) |
|---|---|---|---|---|
| `model.pt` | 50,47 | 45,78 % | 56,00 | 50,26 % |
| `model-1214.pt` | 53,21 | 48,17 % | 59,36 | 53,24 % |

`model.pt` fue evaluado por el equipo de RoboDojo; `model-1214.pt` fue evaluado por DeepCybo con el protocolo oficial de RoboDojo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks fuera de RoboDojo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3B parametros, la inferencia en precision completa requiere del orden de 12-14 GB solo para pesos, mas las activaciones del codificador visual y del estado del simulador; no se ha publicado una cifra oficial.
- GPU recomendadas: no disponibles. El repositorio no indica GPU objetivo ni requisitos de memoria.
- Encaje en GPU de consumo: no confirmado. Con 3B parametros y cuantizacion de 4 bits podria encajar en tarjetas de 8-12 GB, pero sin datos publicados de cuantizacion ni de soporte no es una afirmacion verificada.
- Opciones de despliegue: el flujo oficial es la CLI `physbrain-vla` del repositorio de GitHub, con entorno Python 3.10, y la evaluacion mediante el simulador RoboDojo y su XPolicyLab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 117,8 GB, que incluye los dos checkpoints y los videos de rollout.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos VLA bajo el mismo protocolo de RoboDojo, ni datos de parametros, contexto o licencia de alternativas que permitan una comparacion fiable.

| Modelo | Parametros | Contexto | Rendimiento en RoboDojo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysBrain-1.5-VLA-3B-RoboDojo | 3B | no disponible | 53,21 puntos / 48,17 % SR (`model-1214.pt`) | no disponible | Hugging Face y GitHub |
| Alternativas VLA similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo entrenado sobre datos de simulacion de RoboDojo, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo VLA el riesgo se traduce en predicciones de accion invalidas o no alcanzables mas que en texto incorrecto.
- Limitaciones de contexto e idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Licencia: no disponible. Antes de usar el modelo en produccion o en un producto comercial hay que confirmar los terminos de la licencia, tanto del checkpoint como del modelo base Qwen3-VL y de PhysBrain-1.5-2B.
- Los resultados de `model.pt` provienen del equipo de RoboDojo y los de `model-1214.pt` de la infraestructura de DeepCybo; aunque siguen el mismo protocolo, no comparan exactamente las mismas ejecuciones.
- La tasa de exito media es inferior al 50 %, por lo que la politica no es adecuada para despliegue real sin un bucle de control, deteccion de fallos y posible ajuste fino adicional.
- El repositorio ocupa 117,8 GB, en buena parte por los videos de rollout; hay que planificar el espacio en disco antes de descargar.
- No se han publicado datos de VRAM, latencia ni cuantizaciones soportadas, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepCybo/PhysBrain-1.5-VLA-3B-RoboDojo
- Checkpoint `model.pt`: https://huggingface.co/DeepCybo/PhysBrain-1.5-VLA-3B-RoboDojo/blob/main/model.pt
- Checkpoint `model-1214.pt`: https://huggingface.co/DeepCybo/PhysBrain-1.5-VLA-3B-RoboDojo/blob/main/model-1214.pt
- Videos de rollout: https://huggingface.co/DeepCybo/PhysBrain-1.5-VLA-3B-RoboDojo/tree/main/videos
- Repositorio de PhysBrain 1.5: https://github.com/DeepCybo-PhysAI/PhysBrain-1.5
- Repositorio de PhysBrain-1.5-VLA-3B: https://github.com/DeepCybo-PhysAI/PhysBrain-1.5-VLA-3B
- Guia de evaluacion en RoboDojo: https://github.com/DeepCybo-PhysAI/PhysBrain-1.5-VLA-3B/blob/main/evaluation/RoboDojo/README.md
- Adaptador de politica para RoboDojo: https://github.com/DeepCybo-PhysAI/PhysBrain-1.5-VLA-3B/tree/main/evaluation/RoboDojo
- Simulador RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
- Protocolo de evaluacion de RoboDojo: https://robodojo-benchmark.com/leaderboard/protocol?lang=en
- Informe tecnico de PhysBrain 1.5: https://arxiv.org/abs/2609.14973
