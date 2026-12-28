# ipplab/WAM-vs-VLA

## Resumen

WAM-vs-VLA es una coleccion de politicas de manipulacion robotica desarrollada por el laboratorio iPPLab (autores: Ying Wu, Boxuan Dong, Heshuai Li y colaboradores) para comparar de forma controlada dos paradigmas: los world-action models (WAM), que aprenden a predecir video futuro ademas de acciones, y los vision-language-action models (VLA), que predicen acciones a partir de caracteristicas multimodales. El paquete contiene dos familias de checkpoints emparejadas con el mismo diseno de "action expert" de 638M de parametros: **W-WAM Standard**, construido sobre el backbone Wan2.2-TI2V-5B, y **Q-VLA M30**, construido sobre Qwen3-VL-8B-Instruct y que lee caracteristicas de las capas 4 a 33.

La comparacion se realizo en 114 tareas simuladas (LIBERO, LIBERO-Plus, LIBERO-Pro, RoboTwin 2.0 y RoboCasa 100/200), donde W-WAM gano 62, empato 20 y perdio 32. La conclusion principal es que la prediccion de video futuro aporta una ventaja consistente: en las seis ablaciones de video realizadas, W-WAM queda por detras de Q-VLA al eliminar el coentrenamiento con video. Cada familia incluye cinco conjuntos de pesos (libero, robotwin, rc100, plus51 y rc200), con tamanos por checkpoint de 8,19-8,21 GiB para W-WAM y 12,82-12,83 GiB para Q-VLA.

Es relevante ahora porque ofrece artefactos reproducibles y pesos completos en formato JAX/Flax/Orbax para un debate tecnico abierto en robotica aprendida: si un modelo que predice el futuro visual supera a un VLA puro cuando el resto de condiciones (datos, arquitectura del experto de accion y calendario de entrenamiento) estan igualadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos politicas emparejadas con action expert de 638M de parametros: W-WAM sobre backbone de difusion video Wan2.2-TI2V-5B (flow matching) y Q-VLA sobre backbone VLM Qwen3-VL-8B-Instruct (lectura de capas 4-33) |
| Parametros totales | No disponible de forma explicita; 638M de parametros en el action expert compartido. Los checkpoints W-WAM ocupan 8,19-8,21 GiB y los Q-VLA 12,82-12,83 GiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos JAX/Orbax sin cuantizacion documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Flax/Orbax (libreria JAX); descarga por carpetas de checkpoint via `hf download` |

## Arquitectura y entrenamiento

El diseno experimental empareja dos backbones preentrenados con el mismo modulo de accion de 638M de parametros y los entrena de forma independiente sobre demostraciones y calendarios equivalentes. **W-WAM Standard** parte de Wan2.2-TI2V-5B y aprende conjuntamente a predecir acciones y video futuro mediante flow matching; en inferencia, el action expert consume la observacion actual sin generar el video, de modo que el coste de generacion no se paga en el despliegue. **Q-VLA M30** parte de Qwen3-VL-8B-Instruct, extrae caracteristicas multimodales de las capas 4 a 33 y aprende solo la prediccion de acciones. La ablacion clave es el coentrenamiento con video: al eliminarlo, W-WAM pierde frente a Q-VLA en las seis variantes probadas, lo que aisla la prediccion futura como fuente de la ganancia.

Los datos de entrenamiento provienen de entornos simulados. Cada conjunto de pesos se corresponde con un pool concreto: LIBERO (10 epocas, paso final 21.700), RoboTwin 2.0 (5 epocas, 29.365 pasos), RoboCasa 100 (10 epocas, 50.850 pasos), LIBERO +51 (10 epocas, 48.380 pasos, que anade 17 demostraciones por tarea de tres grupos: entorno, pose de camara y ruido de sensor) y RoboCasa 200 (5 epocas, 52.220 pasos, que combina unas 50 demostraciones humanas por tarea con 50 o 150 demostraciones generadas). La evaluacion de RoboTwin comparte pesos entre variantes Clean y Randomized y filtra semillas por tarea hasta completar 100 ensayos validos. No se documenta el numero total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de acciones para manipulacion robotica en espacios de accion de robot, como politica de control.
- Prediccion de video futuro (W-WAM), usada como senal auxiliar de coentrenamiento y ablacionada en inferencia.
- Comprension multimodal de la observacion robotica en Q-VLA mediante caracteristicas de un VLM de 8B (capas 4 a 33).
- Flow matching como objetivo de modelado generativo para la accion.
- Evaluacion en simulacion multi-entorno: LIBERO, LIBERO-Plus, LIBERO-Pro, RoboTwin 2.0 y RoboCasa.
- Capacidad de escala de datos mediante demostraciones humanas y generadas (protocolo RoboCasa 100 y 200).
- Soporte de tool calling: no disponible (el paquete es una politica robotica, no un asistente de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no (solo ingles en metadatos).

## Casos de uso

- Evaluacion comparativa de paradigmas en robotica: el paquete sirve para reproducir el experimento controlado WAM frente a VLA con pesos identicos en diseno de action expert, util para investigadores que quieran validar si el coentrenamiento con video mejora su propio backbone.
- Manipulacion de laboratorio en LIBERO: el checkpoint `libero-w-wam-standard-e10` o `libero-q-vla-m30-e10` permite ejecutar politicas entrenadas a 10 epocas sobre las tareas estandar de LIBERO, LIBERO-Plus y LIBERO-Pro, indicado para reproducir el conjunto principal del paper.
- Manipulacion bi-manual en RoboTwin 2.0: los checkpoints `robotwin-*` comparten pesos entre Clean y Randomized, lo que permite evaluar robustez frente a aleatorizacion con un unico artefacto y sin reentrenamiento.
- Aprendizaje a partir de demostraciones humanas y generadas en RoboCasa: los pools rc100 y rc200 permiten estudiar el efecto de escala de datos generados (50 frente a 150 demostraciones sinteticas por tarea) con el protocolo Kitchen-24 de objetos no vistos.
- Estudio de robustez de politicas VLA: Q-VLA M30, con backbone Qwen3-VL-8B, es adecuado para analizar que capas intermedias (4-33) aportan mas senal para la accion y para comparar contra W-WAM en las mismas tareas.
- Linea base para investigacion de world models en robotica: las seis ablaciones de video documentadas en el repositorio permiten usar W-WAM como linea base cuantitativa (62 victorias, 20 empates, 32 derrotas en 114 tareas) al proponer nuevas variantes.
- Desarrollo de pipelines de evaluacion reproducible: el driver de simulacion con filtrado de semillas y los ficheros JSONL reanudables sirven como plantilla para infraestructura de evaluacion en laboratorio.

## Benchmarks y rendimiento

| Metrica | W-WAM Standard | Q-VLA M30 |
|---|---|---|
| Tareas ganadas en 114 tareas simuladas | 62 | 32 (20 empates) |
| Ablaciones de video | Cae por detras de Q-VLA en las 6 ablaciones sin coentrenamiento de video | 6-0 frente a W-WAM sin video |
| Resultados por tarea (LIBERO, RoboTwin, RoboCasa 100/200, +51) | No disponibles en la informacion proporcionada | No disponibles en la informacion proporcionada |

No se han publicado resultados de benchmarks numericos por tarea (tasas de exito, MMLU, HumanEval u otros) en la informacion disponible; los datos del paper enlazado en el repositorio pueden incluirlos.

## Requisitos de hardware

- VRAM estimada: los checkpoints pesan 8,19-8,21 GiB (W-WAM Standard) y 12,82-12,83 GiB (Q-VLA M30), excluyendo ficheros compartidos. En carga completa en precision nativa (JAX/Orbax, sin cuantizacion documentada) se espera un consumo de memoria superior al tamano de disco.
- GPU recomendadas: no disponibles de forma explicita; el entorno documentado contempla CPU y GPU NVIDIA con CUDA 13.
- Cabe en GPU de consumo: no confirmado; el tamano de los checkpoints (8-13 GiB) sugiere que las variantes W-WAM pueden ser ajustadas en GPUs de 24 GB en precision nativa, pero no hay confirmacion del autor.
- Opciones de despliegue: entorno Python 3.12 con `uv` y grupo `cuda13` para GPU NVIDIA; inferencia en CPU segun el ejemplo del README; descarga por conjuntos con `hf download`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles. W-WAM no genera video en inferencia, lo que reduce el coste respecto a la generacion completa.

## Comparativa con modelos similares

| Modelo | Backbone | Action expert | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| W-WAM Standard (este paquete) | Wan2.2-TI2V-5B | 638M parametros, con coentrenamiento de video | No disponible | No disponible | Hugging Face, 8,19-8,21 GiB por checkpoint |
| Q-VLA M30 (este paquete) | Qwen3-VL-8B-Instruct | 638M parametros, solo acciones | No disponible | No disponible | Hugging Face, 12,82-12,83 GiB por checkpoint |
| Alternativas de VLA del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico par comparable documentado es el que forma el propio repositorio; no se han listado en la informacion disponible otras politicas VLA o WAM de referencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los pesos; hay que consultar al autor antes de cualquier despliegue en produccion.
- Evaluacion exclusivamente en simulacion: los resultados provienen de LIBERO, RoboTwin 2.0 y RoboCasa; no hay evidencia de transferencia a robot real.
- Idiomas: los metadatos declaran solo ingles; cualquier prompt o instruccion en otro idioma no esta soportado.
- Riesgo de sobreajuste a los pools de entrenamiento: cada checkpoint esta asociado a un conjunto de datos concreto (libero, robotwin, rc100, plus51, rc200) y no se debe asumir generalizacion cruzada.
- El repositorio pesa 112,9 GB; el README advierte de descargar solo la carpeta necesaria mediante `--include` para evitar descargas completas.
- Requisitos de entorno estrictos: revision fijada (119d5cbe...), Linux x86-64, Python 3.12 y `uv`; el driver de simulacion necesita gestionar semillas y conservar ambos JSONL para reanudar evaluaciones interrumpidas.
- El diseno experimental es una comparacion controlada, no un modelo instruccional: no soporta tool calling, agentes ni generacion de texto abierta.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la politica puede producir trayectorias no validas ante observaciones fuera de distribucion; no hay datos publicados de robustez fuera de simulacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipplab/WAM-vs-VLA
- Paper: https://arxiv.org/abs/2612.41454
- Repositorio de codigo: https://github.com/iPPLab/WAM-vs-VLA
- Resultados y ablaciones: https://github.com/iPPLab/WAM-vs-VLA#results
- Documentacion de datos: https://github.com/iPPLab/WAM-vs-VLA/blob/119d5cbebf911f9fe488a1d17c1d52aeca0673cf/docs/data.md#training-pools
- Driver de evaluacion RoboTwin: https://github.com/iPPLab/WAM-vs-VLA/blob/119d5cbebf911f9fe488a1d17c1d52aeca0673cf/simulation/README.md#robotwin
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Backbone Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
