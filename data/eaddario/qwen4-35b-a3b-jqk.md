# eaddario/Qwen4-35B-A3B-JQK

## Resumen

Qwen4-35B-A3B-JQK es una cuantizacion experimental en formato GGUF del modelo Qwen4-35B-A3B, desarrollado por Qwen (Alibaba). El autor de esta version cuantizada es el usuario eaddario, que la publica bajo licencia Apache 2.0 con el objetivo de reducir el peso del modelo manteniendo una degradacion controlada de la calidad mediante una tecnica propia que combina "degrade-one Delta-KL" con cuantizacion IQ_NL y JQ_K.

El modelo base es un transformer de tipo mixture of experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. Esta orientado a generacion de texto y razonamiento en ingles, y su interes reside en que permite ejecutar un MoE de gran tamano en hardware mas modesto gracias a la cuantizacion, a costa de una perdida de fidelidad respecto al modelo original.

La ficha se basa unicamente en la informacion disponible en Hugging Face. La model card del autor esta incompleta: indica explicitamente "Upload in progress" y que la tarjeta completa se publicara cuando terminen de subirse los ficheros. Por tanto, muchos datos tecnicos (contexto, composicion del dataset de calibracion, resultados de evaluacion) no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture of experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con variantes IQ_NL y JQ_K (cuantizacion experimental basada en Delta-KL) |
| Idiomas soportados | ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos, con 35B parametros totales y unos 3B activos por token. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion de esta publicacion no esta en el modelo base sino en el proceso de cuantizacion. El autor describe una tecnica "degrade-one Delta-KL" combinada con cuantizacion IQ_NL y JQ_K. El termino Delta-KL hace referencia a la divergencia de Kullback-Leibler entre las distribuciones de salida del modelo original y el cuantizado, usada como metrica de degradacion. La calibracion se realiza con el dataset eaddario/imatrix-calibration, presumiblemente para construir una matriz de importancia (imatrix) que guie la asignacion de bits. No se detalla el procedimiento exacto ni los hiperparametros en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta a instrucciones propias de un modelo de la familia Qwen.
- Eficiencia computacional por su naturaleza MoE: solo se activan unos 3B parametros por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B.
- Capacidades multilingues limitadas al ingles segun la model card (el modelo base podria soportar mas idiomas, pero esta cuantizacion declara solo en).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: al ser un GGUF MoE con 3B parametros activos, puede ejecutarse con llama.cpp u Ollama en equipos con VRAM limitada, algo inviable con el modelo denso equivalente.
- Prototipado de asistentes conversacionales en ingles: permite validar pipelines de generacion de texto antes de migrar a la version completa o a un servicio en la nube.
- Investigacion sobre cuantizacion: util para estudiar el impacto de la tecnica Delta-KL e IQ_NL/JQ_K comparando salidas frente al modelo original.
- Evaluacion de degradacion de calidad: sirve como caso de estudio para medir como afecta la cuantizacion a un MoE en tareas de razonamiento y generacion.
- Inferencia en entornos con CPU o GPUs modestas: el formato GGUF permite ejecucion parcial en CPU con offloading, adecuado para demos y pruebas offline.
- Generacion de texto por lotes en ingles: para tareas de resumen, redaccion o clasificacion donde no se requiere la maxima fidelidad del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card esta incompleta y no incluye metricas de perplejidad, MMLU, HumanEval ni comparaciones de Delta-KL frente al modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se detallan los tamanos de fichero ni los niveles de cuantizacion concretos. Como referencia, un MoE de 35B en GGUF suele ocupar entre 18 y 25 GB segun el nivel de bits.
- GPU recomendadas: no disponible. Por el perfil MoE, una RTX 4090 (24 GB) o superior seria el objetivo razonable para una cuantizacion de 4-5 bits.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 o superiores, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de MoE sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JQK | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo base | 35B | ~3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Model card incompleta: el autor indica "Upload in progress", por lo que faltan especificaciones y posiblemente ficheros.
- Cuantizacion experimental: la tecnica Delta-KL e IQ_NL/JQ_K no esta estandarizada ni validada de forma publica; la calidad puede degradarse respecto al modelo original.
- Solo ingles declarado: no se garantiza soporte multilingue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la perdida de fidelidad de la cuantizacion.
- Sin datos de benchmarks: no es posible evaluar la magnitud de la degradacion.
- Sin descargas ni likes: modelo recien publicado, sin validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- No apto para produccion sin evaluacion previa: al ser experimental y sin metricas, no se recomienda su uso critico sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eaddario/Qwen4-35B-A3B-JQK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/eaddario/imatrix-calibration
