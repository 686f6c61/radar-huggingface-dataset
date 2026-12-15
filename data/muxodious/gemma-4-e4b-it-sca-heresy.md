# MuXodious/gemma-4-E4B-it-SCA-heresy

## Resumen

Gemma-4-E4B-it-SCA-heresy es una variante «decensored» del modelo google/gemma-4-E4B-it, publicada por el usuario MuXodious. Se ha generado aplicando Sparse Column Abliteration (SCA) mediante la herramienta Heretic v2.2.0.dev0 sobre los pesos del modelo base de Google DeepMind. El objetivo declarado es reducir la tasa de rechazos (refusals) del modelo original manteniendo la mayor fidelidad posible a su comportamiento previo, medida mediante divergencia KL.

El modelo base, Gemma-4-E4B-it, pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal que procesa texto, imagen y audio (audio nativo en E2B, E4B y 12B) y genera texto. La variante E4B tiene 4,5B de parámetros efectivos (8B con embeddings), arquitectura densa con atención híbrida (sliding window de 512 tokens intercalada con atención global), ventana de contexto de 128K tokens y soporte de más de 140 idiomas. Este derivado conserva la licencia Apache 2.0 y el pipeline any-to-any.

La relevancia de esta ficha radica en que documenta un caso concreto de «abliteration» sobre un modelo multimodal reciente: el autor reporta una reducción de rechazos de 101/101 a 11/101 con una divergencia KL de 0,0648 respecto al original. Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global), Per-Layer Embeddings (PLE) en el modelo base |
| Parametros totales | 4,5B efectivos (8B con embeddings) segun la model card del modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el repo ocupa 15,9 GB) |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; el campo de idiomas del repo figura como no disponible |
| Licencia | Apache 2.0 (license_link apunta a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Gemma-4-E4B-it emplea una arquitectura transformer densa con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (512 tokens) con atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo incorpora Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings pequeña por token, lo que explica la diferencia entre parámetros efectivos (4,5B) y totales con embeddings (8B). Incluye además un codificador de visión de ~150M de parámetros y un codificador de audio de ~300M.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card enlaza a un informe técnico en arXiv (2607.02770) que no se ha consultado aquí. La innovación específica de este derivado es la Sparse Column Abliteration (SCA) aplicada con Heretic v2.2.0.dev0: se seleccionaron 3889 columnas (column_budget y columns_selected coinciden en 3889) con política «benign-aware», ventana de capas entre 13 y 37, window_lo 0,33, window_hi 0,86, fraction 0,0013 y alpha 7,39. El resultado reportado es una reducción de rechazos de 101/101 en el original a 11/101 en este modelo, con una divergencia KL de 0,0648.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio (audio nativo en la variante E4B).
- Generación de código y capacidades agénticas mejoradas respecto a versiones anteriores de la familia.
- Soporte nativo de function calling y llamada a herramientas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas.
- Flujos agénticos multiturno y razonamiento multi-paso.
- Reducción de rechazos: el autor reporta 11/101 rechazos frente a 101/101 del original, orientado a usos sin filtrado de contenido.

## Casos de uso

- Investigación sobre alineación y abliteration: este modelo sirve como caso de estudio reproducible para medir el efecto de SCA sobre la tasa de rechazos y la divergencia KL respecto al modelo original, útil en trabajos académicos sobre seguridad de modelos.
- Evaluación de robustez de filtros de contenido: permite comparar el comportamiento del modelo base frente al derivado en conjuntos de prompts sensibles, cuantificando cuánto se degrada la alineación tras la ablación.
- Generación multimodal en local para prototipos: al tratarse de un modelo E4B con 4,5B efectivos y 128K de contexto, puede desplegarse en portátiles o equipos de consumo para tareas de descripción de imágenes, transcripción de audio y diálogo.
- Asistentes conversacionales sin restricciones de rechazo: escenarios de ficción creativa, guiones o role-play donde el modelo original rechazaría peticiones legítimas, aprovechando la menor tasa de refusals reportada.
- Procesamiento de documentos largos con entrada multimodal: la ventana de 128K tokens permite analizar informes extensos acompañados de imágenes o audio en una sola pasada.
- Pipelines de agentes con tool calling: el soporte nativo de function calling y rol system permite integrarlo en flujos automatizados que requieren invocar herramientas externas.
- Evaluación comparativa de cuantizaciones: el repo de 15,9 GB en safetensors permite generar versiones GGUF y medir el impacto de la cuantización sobre la divergencia KL y la tasa de rechazos.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| Rechazos (refusals) | 11/101 | 101/101 |
| Divergencia KL | 0,0648 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del modelo base menciona mejoras en benchmarks de código y capacidades agénticas, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 15,9 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16 con codificadores de visión y audio). Con cuantización a 8 bits o 4 bits el requisito bajaría sustancialmente, pero no se proporcionan cifras.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño efectivo (4,5B) y el diseño «on-device» declarado para la familia E4B, cabría esperar ejecución en GPU de consumo, pero no se confirma con datos.
- Cabe en GPU de consumo: no confirmado en la información disponible; la model card del modelo base indica que los modelos pequeños están diseñados para ejecución local en portátiles y móviles.
- Opciones de despliegue: transformers (librería declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuXodious/gemma-4-E4B-it-SCA-heresy | 4,5B efectivos (8B con embeddings) | 128K | 11/101 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it | 4,5B efectivos (8B con embeddings) | 128K | 101/101 | Apache 2.0 | Hugging Face (modelo base oficial) |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | No disponible | Apache 2.0 | Hugging Face (familia oficial) |
| Gemma 4 12B Unified | 11,95B | 256K | No disponible | Apache 2.0 | Hugging Face (familia oficial) |

La comparativa se limita a variantes de la propia familia Gemma 4 porque la información proporcionada no incluye datos de modelos de otros proveedores. El derivado se diferencia del original únicamente por la ablación SCA y la consiguiente reducción de rechazos, con una divergencia KL de 0,0648 que cuantifica el alejamiento del comportamiento original.

## Limitaciones y advertencias

- La ablación SCA modifica los pesos del modelo; la divergencia KL de 0,0648 indica una desviación medible respecto al original que puede afectar a la calidad en tareas no relacionadas con los rechazos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad tras la ablación; el modelo base ya presenta riesgo de alucinación habitual en modelos de este tamaño.
- La reducción de rechazos implica menor alineación de seguridad: el modelo puede generar contenido que el original rechazaría, con implicaciones legales y éticas en producción.
- Licencia: el repo declara Apache 2.0, pero el license_link apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial del modelo base.
- Idiomas: el campo de idiomas del repo figura como no disponible; los más de 140 idiomas corresponden a la model card del modelo base y no se ha verificado su preservación tras la ablación.
- Artefacto con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- Los detalles de cuantización, hardware y latencia no están documentados; cualquier despliegue requiere validación propia.
- El tamaño del repo (15,9 GB) es considerable para un modelo de 4,5B efectivos, probablemente por los codificadores multimodales y los embeddings PLE; conviene planificar el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/gemma-4-E4B-it-SCA-heresy
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Heretic: https://heretic-project.org
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
