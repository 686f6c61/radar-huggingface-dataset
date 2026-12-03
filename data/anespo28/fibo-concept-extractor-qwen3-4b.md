# anespo28/fibo-concept-extractor-qwen3-4b

## Resumen

FIBO Concept Extractor (Qwen3-4B) es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por Tony Esposito (usuario anespo28) como proyecto personal de codigo abierto. Su proposito es leer texto bancario y financiero en ingles y devolver los conceptos de FIBO (Financial Industry Business Ontology) a los que el texto hace referencia, en forma de lista JSON con la etiqueta canonica y el URI de clase de cada concepto. FIBO es la ontologia estandar del sector financiero publicada por el EDM Council, y el mapeo de texto libre a conceptos FIBO constituye el primer paso para construir capas semanticas, grafos de conocimiento y productos de datos gobernados que los agentes de IA puedan utilizar con definiciones compartidas y versionadas.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales y pesos en precision completa bf16 (aproximadamente 8 GB). Se ha entrenado mediante LoRA (r=16, alpha 32, dropout 0.05 sobre todos los modulos lineales) durante 3 epocas con una tasa de aprendizaje de 1e-4 coseno, batch efectivo de 16 y longitud maxima de secuencia de 1024, y posteriormente se han fusionado los pesos del adaptador en el modelo base.

La relevancia del modelo reside en su enfoque especializado: en lugar de competir en capacidades generales, resuelve una tarea concreta de extraccion de informacion estructurada sobre una ontologia estandar del sector financiero, con un dataset generado de forma determinista a partir de la ontologia publica (10.213 ejemplos de instruccion, 2.997 conceptos, 2.711 con definiciones) y sin intervencion de LLM en el etiquetado. Su licencia Apache 2.0 y su compatibilidad con vLLM, SGLang, llama.cpp y Ollama facilitan su despliegue en pipelines de datos financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con max sequence length 1024) |
| Tipos de cuantizacion | bf16 en el checkpoint publicado; conversion a GGUF posible con herramientas estandar para llama.cpp u Ollama |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento MIT |
| Formato de pesos | safetensors (checkpoint completo en bf16, ~8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen3-4B-Instruct-2507, sin componentes MoE ni atencion hibrida. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16, alpha 32 y dropout 0.05 en todos los modulos lineales, durante 3 epocas, con tasa de aprendizaje 1e-4 y scheduler coseno, batch efectivo 16 y longitud maxima de secuencia 1024. El adaptador resultante se fusiono en los pesos del modelo base, por lo que el checkpoint publicado es un modelo completo en bf16 y no requiere cargar el adaptador por separado. El entrenamiento se ejecuto en una unica GPU A10G de 24 GB mediante Hugging Face Jobs.

Los datos de entrenamiento proceden del dataset anespo28/fibo-concept-extraction, compuesto por 10.213 ejemplos de instruccion generados de forma determinista a partir de la ontologia FIBO publica (2.997 conceptos, de los cuales 2.711 tienen definiciones). No se utilizo ningun LLM para etiquetar los datos ni se incluye texto propietario o de clientes; cada registro esta marcado como sintetico. El modelo se entreno con un system prompt especifico que instruye a extraer conceptos FIBO y responder unicamente con una lista JSON de objetos con campos "concept" y "uri". No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Extraccion de conceptos FIBO desde texto bancario y financiero en ingles, devolviendo una lista JSON con etiqueta canonica y URI de clase.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Salida estructurada JSON con validacion del 100% en el conjunto de evaluacion (16/16 salidas parseables).
- Manejo de pasajes que no contienen conceptos FIBO: devuelve una lista vacia.
- Capacidad multilingue limitada al ingles, en linea con las etiquetas y definiciones de FIBO.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Construccion de capas semanticas sobre datos bancarios: el modelo mapea parrafos de politicas o descripciones de productos a conceptos FIBO, lo que permite etiquetar tablas y documentos con URIs estandar y alimentar un catalogo de datos gobernado.
- Poblacion de grafos de conocimiento financieros: cada extraccion JSON se puede transformar directamente en tripletas RDF usando el URI FIBO como predicado u objeto, facilitando la integracion con almacenes como GraphDB o Neo4j.
- Enriquecimiento de documentacion de productos financieros: a partir de descripciones de productos (hipotecas, prestamos, garantias) el modelo identifica los conceptos implicados y permite clasificar y comparar productos de forma consistente.
- Normalizacion de requisitos regulatorios: en notas de requisitos o parrafos de politicas internas, el modelo extrae los conceptos FIBO mencionados para alinear el texto con la ontologia antes de un analisis de cumplimiento humano.
- Preprocesamiento para agentes de IA financieros: el extractor actua como paso previo que traduce texto libre a conceptos compartidos, de modo que un agente posterior opera sobre definiciones versionadas en lugar de interpretaciones ambiguas.
- Generacion de datasets de entrenamiento y evaluacion: dado que el modelo produce JSON estructurado y determinista con decodificacion greedy, se puede usar para etiquetar grandes volumenes de texto y revisar manualmente solo los casos dudosos.
- Integracion en pipelines de ingesta documental: el checkpoint es compatible con vLLM y SGLang, lo que permite servirlo como endpoint de extraccion por lotes en procesos ETL de documentos financieros.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Casos de evaluacion (held-out) | 16 |
| Validez de JSON | 100% (16/16) |
| Precision a nivel de concepto | 0.455 |
| Recall a nivel de concepto | 0.500 |
| F1 a nivel de concepto | 0.476 |
| Verdaderos positivos | 20 |
| Falsos positivos | 24 |
| Falsos negativos | 20 |

La evaluacion se realizo sobre 16 pasajes reservados escritos especificamente para la evaluacion y nunca vistos en entrenamiento, con coincidencia a nivel de URI FIBO. El propio autor advierte que se trata de resultados iniciales sobre un conjunto pequeno y que deben considerarse una linea base, no un benchmark de produccion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para secuencias cortas.
- GPU recomendadas: A10G (24 GB, la usada en entrenamiento), A100, H100, L40S o RTX 4090 para despliegue en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (por ejemplo RTX 3090, RTX 4090); con cuantizacion GGUF Q4 es probable que quepa en GPUs de 8 GB, aunque no se documentan cifras oficiales.
- Opciones de despliegue: transformers con device_map="auto", vLLM, SGLang, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FIBO Concept Extractor (Qwen3-4B) | 4.022 M | no disponible (entrenado a 1024) | Extraccion de conceptos FIBO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en esta ficha | Generacion general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion de ontologias financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en extraccion de conceptos FIBO con los que comparar directamente. El modelo base Qwen3-4B-Instruct-2507 es la referencia natural, ya que el ajuste fino anade la tarea de extraccion estructurada a costa de especializar el comportamiento.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos (definiciones de ontologia y frases de plantilla); los estilos de redaccion del mundo real difieren y la calidad de extraccion sobre ellos no esta probada mas alla de la evaluacion de 16 casos.
- Solo ingles, en linea con las etiquetas y definiciones de FIBO.
- Las etiquetas genericas (por ejemplo "Loan" o "Contract") pueden sobreextraerse; para uso en produccion se recomienda revisar la salida o restringirla contra el inventario de conceptos incluido en el repositorio del dataset.
- El modelo devuelve los conceptos que considera relevantes; no es una herramienta de cumplimiento normativo y su salida no constituye asesoramiento legal o regulatorio.
- La evaluacion publicada es una linea base sobre un conjunto muy pequeno (16 casos) con F1 de 0.476; no debe interpretarse como un benchmark de produccion.
- Requiere usar exactamente el system prompt con el que fue entrenado y decodificacion greedy para obtener el JSON mas estable.
- Riesgo de alucinacion de URIs FIBO no presentes en el inventario, dado que el modelo genera texto y no consulta la ontologia en tiempo de inferencia.
- Licencia Apache 2.0 en los pesos (heredada del modelo base) y MIT en los datos de entrenamiento; las etiquetas, definiciones y URIs de FIBO pertenecen al EDM Council bajo licencia MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anespo28/fibo-concept-extractor-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/anespo28/fibo-concept-extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- FIBO (EDM Council): https://spec.edmcouncil.org/fibo/
