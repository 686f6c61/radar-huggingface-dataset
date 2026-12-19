# mradermacher/Muse-Glimmer-1.5-30B-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GGUF es una compilación de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B-Heretic, publicada por mradermacher a partir del modelo base de synthetic0x. El modelo original es un transformer multimodal de aproximadamente 27.850 millones de parámetros, con capacidades de razonamiento y conversación, y ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) que da nombre al sufijo Heretic.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas listas para ejecución local con llama.cpp y derivados, lo que permite desplegar un modelo de casi 28.000 millones de parámetros en hardware de consumo mediante cuantizaciones de 2 a 8 bits. El modelo está orientado a inglés y se distribuye bajo licencia Apache 2.0.

Cabe señalar que la información disponible sobre el modelo base es limitada: no se publican detalles de entrenamiento, benchmarks ni longitud de contexto en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (post-norm-dmetric, segun tags); detalles no disponibles |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con normalización post-norm, segun las etiquetas de la model card (post-norm-dmetric). Incorpora capacidades de razonamiento y multimodalidad, y se distribuye con un proyector multimodal (mmproj) en formato GGUF, lo que confirma el soporte de entrada visual. La variante Heretic indica que el modelo ha sido sometido a un proceso de abliteration, una técnica que modifica los pesos para eliminar la tendencia a rechazar peticiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del modelo base. La cuantización publicada por mradermacher es estática, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (etiqueta reasoning en la model card).
- Capacidades multimodales: el repositorio incluye proyector mmproj en Q8_0 y f16, lo que indica soporte de entrada de imagen.
- Modo de razonamiento con etiquetas think (mencionado en la model card como reasoning).
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que puede afectar a la seguridad del modelo.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo mediante cuantizaciones Q4_K_M o Q5_K_M, gestionando diálogos multi-turno sin depender de la nube.
- Análisis de imágenes en local: gracias al proyector multimodal mmproj, puede describir imágenes o responder preguntas sobre ellas en entornos sin conexión, útil para prototipos de visión por computador.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el efecto de eliminar mecanismos de rechazo en modelos de razonamiento, comparando respuestas con la versión original.
- Generación de texto creativo sin restricciones: el proceso Heretic reduce los rechazos, lo que puede ser útil en aplicaciones de escritura creativa o generación de contenido donde la censura del modelo supone un obstáculo.
- Evaluación de cuantizaciones: el repositorio ofrece un abanico de cuantizaciones (de Q2_K a f16) que permite medir el impacto de la compresión en la calidad de razonamiento y en el uso de memoria.
- Despliegue en entornos con recursos limitados: las versiones Q3_K_S y Q2_K permiten ejecutar un modelo de ~28.000 millones de parámetros en GPUs con 12-16 GB de VRAM, aunque con pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de cuantización): f16 ~56 GB; Q8_0 ~30 GB; Q6_K ~23 GB; Q5_K_M ~20 GB; Q4_K_M ~17 GB; Q3_K_M ~13 GB; Q2_K ~10 GB. El proyector multimodal añade 2,2 GB (Q8_0) o 3,9 GB (f16).
- GPU recomendadas: A100 80 GB o H100 para f16; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB para Q3_K_M; GPUs de 12 GB para Q2_K.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y similares con cuantizaciones Q4_K_M o inferiores; en GPUs de 12 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base admite transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa rigurosa con alternativas de la misma categoría. La información disponible no identifica modelos comparables.

## Limitaciones y advertencias

- El proceso de abliteration elimina mecanismos de rechazo, lo que puede producir respuestas inseguras o inapropiadas en producción; no se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- Solo se documenta soporte de inglés; el rendimiento en otros idiomas no está verificado.
- No se dispone de longitud de contexto documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad del razonamiento; se recomienda Q4_K_M o superior para tareas exigentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante Heretic deben verificarse por separado en cuanto a sus términos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria del rendimiento de estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Página de descargas del cuantizador: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Heretic-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
