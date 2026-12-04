# kapitoshkina-ai/MedGemma-2-E4B-IT-WHT128-HLUT4

## Resumen

MedGemma-2-E4B-IT-WHT128-HLUT4 es una cuantizacion del modelo multimodal medico google/medgemma-2-e4b-it, desarrollada por el usuario kapitoshkina-ai (con atribucion a "bespoke ontology" y a Google DeepMind / Gemini en la model card). El modelo base es un modelo de la familia Gemma 4 especializado en dominio sanitario, con capacidad de entrada imagen-texto y salida de texto, orientado a tareas de salud. Esta version concreta aplica una cuantizacion propietaria denominada WHT128-HLUT4, que reduce el peso de las matrices lineales y de expertos a 4,125 bits por peso (bpw) mediante transformada de Walsh-Hadamard de 128 puntos y una tabla de codigos Lloyd-Max de 16 centroides.

El interes practico de esta ficha es que permite ejecutar un modelo medico multimodal de unos 4.570 millones de parametros en un espacio de almacenamiento de aproximadamente 9,44 GiB, manteniendo en BF16 sin tocar las componentes consideradas criticas: embeddings, torre de vision, proyeccion de vision, embeddings por capa (PLE) y torre de audio. Es relevante para desarrolladores que quieran desplegar un modelo sanitario en hardware con VRAM limitada sin renunciar a las partes mas sensibles del modelo.

La cuantizacion afecta a 294 matrices (30.822.400 bloques de 1x128) con una relacion senal-ruido de cuantizacion (SQNR) media declarada de 20,5911 dB. No se dispone de datos de benchmarks ni de evaluacion clinica en la informacion proporcionada, por lo que debe tratarse como un artefacto experimental de cuantizacion mas que como un modelo validado para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), con torre de vision, torre de audio y proyeccion de embeddings; detalles internos no disponibles |
| Parametros totales | 4.574.888.906 |
| Parametros activos | no disponible (no se confirma que sea MoE; la model card menciona "expert matrices" sin detallar configuracion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WHT128-HLUT4 propietaria (4,125 bpw, bloques 1x128, centroides Lloyd-Max 0..15); componentes criticas en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | safetensors (repo de 10,2 GB; huella total declarada 9,44034 GiB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 (tag gemma4) y es un modelo multimodal de tipo any-to-any segun el pipeline declarado, con torre de vision (gemma4_vision), torre de audio, proyeccion de embeddings de vision y embeddings por capa (PLE=256). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica de esta version es exclusivamente la cuantizacion: se aplica una transformada de Walsh-Hadamard de 128 puntos seguida de una tabla de codigos Lloyd-Max monotona de 16 centroides (4 bits) sobre bloques de 1x128, con relleno de ceros limpio cuando K % 128 != 0. Se cuantizan 294 matrices lineales y de expertos, mientras que embeddings (con lm_head atado), torre de vision, proyeccion de vision, PLE, torre de audio, layer_scalar y pesos de RMSNorm se mantienen en BF16 sin perdida. El autor declara un SQNR medio de 20,5911 dB sobre las matrices cuantizadas. No hay informacion sobre el proceso de entrenamiento del modelo base ni sobre calibracion de la cuantizacion.

## Capacidades

- Generacion de texto e imagen-texto a texto (pipeline any-to-any), orientada a dominio sanitario por herencia del modelo base MedGemma 2.
- Procesamiento de imagenes medicas a traves de la torre de vision conservada en BF16.
- Procesamiento de audio a traves de la torre de audio conservada en BF16.
- Razonamiento multimodal y respuesta conversacional (sufijo IT, instruction-tuned) segun el modelo base; nivel de detalle no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes clinicos de triaje: el modelo puede procesar texto e imagenes en una misma conversacion gracias a la torre de vision conservada en BF16, lo que permite experimentar con flujos de preevaluacion de sintomas y derivacion sin necesidad de GPUs de gran capacidad.
- Analisis preliminar de imagenes medicas en entornos de investigacion: al mantener intacta la torre de vision, se puede evaluar la capacidad de descripcion y clasificacion de radiografias o fotografias clinicas en un equipo con unos 10 GB de VRAM.
- Transcripcion y analisis de audio clinico: la torre de audio sin cuantizar permite probar pipelines de dictado medico o analisis de consultas grabadas en hardware consumer.
- Despliegue en estaciones de trabajo con VRAM limitada: la huella de 9,44 GiB permite cargar el modelo en GPUs de 12-16 GB, algo inviable con el modelo base en BF16 completo.
- Investigacion sobre cuantizacion extrema: el artefacto sirve como caso de estudio para medir el impacto de WHT128-HLUT4 a 4,125 bpw en tareas medicas multimodales, comparando contra el modelo base.
- Generacion de documentacion clinica asistida: el modelo puede redactar borradores de informes a partir de texto e imagenes en entornos de demo o validacion interna, siempre con supervision humana.
- Educacion y simulacion medica: uso en entornos docentes para generar casos clinicos sinteticos y preguntas de practica a partir de imagenes de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es el SQNR medio de 20,5911 dB sobre las 294 matrices cuantizadas, que mide fidelidad de reconstruccion de pesos, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5-11 GB en BF16 para las componentes no cuantizadas mas overhead de activaciones; el repo pesa 10,2 GB y la huella de shards declarada es 9,44034 GiB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB), H100 (80 GB) para despliegues con mayor paralelismo o lotes grandes.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), siempre que el runtime soporte la cuantizacion propietaria.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este formato WHT128-HLUT4 y probablemente requieran soporte especifico del motor C++ del autor (bespokeontology/medgemma-mi50-p150a y bespokeontology/medgemma-tpu, Apache-2.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-E4B-IT-WHT128-HLUT4 (este) | 4.574.888.906 | no disponible | WHT128-HLUT4 4,125 bpw + BF16 selectivo | health-ai-developer-foundations | Hugging Face, 0 descargas |
| google/medgemma-2-e4b-it (base) | ~4.570 M (heredado) | no disponible | BF16 | health-ai-developer-foundations | Hugging Face |
| Modelos medicos multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Artefacto experimental: 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.
- Sin benchmarks ni evaluacion clinica publicada; no debe usarse para decision clinica sin validacion prospectiva.
- Riesgo de alucinacion inherente al modelo base, agravado potencialmente por la cuantizacion a 4,125 bpw (SQNR medio 20,59 dB, no se reporta el peor caso).
- Idiomas y longitud de contexto no declarados; puede haber limitaciones no documentadas en castellano.
- Licencia health-ai-developer-foundations: restricciones especificas para uso comercial y sanitario; revisar los terminos enlazados antes de cualquier despliegue.
- El formato de cuantizacion propietario puede no ser compatible con runtimes estandar (vLLM, llama.cpp, Ollama); requiere verificar el soporte del motor del autor.
- La model card atribuye co-autoria a herramientas de IA (Gemini) y a "bespoke ontology"; la trazabilidad del proceso de cuantizacion no es verificable de forma independiente.
- No se detalla si la cuantizacion se calibro con datos medicos; el sesgo y la degradacion en subdominios clinicos concretos son desconocidos.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/MedGemma-2-E4B-IT-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/medgemma-2-e4b-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Motor C++ (referencia en model card): https://github.com/bespokeontology/medgemma-mi50-p150a
- Motor TPU (referencia en model card): https://github.com/bespokeontology/medgemma-tpu
