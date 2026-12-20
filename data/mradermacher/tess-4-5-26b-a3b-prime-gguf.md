# mradermacher/Tess-4.5-26B-A3B-Prime-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-GGUF es la version cuantizada en formato GGUF del modelo Tess-4.5-26B-A3B-Prime, desarrollado por el usuario Duckets y cuantizado por mradermacher. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 26.070.385.152 parametros totales y aproximadamente 3.000 millones de parametros activos (segun la nomenclatura A3B), disenado para generacion de texto conversacional en ingles.

El modelo destaca por incorporar caracteristicas tecnicas como "inkling2-loop", "anti-overthinking" y cuantizacion nvfp4 en los pesos originales, orientadas a reducir el razonamiento excesivo en tareas de generacion. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas. La version GGUF facilita el despliegue en hardware de consumo mediante llama.cpp, Ollama y herramientas compatibles.

La relevancia de esta ficha radica en que ofrece una alternativa MoE de ~26B con solo ~3B activos, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con innovaciones "inkling2-loop" y "anti-overthinking" |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 26.070 millones de parametros totales y aproximadamente 3.000 millones activos por token (nomenclatura A3B). Los tags del repositorio indican caracteristicas tecnicas especificas: "inkling2-loop" (mecanismo de bucle o iteracion interna no detallado en la informacion disponible), "anti-overthinking" (orientado a evitar cadenas de razonamiento excesivamente largas) y "nvfp4" (formato de cuantizacion de precision reducida empleado en los pesos originales del modelo base). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF ha sido realizada por mradermacher mediante conversion estatica (quantize_version 2, output_tensor_quantised 1), ofreciendo un rango completo desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), ademas de ficheros mmproj para suplemento multimodal. Existe tambien una version con cuantizacion ponderada/imatrix en el repositorio mradermacher/Tess-4.5-26B-A3B-Prime-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con mecanismo "anti-overthinking" para evitar cadenas de pensamiento excesivamente largas.
- Arquitectura MoE con ~3B parametros activos, lo que reduce el coste de inferencia frente a un modelo denso de 26B.
- Soporte multimodal parcial: el repositorio incluye ficheros mmproj (Q8_0 y f16) como suplemento multimodal, aunque no se detallan las capacidades concretas de vision.
- Compatible con endpoints (tag "endpoints_compatible").
- Capacidad conversacional multi-turno (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con un coste de inferencia reducido gracias a sus ~3B parametros activos, adecuado para despliegues de alto volumen en GPUs de consumo.
- Generacion de texto en produccion con presupuesto de VRAM limitado: la cuantizacion Q4_K_M (17,6 GB) permite ejecutar el modelo en GPUs de 24 GB como la RTX 4090, ofreciendo un equilibrio entre calidad y rendimiento.
- Despliegue en local mediante llama.cpp u Ollama: los ficheros GGUF permiten ejecutar el modelo en estaciones de trabajo sin necesidad de infraestructura cloud, con opciones desde Q2_K (11,0 GB) para hardware mas modesto.
- Asistentes conversacionales con control de razonamiento: la caracteristica "anti-overthinking" reduce la verbosidad en respuestas, util para aplicaciones donde se requiere concision y baja latencia.
- Prototipado de aplicaciones multimodales: los ficheros mmproj permiten explorar capacidades de vision en combinacion con el modelo de lenguaje, aunque las capacidades concretas no estan documentadas.
- Evaluacion comparativa de arquitecturas MoE: el modelo sirve como referencia para investigacion sobre eficiencia de parametros activos frente a modelos densos de tamano similar.
- Integracion en pipelines de generacion de texto en ingles con licencia permisiva: la licencia Apache 2.0 facilita su uso comercial sin restricciones de atribucion complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11,0 GB; Q3_K_S ~12,7 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,3 GB; IQ4_XS ~14,9 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,6 GB; Q5_K_S ~18,7 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB; Q8_0 ~27,9 GB. A estas cifras hay que anadir el overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y cuantizaciones inferiores; A100 40GB/80GB o H100 para Q6_K y Q8_0 con contexto largo; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090 (hasta Q5_K_M), RTX 4080 16GB (hasta IQ4_XS/Q3_K_L) y GPUs de 12 GB solo con Q2_K o Q3_K_S con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (~52 GB en fp16).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-GGUF | 26B | ~3B | no disponible | Apache 2.0 | GGUF |
| Alternativas MoE de ~26B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos concretos de la misma categoria. Los datos de benchmarks y contexto del modelo no estan publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, existe riesgo de generar contenido incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles; no se documenta soporte multilingue. La longitud de contexto no esta disponible, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: no se han publicado benchmarks, lo que dificulta evaluar su calidad frente a alternativas. La ausencia de documentacion sobre tool calling, agentes y capacidades multimodales concretas limita su uso en esos escenarios sin validacion previa. El tag "anti-overthinking" sugiere un comportamiento de razonamiento acotado que puede ser insuficiente en tareas que requieran cadenas de pensamiento largas. La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-GGUF
- Modelo base: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Tess-4.5-26B-A3B-Prime-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
