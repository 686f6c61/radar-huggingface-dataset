# kavin734/specialistirlactrel6

## Resumen

`kavin734/specialistirlactrel6` es una politica de imitacion basada en ACT (Action Chunking with Transformers), publicada en el Hub de Hugging Face por el usuario kavin734 y entrenada con la libreria LeRobot. Resuelve el problema de control robotico de corto alcance a partir de demostraciones teleoperadas: en lugar de predecir una accion por paso, predice un bloque o "chunk" de acciones futuras, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion.

El modelo esta especializado en una unica tarea: "place red block in red box and blue block in blue box". Consume una observacion de estado de 8 dimensiones y una imagen de 360x360 procedente de una camara etiquetada como `right`, y devuelve un vector de accion de 8 dimensiones. El repositorio ocupa 0,2 GB y sus pesos suman 51.672.712 parametros.

Es relevante ahora porque ejemplifica el flujo actual de robotica open source con LeRobot: politicas pequenas, entrenables en una GPU de consumo y desplegables con un solo comando (`lerobot-rollout`), aunque en este caso con un dataset muy reducido (6 episodios, 432 frames) y sin evaluacion publicada, por lo que debe tratarse como una politica experimental o de demostracion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.672.712 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control por observacion, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el modelo no es linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que predice chunks de acciones cortos en lugar de pasos individuales. La arquitectura combina un codificador de imagenes (vision) con un transformer que fusiona la representacion visual y el estado del robot, y un decodificador que emite una secuencia de acciones. Esta formulacion, introducida en el paper arXiv:2304.13705, mitiga el problema de la prediccion de acciones de forma autoregresiva paso a paso, que en manipulacion suele acumular deriva.

El entrenamiento se realizo con LeRobot 0.7.0 sobre el dataset `kavin734/specialistirlrel6`, compuesto por 6 episodios y 432 frames a 30 FPS (unos 14,4 segundos de datos en total), con una unica tarea: "place red block in red box and blue block in blue box". La configuracion registrada es de 5000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el numero de tokens ni composicion de dataset (no aplica) ni si hubo etapas de RLHF/DPO (no aplica en este paradigma). Las entradas son `observation.state` (shape `(8,)`) y `observation.images.right` (shape `(3, 360, 360)`), y la salida es `action` (shape `(8,)`).

## Capacidades

- Control robotico por imitacion para una tarea de manipulacion especifica ("place red block in red box and blue block in blue box").
- Prediccion de chunks de acciones (8 dimensiones) a partir de estado propioceptivo de 8 dimensiones e imagen RGB de 360x360.
- Percepcion visual monocamara (camara `right`).
- Ejecucion en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no aplica).
- Modo "thinking", vision general, audio o generacion de texto: no disponibles.

## Casos de uso

- Demostracion de una politica ACT en un robot `specialist`: sirve para validar el pipeline completo de LeRobot (grabacion de datos, entrenamiento y rollout) antes de invertir en un dataset mayor.
- Prototipo de tarea pick-and-place con bloques de colores: el modelo ya esta entrenado para colocar el bloque rojo en la caja roja y el azul en la caja azul, por lo que permite reproducir la tarea en el robot exacto para el que se grabo.
- Evaluacion de la sensibilidad a datos escasos: con solo 6 episodios y 432 frames, es util para estudiar cuantos datos necesita ACT para generalizar o fallar, y como afecta el sobrentrenamiento con 5000 pasos.
- Base para fine-tuning en tareas relacionadas: al cargar los pesos y reentrenar con `lerobot-train --policy.type=act`, se puede partir de esta politica y adaptarla a variantes de la tarea (posiciones, distancias, colores).
- Investigacion en chunking de acciones: permite reproducir el metodo de arXiv:2304.13705 y comparar tamanos de chunk, tasas de exito y estabilidad frente a politicas paso a paso.
- Integracion en notebooks o scripts de analisis de politicas: el formato safetensors y la libreria `lerobot` permiten inspeccionar pesos, entradas y salidas de forma programatica sin infraestructura adicional.
- Banco de pruebas para calibracion de camaras y puertos: el comando de rollout exige mapear indices de camara y `robot.port`, de modo que la politica sirve como referencia para verificar el montaje fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion para esta politica; no se reportan tasas de exito, ni comparativas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 51,7 M de parametros en fp32 el peso ronda los 207 MB, y la imagen de entrada es de 360x360x3, por lo que el consumo real sera bajo (del orden de 1-2 GB contando activaciones y copias del modelo en GPU).
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente; una NVIDIA RTX 3060 o superior seria adecuada.
- GPU de consumo: si cabe, previsiblemente en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para ejecucion en robot real; `lerobot-train` con `--policy.device=cuda` para reentrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a politicas robotica).
- Latencia y throughput estimados: no disponibles. La model card fija la tasa de datos de entrenamiento en 30 FPS y la camara de rollout en 640x480 a 30 FPS, pero no reporta latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/specialistirlactrel6 (ACT) | 51,7 M | Estado (8,) + imagen 360x360 | Sin evaluacion publicada | no disponible | Hugging Face Hub |
| ACT de LeRobot (politica generica) | no disponible | Configurable (imagen + estado) | Documentado en paper arXiv:2304.13705 con tasas de exito en tareas de manipulacion | Apache-2.0 en el codigo de LeRobot (no en los pesos) | Repositorio LeRobot |
| Otros modelos ACT en el Hub | no disponible | no disponible | no disponible | variable segun autor | Hugging Face Hub |

No se dispone de datos comparativos suficientes para establecer una comparacion cuantitativa con alternativas concretas; la unica referencia metodologica es el paper de ACT.

## Limitaciones y advertencias

- Dataset extremadamente pequeno: 6 episodios y 432 frames (unos 14,4 s a 30 FPS) para una tarea unica; la generalizacion a nuevas posiciones, iluminacion, objetos o distractores es muy dudosa.
- Sin evaluacion: no hay tasa de exito publicada; no se conoce si la politica funciona en el robot real.
- Especificidad de hardware: entrenada para el robot `specialist` y una unica camara `right`; los nombres e indices de camara deben coincidir con los de entrenamiento.
- Licencia no disponible: no se concede explicitamente permiso de uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Riesgo de sobreajuste al sobreentrenar 5000 pasos con solo 432 frames y batch size 32.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni multilingue; cualquier intento de usarlo fuera de control robotico carece de sentido.
- Ausencia de datos de cuantizacion: no hay versiones GGUF ni cuantizadas publicadas; el despliegue en hardware limitado requiere convertir los pesos.
- No se documentan sesgos, pero al depender de una camara y de un estado propioceptivo de 8 dimensiones, cualquier cambio de calibracion o de montaje invalida la politica.
- La model card menciona tareas de entrenamiento solo en texto; no se aclara la variabilidad real de las demostraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/specialistirlactrel6
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/specialistirlrel6
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/specialistirlrel6
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
