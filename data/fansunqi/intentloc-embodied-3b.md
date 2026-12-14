# fansunqi/IntentLoc-Embodied-3B

## Resumen

IntentLoc-Embodied-3B es un modelo de vision-lenguaje especializado en *referring-expression pointing* sobre imagenes naturales: recibe una imagen y una expresion en lenguaje natural ("pass me the glue stick") y devuelve un punto normalizado sobre el objeto referido. Lo desarrolla el autor independiente fansunqi como variante para imagenes naturales del modelo IntentLoc-GUI-7B, dentro del trabajo *IntentLoc: Reframing GUI Grounding as Intent-Level Object Detection*, actualmente en revision.

La arquitectura parte del backbone Qwen2.5-VL-3B-Instruct (3.905.208.334 parametros) y le anade una cabeza detectora compuesta por fusion visual dual con gating, un encoder de 3 capas y un decoder con Crosshair Attention de 3 capas y 8 cabezas de atencion, rematado por un modulo Direct Cross-Attention Readout (DCAR) que convierte los logits de atencion cruzada en una distribucion sobre parches cuya centroide es la prediccion final. El modelo se entrena en dos etapas sobre el split de entrenamiento de RoboRefIt (35.000 expresiones de referencia en escenas interiores desordenadas) y alcanza un 88,40 % de point-in-region accuracy en RoboRefIt 2K, superando a Embodied-R1 (85,58 %) y a Qwen2.5-VL-3B zero-shot (74,90 %).

Su relevancia es concreta: propone reformular el grounding como deteccion de objetos a nivel de intencion en lugar de generacion de coordenadas, y demuestra que una cabeza ligera sobre un VLM de 3B puede superar a baselines mas grandes en una tarea de localizacion fina para robotica de mesa. La licencia es solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen2.5-VL-3B-Instruct + cabeza detectora (fusion dual con gating, encoder de 3 capas, decoder Crosshair Attention de 3 capas con 8 cabezas, DCAR) |
| Parametros totales | 3.905.208.334 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone; `max_pixels` de 1.605.632 para entrada visual) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | other (pesos solo para investigacion; el codigo es MIT; hereda terminos de Qwen2.5-VL-3B-Instruct) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene el transformer del VLM Qwen2.5-VL-3B-Instruct congelado en la primera etapa y anade un mecanismo de *placeholder token*: se insertan los tokens especiales `<|pointer_start|>`, `<|pointer_pad|>` y `<|pointer_end|>` en el prompt, y el estado oculto de la ultima capa del token de relleno se convierte en una *query* semantica a nivel de intencion. Esa query interactua con las caracteristicas visuales mediante una fusion dual con gating, pasa por un encoder de 3 capas y un decoder de Crosshair Attention de 3 capas que enfoca progresivamente el objetivo, y finalmente el modulo DCAR transforma los logits de atencion cruzada en una distribucion sobre parches cuyo centroide es el punto predicho. La inferencia es un unico forward pass; no se usa `generate()`.

El entrenamiento se realizo en dos etapas sobre 2x NVIDIA H20 con DeepSpeed ZeRO-3, sobre el split de entrenamiento de RoboRefIt (35.000 expresiones de referencia en escenas interiores). La etapa 1 (warm start) entrena solo la cabeza IntentLoc y los embeddings de los nuevos tokens con el VLM congelado: 2.188 pasos, learning rate 5e-5 con coseno y 3 % de warmup, perdida patch KL + 0,1 x crosshair. La etapa 2 (SFT conjunta) entrena todos los parametros: 2.188 pasos, learning rates de 5e-6 para el backbone, 1e-6 para la cabeza y 5e-5 para los modulos crosshair, con decaimiento lineal y 10 % de warmup, y perdida 1,0 x LM + 0,5 x patch + 0,1 x crosshair. El objetivo de entrenamiento es una gaussiana isotropa con sigma de 1,5 parches centrada en el punto anotado, en lugar de la distribucion uniforme sobre caja usada en la variante GUI; segun la model card, con el objetivo uniforme la misma receta solo alcanza un 71,4 % en RoboRefIt.

## Capacidades

- Localizacion de objetos por expresion de referencia en imagenes naturales: devuelve un punto normalizado (0,0 en la esquina superior izquierda) sobre el objeto referido.
- Grounding visual a nivel de intencion: interpreta frases de accion ("pass me the glue stick") como consultas semanticas, no solo como descripciones de categoria.
- Deteccion de objetos orientada a robotica de mesa: 66 categorias de objetos en escenas interiores desordenadas (RoboRefIt).
- Inferencia en un unico forward pass mediante la funcion `locate()`, sin generacion autoregresiva.
- Procesamiento de imagenes a resolucion nativa, limitado por `max_pixels` = 1.605.632.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No soporta vision mas alla del grounding puntual: no describe la imagen ni responde preguntas sobre ella.
- Capacidades multilingues limitadas al ingles.
- No soporta enumeracion ni conteo de instancias.

## Casos de uso

- Manipulacion robotica guiada por lenguaje: dado un frame de camara y una orden como "coge el pegamento", el modelo devuelve el punto en pixeles que un brazo robotico puede usar como objetivo de agarre; es su caso de uso principal y para el que fue entrenado sobre RoboRefIt.
- Asistencia a personas con movilidad reducida: un sistema de ayuda domestica puede recibir una peticion verbal y senalar el objeto correspondiente en la vista de camara para que un operador o un manipulador actue.
- Anotacion y verificacion de datasets de grounding: el modelo puede preetiquetar puntos sobre objetos en imagenes de interiores para acelerar el etiquetado humano, con revision posterior dado que siempre devuelve una prediccion.
- Evaluacion de pipelines de percepcion: sirve como referencia de point-in-region accuracy en escenas de mesa para comparar sistemas de grounding bajo el protocolo de Embodied-R1.
- Prototipado de interfaces de seleccion por voz: en una aplicacion de escritorio o movil, el usuario describe un objeto visible en una foto y el modelo calcula la coordenada para resaltarlo o seleccionarlo.
- Investigacion en embodied AI: como componente de localizacion en arquitecturas de agentes que necesitan convertir instrucciones en coordenadas de interaccion, sustituyendo a la generacion de coordenadas por texto.
- Automatizacion de tareas de inventario en entornos de laboratorio o cocina: localizar un objeto concreto sobre una superficie desordenada para guiar una camara o un escaner.

## Benchmarks y rendimiento

Point-in-region accuracy (%) en el split de test oficial RoboRefIt 2K, siguiendo el protocolo de Embodied-R1 (la prediccion es correcta si el punto cae dentro de la region objetivo):

| Modelo | RoboRefIt 2K |
|---|---:|
| Qwen2.5-VL-3B (zero-shot) | 74,90 |
| Embodied-SFT | 83,85 |
| Embodied-R1 | 85,58 |
| IntentLoc-Embodied-3B | 88,40 |

El checkpoint obtiene 1.768 aciertos sobre 2.000. Los valores de Qwen2.5-VL, Embodied-SFT y Embodied-R1 estan citados del paper de Embodied-R1. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8 GB solo para los pesos (3,9 mil millones de parametros), mas el coste de activaciones y del procesamiento visual a resolucion nativa; el repositorio ocupa 7,8 GB.
- Entrenado en 2x NVIDIA H20 con DeepSpeed ZeRO-3; no se documentan requisitos minimos de entrenamiento.
- Cabe en GPUs de consumo con al menos 12-16 GB de VRAM (por ejemplo RTX 4090, RTX 4080, RTX 3090) en bfloat16; en GPUs de 8 GB seria necesario cuantizar, aunque no se publican pesos cuantizados.
- GPUs de datacenter recomendadas para produccion: A100, H100 o H20, por el coste de atencion sobre imagenes de alta resolucion.
- Opciones de despliegue: la model card solo documenta la libreria `transformers` junto con el paquete `intentloc` del repositorio oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y `generate()` no esta soportado por esta clase de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | RoboRefIt 2K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntentLoc-Embodied-3B | 3,9 B | Referring-expression pointing en imagenes naturales | 88,40 | other (solo investigacion) | Pesos en Hugging Face, codigo MIT |
| Embodied-R1 | no disponible | Grounding y razonamiento encarnado | 85,58 | no disponible | no disponible |
| Embodied-SFT | no disponible | Grounding encarnado por SFT | 83,85 | no disponible | no disponible |
| Qwen2.5-VL-3B-Instruct (zero-shot) | 3,9 B | VLM generalista | 74,90 | licencia Qwen2.5-VL | Pesos en Hugging Face |

La comparativa se limita al benchmark publicado por el autor; no hay datos de otros benchmarks ni de modelos de grounding con los que contrastar parametros, contexto o latencia.

## Limitaciones y advertencias

- Grounding de un unico objeto por expresion: no puede enumerar ni contar instancias.
- Entrenado solo en escenas interiores de mesa (RoboRefIt, 66 categorias); imagenes de exterior, medicas o de documentos quedan fuera de distribucion.
- Siempre devuelve un punto: no puede abstenerse cuando la expresion no corresponde a ningun objeto de la imagen, lo que genera falsos positivos silenciosos.
- Los objetivos pequenos y muy ocluidos son el principal modo de fallo segun la model card.
- Solo soporta ingles.
- Licencia de pesos restringida a uso de investigacion; el uso comercial requiere revisar los terminos heredados de Qwen2.5-VL-3B-Instruct.
- El codigo se distribuye bajo MIT, pero los datos de entrenamiento y evaluacion (RoboRefIt) los redistribuyen sus autores originales, no este repositorio.
- No soporta `generate()`; la integracion debe hacerse a traves de la funcion `locate()` del paquete `intentloc`, lo que limita el uso con servidores de inferencia estandar.
- Las imagenes no deben redimensionarse previamente: la entrada va a resolucion nativa acotada por `max_pixels`.
- Riesgo de alucinacion de punto: al no poder abstenerse, en produccion conviene anadir un umbral de confianza externo basado en la distribucion de parches.
- El paper esta en revision y la informacion de citacion esta incompleta; no hay resultados de benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/IntentLoc-Embodied-3B
- Repositorio de codigo: https://github.com/fansunqi/IntentLoc
- Modelo hermano (GUI): https://huggingface.co/fansunqi/IntentLoc-GUI-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
