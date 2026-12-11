# harishvs/swiftpick-30B-A3B

## Resumen

swiftpick-30B-A3B es un modelo de decisión para flujos agénticos, desarrollado por harishvs y entrenado con la librería strands-decider. A diferencia de un LLM generativo, no produce texto libre: elige entre conjuntos de opciones y puntúa elementos en una escala ordenada, y cada respuesta va acompañada de una confianza calibrada. Está pensado para las decisiones "rutinarias" dentro de un agente (enrutado de modelo, selección de herramienta, verificación de argumentos, triaje, guardarraíles, evaluaciones), dejando las decisiones complejas a un LLM.

Técnicamente es un adaptador LoRA más una pequeña cabeza de lectura (readout head) sobre el modelo base nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16, un decoder de mezcla de expertos (MoE) de 31B parámetros totales que activa unos 3B por token. El adaptador y la cabeza se entrenaron únicamente sobre el decoder de texto del modelo base; servido con la opción multimodal, los mismos pesos leen también imagen, vídeo y audio mediante los encoders congelados del base, aunque ese uso no fue entrenado.

El modelo maneja tres tipos de pregunta tipada: noul (sí/no), choice (una entre N opciones) y score (un nivel en una escala ordenada). Su relevancia actual radica en que ofrece una alternativa determinista y con confianza explícita a usar un LLM completo para decisiones de clasificación dentro de pipelines agénticos, reduciendo coste y latencia por decisión. El repositorio pesa 0,6 GB y la licencia es la NVIDIA Open Model Agreement, heredada del base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE decoder (Nemotron-H) con adaptador LoRA y cabeza de lectura para decisiones tipadas |
| Parámetros totales | 31B (modelo base); adaptador LoRA + cabeza de lectura en este repo |
| Parámetros activos | ~3B por token (MoE del base) |
| Longitud de contexto | no disponible (evaluado a ventana de 4096 en JevBench) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (nvidia-open-model-agreement) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre el decoder MoE Nemotron-3-Nano-Omni-30B-A3B, con una cabeza de lectura adicional que puntúa las opciones de una pregunta tipada. La inferencia se realiza en un único forward pass del decoder, sin generación autoregresiva de texto: el modelo lee la entrada y emite directamente una puntuación por opción junto con una confianza calibrada. El adaptador y la cabeza se entrenaron exclusivamente sobre el decoder de texto del base (implementación `nemotron_h` de transformers, sin el código de Hub del base).

El entrenamiento empleó un inventario amplio de datasets de clasificación y comprensión, entre ellos ag_news, dbpedia_14, yahoo_answers_topics, 20_newsgroups, banking77, clinc_oos, amazon_massive_intent, emotion, sst5, glue, boolq, paws, PubMedQA, hotpotqa, Boardgame-QA, ruletaker, vitaminc, civil_comments, measuring-hate-speech, HelpSteer2 y yelp_review_full, entre otros. El código de entrenamiento, la receta y el config están en el repositorio strands-decider, en la rama `nemotron-30b-a3b` y el tag `swiftpick-30B-A3B-v1-mm`; la rama `main` y las releases de strands-decider no pueden cargar este base todavía.

## Capacidades

- Clasificación tipada de opciones: preguntas noul (sí/no), choice (una entre N) y score (nivel en escala ordenada).
- Confianza calibrada por respuesta, apta para umbrales y guardarraíles.
- Selección de herramienta y enrutado de modelo dentro de flujos agénticos.
- Verificación de argumentos y comprobación de consistencia en llamadas a herramientas.
- Triaje y clasificación de documentos, tickets o reseñas.
- Evaluación automática de respuestas (adecuación, calidad) sobre escalas.
- Lectura multimodal zero-shot (imagen, vídeo, audio) mediante los encoders congelados del base, sin entrenamiento específico en esa modalidad.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Enrutado de modelo en un agente: dado un prompt, el modelo elige entre un conjunto de LLM candidatos (choice) con confianza calibrada, permitiendo derivar consultas simples a modelos pequeños y reservar los grandes para las complejas.
- Selección de herramienta: en un agente con N herramientas disponibles, el modelo puntúa cada opción en un único forward pass y devuelve la más probable junto con su confianza, lo que permite aplicar umbrales antes de ejecutar.
- Guardarraíles de contenido: preguntas noul sobre si una entrada cumple una política (spam, toxicidad, tema prohibido) con confianza explícita para decidir si se bloquea o se escala a revisión humana.
- Triaje de tickets de soporte: clasificación de mensajes entrantes en categorías (banking77, clinc_oos) y asignación de prioridad mediante preguntas score, reduciendo el coste frente a usar un LLM generativo por cada ticket.
- Evaluación automática de calidad: puntuación de respuestas generadas en escalas ordenadas (adecuación, HelpSteer2) para construir pipelines de evaluación de LLM sin depender de un juez generativo.
- Verificación de argumentos en llamadas a herramientas: comprobación de que los parámetros de una llamada son coherentes con la intención del usuario antes de ejecutarla, usando preguntas noul y choice.
- Clasificación de documentos y noticias: categorización en taxonomías amplias (dbpedia_14, 20_newsgroups, arxiv-classification) con una sola pasada y confianza por etiqueta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluación | Métrica | Valor | n |
|---|---|---|---|
| JevBench public (ventana 4096) | accuracy | 0,7922 | 231 |
| Held-out short tasks | accuracy | 0,689 | 6000 |
| Boardgame | accuracy | 0,829 | 900 |
| ContractNLI | accuracy | 0,875 | 1026 |
| HotpotQA (held out) | accuracy | 0,886 | 959 |
| MuSiQue | accuracy | 0,935 | 1199 |
| MuSiQue, answerable | accuracy | 0,947 | 599 |
| MuSiQue, unanswerable | accuracy | 0,923 | 600 |
| Adequacy HelpSteer2 | accuracy | 0,744 | 234 |
| Gen: adequacy | accuracy | 0,868 | 302 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA y la cabeza (0,6 GB); la inferencia requiere cargar el modelo base completo Nemotron-3-Nano-Omni-30B-A3B en BF16.
- VRAM estimada para el base en BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché; no disponible una estimación oficial.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para el base en BF16. No se documenta soporte de cuantización para reducir requisitos.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16 sin cuantización, y no se dispone de información sobre variantes cuantizadas.
- Opciones de despliegue: la librería strands-decider con el tag `swiftpick-30B-A3B-v1-mm`; el base puede servirse con transformers (`nemotron_h` para texto, `nemotron_h_omni` con `--multimodal`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos de decisión tipada comparables de la misma categoría.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre; solo elige entre opciones o puntúa en escalas.
- El uso multimodal (imagen, vídeo, audio) es zero-shot y no fue entrenado; los resultados en medios deben interpretarse con cautela.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El código necesario para cargar el modelo está en una rama y un tag concretos, no en `main` ni en las releases de strands-decider, lo que complica su adopción.
- Licencia NVIDIA Open Model Agreement: revisar los términos para uso comercial, redistribución y despliegue en producción.
- Riesgo de alucinación y sesgo: como clasificador calibrado puede asignar alta confianza a decisiones erróneas en distribuciones alejadas del entrenamiento; no se documentan análisis de sesgo.
- Idiomas soportados no documentados; el rendimiento fuera de inglés es incierto.
- Longitud de contexto no documentada; las evaluaciones se realizaron a ventana de 4096, por lo que no se garantiza comportamiento con entradas más largas.

## Enlaces

- Hugging Face: https://huggingface.co/harishvs/swiftpick-30B-A3B
- Repositorio strands-decider: https://github.com/harishvs/strands-decider
- Rama nemotron-30b-a3b: https://github.com/harishvs/strands-decider/tree/nemotron-30b-a3b
- Tag swiftpick-30B-A3B-v1-mm: https://github.com/harishvs/strands-decider/tree/swiftpick-30B-A3B-v1-mm
- Config de entrenamiento: https://github.com/harishvs/strands-decider/blob/swiftpick-30B-A3B-v1-mm/configs/v1/swiftpick-30B-A3B-nemotron-v1.yaml
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
