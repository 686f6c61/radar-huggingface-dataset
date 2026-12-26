# mradermacher/Amuse-Glummer-30B-v1-heretic-GGUF

## Resumen

Amuse-Glummer-30B-v1-heretic-GGUF es una colección de cuantizaciones en formato GGUF del modelo base coder3101/Amuse-Glummer-30B-v1-heretic, publicada por mradermacher. El modelo original es una variante "heretic" (abliterated/decensored) de Amuse-Glummer-30B-v1, es decir, una version con las capas de rechazo suprimidas para reducir las negativas del modelo a peticiones sensibles. El repositorio incluye cuantizaciones estáticas en múltiples niveles de precisión (Q2_K a Q8_0, además de IQ4_XS) y suplementos multimodales mmproj.

El modelo cuenta con aproximadamente 27,85 mil millones de parámetros según los metadatos del Hub, y está etiquetado para conversación en inglés. La colección pesa 197,5 GB en total, aunque cada archivo GGUF individual ocupa entre 10,8 GB (Q2_K) y 29,7 GB (Q8_0), lo que permite desplegarlo en hardware de consumo con las cuantizaciones más bajas. Es relevante para desarrolladores que necesitan un modelo de ~28B sin filtros de contenido, ejecutable localmente con llama.cpp u Ollama, y con soporte multimodal opcional mediante los archivos mmproj.

La información disponible es limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni los benchmarks, y la licencia no está especificada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers; detalles internos no publicados) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base coder3101/Amuse-Glummer-30B-v1-heretic. Los metadatos indican compatibilidad con transformers y la etiqueta "heretic/abliterated", lo que sugiere que se ha aplicado una técnica de ablación de direcciones de rechazo sobre un modelo de ~27,85B parámetros. El repositorio de mradermacher contiene únicamente cuantizaciones GGUF estáticas del modelo original, generadas con convert_type "hf" y quantize_version 2 según los comentarios de la model card.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal. Se ofrecen ficheros mmproj (Q8_0 de 2,2 GB y f16 de 3,9 GB), lo que indica que el modelo base tiene capacidades multimodales (visión) aunque no se documenten en detalle.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Modelo "abliterated" o "heretic": se han suprimido las capas de rechazo, por lo que responde a peticiones que otros modelos rechazarían.
- Capacidades multimodales opcionales mediante los ficheros mmproj (Q8_0 y f16), que permiten entrada de imágenes.
- No se documentan capacidades específicas de tool calling, razonamiento multi-paso o agentes en la información disponible.
- Soporte limitado a inglés según la etiqueta de idioma.
- No se indica modo de pensamiento (thinking) ni otras capacidades especiales.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo se comporta un LLM sin capas de rechazo, comparando sus respuestas con las del modelo base original en un entorno controlado.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o narrativa que requiera contenido sensible que modelos alineados rechazarían, ejecutándose localmente con llama.cpp.
- Evaluación de cuantizaciones: el repositorio ofrece 11 niveles de cuantización GGUF, útil para medir el impacto de la precisión en perplejidad y calidad de respuesta con un modelo de ~28B parámetros.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) caben en GPUs de 24 GB como la RTX 4090, permitiendo inferencia privada sin conexión.
- Análisis de imágenes con modelos abliterated: combinando el GGUF principal con los ficheros mmproj se pueden procesar imágenes localmente en pipelines de investigación que requieran modelos sin filtros.
- Benchmarking de infraestructura de inferencia: el rango de tamaños (10,8 GB a 29,7 GB) permite probar configuraciones de memoria, throughput y latencia en distintos backends (llama.cpp, Ollama) con un modelo de tamaño medio-grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,8 GB; IQ4_XS ~15,4 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q5_K_S ~19,4 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. Añadir ~2,2-3,9 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: A100 40/80 GB, H100 o GPUs de 24 GB (RTX 4090, RTX 3090) para cuantizaciones Q4/Q5; GPUs de 16 GB o menos solo con Q2_K/Q3_K.
- Cabe en GPU de consumo: sí, la RTX 4090 (24 GB) admite hasta Q6_K (~23 GB) sin mmproj; la RTX 3090 (24 GB) tiene margen similar; tarjetas de 16 GB admiten Q2_K a Q3_K_L.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o text-generation-webui). El modelo original en safetensors admite vLLM y TGI, pero esta colección es exclusivamente GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio modelo base sin cuantizar (coder3101/Amuse-Glummer-30B-v1-heretic) y su variante con cuantizaciones imatrix (mradermacher/Amuse-Glummer-30B-v1-heretic-i1-GGUF) son las alternativas más directas, pero no hay métricas para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Amuse-Glummer-30B-v1-heretic-GGUF (este) | ~27,85B | No disponible | No disponible | GGUF |
| Amuse-Glummer-30B-v1-heretic (base) | ~27,85B | No disponible | No disponible | safetensors |
| Amuse-Glummer-30B-v1-heretic-i1-GGUF | ~27,85B | No disponible | No disponible | GGUF (imatrix) |

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": la supresión de capas de rechazo implica que puede generar contenido dañino, ofensivo o ilegal sin restricciones; no es apto para aplicaciones de cara al público sin moderación adicional.
- Sesgos conocidos: no documentados, pero al derivar de un modelo base de ~28B entrenado en inglés es probable que herede sesgos lingüísticos y culturales del corpus original.
- Riesgo de alucinación: no cuantificado; los modelos abliterated suelen presentar degradación en coherencia y seguimiento de instrucciones respecto al modelo alineado original.
- Limitaciones de idioma: solo inglés según la etiqueta; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: la licencia no está disponible en los metadatos, por lo que no se puede confirmar su uso comercial; debe verificarse en el repositorio del modelo base antes de desplegarlo en producción.
- Las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para casos de uso que requieran contexto largo.
- El repositorio solo contiene GGUF; si se necesita safetensors para vLLM o fine-tuning hay que acudir al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-heretic-GGUF
- Modelo base: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-heretic-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Amuse-Glummer-30B-v1-heretic-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
