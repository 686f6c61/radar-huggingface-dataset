# Harrysunshine/nero-bimanual-act-sim-handover

## Resumen

Nero-bimanual-act-sim-handover es una política de control robótico entrenada con el algoritmo ACT (Action Chunking with Transformers) para un robot bimanual AgileX NERO de dos brazos de 7 grados de libertad con pinzas paralelas de dos dedos. La desarrolla el usuario Harrysunshine y se distribuye a través de Hugging Face dentro del ecosistema LeRobot, con un total de 51.648.144 parámetros y un tamaño de repositorio de 0,2 GB.

El modelo resuelve una tarea concreta de manipulación: la transferencia de un cubo entre los espacios de trabajo de ambos brazos (handover) y su depósito en un plato de cerámica, todo ello simulado en NVIDIA Isaac Lab 2.3.2. No es un modelo de lenguaje ni un modelo generativo multimodal, sino una política de imitación que mapea observaciones visuales y de estado articular a comandos de articulación absolutos a 30 Hz.

Su relevancia es acotada pero clara para quien trabaja en robótica bimanual simulada: demuestra un pipeline completo de entrenamiento y evaluación cerrada con ACT sobre un robot AgileX NERO, con resultados de 20 sobre 20 en diseños aleatorios no vistos y un error mediano de colocación de 10,3 mm. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet-18 |
| Parametros totales | 51.648.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT, que combina un codificador visual basado en ResNet-18 para procesar tres cámaras RGB (vista superior, muñeca izquierda y muñeca derecha, a resolución 320x240) con un transformer que predice secuencias de acciones. El espacio de estado y acción es de 16 dimensiones absolutas: siete articulaciones y una pinza por brazo, con objetivos articulares enviados a 30 Hz. La predicción se organiza en trozos de acción (chunk_size=60) de los que se ejecutan 25 pasos por inferencia (n_action_steps=25), lo que reduce la frecuencia de recálculo y suaviza el control.

El entrenamiento se realizó sobre el dataset Harrysunshine/nero-bimanual-sim-handover-v1, compuesto por 80 episodios y 24.960 fotogramas, durante 25.000 pasos, con un pico de VRAM de 4,90 GB. El entorno de simulación es NVIDIA Isaac Lab 2.3.2 y el framework de entrenamiento es Xbotics LeRobot en su versión xbotics-v0.6.1. No se documentan en la información disponible detalles sobre aumentación de datos, regularización ni técnicas de RLHF o DPO, que no aplican a este tipo de política de imitación.

## Capacidades

- Control bimanual coordinado de dos brazos AgileX NERO de 7 grados de libertad con pinzas paralelas de dos dedos.
- Transferencia de objetos entre espacios de trabajo de ambos brazos (handover) y colocación precisa en un receptáculo.
- Fusión de tres vistas RGB (superior y dos muñecas) para estimar la pose del objeto y guiar la manipulación.
- Predicción de secuencias de acciones articulares absolutas a 30 Hz con ejecución por trozos.
- Generalización a diseños aleatorios no vistos en evaluación cerrada dentro del simulador.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni procesamiento de audio.

## Casos de uso

- Investigación en manipulación bimanual simulada: sirve como línea base reproducible para comparar variantes de ACT, cambios en el número de cámaras o estrategias de chunking sobre el mismo robot y tarea.
- Transferencia entre brazos (handover): el modelo cubre explícitamente el paso de un objeto de un espacio de trabajo al otro, un escenario habitual en tareas de ensamblaje donde un brazo no alcanza la zona de destino.
- Colocación precisa en receptáculos: con un error mediano de 10,3 mm en simulación, es adecuado para estudiar tareas de pick-and-place con tolerancias moderadas.
- Generación de datos sintéticos y aumento de datasets: puede ejecutarse en Isaac Lab para producir trayectorias etiquetadas que alimenten posteriores entrenamientos o evaluaciones.
- Evaluación de pipelines de LeRobot: útil para validar el flujo completo de carga de checkpoints, servicio de inferencia y evaluación cerrada con el comando `nero-serve`.
- Pruebas de sim-a-real como punto de partida: aunque no hay evidencia de despliegue en hardware real en la información disponible, la política puede servir de base para experimentos de transferencia al robot AgileX NERO físico.
- Docencia y prototipado rápido: su tamaño reducido (0,2 GB) y su bajo consumo de VRAM en entrenamiento (4,90 GB) lo hacen manejable en entornos académicos con una sola GPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Evaluación cerrada en Isaac Lab (20 diseños aleatorios no vistos) | 20 / 20 (100,0%) |
| Error mediano de colocación | 10,3 mm |
| Pico de VRAM en entrenamiento | 4,90 GB |
| Episodios de entrenamiento | 80 (24.960 fotogramas) |
| Pasos de entrenamiento | 25.000 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento requirió un pico de 4,90 GB, por lo que la inferencia debería caber holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA compatible con PyTorch e Isaac Lab; una RTX 3060, RTX 4060 o superior debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB de VRAM o más, aunque el dato exacto de inferencia no está publicado.
- Opciones de despliegue: servicio `nero-serve` del framework Xbotics LeRobot (`uv run nero-serve --checkpoint Harrysunshine/nero-bimanual-act-sim-handover --port 18091`); la integración con vLLM, llama.cpp, Ollama o TGI no aplica a este tipo de política.
- Latencia y throughput estimados: no disponibles; el control opera a 30 Hz con ejecución de 25 pasos por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nero-bimanual-act-sim-handover | 51,6 M | no aplica | Handover bimanual simulado (AgileX NERO) | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable | no aplica | Manipulación de un solo brazo en tareas diversas | según checkpoint | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Manipulación visomotora | según checkpoint | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al resultado propio de 20 sobre 20 y 10,3 mm de error mediano.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en simulación (Isaac Lab 2.3.2); no hay evidencia de transferencia a hardware real en la información disponible.
- La tarea es muy específica: handover de un cubo a un plato con el robot AgileX NERO; no generaliza a otros objetos, robots o entornos sin reentrenamiento.
- El dataset de entrenamiento es reducido (80 episodios), lo que puede limitar la robustez ante variaciones no representadas en los diseños aleatorios evaluados.
- Riesgo de sobreajuste a las condiciones de iluminación, texturas y físicas del simulador.
- No procesa lenguaje ni instrucciones textuales; no admite tool calling ni razonamiento multi-paso.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del entorno simulado descrito.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harrysunshine/nero-bimanual-act-sim-handover
- Dataset de entrenamiento: https://huggingface.co/datasets/Harrysunshine/nero-bimanual-sim-handover-v1
- LeRobot (framework): https://github.com/huggingface/lerobot
- NVIDIA Isaac Lab: https://github.com/isaac-sim/IsaacLab
- Paper de ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
