# mradermacher/Notesmith-Lite-1.7B-i1-GGUF

## Resumen
Notesmith-Lite-1.7B-i1-GGUF es la versión cuantizada en formato GGUF, elaborada por mradermacher, del modelo Notesmith-Lite-1.7B de JayKayDude. Se trata de un modelo de 1.728.801.600 parámetros (aproximadamente 1.7B) orientado a la tarea de resumen y generación de notas, en particular notas de reuniones, transcripciones y contenido conversacional. La model card lo etiqueta como "lfm3", lo que sugiere una base del linaje Liquid Foundation Model 3, aunque el autor no detalla la arquitectura subyacente.

La relevancia de esta publicación está en su enfoque "on-device": el paquete incluye más de 25 cuantizaciones GGUF con pesos de imatrix, desde IQ1_S (~0.6 GB) hasta Q6_K (~1.5 GB), lo que permite ejecutar el modelo en equipos de consumo e incluso en portátiles sin GPU dedicada. Es una alternativa ligera y especializada para pipelines de resumen de reuniones y transcripciones en inglés y español, con licencia lfm1.0.

El repositorio ocupa 21.3 GB por la acumulación de todos los ficheros de cuantización, pero cualquier usuario solo descarga el GGUF que necesite. El modelo está pensado para inferencia local con llama.cpp, Ollama y herramientas compatibles con GGUF, y no incluye ni publica resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como lfm3, familia Liquid Foundation Model 3; detalles del transformer no publicados) |
| Parametros totales | 1.728.801.600 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | lfm1.0 (other); ver LICENSE en el repositorio |
| Formato de pesos | GGUF (cuantizado); el modelo base en Hugging Face está en formato transformers |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna más allá de la etiqueta "lfm3" que indica que el modelo base pertenece a la familia Liquid Foundation Model 3. La model card de la cuantización no especifica número de capas, cabezas de atención, tipo de atención ni mecanismos híbridos. El pipeline declarado en el Hub es "summarization" y los tags incluyen "conversational", "notes", "meeting-notes" y "transcripts", por lo que el entrenamiento o el ajuste del modelo base está orientado a la síntesis de notas y conversaciones.

Tampoco se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. La cuantización realizada por mradermacher usa pesos de imatrix generados con nicoboss, según los comentarios de la model card, y sigue un flujo "hf -> gguf" documentado en la propia card.

## Capacidades
- Generación de notas de reuniones y resúmenes a partir de transcripciones.
- Resumen y condensación de contenido conversacional multi-turno.
- Soporte bilingüe en inglés y español.
- Formato conversacional ("conversational" en los tags), apto para chat y prompts de sistema.
- Ejecución on-device: todas las cuantizaciones están pensadas para inferencia local ligera.
- Compatible con endpoints (endpoints_compatible), es decir, se puede servir a través de APIs de inferencia que acepten GGUF.
- No se han documentado capacidades de visión, audio, tool calling ni function calling.

## Casos de uso
- Resumen de reuniones corporativas: el modelo convierte transcripciones largas en notas estructuradas con acuerdos y tareas, tarea para la que está específicamente etiquetado. Su tamaño de 1.7B permite procesar volúmenes considerables en local.
- Generación de actas en español e inglés: el soporte bilingüe directo hace innecesario un paso de traducción previo en reuniones mixtas.
- Notas personales sobre llamadas o entrevistas: se ejecuta en una portátil sin GPU o con una RTX sin VRAM alta, mediante cuantizaciones Q4_K_M (~1.2 GB) o Q5_K_M (~1.4 GB).
- Pre-resumen de hilos de chat y correos: el modelo reduce transcripciones de mensajería a puntos accionables, útil en herramientas internas de gestión de proyectos.
- Enriquecimiento de CMS o wikis internas: integración como paso batch tras la ingesta de audio transcrito con Whisper u otro ASR, generando resúmenes que se publican automáticamente.
- Prototipado de asistentes de actas en dispositivos con recursos limitados: valida el flujo de resumen antes de escalar a un modelo de mayor tamaño, gracias a su coste de inferencia muy bajo.
- Filtrado y clasificación de transcripciones: con un prompt adecuado, resume y marca temas recurrentes en grandes lotes de transcripciones almacenadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye MMLU, HumanEval, GSM8K ni evaluaciones específicas de resumen (ROUGE, BERTScore) ni del modelo base ni de las cuantizaciones.

## Requisitos de hardware
- VRAM estimada para inferencia: desde ~0.8 GB en IQ2_XS/IQ2_S, ~1.2 GB en Q4_K_M (cuantización recomendada) hasta ~1.5 GB en Q6_K, más el margen de la ventana de contexto.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, T4, L4). En modelos mayores (A100, H100, RTX 4090) funciona sin problema, pero no se aprovecha la capacidad.
- Cabe en GPU de consumo: sí, holgadamente en cualquier GPU consumer de los últimos cinco años; también en CPU y Apple Silicon (Metal).
- Opciones de despliegue: llama.cpp, Ollama (creando un Modelfile con el GGUF), llama-cpp-python, y servidores compatibles con GGUF y endpoints como LM Studio, Jan o koboldcpp. El modelo base (JayKayDude/Notesmith-Lite-1.7B) se puede cargar con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, en GPU consumer se espera una generación holgada por encima de decenas de tokens por segundo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B-i1-GGUF (este modelo) | ~1.7B | No disponible | Notas y resumen bilingüe en/es | lfm1.0 | GGUF en Hugging Face |
| JayKayDude/Notesmith-Lite-1.7B (base) | ~1.7B | No disponible | Igual, en formato transformers | lfm1.0 | Hugging Face |
| Modelos GGUF de mradermacher para resumen (misma categoría) | Variable | No disponible | Cuantizaciones de otros modelos pequeños | Según modelo base | Hugging Face |
| Modelos de resumen de ~1-3B genéricos (p. ej. Qwen, Llama, Gemma pequeños) | 1-3B | No disponible | Propósito general | Diversas | Hugging Face |

No hay datos públicos de benchmarks ni de contexto que permitan una comparativa cuantitativa rigurosa frente a alternativas; la principal ventaja diferencial de este modelo es su especialización declarada en notas y resumen bilingüe en español, junto con su licencia específica lfm1.0.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado o ajustado para resumen de reuniones y transcripciones, puede reflejar sesgos presentes en esos dominios.
- Riesgo de alucinación: inherente a modelos de generación de 1.7B; puede inventar nombres, cifras o acuerdos en resúmenes, especialmente si la transcripción está incompleta o es ruidosa.
- Limitaciones de contexto e idioma: no se ha publicado la longitud de contexto; el soporte idiomático se limita a inglés y español, y no hay garantías de calidad en otros idiomas.
- Restricciones de licencia: la licencia lfm1.0 ("other") impone condiciones propias que deben revisarse antes de un uso comercial; no se ha detallado su contenido en la información disponible.
- Cuantizaciones extremas (IQ1_*, IQ2_*, Q2_*) degradan la calidad de forma notable; el propio autor lo advierte con comentarios como "for the desperate" o "lower quality".
- El modelo de 1.7B tiene una capacidad de razonamiento limitada; no es adecuado para tareas complejas de lógica, código o matemáticas.
- La model card indica "endpoints_compatible" pero no especifica configuración concreta; la integración con herramientas de terceros puede requerir ajustes.
- El repositorio completo ocupa 21.3 GB; conviene descargar solo el fichero GGUF deseado.

## Enlaces
- Modelo en Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Notesmith-Lite-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Cuantizaciones estáticas (no imatrix): https://huggingface.co/mradermacher/Notesmith-Lite-1.7B-GGUF
- Página de resumen del modelo y descargas: https://hf.tst.eu/model#Notesmith-Lite-1.7B-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuants de baja calidad (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH (agradecimiento del autor): https://www.nethype.de/
