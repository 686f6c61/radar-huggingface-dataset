# hums1207/act_policy

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice fragmentos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion. Este repositorio concreto, `hums1207/act_policy`, es una politica entrenada con LeRobot sobre un brazo seguidor SO-102 con una unica camara de muneca, orientada a la tarea de recogida ("rerobot_picking").

El modelo tiene 51.670.663 parametros y se distribuye en formato safetensors dentro de un repo de 0,2 GB. No es un modelo de lenguaje: su entrada es el estado articular (7 dimensiones) mas una imagen RGB de 480x640, y su salida es un vector de accion de 7 dimensiones. Es relevante como ejemplo practico de pipeline de robotica open source reproducible con LeRobot, aunque su alcance es muy acotado: una sola tarea, un solo tipo de robot y un dataset de 45 episodios.

La licencia Apache 2.0 permite uso comercial y modificacion, lo que lo hace util como punto de partida para experimentos de imitacion en laboratorio o prototipos de bajo coste con hardware SO-102.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; ventana de observacion definida por la configuracion ACT, no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robotica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imagenes) con un transformer que mapea observaciones (estado articular de 7 dimensiones e imagen de muneca de 3x480x640) a secuencias de acciones de 7 dimensiones. La innovacion central del metodo es predecir chunks de acciones de horizonte fijo, lo que suaviza la politica y mitiga el problema de compounding errors tipico de las politicas paso a paso. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizo con LeRobot 0.6.0 sobre el dataset `hums1207/phsyical_AI_20261121_162707`: 45 episodios, 50.933 frames a 30 FPS, tarea "rerobot_picking". Se usaron 30.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta composicion adicional del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables en este paradigma de imitacion supervisada).

## Capacidades

- Control robotico por imitacion: genera comandos de accion de 7 dimensiones a partir de estado articular e imagen de muneca.
- Prediccion de chunks de acciones para movimiento suave y estable.
- Percepcion visual monocamara (cam_wrist) a 480x640.
- Ejecucion de la tarea especifica "rerobot_picking" sobre el robot SO-102 follower.
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Prototipado de manipulacion robotica en laboratorio: usar `lerobot-rollout` con `--strategy.type=base` para validar la politica sobre un SO-102 real y medir tiempos de ciclo en la tarea de picking.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train` sobre un dataset propio del mismo formato para adaptar la politica a nuevas posiciones de objeto o variaciones de iluminacion.
- Docencia en aprendizaje por imitacion: ejemplo reproducible de pipeline completo (grabacion, entrenamiento, despliegue) con hardware de bajo coste y licencia permisiva.
- Benchmark interno de ACT: servir como baseline frente a otras politicas (Diffusion Policy, VQ-BeT) en tareas de picking con un unico brazo.
- Automatizacion de tareas repetitivas de recogida en entornos controlados: la politica puede ejecutar ciclos continuos durante minutos con `--duration` configurable.
- Investigacion en robustez visual: evaluar degradacion de la politica ante cambios de camara, distracciones o posiciones fuera de distribucion, dado que solo se entreno con una camara y 45 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real (sin tabla de exitos por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 dado el tamano del modelo (~52 M parametros, ~0,2 GB de pesos); en la practica el cuello de botella es el preprocesado de imagen, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien CPU para inferencia en tiempo real a 30 FPS, aunque con mayor latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como via oficial; al ser safetensors, puede cargarse con PyTorch directamente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen del hardware, de la camara y del robot. El dataset se grabo a 30 FPS, lo que sugiere que el lazo de control debe operar en ese orden de magnitud.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hums1207/act_policy (este) | 51,7 M | estado 7D + imagen 480x640 | picking SO-102 | apache-2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | estado + multiples camaras | manipulacion generica | codigo abierto (repo del paper) | GitHub |
| Diffusion Policy | no disponible | estado + imagen | manipulacion generica | MIT (repo original) | GitHub |
| Otras politicas LeRobot (p. ej. SmolVLA) | no disponible en esta busqueda | vision-lenguaje-accion | multi-tarea | no disponible | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los modelos citados pertenecen a la misma categoria (politicas de imitacion) pero no se han encontrado resultados comparativos publicados para esta politica concreta.

## Limitaciones y advertencias

- Entrenado para una unica tarea ("rerobot_picking") y un unico robot (SO-102 follower); no generaliza a otras tareas ni morfologias sin reentrenamiento.
- Dataset muy reducido (45 episodios, 50.933 frames), lo que aumenta el riesgo de sobreajuste y de fallo ante posiciones, iluminacion o distractores fuera de distribucion.
- Una sola camara de muneca; sin vision global, la politica puede perder objetos fuera del campo de vision local.
- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa de tasa de exito en robot real.
- Sesgos conocidos: no documentados en la model card; en robotica de imitacion es habitual el sesgo hacia las trayectorias y condiciones del demostrador.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de acciones incorrectas o inseguras ante entradas anomalas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; para produccion es imprescindible validar con protocolos de seguridad fisica.
- El comando de ejemplo de la model card referencia `hums1207/act_policy_L4v2`, distinto del ID del repo (`hums1207/act_policy`); conviene verificar la ruta correcta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hums1207/act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/hums1207/phsyical_AI_20261121_162707
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hums1207/phsyical_AI_20261121_162707
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
