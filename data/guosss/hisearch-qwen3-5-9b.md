# guosss/HiSearch-Qwen3.5-9B

## Resumen

HiSearch-Qwen3.5-9B es un modelo de política de búsqueda (search policy) publicado por el usuario guosss, obtenido por ajuste fino de Qwen/Qwen3.5-9B mediante aprendizaje por refuerzo guiado por rúbricas (Fixed Rubric RL). El modelo no responde directamente a la pregunta: decide, en cada turno, si invoca una recuperación densa o una shell search restringida sobre el mismo corpus de Wikipedia, con un máximo de cinco llamadas por pregunta, hasta emitir una respuesta final.

El checkpoint publicado corresponde al paso 120 de entrenamiento y alcanza un Macro F1 de 58,93 con una media de 3,08 llamadas por pregunta en la evaluación asistida por herramientas. Se entrenó sobre Natural Questions y HotpotQA, y se evaluó en siete benchmarks de QA y multi-hop (NQ, HotpotQA, TriviaQA, PopQA, 2WikiMultiHopQA, MuSiQue y Bamboogle).

Su relevancia reside en que combina razonamiento multi-paso, uso de herramientas y control de presupuesto de llamadas en un único modelo de 9,4 mil millones de parámetros, con licencia Apache 2.0 y pesos en BF16 safetensors, lo que facilita su integración en pipelines de RAG agéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, clase `AutoModelForImageTextToText`), ajustado como política de búsqueda agéntica |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en BF16 (safetensors); no se documentan formatos cuantizados oficiales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), más tokenizer, processor, `system_prompt.txt` y `tools.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, una arquitectura transformer multimodal de la familia Qwen3.5 (cargada en la model card con `AutoModelForImageTextToText`), y se ajusta como política de decisión sobre herramientas. En cada turno el modelo emite una acción: una llamada a recuperación densa (top-3) sobre el corpus de Wikipedia, una llamada a una herramienta de shell restringida, o la respuesta final. El entorno externo ejecuta las llamadas y realimenta los resultados en la conversación hasta que se produce la respuesta final o se agota el límite de cinco llamadas.

El entrenamiento emplea Fixed Rubric RL: cinco criterios de proceso fijos complementan la recompensa por respuesta correcta. Los datos del ajuste corresponden a Natural Questions y HotpotQA; el dataset asociado es guosss/HiSearch-Data. El checkpoint liberado es el del paso 120. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni la existencia de fases adicionales de SFT, DPO o RLHF convencional.

## Capacidades

- Política de búsqueda adaptativa: elige entre recuperación densa y shell search según el estado de la conversación.
- Razonamiento multi-paso con hasta cinco llamadas a herramientas por pregunta.
- Uso de herramientas (tool calling) mediante un conjunto de esquemas proporcionado en `tools.json` y un prompt de sistema en `system_prompt.txt`.
- Respuesta a preguntas (QA) simples y multi-hop sobre Wikipedia.
- Generación de texto y conversación con plantilla de chat de Qwen (aplicada con `tools`).
- Gestión de presupuesto de llamadas, lo que permite controlar coste y latencia.
- Capacidad multimodal heredada del modelo base (clase image-text-to-text), aunque la model card no documenta casos de uso con imágenes.

## Casos de uso

- Atención de preguntas sobre Wikipedia a gran escala: el modelo decide cuándo recuperar y cuándo responder, con una media de 3,08 llamadas por pregunta, lo que reduce el número de recuperaciones frente a políticas que siempre recuperan.
- Sistemas de QA multi-hop en producción: útil en preguntas como las de HotpotQA o MuSiQue, donde se encadenan recuperaciones y el modelo gestiona el bucle de decisión.
- Agente RAG con presupuesto limitado: al fijar un máximo de cinco llamadas por consulta, se acota el coste de recuperación y la latencia máxima por petición.
- Evaluación comparativa de políticas de recuperación: el checkpoint sirve como línea base frente a políticas heurísticas (siempre densa, siempre shell) midiendo Macro F1 y llamadas medias.
- Integración en un entorno aislado de ejecución de herramientas: el modelo emite peticiones de shell restringida que se validan y ejecutan en un sandbox, y los resultados vuelven al contexto.
- Generación de respuestas finales tras recuperación: una vez recopilada la evidencia, el modelo redacta la respuesta con la información recuperada.
- Investigación en aprendizaje por refuerzo guiado por rúbricas: el checkpoint del paso 120 y el dataset publicado permiten reproducir y analizar el uso de criterios de proceso fijos.

## Benchmarks y rendimiento

Resultados de la model card (F1 de respuesta en escala 0-100; cada benchmark pesa por igual en Macro F1; 3.125 preguntas en total; evaluación asistida por herramientas):

| Benchmark | F1 |
|---|---:|
| NQ | 51,47 |
| HotpotQA | 63,75 |
| TriviaQA | 78,31 |
| PopQA | 56,24 |
| 2WikiMultiHopQA | 57,72 |
| MuSiQue | 35,53 |
| Bamboogle | 69,52 |
| **Macro F1** | **58,93** |
| Llamadas medias por pregunta | 3,08 |

No se han publicado comparaciones directas con otros modelos o políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo de pesos (9,41 mil millones de parámetros a 2 bytes por parámetro), más memoria para KV cache y activaciones; el repositorio ocupa 18,8 GB.
- Cuantización a 8 bits: entorno a 9-10 GB de pesos; a 4 bits: alrededor de 5-6 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; L40S o similares de 48 GB también son adecuadas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen ajustado; en cuantización de 8 o 4 bits es viable en GPUs de 12-16 GB (por ejemplo RTX 4080 o 3090).
- Despliegue: carga mediante Transformers con soporte de Qwen3.5, PyTorch, Accelerate y `huggingface_hub` (`device_map="auto"`, `dtype="auto"`). La model card no menciona configuraciones concretas para vLLM, llama.cpp, Ollama o TGI, y el repositorio no publica GGUF.
- Latencia y throughput: no disponibles. Hay que contar además con el coste y la latencia de la recuperación densa y de la ejecución en sandbox de la shell restringida, hasta cinco llamadas por pregunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Resultado publicado |
|---|---|---|---|---|---|
| HiSearch-Qwen3.5-9B | 9,41 B | No disponible | Apache 2.0 | Política de búsqueda híbrida con RL por rúbricas | Macro F1 58,93; 3,08 llamadas |
| HiSearch-Qwen3.5-4B | No disponible | No disponible | No disponible | Mismo esquema, checkpoint 4B | No disponible en la información |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | No disponible | Modelo general multimodal sin ajuste de política de búsqueda | No disponible |

No se dispone de datos comparativos con otras políticas de recuperación o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es autosuficiente: requiere un entorno de recuperación separado con el corpus de Wikipedia, un retriever denso top-3 y una herramienta de shell restringida. El repositorio excluye corpus, índice y servicios de ejecución.
- Seguridad: las peticiones de shell generadas deben validarse y ejecutarse en un entorno aislado; nunca deben pasarse comandos generados a una shell del host.
- Idioma: los metadatos solo declaran inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: presente en la respuesta final si la evidencia recuperada es insuficiente o contradictoria, especialmente en preguntas multi-hop.
- Límite operativo: máximo de cinco llamadas por pregunta; las preguntas que requieran más evidencia quedarán respondidas con información parcial.
- Sesgos: los benchmarks de evaluación corresponden a Wikipedia en inglés (NQ, HotpotQA, TriviaQA, PopQA, 2WikiMultiHopQA, MuSiQue, Bamboogle), por lo que el modelo está sesgado hacia el formato, el dominio y los estilos de pregunta de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 y el corpus de Wikipedia tienen sus propias condiciones que hay que revisar.
- Metadatos del Hub: el modelo registra 0 descargas y 0 likes, y se publicó el 24 de diciembre de 2026; es un artefacto reciente sin validación externa documentada.
- Resultados: las cifras proceden de la evaluación original asistida por herramientas del autor, no de una replicación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guosss/HiSearch-Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/guosss/HiSearch-Data
- Checkpoint 4B complementario: https://huggingface.co/guosss/HiSearch-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
