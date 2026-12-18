# hayeonkim/MOSAR

## Resumen

MOSAR es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para robotica, derivado de π0.5 DROID (acciones en posicion articular) y publicado por el usuario hayeonkim. Sobre esa base, el autor aplica un post-entrenamiento de 15 iteraciones con MOSAR (Multi-student On-policy Self-distillation with Alternating Reinforcement learning) sobre cuatro tareas de RoboLab: Sauce, Mustard, RaisinBox y BowlStacking. El resultado es una mejora sustancial de la tasa de exito frente a π0.5, tanto en los prompts de entrenamiento como en parafraseos no vistos.

El checkpoint tiene 3.616.757.520 parametros (unos 3,6 mil millones), ocupa 7,5 GB en el repositorio y se distribuye en safetensors con los adaptadores LoRA fusionados y la cabeza de valor de RL eliminada. La arquitectura subyacente es PI0Pytorch, construida sobre PaliGemma, y se sirve mediante openpi con la configuracion `pi05_droid_jointpos`. Su relevancia radica en que demuestra que el auto-destilado on-policy combinado con RL alternante mejora de forma medible la generalizacion a instrucciones parafraseadas en tareas de manipulacion robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PI0Pytorch (vision-lenguaje-accion, base PaliGemma) con adaptadores LoRA fusionados |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (Gemma Terms of Use + licencia de openpi) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

MOSAR parte de π0.5 DROID, un modelo de vision-lenguaje-accion que procesa observaciones visuales e instrucciones en lenguaje natural y emite acciones en posicion articular. Sobre ese checkpoint se realiza un post-entrenamiento de 15 iteraciones con MOSAR (Multi-student On-policy Self-distillation with Alternating Reinforcement learning) en cuatro tareas de RoboLab. El checkpoint publicado tiene los adaptadores LoRA fusionados en los pesos y la cabeza de valor de RL eliminada, de modo que la inferencia se realiza con el modelo base de openpi.

El repositorio incluye las estadisticas de normalizacion de DROID (`assets/droid/norm_stats.json` y `droid/norm_stats.json`), sin cambios respecto al modelo base, y un `config.json` con la dimension de accion, el horizonte de acciones y el nombre de la configuracion de openpi. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el esquema exacto de recompensa del RL.

## Capacidades

- Generacion de acciones roboticas en posicion articular a partir de observaciones visuales e instrucciones en lenguaje natural.
- Manipulacion de objetos en tareas de RoboLab: Sauce, Mustard, RaisinBox y BowlStacking.
- Generalizacion a instrucciones parafraseadas no vistas (25 parafraseos retenidos por tarea).
- Aprendizaje por refuerzo y auto-destilado on-policy como parte del proceso de post-entrenamiento.
- Servido como politica remota mediante el servidor de openpi (`scripts/serve_policy.py`).
- Evaluacion reproducible en RoboLab con `scripts/eval.sh` en modos `trained` y `unseen`.
- Soporte de tool calling, agentes multi-paso, vision general, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en manipulacion robotica: el checkpoint sirve como referencia para reproducir la Tabla 1 del paper de MOSAR en RoboLab, ejecutando `scripts/eval.sh checkpoints/MOSAR trained` o `unseen`.
- Servido de politica en un bucle de control real: se levanta con `uv run scripts/serve_policy.py --port 8000 policy:checkpoint --policy.config=pi05_droid_jointpos --policy.dir=../checkpoints/MOSAR` y se consulta desde un cliente de control a traves del puerto 8000.
- Estudio de generalizacion a parafraseos: el checkpoint permite comparar directamente el rendimiento en los 10 prompts de entrenamiento frente a los 25 parafraseos retenidos por tarea, lo que resulta util para medir robustez linguistica en instrucciones roboticas.
- Punto de partida para nuevos post-entrenamientos: al estar fusionados los LoRA y eliminada la cabeza de valor, se puede usar como base limpia para aplicar MOSAR u otro esquema de RL sobre tareas adicionales.
- Integracion en pipelines de simulacion RoboLab: las tareas Sauce, Mustard, RaisinBox y BowlStacking estan soportadas de serie, lo que facilita comparaciones controladas con π0.5 y otros checkpoints.
- Analisis de ablaciones de RL: el checkpoint corresponde a 15 iteraciones de MOSAR; sirve como referencia para estudiar el efecto del numero de iteraciones y del auto-destilado on-policy frente a π0.5 sin post-entrenamiento.

## Benchmarks y rendimiento

Tasa de exito en RoboLab (%, mayor es mejor). Cada celda es Entrenado / No visto (25 parafraseos retenidos por tarea).

| Modelo | Sauce | Mustard | RaisinBox | BowlStacking | Media |
|---|---|---|---|---|---|
| π0.5 | 55,1 / 42,9 | 49,4 / 41,0 | 34,6 / 34,0 | 12,5 / 11,0 | 37,9 / 32,2 |
| MOSAR (este checkpoint) | 75,0 / 78,0 | 54,4 / 62,0 | 46,2 / 54,1 | 36,2 / 33,0 | 53,0 / 56,8 |

La mejora media es de +15,1 puntos en prompts entrenados y de +24,6 puntos en parafraseos no vistos. En Sauce, el rendimiento en no visto (78,0) supera al de entrenado (75,0), lo que sugiere que el modelo no esta sobreajustado a las instrucciones literales de entrenamiento.

## Requisitos de hardware

- Parametros: 3.616.757.520, lo que implica aproximadamente 7,2 GB en fp16/bf16 solo para pesos, mas memoria para activaciones y vision.
- Tamano del repositorio: 7,5 GB, coherente con pesos en precision de 16 bits.
- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos, se situaria en torno a 8-12 GB en bf16 segun el lote y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encajaria en GPUs de gama alta de consumo (por ejemplo, RTX 4090 de 24 GB) y en GPUs de centro de datos (A100, H100).
- Opciones de despliegue: openpi (`scripts/serve_policy.py`), con configuracion `pi05_droid_jointpos`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RoboLab (media entrenado / no visto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSAR (este checkpoint) | 3.616.757.520 | no disponible | 53,0 / 56,8 | other (Gemma + openpi) | Hugging Face, safetensors |
| π0.5 DROID | no disponible | no disponible | 37,9 / 32,2 | Gemma + openpi | openpi |
| Otros VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos numericos en la informacion disponible es frente a π0.5 DROID, del que deriva. No se aportan datos de otros modelos VLA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; al ser un modelo de accion, el fallo se manifiesta como ejecucion incorrecta de la tarea mas que como texto inventado.
- Limitaciones de contexto o idioma: no se especifican; el modelo se evalua con instrucciones en ingles de RoboLab.
- Restricciones de licencia: los pesos derivan de π0.5 (openpi), que a su vez se basa en PaliGemma. El uso esta sujeto a los Gemma Terms of Use y a la licencia de openpi, por lo que hay que revisar ambas antes de cualquier uso comercial.
- Caveat de despliegue: el checkpoint no es autonomo; requiere el directorio `openpi/` del repositorio MOSAR, que anade la configuracion `pi05_droid_jointpos`.
- Caveat de evaluacion: los resultados solo cubren cuatro tareas de RoboLab; no hay evidencia de generalizacion a otros entornos o robots.
- El checkpoint corresponde a 15 iteraciones de MOSAR; no se documentan curvas de rendimiento por iteracion ni ablaciones en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hayeonkim/MOSAR
- Repositorio de codigo: https://github.com/janeyeon/MOSAR
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- openpi (proyecto base de π0.5): no se proporciona enlace directo en la informacion disponible.
