# mradermacher/Kithos-26B-A4B-GGUF

## Resumen

Kithos-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo SubMaroon/Kithos-26B-A4B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura basada en Gemma 4, orientado a roleplay y conversacion, y publicado bajo licencia Apache 2.0. La cuantizacion la ha realizado mradermacher, un autor conocido por generar versiones GGUF de modelos abiertos para su uso en herramientas de inferencia local como llama.cpp, Ollama o SillyTavern.

El modelo base cuenta con aproximadamente 25.230 millones de parametros totales, aunque el sufijo A4B indica que activa alrededor de 4.000 millones de parametros por token, lo que reduce sustancialmente el coste computacional en inferencia frente a un modelo denso de tamano equivalente. El repositorio ofrece un amplio abanico de cuantizaciones (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y suplementos multimodales mmproj, lo que facilita su despliegue en hardware consumer.

Su relevancia actual radica en que combina una arquitectura MoE eficiente con un enfoque especifico para conversacion y roleplay, un nicho con demanda creciente en comunidades de IA local, y lo hace bajo una licencia permisiva que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), etiquetada como gemma4 |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | ~4 mil millones (segun el sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

El modelo base SubMaroon/Kithos-26B-A4B emplea una arquitectura Mixture of Experts derivada de la familia Gemma 4, con aproximadamente 25,2 mil millones de parametros totales y unos 4 mil millones activos por token. Los tags del repositorio indican que se trata de un merge (fusion de modelos) con modificaciones etiquetadas como "heretic", termino habitual en la comunidad para modelos a los que se ha reducido o eliminado el filtrado de contenido. El modelo esta especializado en roleplay y conversacion, y se distribuye con soporte multimodal implicito, a juzgar por la presencia de ficheros mmproj en el repositorio cuantizado.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye estos datos y se limita a describir el proceso de cuantizacion estatica (quantize_version 2, convert_type hf).

## Capacidades

- Generacion de texto conversacional y roleplay, con enfasis en mantener personajes y contextos de ficcion.
- Razonamiento multi-turno en conversaciones extensas, aunque la longitud de contexto no esta documentada.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere soporte de entrada de imagenes, aunque no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) y con herramientas como SillyTavern.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta explicitamente entrenado para roleplay, por lo que puede mantener personajes consistentes en conversaciones largas dentro de SillyTavern u otras interfaces de chat, aprovechando su arquitectura MoE para reducir latencia en hardware local.
- Asistentes conversacionales locales: al estar disponible en GGUF y con cuantizaciones desde 10,7 GB (Q2_K), puede desplegarse en equipos con GPU consumer para prototipos de asistente personal sin depender de la nube.
- Generacion creativa de ficcion: su especializacion en roleplay lo hace adecuado para escribir dialogos, tramas y escenas de ficcion con coherencia de personaje.
- Evaluacion de modelos MoE en investigacion: con 25,2B parametros totales y ~4B activos, sirve como banco de pruebas para estudiar el rendimiento de arquitecturas MoE frente a modelos densos de tamano similar en tareas conversacionales.
- Integracion en pipelines de inferencia local con llama.cpp u Ollama: las cuantizaciones Q4_K_M (16,9 GB) y Q4_K_S (15,6 GB) estan marcadas como "fast, recommended" por el cuantizador, lo que facilita su uso en entornos de produccion local.
- Fine-tuning y experimentacion con merges: al ser un modelo de tipo merge bajo Apache 2.0, puede servir de base para experimentos de fusion de modelos o ajuste fino en nichos conversacionales.
- Aplicaciones multimodales basicas: los ficheros mmproj permiten, en principio, procesar imagenes junto con texto en herramientas compatibles, aunque la model card no detalla el alcance de esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Con Q4_K_M (16,9 GB) se necesitan alrededor de 18-20 GB de VRAM para contexto moderado; con Q2_K (10,7 GB), unos 12-13 GB; con Q8_0 (27,0 GB), unos 28-30 GB.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar Q4_K_M y Q5_K_M con holgura; RTX 3090 (24 GB) es equivalente; A100 (40/80 GB) y H100 permiten Q8_0 y contextos largos. GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) pueden ejecutar Q3_K_L o IQ4_XS con contexto limitado.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con cuantizaciones Q2_K a Q4_K_S; en 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, SillyTavern (via backend compatible con GGUF). No se menciona soporte de vLLM o TGI para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kithos-26B-A4B-GGUF | ~25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | Roleplay, MoE, multimodal (mmproj) |
| Modelos MoE de ~25B con ~4B activos (p. ej. variantes de la familia Gemma) | ~25B / ~4B activos | no disponible | Apache 2.0 o similar | safetensors, GGUF | No se dispone de datos concretos de comparacion en la informacion proporcionada |
| Modelos densos de ~24-27B (p. ej. Mistral Small, Gemma 2 27B) | ~24-27B | 32K-128K (segun modelo) | Apache 2.0 / Gemma license | safetensors, GGUF | Mayor coste por token al ser densos; contexto y benchmarks no comparados aqui |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al ser un modelo de roleplay con etiqueta "heretic", es probable que tenga filtros de seguridad reducidos o eliminados, lo que puede producir contenido sensible.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje, puede generar informacion falsa, especialmente en tareas factuales fuera de su dominio de especializacion.
- Limitaciones de contexto o idioma: solo ingles documentado; la longitud de contexto no esta especificada, lo que dificulta planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un merge con modificaciones "heretic"; conviene revisar la model card del modelo base SubMaroon/Kithos-26B-A4B para confirmar obligaciones adicionales.
- Caveats para produccion: no hay benchmarks publicados, no se documenta soporte de tool calling ni de agentes, y el soporte multimodal solo se infiere de los ficheros mmproj. El repo ocupa 184,9 GB en total, por lo que conviene descargar solo la cuantizacion necesaria.
- El modelo esta orientado a conversacion y roleplay; su rendimiento en tareas de codigo, matematicas o razonamiento formal no esta documentado.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Kithos-26B-A4B-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kithos-26B-A4B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Kithos-26B-A4B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Kithos-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
