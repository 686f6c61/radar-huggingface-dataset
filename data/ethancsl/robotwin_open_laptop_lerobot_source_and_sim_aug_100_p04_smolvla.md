# ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04_smolvla

## Resumen

`ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04_smolvla` es un policy de robotica basado en SmolVLA, un modelo vision-language-action (VLA) compacto desarrollado en el ecosistema LeRobot de Hugging Face. El modelo ha sido fine-tuneado por el usuario ethanCSL a partir del checkpoint base `lerobot/smolvla_base` para la tarea concreta de abrir y manipular portatiles (laptops) con un robot tipo ALOHA.

SmolVLA combina un backbone de vision-lenguaje con una cabeza de accion que produce comandos motores de 14 dimensiones a partir de tres camaras (256x256) y un vector de estado de 6 dimensiones. Su relevancia radica en que demuestra que un policy VLA de tamano reducido (450 millones de parametros) puede entrenarse y desplegarse en hardware de consumo, lo que facilita la investigacion en manipulacion robotica sin depender de clusters de GPU de gran escala.

Este checkpoint concreto esta especializado en una unica familia de tareas: abrir, levantar y manipular portatiles de distintos tamanos y colores. No es un modelo de proposito general, sino un policy de imitacion entrenado sobre 110 episodios (23.318 frames a 30 FPS) del dataset `robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), fine-tune de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que procesa observaciones multimodales (tres imagenes de camara de 256x256 y un vector de estado de 6 dimensiones) y genera un vector de accion de 14 dimensiones. El checkpoint parte de `lerobot/smolvla_base` y se ha fine-tuneado mediante imitacion supervisada sobre el dataset `ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04`, compuesto por 110 episodios y 23.318 frames a 30 FPS.

La configuracion de entrenamiento documentada es: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.6.2. El dataset incluye tareas como "Fully open the the medium foldable silver laptop", "Raise the medium-sized silver laptop using the left arm" o "Lift the rectangular laptop with hinge open with the right arm", lo que indica que el policy esta especializado en manipulacion de portatiles con dos brazos. No se documenta en la informacion disponible si hubo RLHF, DPO ni detalles adicionales sobre la composicion del dataset o innovaciones tecnicas concretas del fine-tune.

## Capacidades

- Generacion de acciones motoras para un robot ALOHA de dos brazos (salida de 14 dimensiones).
- Percepcion visual multimodal a partir de tres camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), cada una con entrada de 256x256.
- Condicionamiento por instruccion en lenguaje natural (task prompt) para seleccionar entre las tareas aprendidas.
- Manipulacion de portatiles: abrir, levantar y sujetar objetos con distintos tamanos y colores.
- Ejecucion de politicas de imitacion en bucle cerrado con frecuencia de 30 FPS.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente en el sentido de los LLM; es un policy de robotica.

## Casos de uso

- **Automatizacion de tareas de manipulacion de portatiles en laboratorio**: el policy puede ejecutar directamente instrucciones como "Fully open the silver laptop" sobre un robot ALOHA, usando las tres camaras como entrada y produciendo comandos de 14 dimensiones a 30 FPS.
- **Investigacion en imitation learning**: sirve como punto de partida para estudiar tecnicas de fine-tuning de VLA compactos sobre tareas concretas, comparando con el checkpoint base `lerobot/smolvla_base`.
- **Validacion de pipelines de LeRobot**: el modelo se puede desplegar con `lerobot-rollout` para verificar el flujo completo de hardware, calibracion de camaras e inferencia antes de entrenar policies propios.
- **Generacion de datos sinteticos y aumentados**: el dataset asociado incluye aumentos de simulacion (`sim_aug_100_p04`), por lo que el policy puede emplearse para evaluar la transferencia sim-a-real en tareas de apertura de portatiles.
- **Benchmark de referencia para manipulacion de objetos articulados**: al estar especializado en portatiles (objetos con bisagra), puede usarse como baseline en experimentos de apertura de articulaciones y agarre.
- **Prototipado en hardware de consumo**: con 450 millones de parametros, el policy puede ejecutarse en una GPU de gama media o incluso en un portatil con GPU dedicada, lo que permite iterar rapidamente sin acceso a clusters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia (sin tabla de tasas de exito por tarea).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; con 450 millones de parametros en safetensors (repo de 0,9 GB), la inferencia en precision completa requiere aproximadamente 2-3 GB de VRAM, y menos si se cuantiza.
- **GPU recomendadas**: no se especifican en la informacion disponible. Por tamano, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- **Cabe en GPU de consumo**: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; no se documenta confirmacion oficial.
- **Opciones de despliegue**: `lerobot-rollout` (CLI oficial de LeRobot) con `--policy.path=ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04_smolvla`; el entrenamiento se realiza con `lerobot-train`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM, no a policies de robotica).
- **Latencia y throughput**: no disponibles; el dataset y el entrenamiento se ejecutan a 30 FPS, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ethanCSL/robotwin_open_laptop_..._smolvla` | 450 M | Policy VLA fine-tuneado para portatiles | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | ~450 M (no confirmado) | Policy VLA base de proposito general | no disponible en la informacion | Hugging Face |
| Otros policies LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | Policies de imitacion sin componente VLA | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, tipo y licencia.

## Limitaciones y advertencias

- **Especializacion extrema**: el policy solo esta entrenado para tareas de apertura y manipulacion de portatiles descritas en el dataset; fuera de ese dominio su comportamiento no esta garantizado.
- **Dataset pequeno**: 110 episodios y 23.318 frames son un volumen reducido, lo que puede limitar la generalizacion a variaciones de objeto, iluminacion o posicion no vistas.
- **Sin evaluacion publicada**: no hay tasas de exito en robot real ni en simulacion, por lo que no se puede cuantificar su fiabilidad en produccion.
- **Dependencia de hardware especifico**: el modelo espera entradas de un robot ALOHA con tres camaras concretas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y un vector de estado de 6 dimensiones; no es portable a otras configuraciones sin reentrenamiento.
- **Riesgo de alucinacion en el sentido de acciones**: como policy de imitacion, puede generar trayectorias no seguras ante entradas fuera de distribucion; se recomienda supervision humana y limites de seguridad en el robot.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- **Modelo de robotica, no de lenguaje**: no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K) ni usarse para tareas de texto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA (arXiv 2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_open_laptop_lerobot_source_and_sim_aug_100_p04
