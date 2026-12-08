# arkojit1/pi05_mjstackroy_aug_bs128_30k_30k

## Resumen

π₀.₅ fine-tuned es un modelo de política robótica (vision-language-action, VLA) obtenido mediante fine-tuning de `lerobot/pi05_base` sobre el dataset `arkojit1/mj_stack_red_on_yellow`. Lo desarrolla el usuario de Hugging Face arkojit1 y resuelve una tarea concreta de manipulación: apilar un bloque rojo sobre un bloque amarillo con un brazo Franka Panda simulado en MuJoCo. El modelo recibe el estado del efector final y tres vistas de cámara, y emite un chunk de 50 acciones cartesianas de traslación y apertura de pinza.

El interés de esta ficha es doble. Por un lado, documenta un caso real de fine-tuning de π₀.₅ con LeRobot 0.7.0 sobre 200 episodios a 50 Hz, con un protocolo de entrenamiento reproducible (batch 128, LR 2.5e-5, 30.000 pasos, 44.9 épocas). Por otro, ilustra el flujo completo de adaptación de un VLA base a una tarea concreta, incluyendo congelación del codificador visual SigLIP y del backbone Gemma-2B y entrenamiento exclusivo del experto de acciones.

El checkpoint final tiene 4.143.404.816 parámetros (unos 4,14 mil millones) y un tamaño de repositorio de 9,4 GB en safetensors. La pérdida de evaluación en episodios reservados es de 0,0099, aunque el propio autor advierte que es una métrica del objetivo de entrenamiento (flow matching) y no una tasa de éxito de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅: codificador visual SigLIP + backbone de lenguaje Gemma-2B + experto de acciones con flow matching |
| Parametros totales | 4.143.404.816 (4,14 mil millones) |
| Parametros activos | no aplica (no es MoE); entrenable solo el experto de acciones (SigLIP y Gemma-2B congelados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (las instrucciones de tarea son 4 frases en ingles sobre "red on yellow") |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅, que combina un codificador visual SigLIP, un backbone de lenguaje Gemma-2B y un experto de acciones entrenado con flow matching. En este fine-tuning se congela todo el modelo base (`train_expert_only=true`) y solo se entrena el experto de acciones, lo que reduce el coste computacional y preserva las representaciones visuales y lingüísticas del modelo original. La política produce chunks de 50 acciones (1,0 s a 50 Hz) y se normaliza el estado y la acción con cuantiles q01–q99.

El entrenamiento se realizó con LeRobot 0.7.0 sobre 180 episodios (de 200 totales, con los últimos 5 de cada una de las 4 tareas reservados para evaluación). Se usaron 8 GPU MI300X con batch global 128, optimizador AdamW con LR pico 2.5e-5, betas (0.9, 0.95), weight decay 0.01, grad clip 1.0, schedule coseno con warmup de 1000 pasos y suelo 2.5e-6, en bf16. Se aplicó aumento de datos de imagen por defecto de LeRobot 0.7 (brillo, contraste, saturación, tono, nitidez y transformaciones afines) solo en frames de entrenamiento. La acción es de 4 dimensiones `[dx, dy, dz, gripper]` en esquema `cartesian_pos`, sin comandar rotación.

## Capacidades

- Generación de acciones robóticas de manipulación: apilado de bloques con brazo Franka Panda simulado en MuJoCo.
- Percepción multimodal con tres cámaras: frontal (`observation.image.front`), muñeca (`observation.image.wrist`) y lateral (`observation.image.side`).
- Condicionamiento por lenguaje: 4 formulaciones distintas de la instrucción "red on yellow".
- Emisión de chunks de acción de 50 pasos (1,0 s a 50 Hz) con flow matching.
- Control cartesiano de traslación y apertura/cierre de pinza (4-D), sin control de orientación.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de audio o visión general más allá de las tres cámaras de entrada.
- Capacidades multilingües: no disponibles; el condicionamiento lingüístico se limita a las 4 frases del dataset.

## Casos de uso

- Investigación en VLA: servir como punto de partida reproducible para estudiar el fine-tuning de π₀.₅ con LeRobot 0.7.0 sobre tareas de apilado, comparando hiperparámetros y protocolos de evaluación.
- Benchmark de manipulación simulada: usar el modelo como baseline en entornos MuJoCo con Franka Panda para tareas de pick-and-place, midiendo tasa de éxito real frente a la pérdida de flow matching.
- Docencia y prototipado: ejemplo didáctico de pipeline completo (dataset LeRobot, fine-tuning con experto de acciones congelado, despliegue con `PI05Policy.from_pretrained`).
- Estudio de aumento de datos: comparar el efecto de las transformaciones de imagen por defecto de LeRobot 0.7 frente a entrenamiento sin aumento en tareas de apilado.
- Evaluación de robustez multi-cámara: analizar cómo afecta el orden y la presencia de las tres vistas (frontal, muñeca, lateral) al rendimiento del experto de acciones.
- Base para transferencia a hardware real: punto de partida para sim-to-real en un Franka Panda físico, siempre que se respete el esquema de acción `cartesian_pos` y el orden de dimensiones.
- Análisis de condicionamiento lingüístico: estudiar la sensibilidad del modelo a las 4 paráfrasis de la instrucción y su generalización a formulaciones nuevas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Eval loss (flow matching) | 0,0099 | Checkpoint final, paso 30.000, 20 episodios reservados |
| Mejor eval loss | 0,0095 | Paso 27.000 |
| Train loss | 0,007 | — |
| Dispersión punto a punto | ±0,0005 | Fase tardía del entrenamiento |
| Épocas | 44,9 | 30.000 pasos, 668,7 pasos/época |

No se han publicado tasas de éxito de la tarea (success rate) ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La eval loss es una métrica del objetivo de entrenamiento, no un indicador de éxito en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,14 mil millones de parámetros en bf16 se estiman en torno a 8-9 GB solo para pesos, más overhead de activaciones y las tres cámaras de entrada.
- GPU de entrenamiento usadas: 8 × AMD MI300X con 16 muestras por GPU (batch global 128).
- GPU recomendadas para inferencia: no disponible; por tamaño, cabría en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) siempre que el runtime de LeRobot lo permita.
- Despliegue: la vía documentada es LeRobot 0.7.0 mediante `PI05Policy.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arkojit1/pi05_mjstackroy_aug_bs128_30k_30k | 4,14 mil millones | no disponible | Apilado rojo sobre amarillo (MuJoCo Franka) | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible en la información | no disponible | VLA base generalista | no disponible | Hugging Face |
| Otros fine-tunes de π₀.₅ sobre datasets LeRobot | no disponible | no disponible | Varía por dataset | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eval loss (0,0099) no es una tasa de éxito; no hay evidencia publicada del rendimiento real en la tarea de apilado.
- El modelo solo comanda traslación y pinza (4-D); no controla la orientación del efector final, lo que limita su aplicabilidad a tareas que requieran rotación.
- Entrenado únicamente sobre 200 episodios simulados en MuJoCo; la transferencia a hardware real (sim-to-real) no está validada.
- El condicionamiento lingüístico se limita a 4 frases en inglés sobre "red on yellow"; no se conoce su comportamiento con instrucciones fuera de distribución.
- Requiere LeRobot 0.7.0: el prompt de π₀.₅ incluye solo las 4 dimensiones reales del estado, no rellenadas a 32 como en LeRobot 0.4.4; cargarlo con otra versión puede fallar o dar resultados incorrectos.
- Es imprescindible respetar el orden de cámaras (frontal, muñeca, lateral) y el esquema de acción `cartesian_pos` en el despliegue.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de política, el riesgo se traduce en acciones incorrectas más que en texto inventado.
- Descargas y likes nulos en el momento de la consulta; sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkojit1/pi05_mjstackroy_aug_bs128_30k_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de fine-tuning: https://huggingface.co/datasets/arkojit1/mj_stack_red_on_yellow
- LeRobot (librería): https://github.com/huggingface/lerobot
