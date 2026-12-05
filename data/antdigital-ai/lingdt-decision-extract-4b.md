# antdigital-ai/LingDT-Decision-Extract-4B

## Resumen

LingDT-Decision-Extract-4B es un modelo compacto de extracción de información y toma de decisiones estructurada desarrollado por Ant Digital Technologies. Se construye sobre el backbone Qwen3.5-4B (4.205.751.296 parámetros reales según los pesos en safetensors) y unifica cuatro capacidades nativas en un único modelo: Information Extract (extracción de información guiada por esquema), Choice (selección única entre candidatos), Noul (juicio booleano) y Score (puntuación de candidatos).

Su rasgo diferencial es que no genera respuestas de forma autorregresiva. En lugar de producir tokens de respuesta, el modelo realiza una predicción directa: una cabeza de extracción dedicada puntúa los tokens del texto fuente contra cada definición de campo en un único prefill del backbone, devolviendo nombres de campo, spans de texto extraídos y offsets de caracteres. Esto lo convierte en un modelo de "Sistema 1" orientado a latencia y eficiencia, no a generación libre.

Es relevante ahora porque cubre un hueco práctico: la extracción estructurada y el enrutamiento de agentes son tareas repetitivas y de alto volumen donde la generación autorregresiva es costosa e imprecisa. El modelo está publicado en inglés y chino, con soporte para extracción de múltiples campos, múltiples spans por campo, solapamiento entre campos y resultados vacíos para campos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso no autorregresivo (backbone Qwen3.5-4B con cabeza de extracción dedicada); tag `qwen3_5_text` |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,4 GB) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LingDT-Decision-Extract-4B parte de Qwen3.5-4B como backbone y lo adapta mediante fine-tuning a un paradigma de predicción no autorregresiva. Una cabeza de extracción dedicada puntúa los tokens del texto fuente contra cada definición de campo en un solo prefill del backbone, lo que permite extraer spans condicionados por campo sin generar tokens de respuesta. El mismo backbone compartido atiende las cuatro capacidades: Information Extract, Noul (juicio binario), Choice (selección de un candidato) y Score (puntuación de candidatos).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí indica que la evaluación cubre extracción de campos en inglés y chino, extracción de información financiera, extracción de argumentos de eventos, diálogo orientado a tareas y ruido de reconocimiento de voz. La innovación técnica central es el enfoque de predicción directa frente a la generación autorregresiva de texto estructurado, junto con una API de extracciones y una API de decisiones para integrar las predicciones en aplicaciones.

## Capacidades

- Extracción de información guiada por esquema: identifica información relevante directamente del texto fuente a partir de definiciones de campo en lenguaje natural, devolviendo nombre de campo, span de texto extraído y offset de caracteres.
- Soporte de múltiples campos, múltiples spans por cada campo, solapamiento entre campos y resultados vacíos para campos ausentes.
- Juicio booleano (Noul): respuesta binaria sí/no sobre una condición.
- Selección única (Choice): elección de un candidato entre un conjunto predefinido.
- Puntuación de candidatos (Score): asignación de una puntuación a cada candidato.
- Predicción no autorregresiva: no genera tokens de respuesta; serializa predicciones ancladas al texto fuente en salida estructurada.
- Capacidad multilingüe limitada a inglés y chino.
- Orientación a enrutamiento de agentes (tag `agent-routing`) y toma de decisiones estructurada.
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, audio ni tool calling en la información disponible.

## Casos de uso

- Extracción de campos en documentos financieros: a partir de una definición de esquema (importe de la transacción, fecha, contraparte), el modelo localiza los spans correspondientes en el documento y devuelve sus offsets; la puntuación de 85,50 F1 en FinSlot respalda este escenario.
- Procesamiento de conversaciones de atención al cliente: extracción de slots en diálogos orientados a tareas, con 84,60 F1 en RiSAWOZ, para poblar sistemas de ticketing o CRM sin generar texto libre.
- Extracción de argumentos de eventos: identificación de participantes y roles en textos noticiosos o informes, serializando los spans detectados en estructuras consumibles por pipelines posteriores.
- Enrutamiento de agentes: uso de las capacidades Choice y Score para seleccionar la herramienta, el agente o la acción adecuada entre un conjunto de candidatos, con 80,94 % de exactitud macro en la suite de 15 benchmarks de selección única.
- Normalización de transcripciones con ruido ASR: extracción de campos sobre salidas de reconocimiento de voz (81,23 F1 en CATSLU-ASR) para estructurar comandos o entidades en asistentes de voz.
- Filtrado y validación documental: uso de Noul para decidir si un documento cumple una condición booleana (por ejemplo, si contiene una cláusula concreta) antes de derivarlo a revisión humana.
- Extracción multilingüe en inglés y chino: procesamiento de documentación y conversaciones en ambos idiomas dentro de un mismo despliegue.

## Benchmarks y rendimiento

| Capacidad | Suite de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77,39 % |
| Information Extract | 10 benchmarks | Micro F1 | 74,76 % |
| Single-choice | 15 benchmarks | Exactitud macro | 80,94 % |

Resultados por benchmark de extracción citados en la model card: FinSlot 85,50 F1; RiSAWOZ 84,60 F1; CATSLU-ASR 81,23 F1. Comparativas declaradas por el autor: +31,29 puntos de Macro F1 sobre Qwen-4B y +12,32 puntos sobre Qwen-27B como baselines generativos, y +30,68 puntos sobre ScaleDown Extract. El modelo ocupa el primer puesto entre nueve modelos evaluados en Macro F1 y Micro F1, liderando ocho de los diez benchmarks. La evaluación es interna del autor y emplea coincidencia estricta de tipo de campo y texto extraído, en escala 0-100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,2 mil millones de parámetros, en FP16/BF16 los pesos ocupan aproximadamente 8,4 GB, y en cuantización de 8 bits en torno a 4,2 GB (estimación a partir del tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, una GPU con 16 GB o más de VRAM debería alojar los pesos en precisión completa.
- GPU de consumo: previsiblemente cabe en tarjetas de consumo con 16 GB o más (por ejemplo, gama RTX 4080/4090) en FP16, y en GPUs de 8-12 GB con cuantización, aunque el autor no publica requisitos ni formatos cuantizados.
- Opciones de despliegue: no disponible; la model card menciona una API de extracciones y una API de decisiones, sin detallar integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un modelo no autorregresivo con cabeza de extracción, los runners estándar de generación podrían no ser directamente compatibles.
- Latencia y throughput: no disponible; el autor destaca la eficiencia de un único prefill del backbone por consulta, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B | 4,2 B (denso) | no disponible | Macro F1 77,39 / Micro F1 74,76 en extraccion; 80,94 % en single-choice | no disponible | Hugging Face |
| Qwen3.5-4B (baseline generativo) | 4 B aprox. | no disponible | Macro F1 31,29 puntos inferior segun el autor | no disponible | Hugging Face |
| Qwen-27B (baseline generativo) | 27 B aprox. | no disponible | Macro F1 12,32 puntos inferior segun el autor | no disponible | Hugging Face |
| ScaleDown Extract | no disponible | no disponible | Macro F1 30,68 puntos inferior segun el autor | no disponible | no disponible |

Los datos comparativos proceden exclusivamente de la model card del autor; no se dispone de cifras independientes para el resto de modelos.

## Limitaciones y advertencias

- Modelo especializado: no está diseñado para generación libre de texto, código, matemáticas ni conversación abierta; su uso fuera de extracción estructurada y decisión entre candidatos no está respaldado por la documentación.
- Cobertura lingüística limitada a inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- La extracción se limita a spans presentes en el texto fuente: no reconstruye relaciones arbitrarias ni infiere información ausente del documento, por lo que los campos no localizados se devuelven vacíos.
- Los benchmarks son evaluaciones internas del autor, con coincidencia estricta de tipo de campo y texto; no se han verificado de forma independiente.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribución.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento ante entradas adversarias.
- Longitud de contexto no publicada: el rendimiento en documentos largos no puede planificarse sin validación previa.
- El formato no autorregresivo puede requerir tooling específico de inferencia; no se confirma compatibilidad con los runners de generación habituales.
- El modelo se publicó en noviembre de 2026 y cuenta con 117 descargas y 3 likes, por lo que la validación comunitaria es todavía muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
