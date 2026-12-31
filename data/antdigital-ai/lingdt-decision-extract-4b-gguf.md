# antdigital-ai/LingDT-Decision-Extract-4B-GGUF

## Resumen

LingDT-Decision-Extract-4B es un modelo denso de 4.205.751.296 parámetros desarrollado por Ant Digital Technologies, construido sobre el backbone Qwen3.5-4B y especializado en extracción de información y toma de decisiones estructurada. A diferencia de los enfoques generativos habituales, no produce respuestas mediante generación autorregresiva: predice directamente campos, elecciones y puntuaciones, lo que permite devolver resultados estructurados con nombres de campo, fragmentos de texto extraídos y offsets de caracteres.

El modelo unifica cuatro capacidades: Information Extract (extracción de información guiada por definiciones de campo en lenguaje natural), Choice (selección de opción única), Noul (juicio booleano) y Score (puntuación de candidatos). Esta versión del repositorio es la conversión a GGUF del modelo base, publicada con cuatro ficheros de precisión (BF16, Q8_0, Q5_K_M y Q4_K_M) y con la cabeza de decisión y los contratos de codificación como artefactos obligatorios que deben acompañar al backbone.

Su relevancia actual radica en que ofrece una alternativa no autorregresiva para tareas de extracción y enrutado de agentes en un tamaño de 4B, lo que permite despliegue local en CPU Linux o en GPU NVIDIA Hopper, además de servir con vLLM o SGLang. El repositorio acumula 3.760 descargas desde su creación el 25 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, no autorregresiva, con cabeza de decisión dedicada; backbone Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0 (8 bits), Q5_K_M (mixta, mayoritariamente 5 bits), Q4_K_M (mixta, mayoritariamente 4 bits) |
| Idiomas soportados | Inglés y chino (según metadatos de la model card y evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone) más `decision_head.safetensors`, `hf_decision_head.py`, `decision_head.json` y `encoding_contract.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone denso y añade una cabeza de decisión que sustituye la generación autorregresiva por predicción directa. Según el informe técnico asociado (arXiv:2612.26357), el entrenamiento combina un aprendizaje unificado multi-granularidad con un post-entrenamiento específico denominado Structured Decision Post-Training (SDPT). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación principal es el mecanismo de extracción nativa: el modelo recibe definiciones de campo en lenguaje natural y devuelve, sin generar texto libre, nombres de campo, spans de texto extraídos y offsets de caracteres. La cabeza de decisión y el contrato de codificación (`encoding_contract.json`) son imprescindibles para el funcionamiento, por lo que la conversión GGUF no es autocontenida en un único fichero. La model card no menciona decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Extracción de información nativa guiada por definiciones de campo en lenguaje natural, con salida estructurada (campo, span de texto, offset de caracteres).
- Selección de opción única (Choice) con predicción directa, sin generación autorregresiva.
- Juicio booleano (Noul) sobre condiciones o afirmaciones.
- Puntuación de candidatos (Score).
- Procesamiento multilingüe en inglés y chino, incluyendo escenarios de diálogo orientado a tareas y ruido de reconocimiento de voz.
- Enrutado de agentes y predicción estructurada para pipelines de decisión.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Extracción de entidades y slots en documentos financieros: el modelo puede recibir definiciones de campo (importe, entidad, fecha) y devolver los spans exactos con offsets, lo que simplifica la trazabilidad y la validación posterior; la evaluación reporta 85,50 F1 en FinSlot.
- Enrutado de agentes en producción: con la capacidad Choice puede seleccionar la herramienta o el agente adecuado entre un conjunto de opciones sin generar texto, reduciendo latencia y eliminando errores de formato en la salida.
- Procesamiento de diálogos orientado a tareas: la extracción de slots en conversaciones multi-turno se beneficia del rendimiento reportado de 84,60 F1 en RiSAWOZ.
- Extracción robusta sobre transcripciones ASR: la evaluación en CATSLU-ASR (81,23 F1) indica que el modelo tolera ruido de reconocimiento de voz, útil para post-procesar transcripciones de call center.
- Filtrado y clasificación booleana de contenido: mediante Noul se pueden aplicar reglas de negocio (¿cumple la afirmación?, ¿requiere escalado?) con una única pasada de inferencia.
- Ranking de candidatos: la capacidad Score permite ordenar respuestas, documentos o propuestas en sistemas de recomendación o de selección de recuperación en RAG.
- Despliegue local en CPU Linux: la disponibilidad de GGUF Q4_K_M y Q5_K_M permite ejecutar el backbone en equipos sin GPU, siempre que se conserven la cabeza de decisión y los ficheros de configuración junto al modelo.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluación interna del modelo original y están en escala 0-100 (mayor es mejor).

| Capacidad | Suite de evaluación | Métrica | Resultado |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77,39 |
| Information Extract | 10 benchmarks | Micro F1 | 74,76 |
| Single-choice | 15 benchmarks | Macro accuracy | 80,94 |
| Information Extract (FinSlot) | Benchmark individual | F1 | 85,50 |
| Information Extract (RiSAWOZ) | Benchmark individual | F1 | 84,60 |
| Information Extract (CATSLU-ASR) | Benchmark individual | F1 | 81,23 |

Comparaciones reportadas por el autor en Information Extract: +31,29 puntos de Macro F1 sobre Qwen-4B y +12,32 puntos sobre Qwen-27B, ambos evaluados como líneas base generativas; +30,68 puntos sobre ScaleDown Extract. El modelo ocupa el primer puesto entre los nueve modelos evaluados en Macro F1 y Micro F1, y lidera 8 de los 10 benchmarks. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de fichero, el repo completo ocupa 18,9 GB (incluye las cuatro precisiones); el backbone en Q4_K_M debería situarse en el entorno de 2,5-3 GB y en BF16 en torno a 8,4 GB, cifras orientativas no confirmadas por el autor.
- GPU recomendadas: la documentación de uso cita inferencia en CPU Linux y en GPU NVIDIA Hopper; para servicio en GPU se indica vLLM o SGLang.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; la única referencia explícita es Hopper para GPU y CPU Linux para local.
- Opciones de despliegue: llama.cpp/GGUF en CPU Linux, vLLM y SGLang en GPU; el endpoint es compatible con la plataforma de endpoints del Hub.
- Latencia y throughput: no disponibles.
- Requisito adicional: los ficheros `hf_decision_head.py`, `decision_head.safetensors`, `decision_head.json` y `encoding_contract.json` deben mantenerse junto al backbone; el GGUF por sí solo no es operativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (IE Macro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B-GGUF | 4,21B | No disponible | 77,39 (evaluación interna) | Apache 2.0 | GGUF en Hugging Face |
| Qwen-4B (línea base generativa) | ~4B | No disponible | 46,10 (derivado del diferencial de +31,29) | No disponible en la ficha | No disponible en la ficha |
| Qwen-27B (línea base generativa) | 27B | No disponible | 65,07 (derivado del diferencial de +12,32) | No disponible en la ficha | No disponible en la ficha |
| ScaleDown Extract | No disponible | No disponible | 46,71 (derivado del diferencial de +30,68) | No disponible en la ficha | No disponible en la ficha |

Las cifras de los competidores son derivadas de los diferenciales publicados por el autor y no de resultados independientes; no se dispone de otros modelos comparables de la misma categoría no autorregresiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información publicada.
- Riesgo de alucinación: al no generar texto libre, el riesgo de alucinación textual es bajo por diseño, pero no se documenta el comportamiento ante campos inexistentes ni la tasa de falsos positivos en extracción.
- Limitaciones de idioma: la cobertura documentada se limita a inglés y chino; el resto de idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones de campo de uso, aunque el modelo se apoya en Qwen3.5-4B y conviene verificar la licencia del backbone base en su repositorio.
- Dependencia de artefactos externos: el GGUF no es autocontenido; la cabeza de decisión y los contratos de codificación deben distribuirse junto al backbone, lo que complica empaquetado y versionado.
- Plataforma de servicio: la documentación referencia CPU Linux y GPU Hopper; el uso en otras GPU no está confirmado.
- Benchmarks: todos los resultados proceden de evaluación interna del autor y describen el modelo original, no la conversión GGUF; no hay verificación independiente.
- Metadatos incompletos: el pipeline no está definido en el Hub, el campo de idiomas aparece vacío en los metadatos y no se publica longitud de contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe técnico: https://arxiv.org/abs/2612.26357
- Guía de uso: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-GGUF/USAGE.md
