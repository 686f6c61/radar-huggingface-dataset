# HAEILx/RLDX-1.1-FT-SO101-TwoCube-LoRA

## Resumen

RLDX-1.1-FT-SO101-TwoCube-LoRA es un ajuste fino mediante LoRA del modelo vision-language-action RLDX-1.1-PT, desarrollado por RLWRLD y adaptado por el usuario HAEILx. El modelo resuelve una tarea concreta de manipulación robótica: recoger un cubo (rojo o verde) indicado por una instrucción en lenguaje natural y depositarlo en un contenedor fijo, sobre el brazo simulado SO101 en el entorno Isaac Lab.

Se trata de un modelo de 6.639.445.568 parámetros (6,6B) que combina un backbone Qwen3-VL con un cabezal de acciones basado en flow matching (MSAT). El ajuste LoRA congela el LLM y entrena únicamente el modelo de acciones con rango 16 y alpha 32, lo que supone 86M de parámetros entrenables. El checkpoint publicado corresponde al paso 8.000 de un entrenamiento de 12.000 pasos.

Su relevancia es doble: por un lado, demuestra que un ajuste LoRA ligero sobre un VLA preentrenado puede superar a un baseline específico (GR00T-N1.5) en una tarea condicionada por lenguaje; por otro, publica una evaluación pareada contrafactual que mide si el prompt realmente cambia la decisión del robot, no solo la tasa de éxito. La licencia es no comercial y share-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: backbone Qwen3-VL + cabezal de acciones MSAT (flow matching) |
| Parametros totales | 6.639.445.568 (6,6B) |
| Parametros activos | no aplica (no es MoE); 86M entrenables en el adaptador LoRA |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en inglés en los ejemplos) |
| Licencia | rlwrld-model-license-v2.0 (solo uso no comercial, share-alike) |
| Formato de pesos | safetensors (modelo completo con adaptadores LoRA como tensores separados, bf16, ~13 GB) |

## Arquitectura y entrenamiento

El modelo parte de RLDX-1.1-PT, un VLA de 6,6B que empareja un backbone de visión-lenguaje Qwen3-VL con un modelo de acciones MSAT basado en flow matching. En este ajuste se congela el LLM (`--tune-top-llm-layers 0`) y se entrena solo el modelo de acciones mediante LoRA de rango 16 y alpha 32, con 86M de parámetros entrenables. Además se recalculan las estadísticas de normalización de estado y acción para el embodiment SO101. La ranura de embodiment utilizada es `GENERAL_EMBODIMENT`, con configuración de modalidad `so101_two_cube_config.py`.

Los datos de entrenamiento provienen del dataset HAEILx/isaaclab_two_cube_counterfactual_gr00t: 300 episodios (150 parejas rojo/verde sobre el mismo layout), 45.937 fotogramas a 10 Hz. Las entradas son vídeo de cámara frontal (superior) y de muñeca, 4 fotogramas a offsets de paso [-6, -4, -2, 0] a 640x480 RGB, estado `single_arm` (5) más `gripper` (1) y la cadena de tarea. La salida es un chunk de 16 pasos de objetivos articulares absolutos a 10 Hz. El entrenamiento usó batch 8, learning rate 1e-4 con decaimiento coseno, 8.000 pasos (~1,4 épocas) en una RTX 3090 con un pico de 18,5 GiB. No se menciona RLHF ni DPO.

## Capacidades

- Control robótico condicionado por lenguaje: genera trayectorias de 16 pasos de objetivos articulares absolutos para el brazo SO101 (5 articulaciones más pinza).
- Grounding de color: selecciona el cubo indicado por el prompt ("rojo" o "verde") entre dos objetos presentes en la escena.
- Percepción multimodal: procesa simultáneamente vídeo de cámara frontal y de muñeca, además del estado propioceptivo del robot.
- Razonamiento multi-paso dentro de la tarea: aproximación, agarre, transporte y depósito en el contenedor.
- Seguimiento de instrucciones en lenguaje natural para desambiguar el objetivo.
- No se documentan capacidades de tool calling, agentes generales, matemáticas, código ni audio; el modelo está especializado en la tarea descrita.

## Casos de uso

- Investigación en manipulación condicionada por lenguaje: sirve como referencia reproducible para estudiar cómo un prompt cambia la decisión de agarre, gracias a la evaluación pareada contrafactual incluida.
- Prototipado de políticas pick-and-place en simulación: permite validar pipelines de percepción-acción en Isaac Lab antes de trasladar el diseño a un robot real.
- Benchmark de ajuste LoRA sobre VLAs: el checkpoint a 8k pasos y su comparación con 4k y 12k permiten estudiar la dinámica de sobreajuste y el punto óptimo de entrenamiento en tareas pequeñas.
- Generación de datos sintéticos y evaluación automatizada: el cliente de evaluación del repositorio de GitHub facilita lanzar barridos de layouts y prompts para medir robustez.
- Base para fine-tuning en nuevos objetos o colores: al mantener el LLM congelado, se puede adaptar el cabezal de acciones a variantes de la tarea con un coste computacional bajo (una sola RTX 3090).
- Estudio de grounding visual en robótica: la métrica de "el prompt cambió el cubo elegido" (100% en este checkpoint) es útil para analizar sesgos de color y fallos de percepción.
- Despliegue en laboratorio con servidor ZMQ: el servidor de inferencia permite integrar la política en bucles de control a 10 Hz con latencia de ~125 ms por consulta.

## Benchmarks y rendimiento

Evaluación pareada en simulación Isaac Lab: 40 layouts (semilla 7), cada uno con prompt rojo y verde, 80 episodios, límite de 30 s.

| Política | Éxito de tarea | Éxito de pareja (ambos prompts) | Fallos de agarre | El prompt cambió el cubo elegido |
|---|---|---|---|---|
| GR00T-N1.5 fine-tune (baseline) | 52,5% | 22,5% | 29 | 94% (34/36) |
| RLDX LoRA, 4k pasos | 47,5% | 20,0% | 37 | 95% (36/38) |
| RLDX LoRA, 8k pasos (este checkpoint) | 88,75% | 77,5% | 6 | 100% (38/38) |
| RLDX LoRA, 12k pasos | 78,75% | 65,0% | 16 | 100% (39/39) |

- 8k frente a GR00T, por episodio: 34 episodios resueltos solo por RLDX y 5 solo por GR00T (McNemar exacto, p < 0,0001).
- 8k frente a 12k: 14 frente a 6 episodios discordantes (p = 0,12), caída no significativa con n = 80.
- Sin errores de grounding de color a 8k: la pinza cerró primero sobre el cubo indicado en 78/80 episodios (1 incorrecto, 1 ninguno).
- Los fallos restantes son mayoritariamente de precisión de agarre (la pinza cierra ligeramente por encima del cubo).
- Los resultados provienen de una única ejecución de 80 episodios con una semilla de layout; diferencias de pocos puntos están dentro de la variación entre ejecuciones.

## Requisitos de hardware

- VRAM para inferencia: ~14,7 GB en el servidor de inferencia con perfil `eager` y pesos bf16.
- Entrenamiento del adaptador LoRA: pico de 18,5 GiB en una RTX 3090.
- GPU recomendadas: RTX 3090 (validada), A100 o H100 para mayor margen; cualquier GPU con al menos 16 GB de VRAM para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y tarjetas con 16 GB o más; no se documentan requisitos para cuantizaciones menores.
- Despliegue: servidor propio del repositorio RLDX-1 (v1.1.0) con `run_rldx_server.py`, comunicación ZMQ con msgpack; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~125 ms por consulta en RTX 3090; salida de 16 pasos a 10 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito de tarea (misma evaluación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1-FT-SO101-TwoCube-LoRA (este) | 6,6B (86M entrenables) | no disponible | 88,75% | rlwrld-model-license-v2.0, no comercial | Hugging Face |
| GR00T-N1.5 fine-tune (baseline) | no disponible | no disponible | 52,5% | no disponible | no disponible |
| RLDX-1.1-PT (modelo base) | 6,6B | no disponible | no evaluado en esta tarea | rlwrld-model-license-v2.0 | Hugging Face |

No se dispone de datos de otros VLAs comparables (por ejemplo, variantes de OpenVLA o π0) en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real.
- Una única escena: una pose de contenedor y dos colores de cubo; entrenado solo para esta tarea.
- Riesgo de sobreajuste al layout de entrenamiento; la evaluación usa layouts muestreados de la misma distribución (semilla 7).
- Los fallos residuales se concentran en precisión de agarre, con la pinza cerrando por encima del cubo.
- Los resultados provienen de una sola ejecución de 80 episodios; la variación entre ejecuciones puede mover varios puntos porcentuales.
- Licencia no comercial y share-alike: cualquier modelo derivado debe distribuirse bajo los mismos términos; el uso comercial requiere licencia aparte de RLWRLD.
- No se documentan sesgos específicos ni comportamiento multilingüe; las instrucciones de ejemplo están en inglés.
- No se han publicado datos de cuantización ni de contexto; el despliegue está atado al servidor de referencia del repositorio.
- Riesgo de alucinación de acciones no caracterizado: al ser un modelo de política, los errores se manifiestan como trayectorias incorrectas, no como texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-TwoCube-LoRA
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/HAEILx/isaaclab_two_cube_counterfactual_gr00t
- Código, escena, generación de datos y cliente de evaluación: https://github.com/KeuntekLee/IsaacLab_Two_Cube_Pick_Place
- Código del servidor de inferencia RLDX-1 (v1.1.0): https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Licencia: LICENSE.md (en el repositorio del modelo)
- Aviso de componentes de terceros: NOTICE (en el repositorio del modelo)
