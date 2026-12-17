# mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF es la version cuantizada en formato GGUF del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4. El modelo ha sido sometido a un proceso de "abliteration" o decensurado (etiquetado como heretic, uncensored y decensored), lo que implica la eliminacion o reduccion de los mecanismos de rechazo aprendidos durante el alineamiento, permitiendo respuestas sin las restricciones tipicas de seguridad de los modelos instructivos convencionales.

El modelo cuenta con 56.376.690.560 parametros totales en los pesos completos segun los metadatos del Hub, con una arquitectura MoE que activa aproximadamente 3.000 millones de parametros por token (segun la nomenclatura A3B), lo que permite un rendimiento computacional propio de un modelo de 3B activos con la capacidad de conocimiento de un modelo de mayor tamano. Esta version GGUF ha sido generada por mradermacher con cuantizaciones estaticas que van desde Q2_K hasta Q8_0, e incluye suplementos multimodales (mmproj) que indican capacidad de vision.

La relevancia de esta ficha radica en que ofrece una alternativa despliegue local de un modelo MoE de gran tamano en hardware de consumo, con cuantizaciones que permiten ejecutarlo en GPUs de gama alta consumer y en configuraciones de CPU con suficiente RAM. La licencia Apache 2.0 facilita su uso comercial, aunque el proceso de decensurado introduce consideraciones importantes para su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) basada en transformer, derivada de la familia Qwen4. La nomenclatura "35B-A3B" indica 35.000 millones de parametros totales (aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, posiblemente por la inclusion de componentes adicionales o por diferencias en el conteo) con aproximadamente 3.000 millones de parametros activos por token. Esta configuracion permite que el modelo tenga una huella computacional reducida durante la inferencia, activando solo una fraccion de los expertos por cada token procesado.

El modelo base es OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, que a su vez es una variante decensurada (abliterated/heretic) de un modelo Qwen4. El proceso de abliteration consiste en identificar y eliminar las direcciones de activacion asociadas con el rechazo de solicitudes, lo que produce un modelo que responde a peticiones que los modelos alineados rechazarian. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La presencia de suplementos mmproj (multi-modal projector) indica que el modelo soporta entrada multimodal (vision), aunque no se detalla la arquitectura del componente visual.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento y generacion de codigo (capacidades inferidas de la familia Qwen4, no confirmadas en la model card).
- Soporte multimodal: los archivos mmproj-Q8_0 y mmproj-f16 indican capacidad de procesamiento de imagenes junto con texto.
- Modo conversacional (tag `conversational` en los metadatos).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Comportamiento decensurado: el modelo no aplica los filtros de rechazo tipicos de los modelos alineados, lo que permite respuestas sobre temas que otros modelos declinarian.
- Capacidades de tool calling y agentes: no disponible (no se menciona en la informacion proporcionada).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando respuestas con versiones alineadas para analizar sesgos y riesgos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido creativo que aborde temas sensibles sin los bloqueos tipicos de modelos comerciales.
- Procesamiento de documentos en japones e ingles: el soporte bilingue permite tareas de traduccion, resumen y analisis de documentos en ambos idiomas.
- Analisis de imagenes en local: gracias a los suplementos mmproj, el modelo puede procesar imagenes junto con texto en despliegues locales con llama.cpp, util para extraccion de informacion de capturas o documentos escaneados.
- Despliegue en hardware consumer: las cuantizaciones Q4_K_M (36,7 GB) y Q3_K_M (29,6 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones de 32 GB con offloading parcial, facilitando experimentacion local sin infraestructura cloud.
- Evaluacion de riesgos en pipelines de IA: investigadores pueden usar el modelo para generar casos adversarios y probar la robustez de sistemas de moderacion o clasificadores de seguridad.
- Desarrollo de asistentes especializados sin censura: aplicaciones de nicho (investigacion juridica, medica o tecnica) donde los filtros genericos de los modelos comerciales resultan contraproducentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Los suplementos mmproj anaden 0,7-1,0 GB adicionales si se usa vision.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB para cuantizaciones Q4_K_M en adelante; RTX 4090 24 GB solo admite cuantizaciones muy bajas (Q2_K) con offloading parcial a RAM o requiere CPU+RAM.
- Cabe en consumer GPU: parcialmente. En RTX 4090 (24 GB) solo Q2_K con offloading; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga), y cualquier runtime compatible con GGUF. Para servidores, vLLM no soporta GGUF de forma nativa en todas las configuraciones, pero llama.cpp con servidor HTTP es la opcion recomendada.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~3B activos, el throughput deberia ser superior al de un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | 56,4B totales / ~3B activos | no disponible | apache-2.0 | GGUF | Decensurado, multimodal (mmproj) |
| Modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 56,4B totales / ~3B activos | no disponible | apache-2.0 | safetensors (presumible) | Version sin cuantizar |
| Qwen4-35B-A3B (familia original) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo alineado de referencia |
| mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF | 56,4B totales / ~3B activos | no disponible | apache-2.0 | GGUF (imatrix) | Cuantizaciones ponderadas de mayor calidad |

## Limitaciones y advertencias

- El proceso de abliteration/decensurado elimina los filtros de seguridad, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente cuestionable sin restricciones. No es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, especialmente en temas sensibles donde el modelo carece de mecanismos de rechazo.
- El proceso de abliteration puede degradar capacidades generales del modelo (razonamiento, coherencia) respecto al modelo original alineado.
- Soporte linguistico limitado a ingles y japones; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo decensurado en produccion conlleva riesgos legales y reputacionales que deben evaluarse.
- El tamano del repo (413 GB) refleja todas las cuantizaciones disponibles; descargar solo el archivo necesario.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.
- La fecha de creacion (2026-12-14) y la ausencia de likes sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
