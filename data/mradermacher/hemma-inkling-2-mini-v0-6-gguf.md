# mradermacher/hemma-inkling-2-mini-v0.6-GGUF

## Resumen

`mradermacher/hemma-inkling-2-mini-v0.6-GGUF` es la version cuantizada en formato GGUF del modelo `naiss-se/hemma-inkling-2-mini-v0.6`, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por NAISS (Suecia) y orientado principalmente al sueco y al ingles. El modelo base cuenta con 26.070.385.152 parametros totales (segun los metadatos del Hub) y esta licenciado bajo Apache 2.0.

La relevancia de esta ficha radica en que el repositorio ofrece cuantizaciones estaticas listas para ejecutar en entornos de inferencia local (llama.cpp, Ollama, LM Studio y similares), con tamanos que van desde 11 GB (Q2_K) hasta 27,9 GB (Q8_0), ademas de suplementos multimodales (`mmproj`) que indican capacidad de vision. El modelo base incluye etiquetas que apuntan a entrenamiento con GRPO y cuantizacion NVFP4, y se distribuye como checkpoint intermedio de la serie Hemma Inkling.

Al tratarse de una cuantizacion de terceros (mradermacher), el modelo hereda las caracteristicas del modelo original pero anade la ventaja practica de pesos GGUF optimizados para hardware de consumo, lo que facilita su despliegue en produccion sin necesidad de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun etiquetas del modelo; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj Q8_0 y f16 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts (MoE), tal como indican las etiquetas `moe` y `nvfp4` del repositorio. La etiqueta `grpo` sugiere que se aplico Group Relative Policy Optimization, una tecnica de aprendizaje por refuerzo utilizada habitualmente para alinear modelos conversacionales. El modelo se distribuye como `intermediate-checkpoint`, lo que indica que forma parte de un proceso de entrenamiento en curso o de una serie de versiones incrementales de la familia Hemma Inkling de NAISS.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas (como decodificacion especulativa o atencion lineal). La presencia de archivos `mmproj` en el repositorio GGUF apunta a que el modelo base incorpora un proyector multimodal para vision, aunque la model card no lo detalla explicitamente. La cuantizacion NVFP4 mencionada en las etiquetas sugiere que el modelo original fue entrenado o ajustado con formatos de precision reducida de NVIDIA.

## Capacidades

- Generacion de texto conversacional en sueco e ingles (etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo MoE de ~26 B, aunque no verificadas en la informacion disponible.
- Soporte multimodal (vision) inferido de la presencia de archivos `mmproj` en el repositorio GGUF.
- Capacidad de ejecucion local mediante llama.cpp y derivados gracias al formato GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de agente y tool calling: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco e ingles, adecuado para empresas nordicas que necesiten un asistente local sin depender de APIs externas.
- Procesamiento de documentos en sueco: generacion de resumenes, extraccion de informacion y clasificacion de textos en lengua sueca, aprovechando su especializacion linguistica.
- Despliegue en infraestructura propia: al estar en GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo (por ejemplo, RTX 4090 con cuantizaciones Q4_K_M de 17,6 GB), lo que permite mantener la confidencialidad de los datos.
- Prototipado rapido de aplicaciones conversacionales: la cuantizacion Q4_K_S (16,2 GB) ofrece un equilibrio entre calidad y velocidad para desarrollo iterativo.
- Analisis de imagenes en combinacion con texto: si se confirma la capacidad multimodal mediante los archivos `mmproj`, podria usarse para tareas de vision-lenguaje como descripcion de imagenes o extraccion de informacion de documentos escaneados.
- Investigacion en modelos MoE: util como checkpoint intermedio para estudiar el comportamiento de arquitecturas MoE durante el entrenamiento y la alineacion con GRPO.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas, lo que permite medir el impacto de la precision en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (11,0 GB): ~12 GB de VRAM.
  - Q3_K_S (12,7 GB): ~14 GB.
  - Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB): ~18-20 GB, recomendadas para calidad/velocidad.
  - Q5_K_M (20,0 GB): ~22 GB.
  - Q6_K (23,6 GB): ~25 GB.
  - Q8_0 (27,9 GB): ~30 GB.
  - Suplementos multimodales: 0,4 GB (mmproj-Q8_0) o 0,7 GB (mmproj-f16) adicionales.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) puede ejecutar hasta Q6_K; RTX 4080/4070 Ti (16 GB) ejecutan Q3_K_M o IQ4_XS con margen ajustado.
  - Profesional/datacenter: A100 40/80 GB, H100, L40S para cuantizaciones altas y mayor contexto.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones Q4-Q6; en GPUs de 16 GB con cuantizaciones Q2-Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (no verificado para GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo para una comparativa rigurosa. A continuacion se presenta una comparativa estructural con alternativas de tamano y enfoque similares, marcando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.6 (este modelo) | ~26,1 B (MoE) | no disponible | Apache 2.0 | GGUF / safetensors | sv, en |
| Mistral 7B / Mixtral 8x7B | 7 B / 46,7 B (MoE) | 32 K | Apache 2.0 | GGUF / safetensors | multi (incl. en) |
| Qwen2.5-32B | 32 B | 128 K | Apache 2.0 | GGUF / safetensors | multi (incl. en) |
| EuroLLM-9B | 9 B | 4 K | Apache 2.0 | safetensors / GGUF | lenguas europeas |

Nota: la comparativa se basa en caracteristicas estructurales conocidas de esos modelos; no se dispone de benchmarks del modelo evaluado para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en sueco e ingles, puede presentar sesgos culturales nordicos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad.
- Limitaciones de contexto o idioma: solo se declaran sueco e ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al ser una cuantizacion de terceros, conviene verificar los terminos del modelo base.
- Es un `intermediate-checkpoint`: puede no representar la version final del modelo y su calidad puede variar respecto a versiones posteriores.
- La model card no documenta la longitud de contexto, los parametros activos ni los datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- La capacidad multimodal se infiere de los archivos `mmproj`, pero no esta confirmada explicitamente en la documentacion.
- El repositorio ocupa 190,5 GB en total (suma de todas las cuantizaciones); descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.6-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.6
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.6-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.6-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
