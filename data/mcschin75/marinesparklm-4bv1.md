# mcschin75/MarineSparkLM-4Bv1

## Resumen

MarineSparkLM-4Bv1 es un adaptador LoRA de instrucciones desarrollado por el Dr. Cheng Siong Chin (Newcastle University, Singapur) sobre el modelo base zjunlp/OceanGPT-basic-4B-Instruct, de 4,06 mil millones de parametros y arquitectura Qwen3. El adaptador anade conocimiento especializado en ingenieria marina y offshore mediante un ajuste fino supervisado con enmascaramiento de perdida sobre las respuestas, entrenado con 2.295 pares pregunta-respuesta distribuidos en diez tematicas del dominio (arquitectura naval, hidrodinamica, propulsion, estructuras offshore, energia offshore, control y autonomia, vehiculos marinos, sensores y comunicaciones, simulacion y operaciones maritimas).

El adaptador entrena 33.030.144 parametros, un 0,81% del modelo base, y su objetivo es sesgar las respuestas del modelo hacia terminologia y razonamiento propios del sector maritimo, donde los modelos generalistas suelen ofrecer respuestas genericas. En una evaluacion manual de 20 prompts puntuada en tres ejes (precision, topicalidad y especificidad, de 0 a 2 cada uno, maximo 120), el adaptador obtiene 84/120 frente a 42/120 del modelo base sin adaptar y 56/120 de un adaptador entrenado solo con continuacion de texto.

La relevancia actual del modelo reside en su caracter abierto (licencia MIT) y en la documentacion inusualmente transparente de sus limitaciones: el propio autor advierte que la precision absoluta es modesta (14-16 aciertos sobre 40) y que el adaptador no debe tratarse como fuente verificada de hechos de ingenieria. Los pesos alojados corresponden a una version con dosis parcial de entrenamiento en abstención (60 ejemplos) que reduce la fabricacion de respuestas inventadas de 14/14 a 7/14 en preguntas fuera de corpus, a costa de 3 puntos de precision en el conjunto de evaluacion interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4,06 mil millones (modelo base) + 33.030.144 en el adaptador (0,81%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (via bitsandbytes); bf16; pesos del adaptador en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre zjunlp/OceanGPT-basic-4B-Instruct, un transformer decoder-only de la familia Qwen3 con 4,06 mil millones de parametros. El adaptador entrena 33.030.144 parametros, lo que representa el 0,81% del total del modelo base, y se aplica mediante la libreria peft. El ajuste es de tipo instrucciones con enmascaramiento de perdida limitado a los tokens de respuesta, de modo que el modelo aprende a responder y no a reproducir las preguntas.

El conjunto de entrenamiento consta de 2.295 pares pregunta-respuesta: 114 escritos manualmente a partir de la lectura de un pasaje real del corpus y 2.181 generados automaticamente pidiendo al modelo base sin adaptar que formulara preguntas sobre 1.197 pasajes adicionales filtrados por precision. La generacion con el modelo base sin adaptar busca evitar contaminar el adaptador con los sesgos de otro adaptador. El corpus cubre diez areas tematicas de ingenieria marina y offshore. El autor documenta ruido tematico residual: una revision manual de un subconjunto de 30 items de evaluacion encontro 4 fuera de tema (13%), por encima de la estimacion inicial de un digito bajo. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con sesgo hacia el dominio de ingenieria marina y offshore.
- Respuesta a preguntas tecnicas sobre arquitectura naval, hidrodinamica, propulsion, estructuras offshore, energia offshore, control y autonomia, vehiculos marinos, sensores y comunicaciones, simulacion y operaciones maritimas.
- Formato de chat mediante plantilla de conversacion (apply_chat_template) heredada del modelo base.
- Capacidad de comprometerse con una respuesta concreta y especifica en el dominio, en lugar de respuestas genericas.
- Entrenamiento parcial en abtencion: la version actual de los pesos incluye una dosis de 60 ejemplos para declinar responder en entidades ficticias fuera de corpus, lo que reduce (no elimina) la fabricacion de respuestas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistencia tecnica en ingenieria naval: el adaptador puede responder consultas sobre consideraciones de diseno de arquitectura naval e hidrodinamica con terminologia del sector, util como primer borrador para ingenieros que necesitan orientacion rapida antes de consultar normativa o bibliografia especializada.
- Formacion interna en empresas offshore: generacion de explicaciones y material de apoyo sobre estructuras offshore y energia offshore para personal en incorporacion, con la advertencia de que las respuestas deben validarse por un experto.
- Clasificacion y redaccion de documentacion tecnica maritima: apoyo en la redaccion de descripciones de sistemas de propulsion, maquinaria y sistemas de control y autonomia, aprovechando el sesgo de dominio del adaptador.
- Soporte a la operacion maritima: respuesta a preguntas sobre procedimientos y operaciones maritimas en ingles, integrable en un asistente interno que derive las consultas criticas a documentacion oficial.
- Prototipado de asistentes conversacionales de dominio: al ser un adaptador LoRA de 0,4 GB sobre un base de 4B, permite experimentar con un asistente especializado en marina sin entrenar un modelo completo, con carga en 4 bits NF4 para reducir memoria y tiempo de carga.
- Investigacion en adaptacion de dominio: el modelo y su harness de evaluacion publico sirven como caso de estudio reproducible para medir como un adaptador LoRA de bajo rango desplaza el comportamiento de un modelo base hacia un dominio tecnico y como afecta el entrenamiento en abstención a la tasa de fabricacion.
- Generacion de preguntas de evaluacion: el pipeline de generacion de pares pregunta-respuesta a partir de pasajes puede reutilizarse para construir conjuntos de evaluacion en otros dominios tecnicos.

## Benchmarks y rendimiento

| Evaluacion | MarineSparkLM-4Bv1 | Modelo base sin adaptar | Adaptador solo continuacion |
|---|---|---|---|
| Evaluacion manual de 20 prompts (precision + topicalidad + especificidad, max. 120) | 84/120 | 42/120 | 56/120 |
| Precision absoluta en conjunto de 40 items | 14-16 aciertos | No disponible | No disponible |
| Fabricacion en 16 preguntas fuera de corpus (version original) | 14/14 (IC 95% Wilson [0,785, 1,000]) | No disponible | No disponible |
| Fabricacion en 16 preguntas fuera de corpus (version actual, dosis 60 ejemplos) | 7/14 | No disponible | No disponible |
| Precision en verificacion de 20 items (version actual) | 69/120 | No disponible | No disponible |

La ganancia del adaptador frente al modelo base se confirma en una segunda evaluacion con prompts nunca vistos en entrenamiento, validacion ni seleccion de checkpoint, con prueba de Wilcoxon pareada p=0,0001. El autor senala que las referencias usadas en la evaluacion principal fueron escritas por el propio modelo base, y que una verificacion con referencias escritas por el autor en un subconjunto de 30 items confirma las comparaciones centrales, aunque con un solo revisor y solo una cuarta parte del conjunto ampliado.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8-9 GB para el modelo base de 4,06B mas el adaptador; en 4 bits NF4 se reduce a unos 3-4 GB, con calidad de salida comparable segun el benchmark de cuantizacion del paper.
- GPU recomendadas: A100 o H100 para despliegue concurrente y throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16; GPUs consumer de 8 GB o mas para carga en 4 bits.
- Cabe en GPU consumer: si, tanto en bf16 (RTX 3090/4090, 24 GB) como en 4 bits (tarjetas de 8 GB).
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), bitsandbytes para carga NF4; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La carga en 4 bits aproximadamente reduce a la mitad el tiempo de carga y la memoria frente a bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MarineSparkLM-4Bv1 | 4,06B + 33M (LoRA) | No disponible | MIT | Adaptador de dominio marino/offshore sobre OceanGPT-basic-4B-Instruct | Hugging Face (mcschin75) |
| zjunlp/OceanGPT-basic-4B-Instruct | 4,06B | No disponible | No disponible | Modelo base de dominio oceanico | Hugging Face (zjunlp) |
| Modelo generalista de ~4B (p. ej. Qwen3-4B) | ~4B | No disponible | No disponible | Proposito general, sin especializacion marina | Hugging Face |

La comparacion cuantitativa directa solo esta disponible frente al modelo base y frente al adaptador de solo continuacion, con los resultados de la tabla de benchmarks. No se han publicado comparaciones con otros adaptadores de dominio marino en la informacion disponible.

## Limitaciones y advertencias

- Precision absoluta modesta: 14-16 aciertos sobre 40 en el conjunto de evaluacion; el adaptador sesga hacia el dominio y hacia respuestas concretas, pero no garantiza correccion factual.
- Riesgo alto de alucinacion: en la version original, el adaptador fabrico respuestas inventadas y seguras en 14/14 preguntas fuera de corpus; la version actual con dosis de 60 ejemplos lo reduce a 7/14, por lo que sigue fallando en la mitad de los casos.
- El entrenamiento en abstención introduce un compromiso: la dosis completa reduce la fabricacion a 6-7/14 pero cuesta 6-8 puntos de precision en el conjunto interno y provoca un falso positivo al declinar una pregunta respondible del corpus ("What is USHUS?"); la dosis de 60 ejemplos evita el falso positivo y limita el coste a 3 puntos (69/120 frente a 72/120).
- Las referencias de la evaluacion principal fueron escritas por el modelo base, no por expertos humanos, salvo la verificacion parcial de 30 items con un unico revisor.
- Ruido tematico residual en el conjunto de entrenamiento: un 13% de items fuera de tema en el subconjunto revisado.
- La generacion aumentada por recuperacion (RAG) sobre este adaptador no muestra beneficio significativo en las evaluaciones del paper.
- La mayoria de documentos de evaluacion held-out aparecen tambien en el corpus de entrenamiento del adaptador de solo continuacion, lo que invalida la limpieza de esa comparacion (no afecta a la comparacion con el adaptador de instrucciones).
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Licencia MIT permite uso comercial, pero la ausencia de garantia factual hace imprescindible la validacion humana en aplicaciones de ingenieria critica.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcschin75/MarineSparkLM-4Bv1
- Modelo base: https://huggingface.co/zjunlp/OceanGPT-basic-4B-Instruct
- Repositorio GitHub (codigo, app, harness de evaluacion y paper): https://github.com/mcschin1/MarineSparkLM-4B
- Paper: referencia arXiv 2611.19151 (segun los tags del repositorio); enlace directo no disponible en la informacion proporcionada.
