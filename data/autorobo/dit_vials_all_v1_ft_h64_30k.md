# autorobo/dit_vials_all_v1_ft_h64_30k

## Resumen

`autorobo/dit_vials_all_v1_ft_h64_30k` es una politica de robotica basada en el metodo Multi-Task Diffusion Transformer (DiT), publicada por el usuario autorobo a traves del ecosistema LeRobot de Hugging Face. El modelo implementa una politica de imitacion que combina un Diffusion Transformer de gran tamano con condicionamiento conjunto de texto e imagen para el aprendizaje multi-tarea en robots reales. Resuelve el problema de generar trayectorias de accion continuas y multimodales a partir de observaciones visuales y de estado, siguiendo el paradigma de Diffusion Policy pero escalado a un transformer con atencion.

El checkpoint concreto esta especializado en una unica tarea fisica: recoger un vial y colocarlo en una gradilla ("Pick up the vial and place it in the rack"), sobre un robot `so101_follower` con dos camaras (una ego y una externa Intel RealSense D455). Se entreno sobre el dataset `autorobo/vials_all_v1`, compuesto por 621 episodios y 387.069 fotogramas a 30 FPS.

Con 248,9 millones de parametros reales en safetensors (el paper del metodo describe la familia en torno a ~450M), es relevante como ejemplo practico de politica DiT lista para desplegar con `lerobot-rollout`, y como referencia reproducible para quien quiera entrenar sus propias politicas multi-tarea sobre hardware asequible tipo SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) multi-tarea con condicionamiento texto + vision; objetivos de diffusion y flow-matching |
| Parametros totales | 248.855.302 (safetensors del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de robotica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (condicionamiento textual en ingles en la tarea de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Multi-Task Diffusion Transformer descrita en el paper arXiv:2507.05331. Extiende Diffusion Policy sustituyendo el backbone convolucional habitual por un Diffusion Transformer de gran escala, con condicionamiento conjunto de texto (la instruccion de tarea) y vision (las dos camaras). Soporta tanto el objetivo de difusion como el de flow-matching, lo que permite elegir entre ambos esquemas de generacion de acciones. La entrada de estado es un vector de 6 dimensiones y la salida es un vector de accion tambien de 6 dimensiones, coherente con un brazo tipo SO-101.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `autorobo/vials_all_v1` (621 episodios, 387.069 fotogramas, 30 FPS, una unica tarea). La configuracion reportada es de 10.000 pasos, batch size 64, optimizador Adam con learning rate 2e-05 y semilla 1000. No se documenta en la model card el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en una politica de imitacion supervisada. Tampoco se detalla la composicion exacta del dataset mas alla de la tarea y el recuento de episodios.

## Capacidades

- Generacion de acciones continuas de 6 grados de libertad a partir de observaciones de estado y de dos camaras RGB de 480x640.
- Condicionamiento por instruccion textual de tarea, lo que permite en principio reutilizar la misma politica para distintas instrucciones si se entrena multi-tarea.
- Aprendizaje por imitacion (behavior cloning) con objetivo de difusion o flow-matching.
- Soporte de multiples camaras como entrada (ego y external_D455) para percepcion visual combinada.
- Integracion nativa con el stack LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico ni capacidades de agente en el sentido de los LLM; es una politica motora.
- No se documentan capacidades multilingues, de vision general, audio ni modo thinking.

## Casos de uso

- Automatizacion de picking y placing en laboratorio: la politica ejecuta la tarea de coger un vial y depositarlo en una gradilla sobre un SO-101, util para prototipos de manipulacion en entornos de biotecnologia o quimica.
- Base para fine-tuning en tareas de ensamblaje similares: al estar entrenada con DiT multi-tarea y condicionamiento textual, sirve como punto de partida para reentrenar con nuevos datasets de viales, tubos o piezas pequenas.
- Investigacion en imitation learning: permite reproducir el metodo DiT con una configuracion concreta (10k pasos, batch 64, lr 2e-05) y comparar con Diffusion Policy clasico sobre el mismo dataset.
- Docencia y formacion en robotica: el flujo `lerobot-rollout` con `--strategy.type=base` facilita demostraciones en vivo de politicas de difusion en hardware de bajo coste.
- Evaluacion de pipelines de datos: el dataset asociado (621 episodios, 387k fotogramas) y esta politica permiten medir el impacto del preprocesado, la frecuencia (30 FPS) y el numero de camaras en el exito de la tarea.
- Benchmark interno de hardware: al ser un modelo de ~249M parametros, se puede usar para medir latencia de inferencia en distintas GPUs de consumo dentro de un bucle de control a 30 FPS.
- Pruebas de robustez visual: con dos camaras (ego y D455) se puede evaluar como afectan cambios de iluminacion, oclusiones o posiciones de objeto a la tasa de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota explicita de que no se han proporcionado resultados de exito en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 248,9M parametros en safetensors (aproximadamente 1 GB en fp32 o 0,5 GB en fp16), la huella de pesos es modesta, pero el consumo real depende del backbone visual y del pipeline de difusion.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar la politica en fp16; se recomienda RTX 3060/4060 o superiores para margen con dos camaras a 30 FPS.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y equivalentes; no hay datos oficiales de latencia por GPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como via principal; al ser pesos safetensors de PyTorch, se puede integrar en pipelines propios con PyTorch, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a politicas de robotica).
- Latencia y throughput estimados: no disponibles; el bucle de control debe sostener 30 FPS para coincidir con la frecuencia de entrenamiento, pero no se publica medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_all_v1_ft_h64_30k | 248,9M | Estado 6D + 2 camaras 480x640 | Pick and place de viales (SO-101) | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (original, Chi et al.) | no disponible | Estado + imagen | Politicas de imitacion visomotora | no disponible | Repos publicos de investigacion |
| Multi-Task DiT (paper arXiv:2507.05331) | ~450M (familia) | Texto + vision | Multi-tarea robotica | no disponible en la informacion | Paper y posible codigo asociado |
| ACT / Action Chunking Transformer (LeRobot) | no disponible | Estado + imagen | Imitacion por chunking de acciones | apache-2.0 (segun LeRobot) | Hugging Face (LeRobot) |

Las cifras de rendimiento comparativo no estan disponibles para este checkpoint; la comparativa se limita a parametros, entradas y licencia.

## Limitaciones y advertencias

- Entrenada para una unica tarea y un unico tipo de robot (`so101_follower`); no se garantiza generalizacion a otras tareas, objetos o morfologias.
- No hay resultados de evaluacion publicados: se desconoce la tasa de exito real en el robot.
- Depende de la calibracion exacta de camaras y del robot; los nombres de camara deben coincidir con las claves de observacion del entrenamiento (`ego`, `external_D455`).
- Riesgo de sobreajuste al dataset de 621 episodios y a las condiciones de iluminacion y posiciones presentes en el mismo.
- No se documentan sesgos especificos, pero al ser una politica visual puede heredar sesgos de los datos de demostracion (posiciones, colores de vial, fondo).
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso; el condicionamiento textual se limita a la instruccion de tarea.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar en el entorno de produccion antes de desplegar.
- El repo ocupa 5,0 GB, lo que puede ser relevante para almacenamiento y despliegue en dispositivos embebidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_ft_h64_30k
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper del metodo (Multi-Task DiT): https://huggingface.co/papers/2507.05331
- Guia LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
