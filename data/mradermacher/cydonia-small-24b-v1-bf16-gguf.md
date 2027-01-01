# mradermacher/Cydonia-Small-24B-v1-bf16-GGUF

## Resumen

Cydonia-Small-24B-v1-bf16-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo base Yrkelia/Cydonia-Small-24B-v1-bf16, publicada por el usuario mradermacher. El modelo original es un transformer conversacional de 23.572.403.200 parámetros (aproximadamente 24B) entrenado y documentado para inglés, con licencia Apache 2.0, orientado a generación de texto y diálogo multi-turno.

La relevancia de esta publicación es práctica: el repositorio original en bf16 requiere ~47 GB de VRAM en pesos puros (48 bytes por parámetro a 16 bits, más overhead de contexto y activaciones), lo que limita su despliegue a GPUs de clase A100-80GB/H100. Las cuantizaciones GGUF publicadas aquí van desde 9,0 GB (Q2_K) hasta 25,2 GB (Q8_0), lo que permite ejecutar el modelo en hardware de consumo con suficiente memoria, usando llama.cpp, Ollama u otros rasters compatibles con GGUF.

Esta ficha cubre la colección GGUF; los datos de arquitectura, entrenamiento y capacidades se limitan a lo disponible en los metadatos del Hub y en la model card del cuantizador, ya que el modelo base no tiene ficha de model card en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas, cabezas y atención no disponibles); el modelo base se describe como conversacional |
| Parametros totales | 23.572.403.200 (~23,57 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (los cuants IQ y los imatrix ponderados no están disponibles en esta publicación) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas; el modelo base original está en safetensors/transformers) |

Tamaños de los cuants publicados: Q2_K 9,0 GB; Q3_K_S 10,5 GB; Q3_K_M 11,6 GB; Q3_K_L 12,5 GB; Q4_K_S 13,6 GB; Q4_K_M 14,4 GB; Q5_K_S 16,4 GB; Q5_K_M 16,9 GB; Q6_K 19,4 GB; Q8_0 25,2 GB. El repositorio completo ocupa 161,4 GB.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura con detalle: se confirma que el modelo base es un transformer de 23,57 B parámetros etiquetado como conversacional (`conversational`) y desarrollado por Yrkelia sobre la librería `transformers`. No hay datos sobre número de capas, tipo de atención, tokenizador, ventana de contexto ni si emplea técnicas híbridas como atención lineal o MoE; la etiqueta de pesos completos y la ausencia de parámetros activos en los metadatos no indican explícitamente si es denso o mixto, por lo que se trata como no disponible.

Tampoco se dispone de información sobre el dataset de entrenamiento (tokens, composición, idioma), ni sobre si se aplicó RLHF, DPO u otro método de alineamiento. Las cuantizaciones de mradermacher son estáticas (no imatrix ni ponderadas), generadas con `quantize_version: 2` y `output_tensor_quantised: 1` a partir del repositorio bf16 original, sin fine-tuning adicional ni cambios en el vocabulario (`vocab_type` vacío).

## Capacidades

- Generación de texto y diálogo multi-turno en inglés, según la etiqueta `conversational`.
- Capacidad de seguimiento de conversación: el formato GGUF es compatible con plantillas de chat en los rasters habituales (llama.cpp/Ollama), aunque la plantilla exacta del modelo base no está disponible.
- Compatible con endpoints: la etiqueta `endpoints_compatible` sugiere uso a través de APIs de inferencia tipo Hugging Face Endpoints.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o visión: no se han documentado en la información disponible.
- Multilingüismo: limitado a inglés; no se declaran otros idiomas.
- No se declara modo de pensamiento (*thinking mode*) ni etiquetas think en la model card.

## Casos de uso

- Asistentes conversacionales en inglés de producción local: con Q4_K_M (14,4 GB) el modelo cabe en una RTX 4090 de 24 GB y mantiene calidad cercana al bf16, apto para chat multi-turno en estaciones de trabajo sin GPU de datacenter.
- Despliegue en entornos con VRAM limitada mediante Q2_K/Q3_K: cuants de 9 a 12,5 GB permiten ejecutar el modelo en GPUs de 12-16 GB (RTX 3060 12GB, RTX 4060 Ti 16GB) para prototipado y pruebas de calidad, sacrificando precisión.
- Inferencia en CPU sin GPU: los GGUF son directamente ejecutables con llama.cpp u Ollama; un Q4_K_S de 13,6 GB puede correr en máquinas con 16-32 GB de RAM en modo CPU o con descarga parcial a GPU, útil para entornos sin acelerador.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece la escalera completa de cuants K (de Q2_K a Q8_0), lo que permite medir la degradación de perplejidad y calidad según el tipo de cuantización antes de fijar una configuración de producción.
- Integración en pipelines de aplicaciones locales (RAG, resumen, generación asistida): al ser un transformer conversacional en inglés, puede servir como motor de generación en aplicaciones de escritorio o servidores domésticos que requieren privacidad de datos, sin depender de APIs externas.
- Servido con servidores compatibles con GGUF (llama-cpp-server, Ollama): la etiqueta `endpoints_compatible` y el formato GGUF permiten exponer el modelo como API HTTP compatible con el esquema OpenAI, integrando el modelo en infraestructura existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y KV cache): ~9-10 GB para Q2_K; ~11-13 GB para Q3_K_M; ~14-15 GB para Q4_K_M; ~17-18 GB para Q5_K_M; ~20-21 GB para Q6_K; ~26-27 GB para Q8_0. El bf16 original requiere ~47 GB solo en pesos.
- GPU recomendadas: A100 40GB/80GB o H100 para el bf16 original y Q8_0; L40S/A6000 (48 GB) para Q6_K/Q8_0 con contexto largo.
- Consumo: cabe en consumer GPU en RTX 4090 (24 GB) con Q5_K_M o inferior; RTX 3090 (24 GB) ídem; RTX 4060 Ti 16GB con Q4_K_S/Q5_K_S; RTX 3060 12GB con Q3_K_M o inferior.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Ollama, llama-cpp-server, y servidores compatibles con el esquema OpenAI; vLLM y TGI no son compatibles con GGUF de forma nativa sin conversión a safetensors.
- Latencia y throughput: no disponibles; dependen del cuant, del hardware y de la longitud de contexto, que no está documentada en el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia-Small-24B-v1-bf16 (GGUF) | 23,57 B | no disponible | Apache 2.0 | GGUF (cuants K) | Hugging Face (mradermacher) |
| Modelo base Yrkelia/Cydonia-Small-24B-v1-bf16 | 23,57 B | no disponible | Apache 2.0 | bf16 safetensors | Hugging Face |
| Alternativas de la misma categoría (~24B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables concretos en la información proporcionada, por lo que no es posible ofrecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Idioma: el modelo declara exclusivamente inglés; su uso en castellano no está soportado oficialmente y la calidad sería impredecible.
- Sesgos: no hay documentación sobre sesgos del modelo base; al desconocerse su dataset de entrenamiento, los sesgos son no caracterizables.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas, por lo que la fiabilidad factual no está verificada.
- Contexto: la longitud de contexto es no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Yrkelia/Cydonia-Small-24B-v1-bf16 por si hubiera restricciones adicionales (no documentadas).
- Cuantizaciones estáticas y de baja precisión: Q2_K y Q3_K degradan notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"); los cuants imatrix/ponderados no están disponibles en esta publicación.
- Repositorio recién creado (0 descargas, 0 likes) y sin ficha de rendimiento: no recomendado para producción sin validación propia.
- Tamaño del repo: 161,4 GB; la descarga completa es pesada; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cydonia-Small-24B-v1-bf16-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Cydonia-Small-24B-v1-bf16
- Lista de cuants del autor: https://hf.tst.eu/model#Cydonia-Small-24B-v1-bf16-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización y FAQ: https://huggingface.co/mradermacher/model_requests
