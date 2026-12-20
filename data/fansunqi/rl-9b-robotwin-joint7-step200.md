# fansunqi/RL-9B-RoboTwin-joint7-step200

## Resumen

RL-9B-RoboTwin-joint7-step200 es un checkpoint de aprendizaje por refuerzo (GRPO, del inglés *Group Relative Policy Optimization*) en modo online sobre el modelo Fast-RUA-9B-SFT, un modelo multimodal de 9.409.813.744 parámetros basado en Qwen3.5-9B con entrenamiento supervisado y co-entrenamiento VQA en proporción 50:50. Lo publica el usuario fansunqi en Hugging Face y está orientado a robótica y agentes encarnados (*embodied AI*), concretamente a la familia de modelos "robot-use-agent" Fast-RUA.

El modelo se ha entrenado de forma conjunta sobre siete tareas del simulador RoboTwin 2.0 (`place_a2b_left`, `place_container_plate`, `beat_block_hammer`, `turn_switch`, `place_mouse_pad`, `move_playingcard_away`, `place_phone_stand`) y corresponde al paso 200 de GRPO, continuación del checkpoint `joint7-step100`. Su relevancia radica en que un único modelo compartido de 9B supera en media (+3,1 %) a siete especialistas RL entrenados por tarea por separado, con una tasa media del 86,1 % en las tareas entrenadas y del 36,7 % en transferencia cero-shot a 43 tareas no vistas.

La licencia es Apache 2.0, el pipeline declarado es `image-text-to-text` y los pesos se distribuyen en formato safetensors con un tamaño de repositorio de 19,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, familia `qwen3_5`), con adaptación para robótica y agente de uso de robot |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un modelo de 9B basado en Qwen3.5-9B sometido a SFT y a co-entrenamiento VQA 50:50. Sobre esa base se aplica un entrenamiento de refuerzo online con GRPO (la variante de optimización de política con recompensas relativas de grupo popularizada para razonamiento y agentes), ejecutado de forma conjunta sobre siete tareas de manipulación robótica del benchmark RoboTwin 2.0. El checkpoint publicado corresponde al paso 200 de ese proceso, continuando el paso 100 del mismo autor.

La evaluación se realiza con el protocolo oficial de RoboTwin 2.0 `demo_randomized` de 100 semillas, con el conjunto `test100` cribado por el experto cuRobo, sin solapamiento con las semillas de entrenamiento y validación, y en modo no-thinking (sin etiquetas think activas). El entrenamiento multi-tarea produce transferencia positiva a tareas no vistas: frente a la base, el modelo gana en 29 de las 43 tareas OOD, empata en 4 y pierde en 10, con mejoras destacadas en `move_stapler_pad` (15 % a 71 %), `click_bell` (19 % a 75 %), `stack_bowls_two` (3 % a 51 %) y `open_microwave` (2 % a 44 %).

## Capacidades

- Generación multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta observaciones visuales junto con instrucciones en lenguaje natural.
- Ejecución de tareas robóticas de manipulación: planificación y generación de acciones para siete tareas RoboTwin 2.0 (colocar objetos, pulsar interruptores, golpear con martillo, mover tarjetas, colocar soportes de teléfono, etc.).
- Agente de uso de robot (*robot-use-agent*): el modelo está diseñado como agente que interpreta la escena y decide acciones, no solo como generador de texto.
- Razonamiento multi-paso y multi-tarea: un único conjunto de pesos resuelve siete tareas distintas sin especialización por tarea.
- Transferencia cero-shot: generaliza a 43 tareas RoboTwin no vistas durante el entrenamiento (36,7 % de éxito medio).
- Modo no-thinking documentado en la evaluación: las evaluaciones se realizan sin etiquetas think activas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Capacidades de audio: no disponible.

## Casos de uso

- Manipulación robótica multi-tarea en simulación: el modelo actúa como política de alto nivel para siete tareas RoboTwin 2.0 con una tasa media del 86,1 %, lo que permite sustituir siete especialistas por un único checkpoint de 9B y simplificar el despliegue en un entorno simulado.
- Evaluación de transferencia cero-shot en robótica: sirve como referencia para medir cuánto generaliza un agente entrenado con GRPO multi-tarea a tareas no vistas (36,7 % en 43 tareas), útil en investigación sobre generalización de políticas.
- Investigación en aprendizaje por refuerzo para agentes encarnados: el checkpoint en el paso 200 de GRPO, junto con el paso 100, permite estudiar la evolución de la política, el sobreajuste y la transferencia OOD a lo largo del entrenamiento.
- Automatización de tareas de pick-and-place en entornos controlados: tareas como `place_a2b_left` (90 %), `place_mouse_pad` (94 %) o `move_playingcard_away` (95 %) son candidatas a integrarse en pipelines de manipulación simulada para validar algoritmos de control antes de pasar a hardware real.
- Generación de datos sintéticos y aumento de datos: al ser un agente multimodal que responde a instrucciones e imágenes, puede usarse para generar trayectorias y demostraciones adicionales en el simulador que alimenten otros entrenamientos.
- Base para fine-tuning específico de dominio: al estar bajo Apache 2.0 y en formato safetensors compatible con `transformers`, puede adaptarse con SFT o RL adicional a tareas robóticas propias o a otros simuladores.
- Prototipado de agentes VQA robóticos: el co-entrenamiento VQA 50:50 de la base permite usar el modelo para responder preguntas sobre la escena además de ejecutar acciones, útil en interfaces de supervisión humano-robot.

## Benchmarks y rendimiento

Evaluación oficial RoboTwin 2.0 `demo_randomized`, protocolo de 100 semillas, modo no-thinking.

Resumen global (50 tareas RoboTwin):

| Split | Tareas | Base (Fast-RUA-9B-SFT) | joint7-step100 | joint7-step200 | Ganancia vs base | Ganancia vs step100 |
|---|---:|---:|---:|---:|---:|---:|
| Entrenadas (in-distribution) | 7 | 28,7 % (201/700) | 72,4 % (507/700) | 86,1 % (603/700) | +57,4 % | +13,7 % |
| No vistas OOD (zero-shot) | 43 | 25,4 % (1.090/4.296) | 33,4 % (1.438/4.300) | 36,7 % (1.580/4.300) | +11,4 % | +3,3 % |
| Todas las tareas RoboTwin 2.0 | 50 | 25,8 % (1.291/4.996) | 38,9 % (1.945/5.000) | 43,7 % (2.183/5.000) | +17,8 % | +4,8 % |

Resultados por tarea en las 7 tareas entrenadas (100 semillas cada una):

| Tarea | Base (SFT) | Mejor RL mono-tarea | joint7-step100 | joint7-step200 | Ganancia vs base | vs RL mono-tarea |
|---|---:|---:|---:|---:|---:|---:|
| `place_a2b_left` | 47 % | 91 % | 88 % | 90 % | +43 % | -1 % |
| `place_container_plate` | 22 % | 82 % | 60 % | 83 % | +61 % | +1 % |
| `beat_block_hammer` | 22 % | 72 % | 51 % | 67 % | +45 % | -5 % |
| `turn_switch` | 23 % | 60 % | 67 % | 88 % | +65 % | +28 % |
| `place_mouse_pad` | 21 % | 94 % | 78 % | 94 % | +73 % | 0 % (empata) |
| `move_playingcard_away` | 26 % | 92 % | 92 % | 95 % | +69 % | +3 % |
| `place_phone_stand` | 40 % | 90 % | 71 % | 86 % | +46 % | -4 % |
| Media (7 tareas) | 28,7 % | 83,0 % | 72,4 % | 86,1 % | +57,4 % | +3,1 % |

Transferencia cero-shot destacada en tareas OOD (43 tareas, 100 semillas):

| Tarea | Base (SFT) | joint7-step100 | joint7-step200 | Δ vs base | Δ vs step100 |
|---|---:|---:|---:|---:|---:|
| `move_stapler_pad` | 15 % | 29 % | 71 % | +56 % | +42 % |
| `click_bell` | 19 % | 62 % | 75 % | +56 % | +13 % |
| `stack_bowls_two` | 3 % | 29 % | 51 % | +48 % | +22 % |
| `open_microwave` | 2 % | 25 % | 44 % | +42 % | +19 % |
| `place_empty_cup` | 40 % | 85 % | 76 % | +36 % | no disponible en el resumen |
| `place_shoe` | 7 % | 20 % | 38 % | +31 % | +18 % |
| `place_a2b_right` | 58 % | 93 % | 85 % | +27 % | -8 % |
| `shake_bottle` | 70 % | 94 % | 97 % | +27 % | +3 % |
| `adjust_bottle` | 3 % | 15 % | 28 % | +25 % | +13 % |
| `place_object_basket` | 12 % | 31 % | 37 % | +25 % | +6 % |
| `place_can_basket` | 11 % | 22 % | 35 % | +24 % | +13 % |
| `shake_bottle_horizontally` | 81 % | 96 % | 97 % | +16 % | +1 % |
| `stamp_seal` | 59 % | 66 % | 73 % | +14 % | +7 % |
| `stack_bowls_three` | 0 % | 2 % | 14 % | +14 % | +12 % |
| `place_object_scale` | 73 % | 73 % | 85 % | +12 % | +12 % |
| `press_stapler` | 93 % | 93 % | 100 % | +7 % | +7 % |

En las 43 tareas OOD, `joint7-step200` gana en 29, empata en 4 y pierde frente a la base en 10; frente a `joint7-step100` gana en 23, empata en 5 y pierde en 15. Algunos retrocesos notables: `click_alarmclock` (43 % base, 46 % step100, 23 % step200), `blocks_ranking_rgb` (18 % a 5 %) y `hanging_mug` (10 % en step100, 2 % en step200). No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros, en FP16/BF16 se necesitan aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 9,5-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones calculadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: para FP16 completo, A100 40/80 GB, H100 80 GB o L40S 48 GB; para cuantización 8 bits, RTX 4090 24 GB o A6000 48 GB; para cuantización 4 bits, GPUs consumer de 8-12 GB como RTX 4070 o superiores.
- Cabe en GPU consumer: sí, en cuantizaciones de 8 y 4 bits; en FP16 requiere GPUs de 24 GB o más (RTX 4090, RTX 3090) con margen ajustado.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI, aunque al ser safetensors compatible con transformers es desplegable con vLLM o TGI si el modelo multimodal está soportado por esas herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RoboTwin (7 tareas entrenadas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| RL-9B-RoboTwin-joint7-step200 | 9,41B | no disponible | 86,1 % medio | Apache 2.0 | Hugging Face (fansunqi) |
| RL-9B-RoboTwin-joint7-step100 | 9,41B (misma base) | no disponible | 72,4 % medio | Apache 2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT (base) | 9,41B | no disponible | 28,7 % medio | no disponible en la información proporcionada | Hugging Face (Haodong082399) |
| Especialistas RL mono-tarea (7 checkpoints) | 9,41B cada uno | no disponible | 83,0 % medio | no disponible | no disponible |

Frente a los siete especialistas RL mono-tarea, el checkpoint conjunto de 9B obtiene +3,1 % de media con un único modelo, lo que reduce el coste de almacenamiento y despliegue (un checkpoint en lugar de siete). Frente a su predecesor `joint7-step100`, gana +13,7 % en las tareas entrenadas y +3,3 % en las OOD. No se dispone de comparación con otros modelos robóticos externos al ecosistema Fast-RUA en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado exclusivamente en el simulador RoboTwin 2.0, su comportamiento fuera de ese dominio de simulación no está caracterizado.
- Riesgo de alucinación en acciones: en tareas OOD con éxito bajo (por ejemplo `dump_bin_bigbin` al 1 %, `handover_block` al 0 %, `lift_pot` al 0 %), el modelo falla sistemáticamente; no debe asumirse capacidad general de manipulación.
- Regresiones frente a la base: en 10 de las 43 tareas OOD el modelo rinde peor que la base SFT (por ejemplo `click_alarmclock` cae del 43 % al 23 % y `blocks_ranking_rgb` del 18 % al 5 %), por lo que el entrenamiento RL multi-tarea no es uniformemente beneficioso.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; no se recomienda asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo base Fast-RUA-9B-SFT no declara licencia en la información disponible, por lo que conviene verificar la cadena de licencias antes de un uso comercial.
- Caveat de producción: el modelo está evaluado en simulación con el protocolo RoboTwin 2.0 y modo no-thinking; no hay evidencia de transferencia a robots físicos ni de latencia en tiempo real.
- Checkpoint intermedio: es el paso 200 de un proceso de RL, no necesariamente el punto óptimo final; el autor publica también el paso 100 para comparación.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-joint7-step200
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Checkpoint anterior: https://huggingface.co/fansunqi/RL-9B-RoboTwin-joint7-step100
- Artículo referenciado en los tags: arXiv:2612.06021 (no se ha verificado el contenido en la información disponible)
- Benchmark RoboTwin 2.0: no se proporciona enlace en la información disponible
