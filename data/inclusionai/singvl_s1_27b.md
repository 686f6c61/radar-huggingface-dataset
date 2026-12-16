# inclusionAI/SingVL_S1_27B

## Resumen

Sing VL S1 27B es un modelo multimodal de decisión desarrollado por inclusionAI, construido sobre la base de Qwen3.5-27B. A diferencia de un LLM generativo convencional, su función es responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo distribuciones de probabilidad sobre etiquetas candidatas en lugar de texto libre. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada.

El modelo soporta tres tipos de tarea: Choice (selección de una opción con probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (valoración sobre 2-10 niveles ordenados con probabilidad por nivel y nivel esperado). Con 27.781.427.952 parámetros y licencia Apache 2.0, está orientado a aplicaciones de enrutamiento, clasificación, verificación de afirmaciones y evaluación multimodal donde se requiere una decisión tipada y calibrada en lugar de generación abierta.

Su relevancia actual radica en que propone un paradigma distinto al de los modelos generativos: decisiones estructuradas y probabilísticas sobre entradas multimodales, con métricas publicadas en un índice propio (Public Decision Index 0.3) que cubre 43 benchmarks de texto y 11 de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens en texto y 10.000 tokens en visión (según la evaluación publicada) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sing VL S1 27B se construye sobre Qwen3.5-27B y adopta un esquema de decisión tipada: cada pregunta se serializa como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. La arquitectura combina atención bidireccional completa con Gated DeltaNet (GDN) causal, lo que permite procesar tanto texto/JSON como hasta cuatro imágenes en una única pasada de forward. El modelo no genera texto libre, sino distribuciones de probabilidad sobre opciones, niveles o proposiciones sí/no.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación publicada se realizó con BF16 SDPA, una pasada de forward por pregunta, orden original de candidatos y temperatura 1. El adaptador actual sigue el trabajo SingVL S1 4B #436 con pesos de 27B; la ejecución original de visión utilizó un preprocesamiento de imagen distinto y no se reportan nuevas puntuaciones completas del conjunto.

## Capacidades

- Decisión tipada sobre texto y JSON: selección de opciones (Choice), verificación de proposiciones sí/no (Noul) y valoración ordinal en 2-10 niveles (Score).
- Procesamiento multimodal: hasta cuatro imágenes por consulta, con marcadores `<image>` explícitos o inserción automática antes del texto de estado.
- Razonamiento y conocimiento general evaluado en MMLU (90,34), MMLU-Pro (81,30), GPQA Diamond (67,35), ARC-Challenge (97,61) y HellaSwag (98,59).
- Razonamiento matemático y lógico: GSM8K (83,21), CLadder (97,70), BBH (96,53), MuSR (93,35) y CRUXEval (91,75).
- Soporte de tool calling y enrutamiento: BFCL (97,70), ToolRet (73,14) y API-Bank (86,42).
- Verificación de afirmaciones y detección de alucinaciones: HoVer (90,90) y RAGTruth (F1 85,02 en clase alucinada).
- Capacidades de visión: CV-Bench (90,33), BLINK (88,66), RealWorldQA (87,78), CharXiv (88,53), InfographicVQA (99,59), Mind2Web (96,20) y KIE (96,43).
- Clasificación de intenciones y moderación: BANKING77 (94,09), CLINC150+OOS (97,71) y Hateful Memes (85,33).
- No se documenta modo de pensamiento explícito ni capacidades de audio.

## Casos de uso

- Enrutamiento de consultas a modelos o herramientas: el modelo puede evaluar una pregunta de usuario contra un conjunto de candidatos (Choice) y devolver la probabilidad de cada ruta, integrándose en pipelines de orquestación con BFCL (97,70) y RouterBench como referencia.
- Verificación de afirmaciones en pipelines RAG: con Noul y Score puede comprobar si una respuesta generada está respaldada por el contexto recuperado, usando HoVer (90,90) y RAGTruth (F1 85,02) como métricas de referencia.
- Clasificación de intenciones en atención al cliente: sobre texto de conversación, BANKING77 (94,09) y CLINC150+OOS (97,71) indican buen rendimiento en categorización de consultas con etiquetas predefinidas.
- Evaluación multimodal de documentos e infografías: con hasta cuatro imágenes por consulta y InfographicVQA (99,59) y KIE (96,43), es adecuado para extraer decisiones estructuradas de capturas, formularios o gráficos.
- Moderación de contenido multimodal: Hateful Memes (85,33) y PhishNChips (90,80) muestran capacidad para decisiones binarias de seguridad sobre texto e imagen.
- Selección de herramientas y APIs en agentes: ToolRet (73,14) y API-Bank (86,42) respaldan su uso como componente de decisión en agentes que eligen entre herramientas disponibles.
- Puntuación ordinal de calidad: con Score (2-10 niveles) puede valorar reseñas, respuestas o candidatos generados, devolviendo nivel esperado y distribución de probabilidad.
- Evaluación de razonamiento visual: CV-Bench (90,33) y BLINK (88,66) lo hacen apto para tareas de comparación y razonamiento sobre pares de imágenes.

## Benchmarks y rendimiento

Public Decision Index 0.3:

| Panel | Public Index | Peticiones completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 75,76 | 140.178 | 0 |
| Visión | 84,5116 | 12.210 | 0 |

Resultados destacados de visión (11 benchmarks):

| Benchmark | Accuracy | Skill |
|---|---:|---:|
| CV-Bench | 90,33 | 84,05 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,78 | 80,02 |
| CharXiv | 88,53 | 84,71 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 96,20 | 94,93 |
| Winoground | 95,75 | 91,50 |
| KIE (CORD+FUNSD) | 96,43 | 94,12 |
| Moderation (Hateful Memes) | 85,33 | 70,65 |
| R-Bench-M | 63,16 | 55,78 |
| MMMU-Pro vision | 62,37 | 56,84 |

Resultados destacados de texto (43 benchmarks, selección):

| Benchmark | Métrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| MMLU | accuracy | 90,34 | 87,12 |
| MMLU-Pro | accuracy | 81,30 | 78,97 |
| GPQA Diamond | accuracy | 67,35 | 56,46 |
| ARC-Challenge | accuracy | 97,61 | 96,81 |
| HellaSwag | accuracy | 98,59 | 98,12 |
| GSM8K | accuracy | 83,21 | 80,09 |
| BBH | accuracy | 96,53 | 94,97 |
| MuSR | accuracy | 93,35 | 89,43 |
| CLadder | accuracy | 97,70 | 95,40 |
| CRUXEval | accuracy | 91,75 | 86,92 |
| HoVer | accuracy | 90,90 | 81,80 |
| RAGTruth | F1 clase alucinada | 85,02 | 68,94 |
| HLE | accuracy | 17,17 | 0,91 |

Los benchmarks marcados en la model card con † (RouterBench, SGD/SGD-X, MMLU, ARC-Easy, ARC-Challenge, SimpleBench) se reportan por separado en el Decision Index y se excluyen del Text Index.

## Requisitos de hardware

- El ejemplo de la model card carga el checkpoint completo en BF16 en un único dispositivo y recomienda un acelerador con al menos 80 GB de memoria para los ejemplos cortos, con memoria adicional para prompts largos.
- GPU recomendadas: A100 80 GB, H100 80 GB o superiores; no cabe en GPUs de consumo con 24 GB en BF16.
- No se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI; el uso publicado es mediante Transformers con el código de inferencia incluido en el repositorio.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de comparativas directas con modelos de decisión tipada equivalentes en la información proporcionada. Como referencia de la misma familia, la model card menciona SingVL S1 4B (#436), pero sin tabla comparativa de parámetros, contexto y rendimiento. No disponible.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre, sino distribuciones sobre etiquetas candidatas; no debe usarse como un chat generalista.
- Los resultados publicados corresponden a un adaptador de evaluación concreto (Scheme1 v2, BF16 SDPA, temperatura 1, orden original de candidatos); cambios en el preprocesamiento o en el adaptador pueden alterar las puntuaciones.
- La ejecución original de visión utilizó un preprocesamiento de imagen distinto y no se reportan nuevas puntuaciones completas del conjunto.
- El rendimiento en HLE es bajo (17,17 de accuracy, 0,91 de skill), lo que indica limitaciones en razonamiento de alta dificultad.
- Benchmarks como Humicroedit (69,56), R-Bench-M (63,16) y MMMU-Pro vision (62,37) muestran margen de mejora en tareas específicas.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento.
- No se especifican los idiomas soportados; el material publicado está en inglés.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de uso responsable.
- El tamaño del repositorio (111,1 GB) y los requisitos de 80 GB de VRAM limitan el despliegue en entornos con recursos restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Resultados del Public Decision Index (dataset): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/2b885a33024c1ad0147400ad9bfa54f532a6aa07
- Pull request del adaptador SingVL S1 4B #436: https://github.com/apolinario/decision-index/pull/436
