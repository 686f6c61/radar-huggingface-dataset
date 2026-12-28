# antdigital-ai/LingDT-Decision-Extract-4B-GGUF

## Resumen

LingDT-Decision-Extract-4B-GGUF es la distribucion en formato GGUF de LingDT-Decision-Extract-4B, un modelo compacto de 4.205.751.296 parametros desarrollado por Ant Digital Technologies. A diferencia de los modelos generativos habituales, no produce respuestas de forma autorregresiva: es un modelo de decision de tipo "System One" no autorregresivo y denso que unifica cuatro capacidades nativas en un unico modelo: Information Extract (extraccion de informacion), Choice (seleccion de opcion unica), Noul (juicio booleano) y Score (puntuacion de candidatos).

Su rasgo diferencial es la extraccion nativa de informacion: identifica fragmentos relevantes directamente a partir de definiciones de campos en lenguaje natural y devuelve resultados estructurados con nombre de campo, texto extraido y desplazamientos de caracteres (offsets). Esto lo posiciona como una alternativa especializada a los modelos generativos para tareas de extraccion y enrutamiento de agentes, con menor coste de inferencia al no requerir decodificacion autoregresiva.

El repositorio GGUF ofrece cuatro variantes (BF16, Q8_0, Q5_K_M y Q4_K_M) para facilitar el despliegue en distintos entornos de hardware. El modelo base esta construido sobre Qwen3.5-4B, se publica bajo licencia Apache 2.0 y la model card reporta 77,39 % de Macro F1 en extraccion de informacion y 80,94 % de exactitud macro en seleccion de opcion unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso no autorregresivo (decision model con cabezas de decision dedicadas); backbone Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0 (8 bits), Q5_K_M (precisión mixta, mayoritariamente 5 bits), Q4_K_M (precisión mixta, mayoritariamente 4 bits) |
| Idiomas soportados | Ingles y chino (`en`, `zh` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; incluye cabezas de decision y configuracion en safetensors (`decision_head.safetensors`) y JSON (`hf_decision_head.py`, `decision_head.json`, `encoding_contract.json`) |

## Arquitectura y entrenamiento

LingDT-Decision-Extract-4B es un modelo denso no autorregresivo construido sobre el backbone Qwen3.5-4B. En lugar de generar texto token a token, realiza prediccion directa tanto para la extraccion de informacion como para la toma de decisiones estructuradas. La model card menciona un esquema de aprendizaje unificado multi-granularidad y un posentrenamiento especifico de decision estructurada, denominado SDPT (Structured Decision Post-Training), descritos en el informe tecnico asociado (arXiv:2612.26357).

La distribucion GGUF conserva la cabeza de decision y el contrato de codificacion (`encoding_contract.json`) ademas del backbone cuantizado. Segun la documentacion, es necesario elegir un unico backbone GGUF y mantener junto a el las cabezas de decision y la configuracion, ya que el modelo no funciona con un archivo GGUF aislado. El repositorio incluye instrucciones de USAGE.md para configurar vLLM y SGLang mediante un plugin de LingDT, asi como llama.cpp con CUDA.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Extraccion nativa de informacion: identifica informacion relevante en texto fuente a partir de definiciones de campos en lenguaje natural y devuelve resultados estructurados con nombre de campo, fragmento extraido y desplazamientos de caracteres.
- Seleccion de opcion unica (Choice): eleccion entre candidatos dados, con 80,94 % de exactitud macro en un conjunto de 15 benchmarks.
- Juicio booleano (Noul): evaluacion de afirmaciones como verdadero o falso.
- Puntuacion de candidatos (Score): asignacion de puntuaciones a opciones o resultados propuestos.
- Prediccion directa y no autorregresiva, orientada a reducir coste y latencia frente a enfoques generativos.
- Soporte de extraccion en ingles y chino, incluyendo dominios financiero, argumentos de eventos, dialogo orientado a tareas y ruido de reconocimiento de voz.
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con el esquema conversacional del Hub.
- Enrutamiento de agentes (`agent-routing` segun las etiquetas del repositorio).

## Casos de uso

- Extraccion de campos financieros estructurados: el modelo consigue 85,50 de F1 en FinSlot, por lo que resulta adecuado para procesar informes, contratos o titulares y devolver campos como entidades, importes o fechas con sus offsets de caracter en el texto original.
- Rellenado de slots en dialogos orientados a tareas: con 84,60 de F1 en RiSAWOZ, puede emplearse en asistentes conversacionales para extraer los parametros de la intencion del usuario sin depender de generacion autoregresiva.
- Procesamiento de transcripciones de voz: su resultado de 81,23 en CATSLU-ASR lo hace util para extraer informacion estructurada de transcripciones con ruido de ASR en flujos de atencion al cliente o post-procesado de llamadas.
- Enrutamiento de agentes: la capacidad Choice permite clasificar una peticion entre opciones predefinidas (herramientas, departamentos, intenciones) y combinarla con el juicio booleano Noul para decidir si una condicion se cumple antes de invocar una herramienta.
- Re-ranking de candidatos en pipelines RAG: la capacidad Score puede puntuar documentos o respuestas candidatas para ordenar resultados antes de pasar al modelo generativo final.
- Extraccion de argumentos de eventos: los benchmarks de event argument extraction cubiertos en la evaluacion respaldan su uso en vigilancia de noticias, analisis de incidentes o registro de eventos estructurados.
- Clasificacion y verificacion en pipelines de datos: Noul permite validar afirmaciones o condiciones sobre registros extraidos, integrándose con herramientas de vLLM o SGLang mediante el plugin de LingDT.

## Benchmarks y rendimiento

La model card reporta evaluaciones internas; mayor es mejor.

| Capacidad | Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77,39 % |
| Information Extract | 10 benchmarks | Micro F1 | 74,76 % |
| Single-choice | 15 benchmarks | Exactitud macro | 80,94 % |

Resultados destacados de extraccion: 85,50 F1 en FinSlot, 84,60 en RiSAWOZ y 81,23 en CATSLU-ASR. En comparacion con lineas base generativas evaluadas en el mismo estudio, la model card indica una mejora de 31,29 puntos de Macro F1 sobre Qwen-4B, de 12,32 puntos sobre Qwen-27B y de 30,68 puntos sobre ScaleDown Extract, quedando primera entre los nueve modelos evaluados en Macro F1 y Micro F1 y liderando ocho de los diez benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; como referencia, el repositorio completo ocupa 18,7 GB y el modelo tiene 4,21 mil millones de parametros, por lo que una cuantizacion Q4_K_M deberia situarse en el entorno de los 2,5-3 GB de pesos, Q8_0 en torno a 4-4,5 GB y BF16 en unos 8,5 GB (estimacion aproximada, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, las variantes cuantizadas son aptas para GPU de consumo y la BF16 requiere al menos una GPU con 8-16 GB de VRAM.
- Opciones de despliegue documentadas: vLLM y SGLang mediante el plugin de LingDT, y llama.cpp con CUDA, segun USAGE.md del repositorio.
- Latencia y throughput: no disponibles. El diseno no autorregresivo sugiere menor coste de decodificacion, pero no hay cifras publicadas.
- Nota importante: los archivos GGUF no son autosuficientes; deben mantenerse junto al backbone las cabezas de decision (`decision_head.safetensors`) y el resto de archivos de configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Extraccion (Macro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B | ~4,21 B | Denso no autorregresivo | 77,39 % | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen-4B (linea base generativa del informe) | ~4 B | Autoregresivo | 46,10 % (diferencia de 31,29 puntos) | No disponible en la informacion | No disponible en la informacion |
| Qwen-27B (linea base generativa del informe) | ~27 B | Autoregresivo | 65,07 % (diferencia de 12,32 puntos) | No disponible en la informacion | No disponible en la informacion |
| ScaleDown Extract | No disponible | Especializado en extraccion | 46,71 % (diferencia de 30,68 puntos) | No disponible en la informacion | No disponible en la informacion |

Los nombres de los modelos comparables provienen de la model card; los valores derivados se calculan restando la diferencia publicada al resultado de LingDT (77,39 %).

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre, respuestas conversacionales ni razonamiento en cadena. Solo cubre las cuatro tareas de decision definidas (extract, choice, noul, score).
- Soporte de idiomas limitado a ingles y chino segun la model card; no se documenta calidad en castellano ni en otros idiomas.
- Longitud de contexto no publicada: no se puede garantizar el comportamiento en documentos largos.
- Los benchmarks son evaluaciones internas del autor y no se han verificado de forma independiente en la informacion disponible; las graficas de comparacion no incluyen los valores numericos de los competidores en el texto.
- El despliegue GGUF requiere las cabezas de decision y la configuracion adicionales; usar solo el archivo GGUF en llama.cpp sin el plugin correspondiente puede producir resultados incorrectos.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion, aunque la naturaleza discriminativa del modelo reduce la generacion de texto libre.
- Licencia Apache 2.0: permite uso comercial con obligacion de incluir el aviso de licencia y los cambios realizados.
- Los resultados reportados en el repositorio GGUF describen al modelo original en safetensors, no necesariamente a las versiones cuantizadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-GGUF
- Modelo base (safetensors): https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
- Documentacion de uso del repositorio: USAGE.md (disponible en el repositorio de Hugging Face)
- Recursos graficos de la model card: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B/resolve/main/assets/
