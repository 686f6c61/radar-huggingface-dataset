# advanced-control/act_piper_hang_cup_1227_n20

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación publicado en arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. Este checkpoint concreto, `advanced-control/act_piper_hang_cup_1227_n20`, ha sido entrenado con LeRobot 0.6.1 sobre 20 episodios (9805 fotogramas a 15 FPS) de una tarea de manipulacion con un brazo Piper, aparentemente orientada a colgar una taza ("hang_cup").

El modelo consume el estado del robot y tres vistas de camara (360x640) y genera una accion de 7 dimensiones, lo que lo convierte en una politica de control visual-motor para un robot fisico especifico. Con 51,67 millones de parametros y un repositorio de 0,2 GB, es un modelo pequeno que puede ejecutarse en GPU de consumo.

Su relevancia radica en que demuestra el flujo completo de entrenamiento de politicas con LeRobot y sirve como ejemplo reproducible para tareas de manipulacion con datos teleoperados escasos, aunque carece de evaluacion publicada en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politica visuomotora; ventana de observacion determinada por el chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue el metodo ACT del paper arXiv:2304.13705: un transformer que recibe observaciones (estado articular de 7 dimensiones y tres imagenes RGB de 360x640: `camera_hand`, `camera_chest` y `camera_top`) y predice un chunk de acciones de 7 dimensiones. La prediccion por chunks reduce el error de acumulacion y mejora la estabilidad frente a politicas que predicen un unico paso.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_hang_cup_1227_n20` (20 episodios, 9805 fotogramas, 15 FPS). Configuracion: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se indica en la informacion disponible si hubo tecnicas adicionales como aumento de datos, regularizacion temporal o RLHF/DPO (este ultimo no aplica en aprendizaje por imitacion supervisado).

## Capacidades

- Control visuomotor de un brazo robotico Piper con 7 grados de libertad a partir de estado articular e imagenes.
- Aprendizaje por imitacion: reproduce la tarea "hang cup" (colgar una taza) a partir de demostraciones teleoperadas.
- Fusión de tres camaras simultaneas (`camera_hand`, `camera_chest`, `camera_top`) en una representacion comun.
- Prediccion de chunks de acciones, no de un unico paso, para mayor robustez temporal.
- Integracion directa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Automatizacion de tareas de pick-and-place en laboratorio: el modelo reproduce la secuencia de colgar una taza usando las tres vistas de camara, adecuado porque el checkpoint ya esta entrenado para esa tarea concreta con 7-DoF.
- Prototipado rapido de politicas de manipulacion: sirve como punto de partida para reentrenar con `lerobot-train --policy.type=act` sobre nuevos datasets y comparar curvas de entrenamiento.
- Investigacion en aprendizaje por imitacion con datos escasos: 20 episodios y 9805 fotogramas son un caso de estudio realista de few-shot imitation learning.
- Validacion de pipeline de hardware: usar `lerobot-rollout` con este politico para comprobar calibracion de camaras, puertos del robot y sincronizacion antes de entrenar modelos mas grandes.
- Demostracion de referencia para documentacion interna: ejemplo reproducible de un checkpoint ACT publicado en el Hub con configuracion completa de entrenamiento.
- Banco de pruebas de inferencia en GPU de consumo: con 51,67 M de parametros, permite medir latencia y throughput del bucle de control a 15 FPS sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay datos de tasa de exito en robot real ni comparativas frente a otros checkpoints.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 51,67 M de parametros en safetensors (peso aproximado de 0,2 GB en el repositorio), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM para el bucle de control a 15 FPS; el entrenamiento con batch size 8 y 100.000 pasos es viable en RTX 4090 o A100 segun la model card (usa `--policy.device=cuda`).
- Cabe en GPU de consumo: si, por el tamano del checkpoint; no se especifica el minimo exacto.
- Opciones de despliegue: `lerobot-rollout` (script oficial), `lerobot-train` para reentrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son formatos de LLM.
- Latencia y throughput: no disponibles; el dataset se grabo a 15 FPS, lo que sugiere que el bucle de control debe sostener al menos esa frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_hang_cup_1227_n20 | 51,67 M | 3 camaras 360x640 + estado (7,) | Sin evaluacion publicada | apache-2.0 | Hugging Face |
| ACT original (arXiv:2304.13705) | no disponible en la informacion | no disponible | Resultados en paper, no comparables directamente | no disponible en la informacion | Paper |
| Otros checkpoints LeRobot ACT | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- Entrenado sobre una unica tarea ("hang cup") con 20 episodios: la generalizacion a nuevas posiciones de objeto, iluminacion o distractores no esta evaluada.
- Sin resultados de evaluacion en robot real: no hay tasa de exito conocida ni condiciones de fallo documentadas.
- Depende de la configuracion exacta de camaras (`camera_hand`, `camera_chest`, `camera_top`) y de sus resoluciones (360x640); cambiar nombres, angulos o resolucion degradara el rendimiento.
- Es una politica de control, no un modelo de lenguaje: no tiene capacidades multilingues, de razonamiento ni de tool calling.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se especifican sesgos ni riesgos de alucinacion en el sentido de LLM; el riesgo relevante es el fallo fisico del robot en produccion.
- No hay datos de cuantizacion ni de despliegue en CPU, por lo que el despliegue fuera de GPU queda sin documentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n20
- Dataset: https://huggingface.co/datasets/advanced-control/piper_hang_cup_1227_n20
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_1227_n20
