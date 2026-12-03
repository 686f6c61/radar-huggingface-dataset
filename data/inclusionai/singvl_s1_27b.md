# inclusionAI/SingVL_S1_27B

## Resumen

Sing VL S1 27B es un modelo multimodal de decisión desarrollado por inclusionAI, construido sobre la base de Qwen3.5-27B. A diferencia de los modelos generativos convencionales, su función principal es responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo probabilidades calibradas sobre etiquetas candidatas en lugar de texto libre. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada.

El modelo ofrece tres tipos de decisión tipada: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (evalúa la entrada contra 2-10 niveles ordenados y devuelve la probabilidad de cada nivel junto con el nivel esperado). Esta aproximación de "decisiones tipadas" lo orienta a tareas de enrutamiento, clasificación, verificación y evaluación automatizada más que a la generación abierta.

Con 27.781.427.952 parámetros y licencia Apache 2.0, el modelo se distribuye en formato safetensors con un repositorio de 55,6 GB. Su relevancia actual radica en que ofrece una alternativa determinista y probabilística a los LLM generativos para pipelines de decisión, con soporte para contexto largo (hasta 65.536 tokens en texto) y evaluación multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B, con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (texto); 10.000 tokens (visión) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Sing VL S1 27B se construye sobre Qwen3.5-27B y adopta una arquitectura híbrida que combina atención bidireccional completa con Gated DeltaNet (GDN) de tipo causal. Esta combinación permite procesar la pregunta completa como prompt y puntuar las etiquetas candidatas en la última posición de entrada, en lugar de generar texto autoregresivamente. El modelo acepta texto, JSON e imágenes (hasta cuatro por petición) y utiliza marcadores `<image>` para alinear las imágenes con su posición en el prompt.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que la evaluación pública se realizó con el adaptador Scheme1 v2, BF16 SDPA, una pasada forward por pregunta, orden original de candidatos y temperatura 1. El adaptador de inferencia descargable utiliza el mismo esquema de atención y lectura de candidatos con preprocesamiento nativo de Transformers y batching de preguntas de texto.

## Capacidades

- Decisión tipada con tres modos: Choice (selección entre opciones con probabilidad por candidato), Noul (probabilidad de proposición sí/no) y Score (puntuación en 2-10 niveles ordenados con nivel esperado).
- Procesamiento multimodal: acepta hasta cuatro imágenes junto con texto o JSON en una misma petición.
- Respuesta a preguntas con nombre sobre estado textual o JSON, codificando cada pregunta como prompt completo.
- Soporte de tool calling y enrutamiento de funciones (evaluado en BFCL, ToolRet, API-Bank, When2Call).
- Clasificación de intenciones y enrutamiento (BANKING77, CLINC150+OOS, RouterBench).
- Verificación de hechos y detección de alucinaciones (HoVer, RAGTruth, ContractNLI, ANLI, NLI4CT).
- Razonamiento matemático y lógico en formato de decisión (GSM8K, CLadder, ARC, BBH, MMLU-Pro).
- Comprensión de documentos e infografías (InfographicVQA, KIE CORD+FUNSD, CharXiv).
- Evaluación de agentes e interacción web (Mind2Web, SGD/SGD-X).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar la intención de un mensaje entrante entre un conjunto cerrado de categorías (Choice) con probabilidad calibrada, integrándose en un sistema de triaje que derive cada caso al departamento adecuado. Su evaluación en BANKING77 (94,79 macro-F1) y CLINC150+OOS (96,93 macro-F1) respalda este uso.
- Verificación de respuestas en pipelines RAG: dado un contexto recuperado y una respuesta generada, el modelo puede emitir una decisión Noul sobre si la afirmación está respaldada, o una decisión Score sobre el grado de fidelidad. Su F1 de 85,12 en la clase alucinada de RAGTruth y 90,77 de accuracy en HoVer lo hacen adecuado para filtrado automático.
- Selección de herramientas en agentes: con decisiones Choice sobre un catálogo de funciones, el modelo decide qué herramienta invocar y con qué probabilidad, evaluado en BFCL (97,40 de exactitud por caso) y When2Call MCQ (90,42).
- Moderación de contenido multimodal: clasificación de memes e imágenes con texto (Hateful Memes, 85,08 de accuracy) y decisiones Score sobre niveles de toxicidad, útil para sistemas de revisión que requieren umbrales graduados.
- Extracción y validación de documentos: con hasta cuatro imágenes por petición, el modelo puede responder preguntas de tipo Choice o Noul sobre campos de facturas, formularios o infografías (InfographicVQA 99,18; KIE 96,47), sustituyendo a pipelines OCR + reglas en tareas de verificación estructurada.
- Evaluación automatizada de calidad: el modo Score permite puntuar salidas de otros modelos (respuestas, resúmenes, textos generados) en escalas ordenadas de 2 a 10 niveles con probabilidad por nivel y nivel esperado, lo que facilita métricas continuas y comparables en procesos de evaluación de LLM.
- Clasificación de riesgo y phishing: decisiones binarias o graduadas sobre correos, URLs o mensajes (PhishNChips, 80,25 de accuracy) para sistemas de seguridad que necesitan probabilidad calibrada en lugar de texto generado.

## Benchmarks y rendimiento

Resultados publicados en la model card (Public Decision Index 0.3: Text 74,50; Vision 84,496). Se muestran los benchmarks más representativos.

| Benchmark | Métrica original | Raw | Skill |
|---|---:|---:|---:|
| BFCL | exactitud por caso | 97,40 | 96,49 |
| ToolRet | nDCG@10 | 73,01 | 68,84 |
| API-Bank | accuracy | 86,81 | 86,56 |
| BANKING77 | macro-F1 | 94,79 | 94,72 |
| CLINC150+OOS | macro-F1 | 96,93 | 96,91 |
| MMLU | accuracy | 89,80 | 86,40 |
| MMLU-Pro | accuracy | 80,20 | 77,73 |
| GPQA Diamond | accuracy | 64,29 | 52,38 |
| GSM8K | accuracy | 84,84 | 82,01 |
| ARC-Challenge | accuracy | 97,35 | 96,47 |
| HellaSwag | accuracy | 98,48 | 97,97 |
| WinoGrande | accuracy | 95,74 | 91,48 |
| BBH fixed-option | accuracy | 93,21 | 90,16 |
| RAGTruth (clase alucinada) | F1 | 85,12 | 69,15 |
| HoVer | accuracy | 90,77 | 81,54 |
| ContractNLI | macro-F1 | 86,67 | 80,72 |
| CV-Bench | accuracy | 90,09 | 83,65 |
| BLINK | accuracy | 89,18 | 83,25 |
| RealWorldQA | accuracy | 88,62 | 81,41 |
| CharXiv | accuracy | 88,91 | 85,21 |
| InfographicVQA | accuracy | 99,18 | 98,91 |
| Mind2Web | accuracy | 95,68 | 94,24 |
| MMMU-Pro vision | accuracy | 61,39 | 55,71 |
| HLE | accuracy | 13,17 | 0,00 |

No se dispone de comparaciones directas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 requiere al menos 80 GB de memoria de acelerador para los ejemplos cortos, con memoria adicional para prompts largos (hasta 65.536 tokens en texto).
- GPU recomendadas: A100 80 GB, H100 80 GB u otras aceleradoras con 80 GB o más para el checkpoint BF16 completo en un solo dispositivo.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en BF16 sin cuantización; la información disponible no detalla opciones de cuantización.
- Opciones de despliegue: el modelo se distribuye con un adaptador de inferencia propio (`inference/model.py`) que requiere Python 3.12, PyTorch y torchvision compatibles con el hardware. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card indica una pasada forward por pregunta y temperatura 1 en la evaluación pública, pero no publica métricas de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Sing VL S1 27B se posiciona como modelo de decisión tipada sobre Qwen3.5-27B, una categoría poco habitual frente a los LLM generativos convencionales, por lo que la comparación directa con alternativas de la misma categoría no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Categoría |
|---|---:|---|---|---|
| Sing VL S1 27B | 27,78 B | 65.536 (texto) | Apache 2.0 | Decisión multimodal tipada |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: está diseñado para responder preguntas con nombre y devolver probabilidades sobre etiquetas candidatas, por lo que no es adecuado para tareas de generación abierta o conversación.
- El rendimiento en HLE es muy bajo (13,17 de accuracy raw, 0,00 en skill), lo que indica limitaciones severas en razonamiento de alta dificultad.
- Los resultados en ChessBench (29,62), Humicroedit (68,84), SATA-Bench (54,55) y R-Bench-M (63,16) muestran debilidades en dominios específicos de razonamiento especializado.
- El contexto de visión está limitado a 10.000 tokens y a un máximo de cuatro imágenes por petición, con un rango de área de imagen de 65.536 a 1.806.336 píxeles en la evaluación.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni técnicas de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero la información disponible no incluye términos adicionales de responsabilidad o restricciones de uso.
- El despliegue requiere hardware de al menos 80 GB de VRAM en BF16, lo que limita su uso en entornos con GPUs de consumo.
- No se han publicado datos sobre cuantización, lo que impide confirmar la viabilidad de despliegues en hardware más modesto.
- La fecha de creación del repositorio (2026-12-01) y el número reducido de descargas (562) y likes (3) sugieren un modelo reciente con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Repositorio de inferencia incluido en el modelo: `inclusionAI/SingVL_S1_27B/inference` (referenciado en la model card)
- Paper, blog, repositorio adicional o demo: no disponibles en la información proporcionada.
