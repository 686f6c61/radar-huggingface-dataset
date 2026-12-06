# nainiayoub/FLoRaQA-Q-Generation-Llama-3-8B

## Resumen

FLoRaQA-Q-Generation-Llama-3-8B es un adaptador LoRA sobre Meta-Llama-3-8B desarrollado por Ayoub Nainia (junto con Regine Vignes-Lebbe, Hajar Mousannif y Jihad Zahir) para la primera etapa de F-LoRA-QA, un sistema de dos fases que extrae relaciones personaje-especie a partir de descripciones botanicas en frances reformulando la tarea como generacion de preguntas seguida de respuesta a preguntas. Dada una descripcion botanica, el adaptador propone la lista de preguntas que esa descripcion puede responder; cada pregunta se pasa despues, junto con el texto original, al adaptador de respuesta (`nainiayoub/FLoRaQA-Llama-3-8B`), de modo que una descripcion en texto libre se convierte en un conjunto de pares pregunta-respuesta, es decir, en aserciones de caracter-estado.

El modelo no es un LLM completo, sino un adaptador PEFT de bajo rango (r = 64, alpha = 16) que se carga sobre los pesos congelados de LLaMA 3-8B. Su interes es doble: por un lado, demuestra que el ajuste fino eficiente en parametros permite especializar un modelo general de 8B en un dominio cientifico muy concreto (botanica descriptiva en frances) con recursos modestos (una sola A100 en Google Colab); por otro, la formulacion como generacion de preguntas evita el problema de definir de antemano un esquema fijo de extraccion, dejando que el modelo descubra que informacion es extraible de cada descripcion.

El trabajo se publico en RANLP 2025 y esta pensado para pipelines de digitalizacion de floras y colecciones botanicas, donde la conversion de descripciones en lenguaje natural a datos estructurados sigue siendo un cuello de botella manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Meta-Llama-3-8B) |
| Parametros totales | no disponible para el adaptador; el modelo base LLaMA 3-8B tiene 8.030 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base LLaMA 3-8B soporta 8.192 tokens |
| Tipos de cuantizacion | no especificados; al ser un adaptador PEFT, la cuantizacion depende de la carga del modelo base (4-bit/8-bit posibles via bitsandbytes) |
| Idiomas soportados | frances (fr) |
| Licencia | llama3 (heredada de Meta-Llama-3-8B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r = 64, alpha = 16, dropout 0.1 |
| Modulos adaptados | q, k, v, o, gate, up, down |
| Tamano del repositorio | 0.7 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion (query, key, value, output) y las proyecciones de la red feed-forward (gate, up, down) de LLaMA 3-8B, con los pesos base congelados. Se entreno con AdamW y gradientes fusionados, usando gradient checkpointing, en una unica NVIDIA A100 en Google Colab. El rango es r = 64 con alpha = 16 y dropout 0.1; el resto de hiperparametros se detalla en el paper.

Los datos de entrenamiento son el conjunto de instrucciones F-LoRA-QA (registros con contexto, pregunta y respuesta): 16.962 pares pregunta-respuesta extraidos de 2.913 descripciones de cuatro floras francesas, redactados por un modelo general y verificados manualmente. Se reservan 1.697 pares adicionales de una flora no vista para evaluacion. El formato de prompt es de estilo instruccion, en frances, con secciones `### Context:` y `### Response (All possible questions to ask the context):`. La innovacion principal no es arquitectonica sino de formulacion de la tarea: en lugar de extraer directamente tripletas o entidades, el modelo genera las preguntas pertinentes, lo que actua como paso intermedio interpretable y desacopla la extraccion del esquema de salida.

## Capacidades

- Generacion de preguntas en frances a partir de descripciones botanicas (fase 1 del pipeline F-LoRA-QA).
- Generacion de texto en frances condicionada a contexto largo (descripciones de especies).
- Extraccion de informacion indirecta: al proponer preguntas, identifica implicitamente que atributos (caracteres) son relevantes en el texto.
- Encadenamiento con el adaptador de respuesta para producir pares pregunta-respuesta completos.
- Generacion determinista disponible (`do_sample=False`) para resultados reproducibles.
- No soporta de forma nativa tool calling, function calling, vision, audio ni modo de razonamiento explicito; hereda las capacidades generales del modelo base pero el adaptador esta especializado en la tarea descrita.

## Casos de uso

- Digitalizacion de floras y obras taxonomicas: dado el texto descriptivo de una especie en frances, el adaptador genera las preguntas que permiten extraer caracteres y estados, que despues se responden y se almacenan como datos estructurados en bases de datos de biodiversidad.
- Construccion de bases de datos de caracteres morfologicos: integrado en un pipeline con el adaptador de respuesta, convierte descripciones en aserciones caracter-estado reutilizables en analisis filogenetico o claves de identificacion.
- Enriquecimiento de colecciones digitales de museos de historia natural: procesamiento por lotes de descripciones escaneadas y OCR-izadas para generar metadatos consultables.
- Curacion asistida por expertos: el modelo propone preguntas y el botanico revisa y valida, reduciendo el tiempo de lectura frente a la extraccion manual.
- Investigacion en extraccion de informacion cientifica: linea base reproducible para comparar estrategias de extraccion (generacion de preguntas frente a extraccion directa de entidades) en dominios de baja资源.
- Docencia y formacion en botanica descriptiva: generar preguntas a partir de descripciones sirve como material de autoevaluacion sobre que caracteres contiene un texto.
- Prototipado de asistentes de dominio: combinado con el adaptador de respuesta y una interfaz de chat, permite consultar descripciones botanicas en frances de forma conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper evalua el pipeline de dos etapas de extremo a extremo y reporta metricas automaticas sobre la etapa de respuesta (adaptador `nainiayoub/FLoRaQA-Llama-3-8B`); las preguntas generadas por este adaptador se validaron manualmente durante la construccion del conjunto de datos. Los autores senalan ademas que las metricas basadas en solapamiento de cadenas subestiman la correccion en este dominio (vease *Beyond BLEU*, R2LM 2025).

## Requisitos de hardware

- El adaptador en si ocupa 0.7 GB; requiere cargar el modelo base LLaMA 3-8B, cuyo peso en precision completa (fp16/bf16) ronda los 16 GB.
- VRAM estimada: ~16-18 GB en bf16 para inferencia del base mas el adaptador; ~6-8 GB con cuantizacion 4-bit del base (bitsandbytes), aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: A100 (usada en entrenamiento), H100, L40S; en consumer, RTX 4090 (24 GB) permite bf16; RTX 3090/4080 con cuantizacion 4-bit.
- Despliegue: transformers + peft (metodo documentado en la model card). Compatible con vLLM y TGI cargando el adaptador LoRA sobre el base; llama.cpp/Ollama requeririan fusionar el adaptador en un GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: reproducible en una unica A100 (Google Colab) segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLoRaQA-Q-Generation-Llama-3-8B | adaptador LoRA sobre 8B | no disponible (base 8.192) | Generacion de preguntas botanicas en frances | llama3 | Hugging Face + demo |
| FLoRaQA-Llama-3-8B (adaptador hermano) | adaptador LoRA sobre 8B | no disponible (base 8.192) | Respuesta a preguntas botanicas en frances | llama3 | Hugging Face |
| Meta-Llama-3-8B (base) | 8.030 M | 8.192 | LLM generalista | llama3 | Hugging Face |
| Modelos de extraccion botanica especializados | no disponible | no disponible | Extraccion de caracteres | variable | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con botanica descriptiva en frances; su uso fuera de ese dominio o idioma no esta validado.
- Las respuestas (y las preguntas) son texto generado, no consultas a una base de datos: deben verificarse contra la descripcion fuente, como hicieron los autores con revision experta.
- Riesgo de alucinacion: puede proponer preguntas sobre caracteres que la descripcion no contiene o generar preguntas irrelevantes.
- Las metricas de solapamiento de cadenas (BLEU y similares) subestiman la correccion en este dominio; la evaluacion fiable requiere revision humana.
- Licencia llama3 heredada de Meta: el uso comercial esta sujeto a los terminos de la licencia de Llama 3, incluida la politica de uso aceptable y los requisitos de atribucion.
- Requiere acceso al modelo base `meta-llama/Meta-Llama-3-8B`, cuyo acceso esta controlado por Meta.
- No se documentan sesgos especificos; al estar entrenado con floras francesas, puede reflejar sesgos taxonomicos y geograficos de esas fuentes.
- Sin soporte nativo de tool calling ni de agentes; su valor esta en el pipeline de dos etapas con el adaptador de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nainiayoub/FLoRaQA-Q-Generation-Llama-3-8B
- Adaptador de respuesta: https://huggingface.co/nainiayoub/FLoRaQA-Llama-3-8B
- Demo en vivo: https://huggingface.co/spaces/nainiayoub/flora-qa
- Paper en ACL Anthology: https://aclanthology.org/2025.ranlp-1.91/
- PDF del paper: https://aclanthology.org/2025.ranlp-1.91.pdf
- Material suplementario (Zenodo): doi:10.5281/zenodo.16993669
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
