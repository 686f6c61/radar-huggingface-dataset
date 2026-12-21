# Faless/smolvla-piper-apples-sim

## Resumen

SmolVLA apple harvesting es un modelo de política robótica (visión-lenguaje-acción) ajustado a partir de `lerobot/smolvla_base` por el autor Faless, orientado al control de un brazo AgileX PiPER de 6 articulaciones con pinza paralela para la recolección de manzanas en entornos simulados. El modelo consume dos cámaras (muñeca y frontal) y un vector de estado de 8 dimensiones (6 articulaciones, posición de pinza y esfuerzo de pinza) para producir acciones de 7 dimensiones en el espacio articular, emitidas en bloques de 43 pasos.

La relevancia de esta ficha radica en que es un ejemplo de fine-tuning de SmolVLA sobre datos exclusivamente simulados (600 episodios de teleoperación del dataset `AIRLab-POLIMI/piper-apples-sim-teleop`), con evaluación tanto en simulación como en un brazo físico con manzanas artificiales. El modelo tiene 450 millones de parámetros, se distribuye en formato safetensors bajo licencia Apache 2.0 y se integra en el ecosistema LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción SmolVLA (base `lerobot/smolvla_base`), salida en espacio articular con chunks de 43 acciones |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, una política SmolVLA del ecosistema LeRobot que combina un codificador visual y un modelo de lenguaje pequeño para mapear observaciones multimodales a acciones robóticas. Las entradas son `observation.images.camera1` (cámara de muñeca) y `observation.images.camera2` (cámara frontal), más un estado de 8 dimensiones (6 articulaciones, posición de pinza y esfuerzo de pinza). En el dataset original las cámaras se denominan `ego` y `front` y se renombraron en el entrenamiento mediante `rename_map` en `train_config.json`. La salida es una acción de 7 dimensiones (6 articulaciones y pinza) en chunks de 43.

El ajuste se realizó únicamente sobre los 600 episodios teleoperados de simulación del dataset `AIRLab-POLIMI/piper-apples-sim-teleop`, durante 55.000 pasos (cinco épocas), con tamaño de lote 96 y programación coseno con learning rate máximo de 1e-4. No se emplearon datos reales en el entrenamiento. No se documentan detalles sobre RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Control robótico en espacio articular para un brazo AgileX PiPER de 6 articulaciones con pinza paralela.
- Percepción visual multimodal mediante dos cámaras simultáneas (muñeca y frontal).
- Generación de secuencias de acción en chunks de 43 pasos a partir de estado proprioceptivo de 8 dimensiones.
- Ejecución de una tarea concreta: recoger manzanas de un seto una a una y depositarlas en una cesta.
- Generalización evaluada a escenarios simulados no vistos (fila en espaldera y fila densa).
- Transferencia a brazo físico con manzanas artificiales, sin datos reales en el entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Recolección agrícola simulada: el modelo puede ejecutar la política de recogida de manzanas en entornos simulados para validar estrategias de agarre y trayectorias antes de desplegar en hardware, gracias a su entrenamiento específico sobre 600 episodios de teleoperación.
- Transferencia sim-a-real en robótica de manipulación: sirve como punto de partida para evaluar cuánto generaliza una política entrenada solo en simulación a un brazo físico, como demuestra la evaluación con 105/149 manzanas recolectadas sin ayuda del operador.
- Investigación en aprendizaje por imitación: el modelo y su configuración de entrenamiento (55k pasos, lote 96, lr 1e-4) son reproducibles dentro de LeRobot, lo que facilita experimentos comparativos sobre fine-tuning de SmolVLA.
- Benchmark de generalización a escenarios no vistos: los resultados en fila en espaldera (261/354) y fila densa (126/294) permiten usar el modelo como referencia para medir la degradación de políticas ante cambios de distribución visual.
- Desarrollo de pipelines de datos robóticos: el modelo consume un formato estandarizado de observaciones (dos cámaras más estado de 8 dimensiones) que puede reutilizarse para entrenar variantes sobre nuevos datasets de teleoperación.
- Prototipado de control en espacio articular: al emitir acciones en chunks de 43 pasos sobre 6 articulaciones y pinza, es adecuado para integrarse en bucles de control de bajo nivel en simuladores de brazos PiPER.

## Benchmarks y rendimiento

Resultados publicados en la model card (estudio del autor, sin datos reales en entrenamiento):

| Escenario | Resultado |
|---|---|
| Laboratorio simulado, tres pasadas sobre 60 escenas (609 manzanas), conjunto principal | 561/609 entregadas |
| Laboratorio simulado, conjunto reservado (held-out) | 561/609 entregadas |
| Fila simulada en espaldera, nunca vista en entrenamiento | 261/354 |
| Fila simulada densa | 126/294 manzanas objetivo |
| Brazo físico, manzanas artificiales | 105/149 recolectadas sin ayuda del operador |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros y pesos safetensors de 0,9 GB, la inferencia en precisión completa requiere aproximadamente 1,8 GB solo para pesos, más memoria para los dos flujos de cámara y el búfer de acciones.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPU de consumo, aunque no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí (el repo ocupa 0,9 GB), pero no se especifica qué tarjetas se han probado.
- Opciones de despliegue: LeRobot (`SmolVLAPolicy.from_pretrained`), según el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA apple harvesting (este modelo) | 450.046.176 | no disponible | 561/609 en lab simulado; 105/149 en brazo físico | Apache 2.0 | Hugging Face (LeRobot) |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otros modelos de política robótica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificable en la información proporcionada es el modelo base `lerobot/smolvla_base`, del que este fine-tuning hereda arquitectura y licencia; no se dispone de datos de rendimiento del base ni de otros modelos comparables.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de simulación: el rendimiento en el mundo real puede degradarse, como refleja la caída a 105/149 en brazo físico con manzanas artificiales.
- Tarea muy específica: solo recoge manzanas de un seto y las deposita en una cesta; no es un modelo generalista de manipulación.
- Hardware específico: asume un brazo AgileX PiPER de 6 articulaciones con pinza paralela y un espacio de estado de 8 dimensiones; no es directamente transferible a otras configuraciones sin reentrenamiento.
- Sensibilidad a cambios de escena: el rendimiento cae en fila densa (126/294) y en fila en espaldera (261/354), lo que indica limitaciones de generalización visual.
- Dependencia de dos cámaras calibradas (`camera1` de muñeca y `camera2` frontal) con los nombres y el mapeo de renombrado del entrenamiento.
- No se documentan sesgos, riesgos de alucinación ni comportamientos fuera de la tarea; al ser un modelo de política, no genera texto libre.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales del autor.
- El modelo tiene 46 descargas y 0 likes en el Hub, por lo que no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim
- Dataset de entrenamiento: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-teleop
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
