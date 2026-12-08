# mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `llama-3-8b-instruct-abliterated-Orthogonalized`, una variante del Llama 3 8B Instruct de Meta a la que se le ha aplicado una técnica de "abliteración" combinada con ortogonalización de pesos. El objetivo declarado es eliminar o atenuar el comportamiento de rechazo del modelo original mediante manipulación de activaciones y pesos, enmarcado dentro de la investigación en interpretabilidad mecanicista y seguridad de IA. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de la comunidad.

El modelo base (Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized) parte de la arquitectura transformer decoder-only de Llama 3 con 8.030.261.248 parámetros totales, contexto nativo de 8.192 tokens y licencia Llama 3. Esta versión i1-GGUF emplea cuantizaciones con matriz de importancia (imatrix) para preservar mejor la calidad en niveles bajos de bits, e incluye un abanico amplio de tipos de cuantización desde IQ1_S hasta Q6_K.

Es relevante para quienes investigan alineación, edición de modelos y comportamiento de rechazo, así como para desarrolladores que necesitan ejecutar un Llama 3 8B "sin censura" en hardware de consumo mediante llama.cpp u Ollama. No obstante, conviene subrayar que se trata de un modelo derivado de la comunidad, sin benchmarks publicados en la información disponible, y sujeto a la licencia Llama 3 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (contexto nativo de Llama 3 8B; no confirmado explicitamente en la informacion) |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M y otros del conjunto imatrix (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 23,6 GB |
| Cuantizaciones con tamano listado | i1-Q2_K: 3,3 GB; i1-IQ3_M: 3,9 GB; fichero imatrix: 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es un Llama 3 8B Instruct estándar: transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención con GQA. Sobre esa base, el autor original aplicó dos transformaciones de edición de modelo: abliteración (eliminación de la dirección de rechazo en el espacio de activaciones, típicamente mediante proyección ortogonal de las activaciones asociadas a respuestas negativas) y ortogonalización de pesos, técnica que busca preservar las capacidades originales mientras se suprime el comportamiento de rechazo. Los tags del repositorio confirman el uso de activation-steering, weight-orthogonalization y mechanistic-interpretability.

No se dispone en la información proporcionada de detalles sobre el dataset de edición, el número de tokens empleados en el proceso, ni si hubo etapas adicionales de RLHF o DPO más allá del alineamiento original de Llama 3 Instruct. Las cuantizaciones i1-GGUF de mradermacher emplean una matriz de importancia (imatrix) generada a partir de datos de calibración para mejorar la fidelidad de los cuantizados de baja precisión, especialmente en el rango IQ1–IQ3.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3 8B Instruct.
- Razonamiento general y respuesta a instrucciones.
- Generación de código y tareas de programación básicas propias de un 8B.
- Matemáticas de nivel medio, limitadas por el tamaño del modelo.
- Comportamiento de rechazo atenuado o eliminado respecto al modelo original (objetivo declarado de la abliteración).
- Capacidades multilingües limitadas: el modelo está etiquetado únicamente para inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación en seguridad y alineación: analizar cómo la abliteración y la ortogonalización de pesos afectan al comportamiento de rechazo y a las capacidades generales, comparando respuestas frente al Llama 3 8B Instruct original en un mismo conjunto de prompts.
- Experimentos de interpretabilidad mecanicista: estudiar la dirección de rechazo en el espacio de activaciones y validar si la edición mediante proyección ortogonal elimina dicha dirección sin degradar el rendimiento en tareas neutras.
- Despliegue local en hardware de consumo: con cuantizaciones de 3,3–3,9 GB (i1-Q2_K, i1-IQ3_M) cabe en GPUs de 6–8 GB de VRAM o incluso en CPU con llama.cpp, lo que permite prototipado rápido sin infraestructura cloud.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera temáticas sensibles, usando la variante abliterada para evitar rechazos, siempre con revisión humana y cumplimiento legal.
- Evaluación comparativa de cuantizaciones: usar los distintos niveles i1 (de IQ1_S a Q6_K) para medir la degradación de perplejidad y calidad conversacional según bits, con el fichero imatrix como referencia.
- Fine-tuning ligero o destilación: servir como base de partida para ajustes LoRA/QLoRA en dominios específicos donde se prefiera un modelo sin comportamiento de rechazo por defecto, sobre infraestructura de una sola GPU.
- Pruebas de robustez y red-teaming: generar respuestas a prompts adversarios para evaluar filtros y salvaguardas de sistemas de moderación externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 8B en GGUF): aproximadamente 3,3 GB en i1-Q2_K, 3,9 GB en i1-IQ3_M, y en torno a 4,5–5,5 GB en cuantizaciones Q4_K_M/IQ4_XS (estimación basada en el tamaño de fichero; no confirmada en la información).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100. Para cuantizaciones Q4–Q6 se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, desde GPUs de 6 GB con cuantizaciones IQ2/IQ3, y con holgura en 8–12 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con endpoints OpenAI (el tag `endpoints_compatible` está presente). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para esos motores habría que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| llama-3-8b-instruct-abliterated-Orthogonalized (i1-GGUF, este) | 8,03 B | 8.192 | llama3 | GGUF | Abliterado + ortogonalizado, solo ingles, sin benchmarks publicados |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 | llama3 | safetensors, GGUF | Modelo original con alineamiento intacto; referencia de comparación |
| Llama 3.1 8B Instruct (Meta) | 8,03 B | 131.072 | llama3.1 | safetensors, GGUF | Contexto mucho mayor y multilingüe; sucesor directo |
| Mistral 7B Instruct | 7,24 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa permisiva para uso comercial, sin edición de rechazo |

## Limitaciones y advertencias

- La abliteración elimina o atenúa el rechazo, lo que puede producir contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo elevado de alucinación, propio de un modelo de 8B y potencialmente agravado por la edición de pesos.
- Idiomas: solo inglés etiquetado; el rendimiento en castellano no está garantizado.
- Contexto limitado a 8.192 tokens (salvo confirmación en contra), insuficiente para tareas de documentos largos.
- Licencia Llama 3: uso comercial permitido bajo condiciones (atribución, política de uso aceptable, límite de 700 millones de usuarios mensuales para productos derivados); revisar el texto completo antes de producción.
- Modelo derivado de la comunidad sin evaluación formal de seguridad ni benchmarks publicados; la calidad tras la ortogonalización no está verificada de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.
- Los cuantizados IQ1/IQ2 pueden degradar notablemente la coherencia; se recomienda IQ3 o superior para uso práctico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF
- Modelo base: https://huggingface.co/Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized
- Cuantizados estáticos: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
