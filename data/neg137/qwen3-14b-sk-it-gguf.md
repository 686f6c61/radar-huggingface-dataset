# neg137/Qwen3-14B-sk-it-GGUF

## Resumen

Qwen3-14B-sk-it-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3-14B-sk-it (v1), un ajuste fino supervisado (SFT) en eslovaco construido sobre slovak-nlp/Qwen3-14B-sk, que a su vez deriva de la familia Qwen3 de Alibaba. Lo publica el usuario neg137 y está pensado para ejecutarse localmente con llama.cpp, Ollama o LM Studio, sin necesidad de infraestructura de GPU de datacenter. El problema que aborda es la falta de modelos de instrucciones de calidad media (14B) específicamente alineados para eslovaco, un idioma con poca cobertura en los grandes modelos multilingües.

El modelo conserva la arquitectura Qwen3ForCausalLM con 14.768.307.200 parámetros y un contexto nativo de 40.960 tokens, aunque el ajuste fino se realizó con max_seq_length de 8.192. El repositorio contiene únicamente la cuantización Q4_K_M (9,0 GB), generada con llama.cpp. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

Es relevante ahora porque demuestra el patrón de adaptación de un modelo base fuerte a un idioma de bajos recursos mediante SFT con datos nativos y traducidos, y porque incluye una evaluación sobre el benchmark eslovaco sk-bench (216 de 269 tareas). Los resultados, si bien modestos en instrucciones estrictas (37,32% en ifeval_sk), son sólidos en conocimiento (71,20%) y clasificación (81,08%), lo que orienta sobre su idoneidad real en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 nativo; ajuste fino con max_seq_length=8.192 |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repo; 9,0 GB) |
| Idiomas soportados | Eslovaco (principal), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 14,8B parámetros, heredado de slovak-nlp/Qwen3-14B-sk y ajustado mediante SFT con LoRA sobre 125.946 ejemplos de entrenamiento y 1.271 de validación (127.217 conversaciones totales, 265,15 MB en JSONL). El dataset combina recursos nativos eslovacos con datos traducidos y curados de código abierto, cubriendo chat multi-turno, gramática y ortografía eslovaca, conocimiento enciclopédico, comprensión lectora y RAG, seguimiento estricto de instrucciones (IFEval), programación, matemáticas y razonamiento paso a paso. La plantilla usada es Qwen3 ChatML, con un 95,0% de conversaciones en modo no-thinking y un 5,0% con trazas de razonamiento etiquetas think.

Una decisión destacable es que el chat_template embebido en el GGUF desactiva el modo thinking por defecto, coherente con la distribución del dataset. Esto evita que el modelo emita bloques de razonamiento no deseados en Ollama, LM Studio o llama.cpp sin necesidad de flags adicionales. No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa); las capacidades provienen del Qwen3 base. El ajuste se realizó con contexto de 8.192 tokens pese a que el modelo soporta 40.960 nativos, lo que puede afectar al rendimiento en ventanas muy largas.

## Capacidades

- Generación de texto conversacional en eslovaco e inglés, con plantilla ChatML y modo no-thinking por defecto.
- Razonamiento y conocimiento enciclopédico: 71,20% de media en la categoría Knowledge & Reasoning de sk-bench.
- Comprensión lectora y QA sobre documentos (RAG): 54,22% de media, con 89,56% en belebele.
- Clasificación de texto: sentimiento, NLI, hate speech y toxicidad, con 81,08% de media.
- Gramática y morfología eslovaca: 68,00% en skj1.
- Programación y matemáticas: incluidas en el dataset de SFT, aunque sin métricas desglosadas publicadas.
- Seguimiento de instrucciones estrictas: 37,32% en ifeval_sk (métrica débil).
- Soporte de tool calling / function calling: no documentado explícitamente en la model card.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente en eslovaco: el modelo gestiona conversaciones multi-turno con hasta 8.192 tokens efectivos de contexto (40.960 nativos en teoría), suficiente para historiales de soporte e integración con bases de conocimiento vía RAG.
- Clasificación automática de reseñas y comentarios: con un 95,15% en sklep_sentiment y 89,94% en movie_review, es adecuado para etiquetar sentimiento y moderar contenido en pipelines de análisis de opinión.
- Moderación de contenido: 79,38% en sklep_hate_speech y 70,03% en toxic_sk permiten usarlo como filtro previo en foros y redes sociales eslovacas, siempre con revisión humana.
- Asistente de gramática y ortografía: 68,00% en skj1 lo hace útil para corrección y reescritura de textos, aunque requiere validación en producción por el margen de error.
- Generación aumentada por recuperación (RAG) sobre documentación interna: 63,96% en sklep_qa y 52,44% en multi_wiki_qa indican un rendimiento aceptable para responder preguntas sobre corpus cerrados.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (9,0 GB), puede ejecutarse en una GPU consumer de 16 GB o incluso en CPU con llama.cpp, lo que facilita prototipos y entornos con requisitos de privacidad.
- Evaluación comparativa de modelos eslovacos: sirve como referencia SFT de 14B para contrastar con modelos más grandes o con cuantizaciones superiores en experimentos de investigación.

## Benchmarks y rendimiento

Evaluación sobre sk-bench con el checkpoint Q4_K_M, temperatura 0,0, contexto 8.192/16.384 y modo no-thinking, en una NVIDIA Tesla T4 de 16 GB. Cubre 216 de 269 tareas (25 datasets, 5 de 6 categorías).

| Categoría | Puntuación media (%) |
|---|---|
| Media de 5 categorías | 62,36 |
| Knowledge & Reasoning | 71,20 |
| Reading & QA | 54,22 |
| Classification | 81,08 |
| Generation | no evaluada (datasets no disponibles) |
| Instruction (ifeval_sk) | 37,32 |
| Grammar & Morphology (skj1) | 68,00 |

| Dataset destacado | Puntuación (%) | Métrica |
|---|---|---|
| sklep_sentiment | 95,15 | avg_all |
| belebele | 89,56 | em_relaxed |
| movie_review | 89,94 | avg_all |
| arc | 86,83 | em_relaxed |
| driving_test | 84,88 | em_relaxed |
| slovakcopa | 83,00 | em_relaxed |
| sklep_rte | 81,48 | avg_all |
| mmlu | 67,31 | em_relaxed |
| truthfulqa | 66,77 | em_relaxed |
| slovak_tests_qa | 26,97 | avg_all |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,0 GB para el archivo Q4_K_M, más overhead de contexto; con 8.192 tokens de contexto conviene reservar 12-16 GB.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) es la usada en la evaluación oficial; también válidas RTX 4080/4090 (16-24 GB), A100 y H100 para mayor throughput.
- Cabe en GPU consumer: sí, en modelos con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En 12 GB requeriría cuantizaciones menores no incluidas en el repo.
- Opciones de despliegue: Ollama (ollama run hf.co/neg137/Qwen3-14B-sk-it-GGUF:Q4_K_M), llama.cpp (llama-cli), LM Studio. vLLM y TGI no están documentados para este GGUF.
- Parámetros de muestreo recomendados: temperature 0,7, top_p 0,8, num_ctx 8.192.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-14B-sk-it-GGUF (este) | 14,8B | 40.960 nativo / 8.192 SFT | sk, en | Apache 2.0 | GGUF Q4_K_M | SFT eslovaco, sk-bench 62,36 media |
| slovak-nlp/Qwen3-14B-sk (base) | 14,8B | 40.960 | sk, en | Apache 2.0 | safetensors | Modelo base sin SFT de instrucciones |
| Qwen3-14B (original) | 14,8B | 40.960 | multilingüe | Apache 2.0 | safetensors, GGUF | Mejor cobertura multilingüe, sin foco eslovaco |
| Modelos eslovacos de menor tamaño (p. ej. variantes 7B) | ~7B | variable | sk, en | variable | variable | Menor coste de inferencia, menor capacidad |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una versión experimental v1: el propio autor la describe como primer intento, por lo que la calidad puede ser inconsistente.
- Rendimiento débil en seguimiento estricto de instrucciones (37,32% en ifeval_sk), lo que desaconseja su uso en flujos que exijan formato y restricciones muy precisas sin validación posterior.
- Comprensión lectora y QA limitadas en algunos conjuntos (26,97% en slovak_tests_qa), con riesgo de respuestas incorrectas en preguntas complejas.
- Riesgo de alucinación inherente a los modelos de 14B; no se han publicado evaluaciones específicas de factualidad más allá de truthfulqa (66,77%).
- Sesgos no documentados: no hay análisis de sesgos de género, etnia o políticos en la model card.
- Cobertura de idiomas limitada a eslovaco e inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- El ajuste se hizo con contexto de 8.192 tokens pese a los 40.960 nativos; usar ventanas mayores puede degradar la calidad.
- Solo se distribuye Q4_K_M; no hay versiones de mayor precisión (Q5, Q6, Q8) ni safetensors del modelo ajustado en este repo.
- La evaluación se realizó sobre el checkpoint cuantizado, por lo que las puntuaciones en bf16 podrían ser ligeramente superiores.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento (algunos con posibles restricciones de atribución).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/neg137/Qwen3-14B-sk-it-GGUF
- Modelo base: https://huggingface.co/slovak-nlp/Qwen3-14B-sk
- Benchmark sk-bench: https://github.com/slovak-nlp/sk-bench
- Dataset skquad: https://huggingface.co/datasets/TUKE-DeutscheTelekom/skquad
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
