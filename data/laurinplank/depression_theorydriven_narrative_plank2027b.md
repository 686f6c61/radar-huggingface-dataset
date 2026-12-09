# laurinplank/depression_theorydriven_narrative_plank2027b

## Resumen

`depression_theorydriven_narrative_plank2027b` es un modelo de evaluación lingüística (L-BAM, Language-Based Assessment Model) desarrollado por el usuario `laurinplank` que estima la presencia de sintomatología depresiva a partir de narrativas escritas. No se trata de un modelo generativo ni de un transformer entrenado de extremo a extremo, sino de un artefacto de representación de constructo: un vector de anclaje (aCCR, *anchored contextualized construct representation*) que codifica los ítems del inventario BDI-II (Beck Depression Inventory-II) en el espacio de embeddings del modelo de frases `deepset-mxbai-embed-de-large-v1`.

El funcionamiento es deliberadamente simple y transparente: se codifica el texto del usuario con el sentence encoder, se calcula la similitud coseno contra el vector de anclaje y se obtiene una puntuación de afinidad con el constructo depresivo. El repositorio no contiene pesos de un modelo propio (0.0 GB), sino los ficheros `aCCR_en.npy` y `aCCR_de.npy` con las representaciones de anclaje para inglés y alemán.

Su relevancia es metodológica: propone una alternativa interpretable y ligera a los clasificadores opacos para la evaluación psicológica basada en lenguaje, con validación declarada en dos idiomas. No obstante, el proyecto es muy reciente (creado en diciembre de 2026), no tiene descargas ni likes y no publica benchmarks en la información disponible, por lo que debe considerarse un artefacto de investigación, no una herramienta clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio; vector de anclaje aCCR sobre embeddings de `deepset-mxbai-embed-de-large-v1` (sentence transformer) |
| Parámetros totales | No disponible (el repo no contiene pesos del encoder; 0.0 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder subyacente; no especificada en la model card) |
| Tipos de cuantización | No disponible (ficheros `.npy` de precisión nativa del embedding) |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.npy` (arrays NumPy: `aCCR_en.npy`, `aCCR_de.npy`) |

## Arquitectura y entrenamiento

El modelo no entrena una red neuronal nueva. La técnica aCCR (representación de constructo contextualizada y anclada) consiste en proyectar la descripción teórica de cada ítem del BDI-II al espacio de embeddings del sentence encoder `deepset-mxbai-embed-de-large-v1` y agregar esas proyecciones en un único vector de anclaje por idioma. La inferencia se reduce a una similitud coseno entre el embedding del texto evaluado y dicho vector.

La model card no detalla el corpus de validación, el número de textos empleados, la composición del dataset ni si hubo ajuste fino, RLHF o DPO (no aplica en este tipo de artefacto). Tampoco se especifican métricas de correlación con puntuaciones BDI-II reales. La innovación declarada es la interpretabilidad: el anclaje es trazable a los ítems del cuestionario, a diferencia de un clasificador caja negra.

## Capacidades

- Puntuación de afinidad con el constructo depresivo a partir de texto libre narrativo (no diagnóstico).
- Soporte bilingüe inglés y alemán mediante vectores de anclaje separados.
- Evaluación a nivel de frase o fragmento mediante similitud coseno.
- Integración sencilla en pipelines Python con `sentence-transformers`, `scikit-learn` y `numpy`.
- No genera texto, no razona, no ejecuta código, no hace tool calling ni soporta agentes.
- No dispone de modo thinking, visión ni audio.
- No realiza clasificación multietiqueta ni desagregación por síntoma individual en la interfaz publicada.

## Casos de uso

- Investigación en psicolingüística computacional: medir la correlación entre rasgos lingüísticos y sintomatología depresiva en corpus anotados con BDI-II, usando el vector aCCR como referencia reproducible.
- Triaje exploratorio en estudios longitudinales: puntuar diarios o narrativas de participantes a lo largo del tiempo para detectar variaciones de afinidad con el constructo, siempre con supervisión de investigadores.
- Validación cruzada de instrumentos: comparar las puntuaciones aCCR con escalas administradas por psicólogos para estudiar la validez convergente del método.
- Análisis de corpus clínicos retrospectivos: procesar transcripciones anonimizadas en inglés o alemán y obtener una señal cuantitativa agregada para estratificar muestras.
- Docencia y formación en evaluación psicológica asistida por IA: ilustrar cómo se construye un anclaje teórico interpretable frente a clasificadores opacos.
- Prototipado de sistemas de cribado no clínico: como primer filtro en aplicaciones de bienestar que deriven a profesionales, nunca como sustituto del juicio clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la del sentence encoder subyacente `deepset-mxbai-embed-de-large-v1` (modelo de embeddings de tamaño grande, típicamente varios cientos de millones de parámetros); el vector aCCR en sí ocupa kilobytes.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para el encoder en FP16; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4070, 4090 y similares, siempre que se cargue el encoder en precisión reducida.
- Opciones de despliegue: `sentence-transformers` en Python; también es posible exportar el encoder a ONNX o usarlo con `text-embeddings-inference`. No aplica vLLM, llama.cpp ni Ollama para el vector aCCR.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del encoder y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `depression_theorydriven_narrative_plank2027b` | Vector aCCR sobre embeddings | en, de | CC-BY-4.0 | Hugging Face, 0 descargas | Artefacto de investigación, sin benchmarks |
| Clasificadores supervisados de depresión sobre texto (p. ej. basados en BERT) | Modelo entrenado extremo a extremo | Variable | Variable | Variable | Requieren dataset etiquetado y no son interpretables por ítem |
| Sentence encoder base `deepset-mxbai-embed-de-large-v1` | Modelo de embeddings | Multilingüe (foco de/en) | No disponible en esta ficha | Hugging Face | Es el componente subyacente, no evalúa depresión por sí mismo |

No se dispone de comparaciones cuantitativas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un instrumento diagnóstico: la similitud coseno con un anclaje teórico no equivale a una puntuación BDI-II validada clínicamente.
- Riesgo de alucinación conceptual: la puntuación puede reflejar estilo lingüístico (tono negativo, vocabulario emocional) sin capturar el constructo real.
- Sesgos potenciales por idioma, género, cultura y dominio textual no documentados en la model card.
- Solo validado declaradamente en inglés y alemán; no usar en otros idiomas.
- Sin métricas publicadas de sensibilidad, especificidad ni correlación con escalas clínicas.
- Repositorio sin descargas ni validación comunitaria; creado en diciembre de 2026.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el uso clínico requiere validación regulatoria independiente.
- Depende de la disponibilidad y versión del encoder `deepset-mxbai-embed-de-large-v1`; cambios en este alteran las puntuaciones.
- No debe integrarse en productos de salud mental sin supervisión profesional y evaluación ética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurinplank/depression_theorydriven_narrative_plank2027b
- Encoder subyacente: https://huggingface.co/mixedbread-ai/deepset-mxbai-embed-de-large-v1
- Librería sentence-transformers: https://www.sbert.net/
- Inventario BDI-II (referencia del constructo): no disponible en la información proporcionada
- Paper o blog del método aCCR: no disponible en la información proporcionada
