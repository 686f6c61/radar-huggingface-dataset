# murv2026/act_ur3_lego_stack

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. Este checkpoint concreto, publicado por el usuario murv2026 bajo el identificador `murv2026/act_ur3_lego_stack`, ha sido entrenado con LeRobot sobre un dataset propio de apilamiento de piezas de Lego con un brazo UR3, y se distribuye como politica lista para inferencia en tareas de manipulacion.

El modelo resuelve el problema del control visuomotor de precision a partir de demostraciones teleoperadas: en lugar de generar una accion por paso y acumular error, predice secuencias de acciones de forma coherente, lo que reduce el error compuesto y mejora la tasa de exito en tareas de contacto. Es relevante porque ejemplifica el flujo completo de LeRobot (entrenamiento, publicacion en el Hub y evaluacion) aplicado a un robot industrial colaborativo como el Universal Robots UR3.

Con 51,6 millones de parametros y un repositorio de 0,2 GB, es un modelo pequeno y ligero, pensado para ejecutarse en tiempo real junto al bucle de control del robot. La informacion disponible sobre el dataset de entrenamiento, la longitud de contexto y los idiomas es limitada; los detalles que no constan se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.600.007 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT se basa en un transformer que combina un codificador de observaciones (imagenes de camaras y estado de las articulaciones) con un decodificador que genera un chunk de acciones futuras en una sola pasada. La innovacion principal del metodo es la prediccion de secuencias de acciones con un mecanismo de agregacion temporal (temporal ensembling) que suaviza las transiciones entre chunks y reduce el error acumulado, algo critico en tareas de contacto como apilar piezas. El paper de referencia es arXiv:2304.13705.

Este checkpoint se ha entrenado con LeRobot a partir del dataset `murv2026/lego_stack_20261207_175319_train`, correspondiente a demostraciones teleoperadas de apilamiento de Lego con un UR3. No se dispone de informacion sobre el numero de episodios, la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (en robotica por imitacion no es lo habitual). Tampoco consta el esquema exacto de camaras ni la configuracion de hiperparametros utilizada.

## Capacidades

- Generacion de chunks de acciones para control visuomotor de un brazo robotico UR3 en tareas de apilamiento.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas (behavior cloning).
- Procesamiento de observaciones visuales y de estado de las articulaciones para producir comandos de accion.
- Agregacion temporal de acciones para transiciones suaves entre chunks.
- Integracion nativa con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingues, de vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Apilamiento de piezas de Lego con UR3: el modelo reproduce la secuencia de acciones aprendida para colocar piezas una sobre otra, adecuado por su entrenamiento especifico en esta tarea.
- Automatizacion de tareas de pick-and-place de precision: puede integrarse en una celda con camaras para manipular objetos pequenos donde el control por posiciones clasico resulta fragil.
- Prototipado rapido de politicas robotica: sirve como punto de partida para reentrenar con nuevos datasets de LeRobot y validar el flujo completo antes de escalar a produccion.
- Evaluacion comparativa de metodos de imitacion: al ser un checkpoint ACT estandar, permite contrastar tasas de exito frente a otras politicas sobre el mismo entorno.
- Demostraciones e investigacion en laboratorio: util para estudiar el efecto del chunking y del ensembling temporal en tareas de contacto.
- Benchmark interno de hardware robotico: permite medir latencia de inferencia y estabilidad del bucle de control en un UR3 real o en simulacion.
- Formacion y docencia: ejemplo didactico de pipeline LeRobot de extremo a extremo, desde la teleoperacion hasta la evaluacion con `lerobot-record`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 51,6 millones de parametros; en la practica el cuello de botella es la memoria de las camaras y el preprocesado, no los pesos.
- GPU recomendadas: cualquier GPU con CUDA de gama media o superior; una RTX 3060 o RTX 4090 es mas que suficiente. Para entrenamiento se recomienda al menos una RTX 3090 o A100 si se amplia el dataset.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con CUDA, e incluso es viable en CPU para inferencia con latencia mayor.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch y CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware, del numero de camaras y de la frecuencia de control del UR3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_ur3_lego_stack (este) | 51,6 M | no disponible | Apilamiento Lego con UR3 | apache-2.0 | Hugging Face (LeRobot) |
| ACT generico (paper 2304.13705) | variable segun configuracion | no disponible | Imitacion visuomotora | codigo abierto (repositorio original) | GitHub / papers |
| Diffusion Policy | no disponible en esta ficha | no disponible | Imitacion visuomotora | no disponible | Repositorios de investigacion |
| VQ-BeT | no disponible en esta ficha | no disponible | Imitacion visuomotora | no disponible | Repositorios de investigacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de parametros y contexto de los otros metodos no constan.

## Limitaciones y advertencias

- Modelo altamente especializado: solo es valido para la tarea y el robot con los que fue entrenado (UR3 y apilamiento de Lego); no generaliza a otros objetos, entornos o brazos sin reentrenamiento.
- Riesgo de fallo ante cambios de iluminacion, posicion de camaras o disposicion de las piezas respecto al dataset original.
- No se documentan sesgos, pero al derivar de un dataset pequeno y de un unico operador, puede heredar sesgos de las demostraciones (trayectorias, velocidades, agarres).
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias de seguridad ni de robustez en entornos reales.
- No hay informacion sobre el numero de episodios ni la calidad del dataset, lo que impide estimar su fiabilidad en produccion.
- No dispone de capacidades de lenguaje ni de interpretabilidad; la evaluacion debe hacerse empiricamente con `lerobot-record`.
- Advertencia general: no debe desplegarse en un robot real sin validacion previa en entorno controlado y con protocolos de seguridad del UR3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murv2026/act_ur3_lego_stack
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de politicas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/murv2026/lego_stack_20261207_175319_train
