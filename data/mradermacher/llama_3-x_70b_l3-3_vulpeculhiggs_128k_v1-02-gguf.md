# mradermacher/Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02-GGUF

## Resumen

Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02-GGUF es la versión cuantizada en formato GGUF del modelo fusionado Nexesenex/Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02, un merge de modelos de la familia Llama 3.x de 70.000 millones de parámetros con ventana de contexto extendida a 128K tokens. La cuantización la ha realizado mradermacher, un colaborador habitual de la comunidad que publica versiones GGUF de modelos populares para facilitar su ejecución en hardware de consumo mediante llama.cpp y Ollama.

El modelo base es un merge construido con mergekit, una herramienta que combina los pesos de varios modelos para obtener capacidades híbridas. Al tratarse de un merge de Llama 3.x, hereda la arquitectura transformer decoder-only densa de Meta, pero no se dispone de información detallada sobre qué modelos concretos se fusionaron ni con qué proporciones. El resultado es un modelo conversacional orientado a inglés con contexto largo, pensado para usuarios que quieren ejecutar localmente un modelo de 70B con ventana de 128K tokens.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de gran tamaño con contexto extendido en entornos con recursos limitados, gracias a las cuantizaciones Q2_K a Q8_0 que reducen el peso desde los 141 GB en fp16 hasta los 26,5 GB en Q2_K. No obstante, al ser un merge de procedencia comunitaria, carece de benchmarks publicados y de licencia explícita, lo que limita su uso en producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.x) |
| Parametros totales | 70.553.755.712 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (segun nombre del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un merge de modelos Llama 3.x de 70B construido con mergekit. La arquitectura subyacente es la de Llama 3.x: un transformer decoder-only denso con atención multi-cabeza agrupada (GQA), normalización RMSNorm y activación SwiGLU. El nombre del modelo indica una ventana de contexto de 128K tokens, aunque no se detalla si se logró mediante extensión del contexto original de Llama 3.x o si procede de alguno de los modelos fusionados.

No se dispone de información sobre los modelos concretos que se fusionaron, las proporciones del merge, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia fusión de pesos. Esta opacidad es habitual en merges comunitarios y supone una limitación importante a la hora de evaluar el modelo.

## Capacidades

- Generación de texto conversacional en inglés, heredada de la familia Llama 3.x.
- Razonamiento de varios pasos y respuesta a instrucciones, presumiblemente por la combinación de modelos fusionados.
- Generación de código y matemáticas a nivel de un modelo de 70B, aunque sin benchmarks que lo confirmen.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de documentos largos: con 128K tokens de contexto, el modelo puede procesar informes, contratos o expedientes completos en una sola pasada sin truncar, algo útil para resumen y extracción de información en inglés.
- Asistente conversacional local: al ejecutarse en formato GGUF con llama.cpp u Ollama, permite desplegar un chatbot de 70B en una estación de trabajo con GPU de consumo, sin depender de APIs externas.
- Generación de código en entornos aislados: para equipos que necesitan un asistente de programación sin conexión a internet, las cuantizaciones Q4_K_M (42,6 GB) ofrecen un equilibrio razonable entre calidad y requisitos de VRAM.
- Investigación sobre merges de modelos: útil para estudiar el comportamiento de modelos fusionados con contexto extendido y comparar su calidad frente a Llama 3.x original en tareas concretas.
- Prototipado de pipelines RAG: el contexto de 128K permite incluir muchos fragmentos recuperados en el prompt, lo que simplifica la fase de recuperación en pruebas de concepto.
- Fine-tuning posterior sobre GGUF: aunque limitado, permite experimentar con adaptadores LoRA sobre el modelo cuantizado para dominios específicos en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantización, lo que facilita medir la degradación de calidad entre Q2_K y Q8_0 en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~26,5 GB; Q3_K_M ~34,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB. Hay que añadir espacio para el contexto KV cache, que con 128K tokens puede ser considerable.
- GPU recomendadas: para Q4_K_M o superiores, una o dos A100 80 GB, H100 80 GB o RTX 6000 Ada. Para Q2_K o Q3_K, una RTX 4090 (24 GB) no basta sola; se requiere offloading a RAM o configuraciones multi-GPU.
- En GPU de consumo: solo es viable con cuantizaciones muy bajas y offloading parcial a RAM del sistema; por ejemplo, Q2_K con parte de las capas en CPU. No cabe íntegramente en una RTX 4090, 3090 o 4080.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de endpoints (el tag endpoints_compatible lo indica). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles. Dependen fuertemente del hardware y del grado de offloading.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02-GGUF | 70,5B | 128K | no disponible | GGUF en HF | Merge comunitario, sin benchmarks |
| Llama 3.3 70B Instruct (Meta) | 70,5B | 128K | Llama 3.3 Community License | Safetensors y GGUF oficiales | Modelo original con benchmarks publicados |
| Qwen2.5 72B Instruct | 72,7B | 128K | Apache 2.0 | Safetensors y GGUF | Multilingüe, benchmarks públicos |
| Mistral Large 2 | 123B | 128K | Mistral Research License | API y pesos | Mayor tamaño, licencia restrictiva |

La comparación directa con Llama 3.3 70B es la más pertinente, ya que el merge parte de esa familia. La ventaja del modelo de mradermacher es la disponibilidad de cuantizaciones GGUF listas para usar; la desventaja es la ausencia de benchmarks y de licencia clara, frente a la licencia comunitaria oficial de Meta y a la Apache 2.0 de Qwen2.5 72B.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es un riesgo legal relevante para producción.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, razonamiento o seguridad del merge.
- Procedencia opaca: se desconoce qué modelos se fusionaron y en qué proporciones, lo que impide auditar sesgos o comportamientos heredados.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de 70B sin evaluación específica; sin benchmarks no se puede acotar.
- El contexto de 128K puede degradar la calidad en posiciones intermedias si la extensión no se entrenó adecuadamente, algo habitual en merges que heredan ventanas extendidas sin verificación.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- El tamaño del repositorio (481,3 GB) y la existencia de archivos partidos en Q6_K y Q8_0 complican la descarga y el despliegue.
- Sin soporte documentado de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_L3.3_VulpeculHiggs_128K_v1.02-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- mergekit: https://github.com/arcee-ai/mergekit
