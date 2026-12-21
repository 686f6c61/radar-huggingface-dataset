# mradermacher/Canarim-7B-Instruct-GGUF

## Resumen

Canarim-7B-Instruct-GGUF es la distribucion en formato GGUF del modelo Canarim-7B-Instruct, un LLM de 7.000 millones de parametros afinado para instrucciones y especializado en portugues. El modelo original lo desarrolla dominguesm y esta construido sobre la arquitectura Llama 2, con 6.738.415.616 parametros segun los metadatos del Hub. Esta version GGUF la cuantiza mradermacher para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de disponer de un asistente conversacional en portugues que pueda ejecutarse localmente en hardware de consumo, algo relevante para aplicaciones en Brasil y Portugal donde los modelos multilingues genericos suelen rendir peor en tareas nativas de portugues. Su relevancia actual radica en la disponibilidad de cuantizaciones desde Q2_K (2,6 GB) hasta f16 (13,6 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

La ficha se centra en la version GGUF distribuida por mradermacher, aunque la informacion disponible sobre el entrenamiento, los datos y los benchmarks del modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 2 (decoder-only) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Portugues (pt) |
| Licencia | Llama 2 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama 2, con 6.738.415.616 parametros. El modelo base, dominguesm/Canarim-7B-Instruct, fue afinado para instrucciones a partir de un modelo Llama 2 de 7B. El dataset asociado en los metadatos es dominguesm/CC-MAIN-2023-23, correspondiente a una instantanea de Common Crawl de 2023, lo que sugiere que el entrenamiento o ajuste incorporo datos web en portugues de esa recopilacion.

No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo original. La version GGUF de mradermacher es una conversion y cuantizacion estatica de los pesos del modelo base; existe tambien una variante con cuantizaciones ponderadas/imatrix en mradermacher/Canarim-7B-Instruct-i1-GGUF, que suele ofrecer mejor calidad por tamano en cuantizaciones bajas.

## Capacidades

- Generacion de texto en portugues, orientada a instrucciones y conversacion.
- Razonamiento basico y respuesta a preguntas en portugues.
- Generacion de codigo y matematicas: no documentado especificamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al portugues segun los metadatos (idioma declarado: pt).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en portugues para atencion al cliente: el modelo puede gestionar dialogos multi-turno en portugues nativo, con la ventaja de ejecutarse localmente mediante llama.cpp sin depender de APIs externas.
- Generacion de contenido en portugues para medios y marketing: redaccion de articulos, resumenes y copys en portugues de Brasil o Portugal, con control total sobre los datos al desplegarse en infraestructura propia.
- Procesamiento de documentos en portugues: clasificacion, extraccion y resumen de textos legales o administrativos en portugues, usando cuantizaciones Q4_K_M o superiores para mantener calidad.
- Educacion y tutoria: despliegue en entornos educativos con hardware modesto (GPU consumer o CPU) gracias a las cuantizaciones de 2,6 a 4,2 GB.
- Prototipado de aplicaciones NLP en portugues: integracion via llama-cpp-python o servidores compatibles con la API de OpenAI para experimentar con agentes y pipelines RAG en portugues.
- Investigacion sobre modelos de bajo coste: evaluacion de tecnicas de cuantizacion comparando Q2_K, IQ4_XS y Q8_0 en tareas de portugues para estudiar el impacto en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB con Q2_K; 4,0-4,2 GB con Q4_K_S/Q4_K_M; 5,6 GB con Q6_K; 7,3 GB con Q8_0; 13,6 GB con f16 (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4070 o superiores para Q4-Q6; A100/H100 no son necesarias para un modelo de 7B, pero pueden usarse para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas desde 6 GB para Q4_K_M y desde 4 GB para Q3/Q2 (con calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI basados en llama.cpp; no aplica vLLM/TGI para GGUF (requeririan pesos safetensors del modelo base).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Canarim-7B-Instruct-GGUF | 6,74B | No disponible | Llama 2 | GGUF | Especializado en portugues |
| dominguesm/Canarim-7B-Instruct | 6,74B | No disponible | Llama 2 | safetensors (transformers) | Modelo base sin cuantizar |
| mradermacher/Canarim-7B-Instruct-i1-GGUF | 6,74B | No disponible | Llama 2 | GGUF (imatrix) | Cuantizaciones ponderadas de mejor calidad |
| Llama 2 7B Chat | 6,74B | 4096 | Llama 2 | safetensors/GGUF | Multilingue generico, no especializado en portugues |

La comparativa con otros modelos de 7B especializados en portugues no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos de Common Crawl es probable que herede sesgos de la web.
- Riesgo de alucinacion: presente como en cualquier LLM de 7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el modelo esta orientado solo a portugues; la longitud de contexto no se especifica, aunque Llama 2 base suele tener 4096 tokens.
- Restricciones de licencia: licencia Llama 2, con condiciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real. La fecha de actualizacion del repo (2026) sugiere mantenimiento activo, pero no hay garantias de soporte.
- Al ser una cuantizacion de terceros, cualquier problema de calidad debe atribuirse al proceso de cuantizacion y no necesariamente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Canarim-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/dominguesm/Canarim-7B-Instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Canarim-7B-Instruct-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Canarim-7B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset asociado: https://huggingface.co/datasets/dominguesm/CC-MAIN-2023-23
