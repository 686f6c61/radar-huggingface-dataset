# cnpcshangbo/smolvla-starpilot-umisample

## Resumen

SmolVLA fine-tuned on Starpilot's public UMI sample es un checkpoint de investigacion de un modelo vision-language-action (VLA) de aproximadamente 450 millones de parametros, publicado por el usuario cnpcshangbo y construido sobre `lerobot/smolvla_base` (a su vez derivado de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`). El modelo resuelve el problema de la manipulacion robotica imitativa: recibe observaciones visuales y de estado del robot y predice acciones por paso en forma de deltas de posicion y rotacion mas anchura absoluta del gripper.

Es relevante ahora porque la model card del autor declara explicitamente sus resultados negativos: el checkpoint fue entrenado sobre 26 de las 31 episodios del dataset publico `starpilot-ai/umiSample` y no supera una linea base de accion cero en ningun episodio reservado. Ademas, el modelo nunca fue entrenado con las instrucciones en lenguaje natural de las tareas, sino con indice de tarea como texto (`"0"`-`"6"`), lo que lo invalida para seguimiento de instrucciones.

Se trata de un artefacto de investigacion con numeros de evaluacion honestos, no de una politica desplegable en robot real; el propio autor lo indica. Su interes practico es documental: muestra los pitfalls tipicos del fine-tuning de VLA con LeRobot 0.7.0 (normalizadores con fuga de datos, prompts mal indexados, seleccion de checkpoint con sesgo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLM2-500M-Video-Instruct, con un action expert sobre el backbone VLM |
| Parametros totales | 450.076.896 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt usado fue una cadena de indice `"0"`-`"6"`, no lenguaje natural) |
| Licencia | Apache-2.0 (el checkpoint; los datos de entrenamiento siguen bajo CC BY 4.0) |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `tokenizer/`; libreria `lerobot` |

## Arquitectura y entrenamiento

El modelo es un SmolVLA de unos 450 M de parametros construido sobre el backbone `SmolVLM2-500M-Video-Instruct`: un codificador visual y un modelo de lenguaje congelados, mas un action expert entrenable que incluye sus proyecciones de entrada y salida de acciones. Respecto al modelo base `lerobot/smolvla_base`, se elimino la capa `state_proj` y se reinicializo aleatoriamente, porque el estado del dataset tiene 46 dimensiones frente a las 32 del preentrenado; `max_state_dim` se fijo a 64. La entrada visual consta de seis vistas de camara (dos RGB de muneca, dos de profundidad de muneca tratadas como RGB ordinario y dos RGB de base), redimensionadas con padding a 512x512 y reescaladas internamente de [0, 1] a [-1, 1] con normalizacion identidad.

El fine-tuning se hizo con LeRobot 0.7.0 (`--policy.type=smolvla`, `--policy.load_vlm_weights=true`, `--policy.max_state_dim=64`), batch 16, learning rate pico 1e-4 con decaimiento coseno, chunk de acciones de 50 y semilla 1000, en una RTX 5090. Se entrenaron 1.500 pasos, con reanudacion tras un crash en el paso 500 y un warm restart del learning rate a ~8e-5 en la reanudacion de 1.500, hasta 5.000 pasos. El checkpoint publicado es el paso 2.000, elegido por tener el menor error medio de primer paso en los episodios reservados; esa seleccion usada despues para reportar introduce sesgo de seleccion. En datos, se usaron 26 episodios de 119.267 fotogramas a 30 fps del dataset UMI de Starpilot (siete tareas, seis vistas de camara, estado de 46 dimensiones y accion de 14 dimensiones); las estadisticas de normalizacion se calcularon con los 31 episodios, incluidos los reservados, por lo que hay fuga de informacion en la normalizacion de estado y accion.

## Capacidades

- Prediccion de acciones de manipulacion bimanual (14 dimensiones: delta de posicion y rotacion de cada brazo mas anchura absoluta de gripper).
- Consumo de multiples vistas visuales simultaneas (RGB de muneca y base) y de un vector de estado de 46 dimensiones.
- Imitacion de politicas a partir de demostraciones (imitation learning) en tareas de ordenacion y manipulacion de objetos de laboratorio/escritorio.
- No demuestra seguimiento de instrucciones en lenguaje natural: el prompt debio ser el indice de tarea como texto (`"0"`-`"6"`), y no hay evidencia de que entienda las frases de tarea originales.
- No se ha verificado tool calling, uso como agente, razonamiento multi-paso, matematica, codigo ni vision generalista; el checkpoint esta orientado a control motor.
- Salida en chunks de 50 acciones, pensada para inferencia open-loop.

## Casos de uso

- Estudio de pipelines de fine-tuning VLA en LeRobot 0.7.0: el checkpoint y su model card sirven como caso documentado para reproducir errores frecuentes (normalizador construido sobre todo el dataset, prompts mal indexados, seleccion de checkpoint con el mismo conjunto de evaluacion).
- Analisis de fuga de datos en evaluacion robotica: el ejemplo permite ilustrar como un normalizador que incluye los episodios reservados (cuenta de muestras 119.267, el total de fotogramas) invalida la evaluacion.
- Investigacion sobre politicas de imitacion bimanual con UMI: el modelo consume dos brazos y seis vistas de camara, lo que lo hace util como referencia para arquitecturas de entrada y salidas de 14 dimensiones.
- Docencia y divulgacion sobre evaluacion honesta de modelos roboticos: publicado con numeros negativos explicitos (no supera la linea base de accion cero en ningun episodio reservado), sirve como ejemplo de reporte transparente.
- Prototipado de benchmarking open-loop: el protocolo de error de primer paso en milimetros y la comparacion de checkpoints (1.500 a 5.000 pasos) es reutilizable como plantilla de evaluacion, siempre que se corrijan las fugas señaladas.
- Reproduccion de entrenamiento sobre RTX 5090: los hiperparametros documentados (batch 16, lr 1e-4, chunk 50, seed 1000, backbone congelado, solo action expert entrenado) facilitan replicar el experimento a escala de una sola GPU consumer.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un VLA de manipulacion). Lo unico reportado es la evaluacion open-loop sobre cinco episodios reservados (2, 10, 15, 25 y 30), en terminos de error de primer paso en milimetros, y la conclusion textual de que el modelo no supera la linea base de accion cero en ningun episodio reservado. Se reporta que al re-evaluar el checkpoint de 1.500 pasos sobre dos episodios reruneados (2 y 10) los errores de primer paso se movieron unos 0,5 mm en direcciones opuestas (8,0 -> 8,56 y 10,9 -> 10,39 mm), cifra comparable a la mejora media de 0,7 mm entre 1.500 y 2.000 pasos. No hay resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 450 M de parametros, pesos en bf16/fp16 ocupan aproximadamente 0,9 GB (tamano del repo 0,9 GB), por lo que la inferencia es viable en GPUs consumer de 8 GB o superiores.
- GPU de entrenamiento usada: RTX 5090, con batch 16, learning rate 1e-4 y backbone VLM congelado.
- GPUs recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060/4060) para inferencia; RTX 4090 o superior para entrenamiento con el mismo batch. No hay datos de latencia en A100 o H100.
- Opciones de despliegue: el modelo esta empaquetado para la libreria `lerobot`, con `config.json` y `tokenizer/`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cnpcshangbo/smolvla-starpilot-umisample` | 450 M | No disponible | No supera linea base de accion cero (error de primer paso en mm sobre 5 episodios) | Apache-2.0 | Hub, libreria lerobot |
| `lerobot/smolvla_base` | ~450 M | No disponible | No disponible en la informacion | Apache-2.0 | Hub |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | ~500 M | No disponible | No disponible en la informacion | Apache-2.0 | Hub |

No se dispone de otros VLA comparables en la misma informacion para una comparativa numerica.

## Limitaciones y advertencias

- No supera la linea base de accion cero en ningun episodio reservado; el propio autor lo describe como "no desplegable como politica de robot".
- Nunca fue entrenado con las instrucciones en lenguaje natural de las tareas: los prompts durante entrenamiento y evaluacion fueron cadenas de indice (`"0"`-`"6"`). Pedirle frases en ingles esta fuera de distribucion y no hay evidencia de seguimiento de instrucciones.
- Fuga de informacion: las estadisticas de normalizacion cubren los 31 episodios, incluidos los 5 reservados (cuenta de muestras 119.267, total de fotogramas), y ademas incluyen la caida de tracking del episodio 7; los numeros de evaluacion no son completamente limpios.
- Sesgo de seleccion: el checkpoint de 2.000 pasos se eligio usando los mismos cinco episodios con los que se reporta, que actuan como conjunto de validacion.
- Los flujos de profundidad de las camaras de muneca se introdujeron como vistas RGB ordinarias, lo que degrada la interpretacion de la senal.
- El episodio 7, con caida de tracking conocida en las poses publicadas, se mantuvo en entrenamiento.
- El conjunto reservado no cubre dos de las siete tareas (no hay episodio reservado para "Roll up the cable" ni "Pencils in the cup").
- Restricciones de licencia: el checkpoint es Apache-2.0, pero los datos de entrenamiento (`starpilot-ai/umiSample`) siguen bajo CC BY 4.0; el repo upstream no incluye archivo NOTICE (comprobado el 2026-12-29).
- Starpilot no respalda este trabajo; es una obra independiente.
- Sesgos relativos a idioma y contexto: no disponibles; no se ha probado en entornos ni tareas fuera del dataset.
- Riesgo de alucinacion en acciones: como modelo de control, el modo de fallo tipico es una accion fisicamente incoherente, agravado por la ausencia de datos de profundidad correctamente explotados y por la normalizacion con fuga.

## Enlaces

- Hugging Face: https://huggingface.co/cnpcshangbo/smolvla-starpilot-umisample
- Dataset de entrenamiento: https://huggingface.co/datasets/starpilot-ai/umiSample
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Licencia de datos (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Repositorio, papers y demos adicionales: no disponibles en la informacion proporcionada.
