# akshitgupta9162/smolvla-a-default

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) disenado para control roboticos mediante imitacion. Este repositorio concreto, `akshitgupta9162/smolvla-a-default`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `lerobot/libero`, que contiene 1693 episodios y 273.465 frames de tareas de manipulacion robotica con un brazo Franka Panda. El modelo consume dos imagenes de camara (256x256) y un vector de estado de 8 dimensiones, y produce un vector de accion de 7 dimensiones.

La relevancia de SmolVLA reside en su propuesta de eficiencia: un VLA de apenas 450 millones de parametros que aspira a rendimiento competitivo en tareas de manipulacion con costes computacionales reducidos, permitiendo despliegue en hardware de consumo. Frente a VLA masivos como OpenVLA (7B) o RT-2, SmolVLA reduce el coste de inferencia en mas de un orden de magnitud, lo que facilita su uso en robots de bajo presupuesto y en iteracion rapida de politicas.

Este checkpoint particular esta entrenado con LeRobot 0.7.1 durante 9012 pasos, batch de 64 y learning rate 1e-4, usando el optimizador AdamW. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el modelo esta especializado en el conjunto de tareas de LIBERO y no constituye un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | panda (Franka Panda) |
| Entradas | `observation.images.image` (3,256,256), `observation.images.image2` (3,256,256), `observation.state` (8,) |
| Salida | `action` (7,) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, segun se describe en el paper arXiv:2506.01844. El modelo procesa dos flujos de imagen (camaras `image` e `image2`) junto con el estado propioceptivo del robot y emite directamente un vector de accion de 7 dimensiones, tipico de un efector tipo Franka Panda (6 grados de libertad mas pinza). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset multimodal ni si se aplicaron tecnicas de RLHF o DPO.

Este checkpoint concreto se ha obtenido por fine-tuning supervisado (imitacion) sobre `lerobot/libero`. La configuracion de entrenamiento reportada es: 9012 pasos, batch size 64, optimizador AdamW, learning rate 1e-4 y semilla 1000, ejecutado con LeRobot 0.7.1. El dataset contiene 1693 episodios y 273.465 frames a 10 FPS, cubriendo 40 tareas de manipulacion (colocar objetos en cestas, abrir cajones, encender la cocina, apilar bowls, etc.). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Control robotico por imitacion: genera acciones de 7 dimensiones a partir de observaciones visuales y de estado para un brazo Franka Panda.
- Percepcion visual multi-camara: procesa dos imagenes RGB de 256x256 de forma simultanea.
- Fusión vision-lenguaje-accion: integra instrucciones de tarea (las 40 tareas de LIBERO) con la percepcion visual para producir acciones.
- Manipulacion de objetos: agarre, colocacion, apilado y apertura/cierre de cajones y puertas.
- Operacion en hardware de consumo: el tamano de 450M parametros permite inferencia en GPU consumer.
- Integracion con LeRobot: compatible con el ecosistema de entrenamiento y despliegue de Hugging Face.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto libre: es un modelo de politica, no un LLM conversacional.
- Capacidades multilingues: no aplicables (no procesa lenguaje natural de forma generativa).

## Casos de uso

- Investigacion en aprendizaje por imitacion: utilizar el checkpoint como linea base reproducible para comparar algoritmos de imitation learning sobre LIBERO, dado que la configuracion de entrenamiento esta completamente documentada.
- Prototipado rapido de politicas roboticas: fine-tunear desde `smolvla_base` con el dataset propio y desplegar en un Panda real usando `lerobot-rollout`, gracias al bajo coste de inferencia del modelo.
- Manipulacion de objetos en entornos de laboratorio: tareas como "put the bowl on the plate" o "open the top drawer and put the bowl inside" se pueden ejecutar directamente con dos camaras y el estado del robot.
- Educacion en robotica: el modelo cabe en una GPU de consumo y el flujo LeRobot esta documentado paso a paso, lo que lo hace adecuado para cursos y talleres practicos.
- Benchmarking de VLA compactos: comparar el rendimiento de este fine-tuning frente a otros checkpoints de SmolVLA sobre las mismas 40 tareas de LIBERO.
- Automatizacion de tareas de pick-and-place en almacen simulado: las tareas de "pick up X and place it in the basket" del dataset son directamente transferibles a entornos de picking estructurados.
- Iteracion de datasets de robotica: usar el modelo para validar rapidamente la calidad de nuevos datasets de teleoperacion antes de escalar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito en LIBERO ni comparaciones cuantitativas con otros VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 para los 450M parametros, mas el overhead del codificador visual y los buffers; en la practica, menos de 4 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna consumer (RTX 30/40 series, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de politica).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del bucle de control del robot (el dataset se grabo a 10 FPS, lo que sugiere un objetivo de control en ese orden).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-a-default (este) | 450M | no disponible | VLA robotico (LIBERO) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA robotico base | Apache 2.0 | Hugging Face |
| OpenVLA | 7B | no disponible | VLA robotico general | no disponible en esta ficha | Hugging Face |
| RT-2 | no disponible | no disponible | VLA robotico (Google) | propietaria | no publico |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas con OpenVLA o RT-2.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta fine-tuneado exclusivamente sobre las 40 tareas de LIBERO con un robot Panda; no generaliza a otros robots, morfologias o tareas fuera de ese conjunto.
- Dependencia de la configuracion de camaras: espera exactamente dos imagenes de 256x256 y un vector de estado de 8 dimensiones; desviarse de ese formato rompe la inferencia.
- Riesgo de sobreajuste al dataset: con 1693 episodios y 9012 pasos de entrenamiento, el modelo puede memorizar trayectorias y fallar ante variaciones de iluminacion, posicion de objetos o fondo.
- Sin datos de benchmarks: no hay evidencia publicada de tasa de exito en LIBERO para este checkpoint concreto, por lo que su rendimiento real es desconocido.
- Sesgos: no documentados, pero al entrenarse solo con escenas de cocina y manipulacion de objetos cotidianos, el modelo no cubre otros dominios.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base es de Hugging Face (LeRobot).
- Sin capacidades de lenguaje: no debe usarse como LLM ni para tareas de texto, tool calling o agentes conversacionales.
- Fecha de creacion futura (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshitgupta9162/smolvla-a-default
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset LIBERO: https://huggingface.co/datasets/lerobot/libero
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/libero
