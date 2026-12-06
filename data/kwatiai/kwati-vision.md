# kwatiai/Kwati-Vision

## Resumen

Kwati-Vision es un adaptador LoRA de razonamiento espacial desarrollado por kwatiai sobre el modelo vision-lenguaje Qwen3-VL-2B-Instruct. Su proposito es mejorar la capacidad del modelo base para responder preguntas de relacion espacial entre objetos en una imagen (por ejemplo, si un objeto esta a la izquierda, encima o detras de otro), una tarea conocida como Visual Spatial Reasoning (VSR). El adaptador se entrena exclusivamente sobre el subconjunto VSR del dataset HuggingFaceM4/the_cauldron.

El modelo no es un modelo completo, sino un adaptador PEFT de aproximadamente 17,4 millones de parametros entrenables (un 0,81% del total del modelo base), lo que lo hace muy ligero: el repositorio ocupa unos 0,1 GB. Se distribuye con licencia Apache 2.0 y esta pensado para cargarse encima de Qwen3-VL-2B-Instruct mediante la libreria PEFT.

Su relevancia radica en que demuestra una mejora medible y acotada en una tarea concreta de percepcion espacial: pasa de un 77,02% de exactitud del modelo base a un 82,83% en un split de evaluacion reservado de 332 pares imagen-pregunta. Es un ejemplo de ajuste fino eficiente en parametros sobre un VLM pequeno (2B) ejecutable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje (Qwen3-VL-2B-Instruct) |
| Parametros totales | 17.432.576 parametros entrenables en el adaptador (0,8127% del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-2B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en FP32; el base se usa en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Kwati-Vision es un adaptador LoRA (r=16, lora_alpha=32, lora_dropout=0.05) aplicado sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo Qwen3-VL-2B-Instruct. El modelo base es un transformer vision-lenguaje de 2B parametros; el adaptador anade 17.432.576 parametros entrenables, manteniendo congelados los pesos del base en FP16 y entrenando la LoRA en FP32.

El entrenamiento se realizo sobre el subconjunto VSR del dataset HuggingFaceM4/the_cauldron, con un split deterministico a nivel de imagen (semilla 42, 90/10): 3.022 pares de entrenamiento y 332 pares de evaluacion no vistos. Se ejecuto 1 epoca (189 pasos de optimizador) con batch efectivo de 16 (micro_batch=2, grad_accum=8), scheduler coseno con LR pico de 1e-4 y 10% de warmup, alcanzando una perdida media final de 0,0853. Todo el entrenamiento cupo en una unica NVIDIA Tesla T4 con un pico de 10,07 GB de VRAM. El presupuesto de resolucion de vision se fijo en min_pixels = 256*32*32 y max_pixels = 512*32*32. No se documenta uso de RLHF ni DPO.

## Capacidades

- Razonamiento espacial visual: responde preguntas de relacion espacial entre objetos (izquierda/derecha, encima/debajo, delante/detras, dentro/fuera) en imagenes.
- Comprension vision-lenguaje general: hereda las capacidades del modelo base Qwen3-VL-2B-Instruct para describir y responder sobre imagenes.
- Respuestas de tipo si/no y respuesta corta: el ejemplo de uso emplea decodificacion determinista (do_sample=False) con max_new_tokens=32, orientada a respuestas concisas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (thinking mode, audio): no documentadas.

## Casos de uso

- Respuesta a preguntas espaciales sobre imagenes: dado un par imagen-pregunta como "¿esta la taza a la izquierda del portatil?", el modelo devuelve una respuesta si/no. Es adecuado porque el adaptador esta especificamente ajustado sobre el subconjunto VSR para esta tarea.
- Anotacion y verificacion de relaciones espaciales en datasets: util para preetiquetar o validar relaciones de posicion entre objetos en corpus de vision, aprovechando la mejora de exactitud frente al base (82,83% frente a 77,02%).
- Asistencia a personas con discapacidad visual: descripcion de la disposicion relativa de objetos en una escena capturada, con respuestas cortas y deterministas.
- Control de calidad en entornos industriales o de almacen: comprobar si un objeto esta en la posicion esperada respecto a otro (por ejemplo, si una pieza esta sobre la bandeja) mediante preguntas espaciales acotadas.
- Robótica y navegacion asistida por vision: modulo ligero de verificacion de relaciones espaciales que se ejecuta en hardware modesto (el adaptador ocupa ~0,1 GB y el base es de 2B), apto para prototipos en GPU de gama media.
- Filtrado y enriquecimiento de catalogos de imagenes: clasificar imagenes segun la disposicion de objetos para busqueda o recomendacion, usando el modelo como clasificador binario de relaciones espaciales.
- Investigacion en eficiencia de ajuste fino: servir de referencia reproducible de un LoRA sobre un VLM pequeno, con configuracion y metricas documentadas para comparar tecnicas de PEFT.

## Benchmarks y rendimiento

Evaluacion sobre el split reservado a nivel de imagen (semilla 42, 90/10; 332 pares no vistos):

| Modelo | Exactitud VSR | Correctas / Total |
|---|---|---|
| Base VLM (Qwen3-VL-2B-Instruct) | 77,02% | No disponible |
| Kwati-Vision (LoRA r=16, alpha=32) | 82,83% | 275 / 332 |

La mejora absoluta es de 5,81 puntos porcentuales sobre el modelo base en esta tarea concreta. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-VL-2B-Instruct en FP16 requiere aproximadamente 4-5 GB para los pesos, mas memoria para activaciones y procesamiento de imagenes; el adaptador anade solo ~17,4 M de parametros (unos 0,1 GB en el repositorio). El entrenamiento se realizo con un pico de 10,07 GB en una Tesla T4.
- GPU recomendadas: NVIDIA Tesla T4 (validada para entrenamiento), asi como GPUs consumer con 8 GB o mas de VRAM para inferencia en FP16; GPUs de datacenter (A100, H100) no son necesarias para un modelo de 2B.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), aunque no se documentan pruebas especificas de inferencia por modelo de GPU.
- Opciones de despliegue: transformers con PEFT (patron documentado en la model card), y en general los frameworks compatibles con Qwen3-VL y PEFT; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VSR (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kwati-Vision (adaptador) | 17,4 M entrenables sobre base 2B | No disponible | 82,83% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible | 77,02% | No disponible en la informacion | Hugging Face |
| Otros adaptadores VSR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es frente a su modelo base. No se dispone de datos de otros adaptadores o modelos especializados en VSR en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: el adaptador esta ajustado unicamente sobre el subconjunto VSR de the_cauldron; su mejora esta acotada a tareas de relacion espacial y no se garantiza en otras tareas de vision-lenguaje.
- Idioma: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: como todo VLM, puede generar respuestas plausibles pero incorrectas, especialmente con imagenes ambiguas, oclusiones o relaciones espaciales complejas.
- Sesgos: no se documentan analisis de sesgos; al heredar el modelo base, puede arrastrar los sesgos de sus datos de entrenamiento.
- Evaluacion limitada: el benchmark se basa en un unico split de 332 pares; la mejora de 5,81 puntos puede no generalizar a otros dominios de imagen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-VL-2B-Instruct, no detallada en la informacion disponible.
- Produccion: requiere cargar el modelo base (2B) ademas del adaptador; no se documentan pruebas de latencia, throughput ni robustez en entornos de produccion.
- Fecha de creacion del repositorio (2026-12-06) posterior a la actualizacion (2026-12-06 07:19), dato a tener en cuenta al verificar la vigencia del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kwatiai/Kwati-Vision
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Libreria PEFT: https://github.com/huggingface/peft
