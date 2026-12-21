# Faless/smolvla-piper-apples-sim-real

## Resumen

SmolVLA apple harvesting es un modelo de politica robotica basado en SmolVLA (Vision-Language-Action), desarrollado por el usuario Faless como fine-tuning de `lerobot/smolvla_base` y del checkpoint `AIRLab-POLIMI/smolvla-piper-apples-sim-planner`. Su proposito es controlar un brazo robotico AgileX PiPER de 6 articulaciones con pinza paralela para recolectar manzanas de un seto, una a una, y depositarlas en una cesta.

El modelo recibe dos camaras (muñeca y frontal) y un estado de 8 dimensiones (6 articulaciones, posicion de pinza y esfuerzo de pinza), y emite acciones de 7 dimensiones en chunks de 40 pasos. Con 450 millones de parametros, es un modelo compacto pensado para inferencia en entornos de robotica real, no para generacion de texto general.

Su relevancia radica en que demuestra el flujo de trabajo sim-a-real en robotica con LeRobot: parte de un checkpoint entrenado en simulacion y lo ajusta con un dataset mixto de episodios simulados y reales, mejorando la tasa de exito de recoleccion en el banco de pruebas simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (Vision-Language-Action), politica de robotica basada en transformer |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control por chunks de 40 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Libreria | lerobot (version de entrenamiento 0.7.0) |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de SmolVLA, una politica Vision-Language-Action que combina observaciones visuales (dos camaras) con estado proprioceptivo para predecir acciones motoras. La entrada consiste en `observation.images.camera1` (camara de muñeca), `observation.images.camera2` (camara frontal) y un vector de estado de 8 dimensiones: 6 articulaciones, posicion de pinza y esfuerzo de pinza. La salida es un vector de accion de 7 dimensiones (6 articulaciones y pinza), emitido en chunks de 40 pasos.

El entrenamiento parte del checkpoint 044000 de `AIRLab-POLIMI/smolvla-piper-apples-sim-planner` y se realiza un epoch adicional sobre el dataset `Faless/piper-apples-sim-real-5m`, que mezcla episodios simulados y reales. Se emplearon 55.000 pasos con batch de 96, schedule coseno con learning rate pico de 5e-5 y optimizador AdamW manteniendo una copia en float32 de los pesos. El dataset contiene 5 millones de pasos o frames (segun el sufijo del nombre). No se dispone de informacion sobre la composicion exacta del dataset ni sobre el uso de RLHF o DPO, que no aplican a este tipo de politica de control.

## Capacidades

- Control de brazo robotico AgileX PiPER de 6 articulaciones con pinza paralela en espacio de articulaciones.
- Recoleccion de manzanas de un seto, una a una, y deposito en cesta.
- Procesamiento de dos flujos de vision simultaneos (camara de muñeca y camara frontal).
- Integracion de estado proprioceptivo de 8 dimensiones (articulaciones, posicion y esfuerzo de pinza).
- Generacion de acciones en chunks de 40 pasos para control a mayor frecuencia efectiva.
- Entrenado con mezcla sim-a-real para reducir la brecha de dominio entre simulacion y robot fisico.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente una politica de control robotico.

## Casos de uso

- Recoleccion agricola automatizada en invernadero o seto: el modelo controla el brazo PiPER para detectar y recolectar manzanas individuales y depositarlas en una cesta, usando las dos camaras para localizar el fruto y la pinza para sujetarlo. Es adecuado porque fue entrenado especificamente para esa tarea con 203 manzanas en 60 escenas simuladas.
- Transferencia sim-a-real en robotica: sirve como ejemplo reproducible de ajuste de una politica SmolVLA con datos mixtos simulados y reales, util para equipos que quieran validar su pipeline de LeRobot antes de desplegar en hardware fisico.
- Prototipado rapido de politicas de manipulacion: con 450 millones de parametros y 0,9 GB de pesos, el modelo se puede cargar en una estacion de trabajo con GPU consumer para experimentar con variantes de la tarea (otro tipo de fruta, otra disposicion del seto) mediante fine-tuning.
- Investigacion en aprendizaje por imitacion: el checkpoint y el dataset asociado permiten reproducir experimentos de comparacion entre politicas entrenadas solo en simulacion y politicas con datos reales, midiendo la mejora en tasa de exito.
- Evaluacion de infraestructura de robotica: util para probar integraciones con LeRobot 0.7.0, el codigo de simulacion y el robot PiPER antes de invertir en un despliegue mayor.
- Docencia y formacion en robotica: el modelo y el repositorio `LearningToHarvest` proporcionan un caso completo de entrenamiento, evaluacion e inferencia con SmolVLA, adecuado para cursos practicos de robotica y aprendizaje profundo.
- Control de bajo coste en entornos de laboratorio: al ser un modelo pequeno (450M parametros), puede ejecutarse en una GPU de gama media junto al resto del stack de control, sin requerir un cluster.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son de exito en recoleccion en el laboratorio simulado (60 escenas, 203 manzanas, una pasada):

| Modelo | Conjunto principal | Conjunto held-out |
|---|---|---|
| SmolVLA apple harvesting (este checkpoint) | 201/203 (99,0%) | 195/203 (96,1%) |
| Checkpoint de partida (AIRLab-POLIMI/smolvla-piper-apples-sim-planner, ckpt 044000) | 97,2% | 93,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a una politica de control robotico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 450 millones de parametros en float32, los pesos ocupan aproximadamente 1,8 GB; en float16 o bfloat16, unos 0,9 GB, a lo que hay que sumar el coste de los dos flujos de vision y del bucle de control.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo es compatible con GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y con GPUs de datacenter (A100, H100) si se requiere margen para el resto del stack.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: la model card muestra la carga mediante `lerobot.policies.smolvla.modeling_smolvla.SmolVLAPolicy.from_pretrained(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/smolvla-piper-apples-sim-real (este) | 450.046.176 | no disponible | 201/203 principal, 195/203 held-out | apache-2.0 | Hugging Face |
| AIRLab-POLIMI/smolvla-piper-apples-sim-planner (ckpt 044000) | no disponible | no disponible | 97,2% principal, 93,1% held-out | no disponible | Hugging Face |
| lerobot/smolvla_base (modelo base) | no disponible | no disponible | no disponible para esta tarea | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria (politicas VLA para recoleccion de manzanas con PiPER) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una politica de control robotico especifica para un brazo AgileX PiPER de 6 articulaciones con pinza paralela y una tarea concreta (recoleccion de manzanas en seto); no es un modelo de proposito general ni soporta generacion de texto, codigo o razonamiento.
- Los resultados de exito (201/203 y 195/203) provienen de un laboratorio simulado con 60 escenas; el rendimiento en un robot fisico real no se reporta en la model card y puede degradarse por diferencias de calibracion, iluminacion, texturas o dinamica.
- No se dispone de informacion sobre sesgos, comportamiento ante frutos danados, condiciones de iluminacion adversas ni objetos fuera de distribucion.
- La licencia apache-2.0 permite uso comercial, pero el modelo base `lerobot/smolvla_base` y el checkpoint de partida `AIRLab-POLIMI/smolvla-piper-apples-sim-planner` tienen licencias no especificadas en la informacion disponible, por lo que conviene verificarlas antes de un despliegue comercial.
- El modelo se entreno con LeRobot 0.7.0; versiones distintas de la libreria pueden requerir ajustes en la carga o en la interfaz de la politica.
- No se especifican requisitos de hardware, latencia ni throughput, por lo que las estimaciones de despliegue deben validarse en el entorno objetivo.
- El dataset de entrenamiento combina episodios simulados y reales, pero no se detalla la proporcion ni el numero de episodios reales, lo que limita evaluar la robustez sim-a-real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-real-5m
- Checkpoint de partida: https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim-planner
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo de simulacion y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
