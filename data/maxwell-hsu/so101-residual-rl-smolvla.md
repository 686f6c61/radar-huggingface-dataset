# Maxwell-HSU/so101-residual-rl-smolvla

## Resumen
El repositorio `Maxwell-HSU/so101-residual-rl-smolvla` agrupa los checkpoints congelados de SmolVLA empleados como politicas base en experimentos de reinforcement learning residual con puerta de critico (critic-gated) sobre el brazo robotico SO-101 en simulacion. Lo publica el usuario Maxwell-HSU y se construye sobre `lerobot/smolvla_base`, la politica de vision-lenguaje-accion de 450 millones de parametros del ecosistema LeRobot.

Los tres checkpoints cubren tareas simuladas distintas (cup over a wall, far cups y SO-101 Bench), con entre 10 y 3.629 demostraciones y entre 10.000 y 30.000 pasos de entrenamiento. El interes actual reside en que sirven de linea base reproducible para estudiar RL residual: un agente aprende correcciones sobre politicas congeladas, y el repositorio separa explicitamente las politicas RL del material publicado.

Incluye tambien el URDF de descripcion del robot SO-101. El repositorio pesa 2,7 GB y requiere LeRobot 0.6.0 con soporte de SmolVLA, ademas del backbone SmolVLM2-500M-Video-Instruct descargado aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (backbone VLM SmolVLM2-500M-Video-Instruct + modulo de accion) |
| Parametros totales | Aproximadamente 450 millones (herencia de SmolVLA); cifra exacta no confirmada en la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria lerobot); incluye URDF |
| Modelo base | lerobot/smolvla_base |
| Version de libreria requerida | LeRobot 0.6.0 con soporte de SmolVLA |
| Tarea (pipeline) | Robotics |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento
SmolVLA es una politica de vision-lenguaje-accion (VLA) que combina un modelo de vision-lenguaje compacto (SmolVLM2-500M-Video-Instruct) con un modulo de prediccion de acciones, pensada para control robotoico de bajo coste computacional. Los checkpoints de este repositorio son politicas finetuneadas desde `lerobot/smolvla_base` con aprendizaje por imitacion (behavior cloning / SFT) sobre demostraciones simuladas.

El entrenamiento se realizo unicamente en simulacion (menciones a Isaac Lab en las etiquetas). Las especificaciones de datos y pasos son:

| Checkpoint | Tarea | Datos de entrenamiento | Pasos |
|---|---|---|---|
| `large_files/checkpoints/smolvla_weak_n10_study2/` | Cup over a wall | 10 demostraciones simuladas | 10.000 |
| `residual/checkpoints/sft_locked/` | Cup over a wall, far cups | 100 demostraciones simuladas | 10.000 |
| `residual/runs/bench_bin1/bc/checkpoints/030000/pretrained_model/` | SO-101 Bench | 3.629 demostraciones de so101_bench_sim | 30.000 |

No se detalla en la model card el numero total de tokens, la composicion del dataset ni si hubo fases de RLHF/DPO. La innovacion metodologica del repositorio no reside en la arquitectura, sino en el protocolo: politicas congeladas y RL residual encima con filtro de critico. Las politicas RL resultantes no estan en este repositorio.

## Capacidades
- Prediccion de acciones para control robotoico SO-101 en simulacion a partir de observaciones visuales y consigna de tarea.
- Imitacion de politicas de manipulacion en tres escenarios simulados: cup over a wall, far cups y SO-101 Bench.
- Servir como politica base congelada para RL residual (correcciones aprendidas).
- Proporciona el URDF `residual/so101_new_calib.urdf` para la descripcion cinematica del robot (sin ficheros de malla).
- Integracion con LeRobot 0.6.0 y smolvla.
- Capacidades de generacion de texto y razonamiento general heredadas del backbone VLM: no documentadas en la model card.
- Tool calling, agentes, vision general o multilingue: no documentado.

## Casos de uso
- Investigacion en RL residual: usar los checkpoints congelados como politica base y aprender correcciones con un critico que decide cuando intervenir, midiendo la mejora frente a behavior cloning puro.
- Reproduccion de estudios de datos escasos: el checkpoint `smolvla_weak_n10_study2` (10 demostraciones) permite replicar el experimento de comparar politicas debiles con RL frente a SFT directo.
- Baseline para tareas de manipulacion en SO-101 Bench: el checkpoint de 30.000 pasos sobre 3.629 demostraciones de `so101_bench_sim` sirve para fijar una referencia en benchmarks de manipulacion simulada.
- Evaluacion de estrategias de puerta con critico: comparar politicas SFT locked con 100 demostraciones frente a RL residual, analizando tasas de exito y numero de intervenciones del critico.
- Entrenamiento de politicas con pocos datos en simulacion: pipeline completo (entorno + URDF + politica) para developers que quieran iterar antes de validar en hardware.
- Generacion de datos sinteticos y ablations: usar los checkpoints como punto de partida en Isaac Lab para probar variaciones de recompensa o curriculum sin reentrenar desde cero.
- Estudio academico de transferencia sim-to-real: los autores consideran la simulacion como unica fase validada; el repo sirve para reproducir resultados antes de pasar a un robot fisico con comprobaciones de seguridad propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card no aporta tablas de exito, recompensas ni comparativas numericas de los checkpoints; solo describe tareas, volumenes de datos y pasos.

## Requisitos de hardware
- VRAM estimada para inferencia (no publicada, estimacion orientativa): un modelo VLA de aproximadamente 450 M en FP16 suele consumir del orden de 1 a 2 GB de VRAM en pesos, mas memoria de activaciones y contexto visual; el dato exacto no se facilita.
- GPU recomendadas: no disponibles en la documentacion; para ejecutar politicas pequenas en simulacion, GPU de consumo tipo RTX 3060/4070/4090 puede ser suficiente en inferencia, pero esto no esta confirmado por el autor.
- Cabe en consumer GPU: probable en inferencia para modelos de este tamano; sin validacion oficial en la model card.
- Opciones de despliegue: LeRobot 0.6.0 con soporte de SmolVLA y el backbone SmolVLM2-500M-Video-Instruct en cache de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Descarga: `hf download Maxwell-HSU/so101-residual-rl-smolvla --local-dir . --include "large_files/*" --include "residual/*"` desde la raiz del repositorio de codigo; el backbone SmolVLM2-500M-Video-Instruct se carga desde la cache de Hugging Face.
- Espacio en disco: aproximadamente 2,7 GB para el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros aprox. | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxwell-HSU/so101-residual-rl-smolvla | ~450 M (SmolVLA) | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | ~450 M (SmolVLA) | No disponible en la ficha | Model card de referencia | Apache 2.0 | Hugging Face, ecosistema LeRobot |
| SmolVLM2-500M-Video-Instruct | ~500 M | No disponible en la ficha | Solida como VLM compacto | Licencia de HuggingFaceTB | Hugging Face |
| Otros VLA para SO-101 (p. ej., pi0/act de LeRobot) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa no esta disponible porque este repositorio no publica evaluaciones numericas y las alternativas equivalentes de la misma categoria no traen datos aqui.

## Limitaciones y advertencias
- Politicas validadas solo en simulacion: la model card pide no ejecutarlas en un robot real sin comprobaciones de seguridad propias.
- El checkpoint de 10 demostraciones es debil a proposito: no debe usarse como referencia de rendimiento; su funcion es dejar margen al RL residual.
- Las politicas RL (resultados reales de los experimentos) no estan en este repositorio; solo estan los SFT congelados.
- No hay datos de benchmarks ni de exito de tarea, por lo que no se puede evaluar el rendimiento desde el repositorio.
- Idiomas y sesgos: no documentados; el uso es robotoico y no generativo general.
- Riesgo de alucinacion sin evaluar en la tarea VLM; el VLM es interno a la politica VLA.
- Restricciones de licencia: Apache 2.0 para los checkpoints (herencia de SmolVLA) y para el URDF (SO-ARM100); usar de forma comercial seria posible dentro de los terminos de Apache 2.0, pero no hay validacion para uso de produccion.
- Dependencia de la cache local: el backbone SmolVLM2-500M-Video-Instruct debe estar disponible en la cache de Hugging Face.
- Requiere LeRobot 0.6.0 o superior: incompatibilidades con versiones antiguas no estan documentadas.
- Repositorio con 0 descargas y 0 likes: sin evidencia comunitaria de validacion externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Maxwell-HSU/so101-residual-rl-smolvla
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Backbone SmolVLM2-500M-Video-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset SO-101 Bench sim: https://huggingface.co/datasets/5hadytru/so101_bench_sim
- Repositorio SO-101 Bench: https://github.com/5hadytru/so101_bench
- Repositorio SO-ARM100 (URDF): https://github.com/TheRobotStudio/SO-ARM100
