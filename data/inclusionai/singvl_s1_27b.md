# inclusionAI/SingVL_S1_27B

## Resumen

Sing VL S1 27B es un modelo multimodal de decisión desarrollado por inclusionAI, construido sobre la base de Qwen3.5-27B. A diferencia de un modelo generativo convencional, su función es responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo distribuciones de probabilidad sobre etiquetas candidatas en lugar de texto libre. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas en la última posición de entrada.

El modelo ofrece tres tipos de decisión: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea cierta) y Score (evalúa la entrada contra 2-10 niveles ordenados y devuelve la probabilidad de cada nivel junto con el nivel esperado). Esta formulación lo orienta a tareas de clasificación, enrutamiento, verificación y moderación en pipelines de producción, más que a la generación abierta.

Con 27.781.427.952 parámetros y pesos en safetensors (55,6 GB de repositorio), el modelo declara una ventana de contexto máxima de 65.536 tokens para texto y 10.000 para visión en sus evaluaciones públicas. Su licencia Apache 2.0 y su compatibilidad con endpoints lo hacen relevante para equipos que necesitan decisiones calibradas y auditables en lugar de respuestas generativas difíciles de evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre Qwen3.5-27B, con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (texto), 10.000 tokens (visión) en evaluaciones públicas |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Sing VL S1 27B parte de Qwen3.5-27B y añade una cabeza de decisión tipada que opera sobre la última posición de entrada. La arquitectura combina atención bidireccional completa con Gated DeltaNet (GDN) causal, un mecanismo de estado recurrente que reduce el coste de secuencias largas. Cada pregunta se serializa como un prompt completo y el modelo puntúa los candidatos en orden original, sin generación autorregresiva, lo que permite una única pasada forward por pregunta.

El modelo procesa estado (texto o JSON) e imágenes de forma conjunta. Sin marcadores `<image>` explícitos, inserta los marcadores antes del texto de estado; con marcadores explícitos, espera uno por imagen en el orden de la lista. La evaluación pública se realizó con el adaptador Scheme1 v2, BF16 SDPA, una pasada forward por pregunta y temperatura 1, con un rango de área de imagen de 65.536 a 1.806.336 píxeles en el panel de visión. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Decisión tipada sobre texto y JSON: preguntas Choice, Noul (sí/no) y Score (escala de 2-10 niveles).
- Procesamiento multimodal de hasta cuatro imágenes por consulta, con inserción automática o explícita de marcadores.
- Salida de distribuciones de probabilidad por etiqueta candidata, no solo la etiqueta ganadora.
- Enrutamiento y selección de herramientas: resultados destacados en BFCL (97,40 de exactitud por caso) y API-Bank (86,81).
- Clasificación de intenciones y textos: BANKING77 (94,79 macro-F1) y CLINC150+OOS (96,93 macro-F1).
- Verificación de afirmaciones y detección de alucinaciones: HoVer (90,77) y RAGTruth (85,12 F1 en la clase alucinada).
- Razonamiento y conocimiento: MMLU (89,80), ARC-Challenge (97,35), GPQA Diamond (64,29) y GSM8K (84,84).
- Comprensión de documentos e infografías: InfographicVQA (99,18) y KIE CORD+FUNSD (96,47).
- Moderación de contenido multimodal: Hateful Memes (85,08).
- Soporte de tool calling y function calling implícito en las tareas de enrutamiento evaluadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas a modelos o herramientas: el modelo puede recibir la consulta del usuario y una lista de candidatos (APIs, agentes o modelos) y devolver la probabilidad de cada opción, apoyándose en sus resultados en BFCL y RouterBench para decidir qué recurso invocar.
- Clasificación de tickets de soporte: con BANKING77 y CLINC150+OOS como referencia, se puede integrar en un sistema de atención al cliente para asignar categoría e intención con umbrales de confianza calibrados.
- Verificación de respuestas en pipelines RAG: la función Noul permite comprobar si una afirmación generada está respaldada por el contexto, usando el F1 de 85,12 en RAGTruth como indicador de detección de alucinaciones.
- Moderación de contenido multimodal: con Hateful Memes y tareas de seguridad, el modelo puede puntuar imágenes y texto combinados para decidir si un contenido requiere revisión humana, devolviendo la probabilidad de cada nivel.
- Extracción y validación de documentos: en facturas, formularios e infografías (KIE CORD+FUNSD 96,47, InfographicVQA 99,18), el modelo puede responder preguntas de elección sobre campos extraídos y señalar inconsistencias.
- Evaluación de calidad de respuestas: la función Score permite puntuar salidas de otro modelo en una escala ordenada, útil para ranking automático o control de calidad en producción.
- Automatización de agentes web: con Mind2Web (95,68) y When2Call (90,42), puede decidir la siguiente acción o si conviene invocar una herramienta en un flujo multi-paso.
- Análisis de sentimiento y sarcasmo: iSarcasmEval (70,61 F1) y ACOS (64,49 F1) permiten clasificar opiniones y detectar ironía en reseñas o redes sociales.

## Benchmarks y rendimiento

| Benchmark | Métrica original | Resultado bruto | Skill |
|---|---|---:|---:|
| BFCL | exactitud por caso | 97,40 | 96,49 |
| API-Bank | exactitud | 86,81 | 86,56 |
| BANKING77 | macro-F1 | 94,79 | 94,72 |
| CLINC150+OOS | macro-F1 | 96,93 | 96,91 |
| MMLU | exactitud | 89,80 | 86,40 |
| MMLU-Pro | exactitud | 80,20 | 77,73 |
| GPQA Diamond | exactitud | 64,29 | 52,38 |
| ARC-Challenge | exactitud | 97,35 | 96,47 |
| GSM8K | exactitud | 84,84 | 82,01 |
| BBH (tareas de opción fija) | exactitud | 93,21 | 90,16 |
| HellaSwag | exactitud | 98,48 | 97,97 |
| WinoGrande | exactitud | 95,74 | 91,48 |
| MuSR | exactitud | 95,08 | 92,18 |
| RAGTruth | F1 clase alucinada | 85,12 | 69,15 |
| HoVer | exactitud | 90,77 | 81,54 |
| CV-Bench | exactitud | 90,09 | 83,65 |
| BLINK | exactitud | 89,18 | 83,25 |
| RealWorldQA | exactitud | 88,62 | 81,41 |
| CharXiv | exactitud | 88,91 | 85,21 |
| InfographicVQA | exactitud | 99,18 | 98,91 |
| Mind2Web | exactitud | 95,68 | 94,24 |
| Winoground | exactitud | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | exactitud | 96,47 | 94,19 |
| MMMU-Pro vision | exactitud | 61,39 | 55,71 |
| R-Bench-M | exactitud | 63,16 | 55,78 |
| HLE | exactitud | 13,17 | 0,00 |

Índice público de decisión 0.3: panel de texto 74,50 (140.178 peticiones, 0 errores) y panel de visión 84,2976 (12.210 peticiones, 0 errores). No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- El checkpoint completo en BF16 requiere al menos 80 GB de memoria en un solo acelerador para los ejemplos cortos, con memoria adicional para prompts largos.
- GPU recomendadas: A100 80 GB, H100 80 GB o aceleradores con capacidad equivalente. Para prompts de hasta 65.536 tokens conviene planificar memoria extra.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantización; no se publican pesos cuantizados en la información disponible.
- Opciones de despliegue: el adaptador de inferencia propio incluido en el repositorio (`inference/model.py`) con PyTorch y torchvision compatibles; compatible con endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluación pública usó una única pasada forward por pregunta en BF16 SDPA, lo que sugiere un coste bajo por consulta en comparación con generación autorregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sing VL S1 27B | 27,78 B | 65.536 texto / 10.000 visión | Decisión tipada multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-27B | 27 B (aprox.) | no disponible | Generación multimodal | no disponible | Hugging Face |
| Modelos generativos multimodales de tamaño similar | no disponible | no disponible | Generación abierta | variable | Hugging Face |

La información disponible no incluye comparaciones de rendimiento con alternativas concretas; los datos de la tabla reflejan solo lo publicado en la model card.

## Limitaciones y advertencias

- El modelo está diseñado para responder preguntas con nombre y etiquetas candidatas; no es un modelo generativo de texto libre y no debe usarse como tal.
- El número de imágenes por consulta está limitado a cuatro.
- El contexto máximo documentado es de 65.536 tokens para texto y 10.000 para visión; superar estos límites puede degradar las decisiones.
- Los resultados en tareas de razonamiento difícil son limitados: HLE 13,17 y ChessBench 29,62, lo que desaconseja su uso en dominios de alta complejidad simbólica.
- No se dispone de información sobre sesgos, idiomas soportados ni composición del entrenamiento, lo que dificulta evaluar riesgos de equidad y cobertura lingüística.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-27B puede tener condiciones adicionales que conviene verificar.
- El despliegue en BF16 exige al menos 80 GB de memoria; no hay cuantizaciones publicadas para entornos con menos VRAM.
- La calibración de probabilidades debe validarse en el dominio de producción antes de fijar umbrales de decisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Repositorio de inferencia incluido en el modelo: `inference/` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
