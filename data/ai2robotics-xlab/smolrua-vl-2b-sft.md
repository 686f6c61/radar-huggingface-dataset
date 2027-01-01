# AI2Robotics-XLab/SmolRUA-VL-2B-SFT

## Resumen

SmolRUA-VL-2B-SFT es un ajuste fino supervisado (SFT) del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por AI2Robotics-XLab y orientado a tareas de robotica, en concreto al benchmark LIBERO. El checkpoint corresponde al paso 85.157 de entrenamiento e incluye los pesos ajustados junto con los ficheros de modelo, tokenizador y procesador necesarios para su carga. Su arquitectura es la del modelo base, identificada en los metadatos del Hub como `lfm3_vl`, con 1.918.181.888 parametros totales (aproximadamente 1,9 mil millones) y un tamano de repositorio de 3,9 GB en formato safetensors.

El modelo es relevante porque demuestra que un modelo de vision-lenguaje de menos de 2.000 millones de parametros puede alcanzar un 89,55 % de exito en el benchmark estandar LIBERO tras un ajuste fino supervisado, lo que lo situa en el rango de modelos ligeros desplegables en hardware de consumo para politicas de manipulacion robotica. La model card reporta una puntuacion de 1.791/2.000 en la evaluacion estandar de LIBERO, con una advertencia importante: el manifiesto de entrenamiento incluye 1.774 de los 2.000 estados iniciales de evaluacion, por lo que existe solapamiento entre entrenamiento y evaluacion que conviene tener en cuenta al interpretar el resultado.

La licencia es la LFM Open License v1.0 (etiquetada como `other` en el Hub), heredada del modelo base de Liquid AI, con terminos propios de redistribucion y uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3_vl` (modelo de vision-lenguaje del modelo base LiquidAI/LFM3-VL-2B); detalles internos no disponibles |
| Parametros totales | 1.918.181.888 (aproximadamente 1,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un modelo multimodal de vision-lenguaje de aproximadamente 1,9 mil millones de parametros. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de bloque, mecanismo de atencion, codificador visual ni configuracion de capas), por lo que no es posible describirla con rigor. El checkpoint publicado requiere codigo personalizado (`custom_code`) para su carga, lo que implica que la implementacion de la arquitectura no esta incluida en librerias estandar y debe resolverse con `trust_remote_code=True` o con el codigo del repositorio.

El entrenamiento consistio en un ajuste fino supervisado sobre el modelo base, llevado hasta el paso 85.157. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El dominio de ajuste es robotica, concretamente el benchmark LIBERO, y la evaluacion se realizo con el arnes descrito en el dataset de rollouts asociado, repartiendo las 2.000 muestras de evaluacion entre dos maquinas que ejecutaban el mismo checkpoint final y el mismo protocolo.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de vision y lenguaje, heredadas del modelo base LFM3-VL-2B.
- Interpretacion de observaciones visuales para la toma de decisiones en entornos de manipulacion robotica (benchmark LIBERO).
- Ejecucion de politicas de accion en tareas de robotica evaluadas con el arnes de LIBERO.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no estan documentados).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de politicas de manipulacion en LIBERO: el modelo esta ajustado especificamente para este benchmark y reporta 1.791/2.000 (89,55 %) en la evaluacion estandar, por lo que es adecuado como linea base reproducible en experimentos de robotica.
- Investigacion en modelos de vision-lenguaje ligeros para robotica: con aproximadamente 1,9 B de parametros y 3,9 GB de pesos, sirve como punto de partida para estudiar el efecto del SFT en modelos pequenos antes de escalar a modelos mayores.
- Prototipado de politicas de accion en entornos simulados: el checkpoint puede cargarse en el arnes de evaluacion descrito en el dataset de rollouts para reproducir los resultados publicados y comparar variantes de entrenamiento.
- Ajuste fino adicional sobre tareas roboticas propias: al ser un checkpoint SFT completo con tokenizador y procesador incluidos, puede reutilizarse como inicializacion para nuevos ajustes en dominios de manipulacion relacionados.
- Comparacion de estrategias de evaluacion: dado el solapamiento documentado entre el manifiesto de entrenamiento y los estados iniciales de evaluacion, el modelo es util como caso de estudio sobre fuga de datos en benchmarks de robotica.
- Despliegue en hardware de consumo para inferencia experimental: el tamano de pesos (3,9 GB) permite cargar el modelo en GPUs de gama alta para consumo con cuantizacion o en FP16/BF16 segun memoria disponible, aunque no se documentan recetas de cuantizacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LIBERO estandar | 1.791/2.000 (89,55 %) | Evaluacion con el arnes descrito en el dataset de rollouts; repartida entre dos maquinas con el mismo checkpoint y protocolo |
| Solapamiento entrenamiento/evaluacion | 1.774 de 2.000 estados iniciales de evaluacion incluidos en el manifiesto de entrenamiento | Caveat reportado por el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,9 GB en BF16/FP16 para los pesos; el pico real dependera de la longitud de contexto y de las activaciones, no documentadas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPUs de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) y con GPUs de datacenter (A100, H100) para evaluacion a mayor escala.
- Cabe en GPU de consumo: si, por tamano de pesos, en GPUs con al menos 8-12 GB de VRAM en BF16/FP16 (estimacion basada en el tamano del checkpoint; no confirmada por el autor).
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` por el uso de `custom_code`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolRUA-VL-2B-SFT | 1,9 B | no disponible | 89,55 % en LIBERO estandar | LFM Open License v1.0 | Hugging Face (AI2Robotics-XLab) |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Alternativas de robotica de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base LiquidAI/LFM3-VL-2B, del que este checkpoint es un ajuste fino; no se han encontrado en la informacion proporcionada otros modelos comparables con datos de rendimiento en LIBERO.

## Limitaciones y advertencias

- Solapamiento entre entrenamiento y evaluacion: el manifiesto de entrenamiento incluye 1.774 de los 2.000 estados iniciales de evaluacion, por lo que el 89,55 % en LIBERO no puede interpretarse como rendimiento en datos no vistos.
- Evaluacion repartida entre dos maquinas: los resultados se obtuvieron con el mismo checkpoint y protocolo en dos maquinas, pero no se documenta verificacion de reproducibilidad independiente.
- Requiere codigo personalizado (`custom_code`): la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de usarlo en produccion.
- Licencia restrictiva: la LFM Open License v1.0 impone terminos de redistribucion y uso que deben revisarse; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Idiomas no documentados: no hay informacion sobre el soporte multilingue del modelo.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita el diseno de aplicaciones con entradas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion ni de sesgos para este checkpoint.
- Dominio muy especifico: el ajuste esta orientado a LIBERO y robotica; el rendimiento fuera de ese dominio no esta caracterizado.
- Sin cuantizaciones publicadas: no se ofrecen variantes GGUF ni cuantizadas, lo que complica el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI2Robotics-XLab/SmolRUA-VL-2B-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset de rollouts: https://huggingface.co/datasets/OpenPhysLab/SmolRUA-VL-2B-SFT-LIBERO
- Licencia: fichero LICENSE incluido en el repositorio del modelo (LFM Open License v1.0)
