# mradermacher/CeyLLaMA-1B-GGUF

## Resumen
CeyLLaMA-1B es un modelo de lenguaje trilingue (tamil, cingales y ingles) desarrollado por ltguoj, entrenado mediante preentrenamiento continuado sobre una base LLaMA 3.2 y especializado en contenido de noticias de Sri Lanka (CeyNews). La version aqui presentada es una cuantizacion GGUF estatica realizada por mradermacher, orientada a su despliegue eficiente en entornos locales y con recursos limitados.

Con 1.560.029.216 parametros totales (aproximadamente 1,56 mil millones), el modelo se situa en la categoria de modelos pequenos, lo que permite ejecutarlo en GPUs de consumo e incluso en CPU mediante llama.cpp. Su relevancia radica en cubrir un nicho linguistico poco representado en los modelos abiertos: el tamil y, especialmente, el cingales, con soporte adicional de ingles.

La ficha se centra en la version GGUF, que ofrece 12 variantes de cuantizacion desde Q2_K (0,8 GB) hasta f16 (3,2 GB), facilitando el equilibrio entre calidad y requisitos de hardware segun el caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en LLaMA 3.2; detalles especificos no disponibles) |
| Parametros totales | 1.560.029.216 (~1,56 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Tamil (ta), cingales (si), ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en formato Hugging Face/transformers |
| Tamano del repositorio | 14,5 GB |
| Modelo base | ltguoj/CeyLLaMA-1B |

## Arquitectura y entrenamiento
El modelo deriva de LLaMA 3.2 y ha sido sometido a un proceso de preentrenamiento continuado (continual pretraining) para incorporar capacidades en tamil y cingales, partiendo de un modelo base con buen rendimiento en ingles. La model card del repositorio GGUF no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La etiqueta "ceynews" sugiere que el corpus de especializacion incluye contenido periodistico de Sri Lanka, lo que orienta el modelo hacia tareas de comprension y generacion de texto informativo en esos idiomas.

La version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, salida con tensor quantised). No se han publicado cuantizaciones ponderadas o con imatrix en el momento de la ficha. La arquitectura subyacente es un transformer decoder-only estandar, sin innovaciones tecnicas documentadas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades
- Generacion de texto en tamil, cingales e ingles, con enfasis en contenido informativo y periodistico.
- Comprension y generacion multilingue con posible mezcla de idiomas en contexto (code-switching), aunque no documentado formalmente.
- Procesamiento de texto de caracter general propio de un modelo base de 1,5 B de parametros.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni otras modalidades.
- Capacidad de ejecucion local en CPU y GPU mediante llama.cpp y formatos GGUF.

## Casos de uso
- Procesamiento de noticias en cingales y tamil: el modelo puede resumir, clasificar y extraer informacion de articulos periodisticos de Sri Lanka, aprovechando su especializacion en el corpus CeyNews y su soporte trilingue.
- Traduccion asistida entre ingles y cingales/tamil: util para medios de comunicacion y organismos publicos que necesitan versiones en varios idiomas de documentos oficiales o noticias.
- Atencion al ciudadano en Sri Lanka: despliegue en entornos con recursos limitados para responder consultas basicas en cingales o tamil, con la ventaja de ejecutarse en hardware de consumo.
- Generacion de contenido educativo multilingue: creacion de materiales didacticos o resumenes en los tres idiomas soportados para escuelas o plataformas locales.
- Analisis de sentimiento y clasificacion de texto en redes sociales: procesamiento de comentarios y publicaciones en tamil y cingales, idiomas con escasa cobertura en modelos abiertos.
- Prototipado e investigacion en NLP de bajos recursos: base para experimentos de fine-tuning en tamil y cingales, dado su tamano manejable y su licencia permisiva dentro del ecosistema Llama.
- Despliegue en dispositivos edge: gracias a las cuantizaciones Q2_K a Q4_K_M (0,8-1,1 GB), puede ejecutarse en Raspberry Pi, portatiles sin GPU dedicada o moviles con llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1 GB (Q2_K) y 2,5 GB (Q8_0) aproximadamente, incluyendo overhead de contexto; f16 requiere en torno a 3,5-4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en A100/H100 aunque el modelo esta sobredimensionado para ese hardware.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (koboldcpp, entre otros). El modelo base en formato transformers puede servirse con vLLM o TGI, aunque la version GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles. En funcion del hardware, un modelo de 1,5 B en Q4_K_M suele alcanzar decenas de tokens por segundo en GPU consumer y varios tokens por segundo en CPU moderna, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CeyLLaMA-1B (este) | 1,56 B | No disponible | ta, si, en | llama3.2 | GGUF, transformers |
| Llama 3.2 1B | 1,24 B | 128 K | Multiples (predominio ingles) | llama3.2 | GGUF, transformers |
| Qwen2.5-1.5B | 1,54 B | 32 K | Multiples (sin cingales destacado) | Apache 2.0 | GGUF, transformers |
| Gemma 2 2B | 2,6 B | 8 K | Multiples (sin cingales destacado) | Gemma Terms | GGUF, transformers |

CeyLLaMA-1B se diferencia de estas alternativas por su cobertura especifica de tamil y cingales, idiomas con escasa representacion en modelos abiertos de este tamano. Frente a Llama 3.2 1B comparte licencia y arquitectura base, pero anade especializacion linguistica. Qwen2.5-1.5B ofrece mayor contexto documentado y licencia Apache 2.0, pero no cubre cingales. Gemma 2 2B es mas grande y con contexto menor. No hay datos de rendimiento comparativo publicados para CeyLLaMA-1B.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al entrenarse con corpus periodistico de Sri Lanka (CeyNews), puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,5 B; su tamano reducido limita la fiabilidad en tareas de razonamiento complejo o conocimiento factual extenso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a tamil, cingales e ingles, con posible degradacion fuera de esos idiomas.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, umbral de usuarios mensuales y requisitos de atribucion; es necesario revisar los terminos antes de uso en produccion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K reducen notablemente la calidad; se recomienda Q4_K_M o superior para uso real. No hay cuantizaciones ponderadas/imatrix disponibles. El modelo no documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran esas capacidades sin fine-tuning previo. El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que indica escasa validacion comunitaria.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/CeyLLaMA-1B-GGUF
- Modelo base: https://huggingface.co/ltguoj/CeyLLaMA-1B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CeyLLaMA-1B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador (nethype GmbH): https://www.nethype.de/
