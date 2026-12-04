# BSC-LT/SwitchXL-Think-OpenThinker3-7B

## Resumen

SwitchXL-Think-OpenThinker3-7B es un ajuste fino por supervisión (SFT) del modelo OpenThinker3-7B, desarrollado por el grupo BSC-LT del Barcelona Supercomputing Center. Su propuesta central es convertir el idioma de la traza de razonamiento (chain of thought) en un parametro controlable en tiempo de inferencia, independiente del idioma del prompt del usuario. Es decir, el modelo puede razonar en un idioma y responder en otro, sobre un conjunto de cinco lenguas: ingles, frances, aleman, italiano y espanol.

Tecnicamente se apoya en la arquitectura Qwen2 (transformer decoder-only de 7B parametros) heredada de OpenThinker3-7B. El control del idioma de razonamiento se implementa mediante una unica etiqueta de idioma (por ejemplo, la etiqueta spanish) insertada al inicio del bloque de pensamiento, seleccionable a traves del nuevo argumento `think_lang` de la plantilla de chat. El modelo se entreno sobre el dataset SwitchXL-Think, derivado del corpus paralelo ReasonXL, con aproximadamente 99K ejemplos que cubren las 25 combinaciones posibles de idioma de prompt por idioma de razonamiento.

Es relevante ahora como prueba de concepto de control linguistico en modelos razonadores: demuestra que la lengua del razonamiento puede separarse de la lengua de la respuesta sin reentrenar el modelo para cada par de idiomas. Los propios autores advierten que es un cold start solo-SFT cuyo rendimiento en tareas de benchmark es inferior al del modelo base, y que la recuperacion del rendimiento se espera en una fase posterior de RLVR multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7B (heredados de OpenThinker3-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; entrenamiento con longitud maxima de secuencia de 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, aleman, italiano y espanol (para prompt y razonamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 30,5 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Qwen2 de OpenThinker3-7B, un transformer decoder-only de 7B parametros. La innovacion no reside en la arquitectura sino en el mecanismo de control: la plantilla de chat incorpora el argumento `think_lang`, que inyecta una etiqueta de idioma al inicio del bloque de razonamiento. El modelo responde en el idioma del prompt del usuario mientras razona en el idioma solicitado. Con `think_lang` vacio se recupera el comportamiento de razonamiento en ingles del modelo base.

El entrenamiento consistio en un SFT de parametros completos en bfloat16 con NeMo-RL, ejecutado en el MareNostrum 5 del BSC (8 nodos con 4 GPU NVIDIA H100 de 64 GB cada uno). Se replico el esquema SFT de ReasonXL: empaquetado de secuencias (first-fit decreasing modificado), longitud maxima de secuencia de 16.384, tamano de lote global de 256, optimizador AdamW, 2 epocas, tasa de aprendizaje maxima de 8e-5 con calentamiento lineal del 10% y decaimiento coseno hasta 8e-6, y recorte de gradiente de 1.0. El dataset SwitchXL-Think parte de unas 4.000 prompts unicas muestreadas del corpus paralelo ReasonXL, expandidas a las 25 combinaciones de idioma (aproximadamente 99K ejemplos, con un 1% reservado para validacion). No se aplico RLHF ni DPO en esta version.

## Capacidades

- Generacion de texto con razonamiento explicito en formato chain of thought.
- Control independiente del idioma de razonamiento y del idioma del prompt sobre cinco lenguas (ingles, frances, aleman, italiano, espanol).
- Razonamiento matematico y resolucion de problemas paso a paso (heredado de OpenThinker3-7B).
- Generacion de codigo y explicaciones tecnicas (capacidad del modelo base).
- Conversacion multi-turno mediante plantilla de chat.
- Seleccion del idioma de razonamiento en tiempo de inferencia mediante `think_lang`, sin reentrenamiento.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de OpenAI a traves de vLLM.
- Capacidades multilingues limitadas a los cinco idiomas de entrenamiento.

## Casos de uso

- Investigacion sobre control linguistico en modelos razonadores: permite estudiar como afecta el idioma de la traza de razonamiento a la calidad de la respuesta final, manteniendo fijo el resto de factores.
- Experimentos de evaluacion multilingue: al poder fijar el idioma de razonamiento y variar el del prompt de forma independiente, se pueden disenar ablaciones controladas sobre las 25 combinaciones disponibles.
- Prototipado de asistentes para usuarios hispanohablantes: razonamiento en espanol con respuesta en el idioma del usuario, util para validar interfaces antes de desplegar un modelo de produccion.
- Generacion de datos sinteticos de razonamiento en varios idiomas: el modelo puede producir trazas de pensamiento en frances, aleman, italiano o espanol para alimentar pipelines de destilacion o aumento de datos.
- Demostraciones y formacion: la capacidad de alternar el idioma del razonamiento facilita explicar el funcionamiento interno de un modelo razonador a audiencias no tecnicas.
- Base para una futura fase de RLVR multilingue: sirve como cold start sobre el que aplicar refuerzo para recuperar el rendimiento de tareas del modelo original, segun la hoja de ruta de los autores.
- Integracion en servicios con vLLM: el despliegue mediante `vllm serve` y la seleccion de `think_lang` por peticion permiten ofrecer el control de idioma como parametro de API en un prototipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los autores indican explicitamente que el rendimiento en tareas de benchmark es inferior al del modelo base OpenThinker3-7B, al tratarse de un cold start solo-SFT, y que la evaluacion automatica del idioma emplea identificacion de idioma con fastText, que puede clasificar mal trazas cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 7B en bfloat16 se requieren aproximadamente 14 GB de pesos, mas memoria para el contexto y la cache KV, que crece con la longitud de secuencia (hasta 16.384 tokens en entrenamiento).
- GPU recomendadas: NVIDIA H100 de 64 GB (usadas en el entrenamiento, 8 nodos x 4 GPU); para inferencia, A100 o H100 son adecuadas para despliegues de produccion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16-24 GB de VRAM (por ejemplo, RTX 4090) usando cuantizacion, aunque no se publican recetas oficiales de cuantizacion.
- Opciones de despliegue: transformers (con `chat_template_kwargs`), vLLM (`vllm serve`), text-generation-inference y endpoints compatibles con la API de OpenAI. No se documenta soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multilingue controlable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwitchXL-Think-OpenThinker3-7B | 7B | no disponible (entrenado a 16.384) | Si, 5 idiomas con `think_lang` | Apache 2.0 | Hugging Face (BSC-LT) |
| OpenThinker3-7B (modelo base) | 7B | no disponible | No (razonamiento en ingles) | no disponible en la informacion | Hugging Face (open-thoughts) |
| Alternativas de razonamiento de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con su modelo base OpenThinker3-7B: comparten arquitectura y tamano, pero SwitchXL-Think anade el control del idioma de razonamiento a costa de un rendimiento de tareas inferior en esta version de prueba de concepto. No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un cold start solo-SFT: el rendimiento en tareas de benchmark es inferior al del modelo base OpenThinker3-7B, segun los propios autores.
- El control del idioma de razonamiento solo funciona para los cinco idiomas de entrenamiento (ingles, frances, aleman, italiano y espanol).
- La evaluacion automatica del idioma usa fastText, que puede clasificar mal trazas cortas, lo que afecta a la fiabilidad de las metricas de control linguistico.
- Riesgo de alucinacion inherente a los modelos de 7B y acentuado por el caracter de prueba de concepto.
- El valor por defecto de `think_lang` es espanol; si no se especifica, el modelo razona en espanol, lo que puede sorprender en integraciones que esperen el comportamiento del modelo base.
- No esta pensado para produccion: los autores lo publican como demostracion de que el idioma de la traza de razonamiento puede conmutarse en inferencia.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias de calidad para tareas reales en esta version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B
- Modelo base OpenThinker3-7B: https://huggingface.co/open-thoughts/OpenThinker3-7B
- Paper del corpus ReasonXL: https://arxiv.org/abs/2604.12378
- Dataset de entrenamiento ReasonXL-SFT: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Video demo: https://www.youtube.com/watch?v=Xq_4ygKTlvU
- Documentacion de vLLM: https://docs.vllm.ai/
