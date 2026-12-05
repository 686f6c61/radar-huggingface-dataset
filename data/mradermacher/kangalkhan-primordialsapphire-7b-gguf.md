# mradermacher/KangalKhan-PrimordialSapphire-7B-GGUF

## Resumen

KangalKhan-PrimordialSapphire-7B-GGUF es la distribucion en formato GGUF del modelo KangalKhan-PrimordialSapphire-7B, un merge de modelos de 7B parametros construido con la herramienta mergekit (variante lazymergekit). El modelo original lo desarrollo el usuario Yuma42 y esta cuantizado y publicado por mradermacher, un conocido distribuidor de cuantizaciones GGUF en Hugging Face. El resultado es un modelo conversacional en ingles, derivado de la fusion de argilla/CapybaraHermes-2.5-Mistral-7B y Yuma42/KangalKhan-RawEmerald-7B.

La relevancia de esta publicacion es practica: ofrece el modelo en once variantes de cuantizacion (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. Al estar bajo licencia Apache 2.0 y contar con 7.241.748.480 parametros totales, se posiciona como una opcion ligera para experimentacion local y prototipado conversacional.

Se trata de un modelo pequeno, sin datos publicados sobre arquitectura detallada, contexto o composicion del entrenamiento mas alla de su origen como merge. No dispone de benchmarks publicados por el autor de la cuantizacion ni por el autor del merge en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-7B, segun los modelos base del merge) |
| Parametros totales | 7.241.748.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 63,9 GB (incluye todas las variantes) |

## Arquitectura y entrenamiento

El modelo es un merge de dos modelos de 7B construido con lazymergekit, una variante de mergekit que fusiona los pesos de los modelos de origen sin necesidad de cargarlos completamente en memoria. Los modelos de origen declarados son argilla/CapybaraHermes-2.5-Mistral-7B (un fine-tune de Mistral-7B orientado a conversacion, entrenado sobre el dataset Capybara de Argilla) y Yuma42/KangalKhan-RawEmerald-7B (un merge previo del mismo autor). La arquitectura subyacente es, por tanto, la de Mistral-7B: un transformer decoder-only con atencion de ventana deslizante, aunque la model card no detalla la configuracion exacta ni la estrategia de merge (pesos, densidades o metodo concreto).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Al tratarse de un merge de pesos y no de un entrenamiento desde cero, las capacidades heredan las de los modelos de origen. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (no se han publicado, segun la model card, cuantizaciones ponderadas ni imatrix en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en ingles, heredada de CapybaraHermes-2.5-Mistral-7B.
- Razonamiento basico y respuesta a instrucciones, propio de los fine-tunes de Mistral-7B.
- Generacion de codigo y matematicas a nivel de modelo de 7B, sin datos especificos publicados.
- Soporte de conversaciones multi-turno mediante plantillas de chat (formato no detallado en la model card).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma declarada.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Prototipado conversacional local: el modelo puede desplegarse en un portatil con GPU de consumo usando la cuantizacion Q4_K_M (4,5 GB) para probar flujos de chat sin depender de APIs externas.
- Experimentacion con merges de modelos: util para investigadores que quieran evaluar el efecto de la fusion de CapybaraHermes con KangalKhan-RawEmerald en tareas conversacionales.
- Generacion de texto asistida en ingles: redaccion de borradores, resumenes y respuestas a preguntas sobre documentos cortos, aprovechando el formato GGUF para integrarlo en pipelines de llama.cpp.
- Educacion y demos: al caber en GPUs de gama media (8-12 GB de VRAM con cuantizaciones Q4-Q5), sirve para talleres y demostraciones de inferencia local.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes que permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo.
- Chatbot de soporte en ingles para entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, adecuado para prototipos internos.
- Fine-tuning ligero posterior: al estar disponible en safetensors el modelo base, puede servir como punto de partida para ajustes con LoRA en tareas especificas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q2_K, 4-5 GB con Q4_K_M, 5-6 GB con Q5_K_M, 6-7 GB con Q6_K y 8-9 GB con Q8_0 (incluyendo overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas de VRAM usando cuantizaciones Q4 o Q5; las variantes Q2_K y Q3_K_S caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KangalKhan-PrimordialSapphire-7B-GGUF | 7,24B | no disponible | apache-2.0 | GGUF | Merge de CapybaraHermes y KangalKhan-RawEmerald |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32k (nominal) | apache-2.0 | safetensors, GGUF | Base ampliamente utilizada, con benchmarks publicos |
| CapybaraHermes-2.5-Mistral-7B | 7,24B | 32k (nominal) | apache-2.0 | safetensors, GGUF | Uno de los modelos de origen del merge |
| Zephyr-7B-beta | 7,24B | 32k (nominal) | MIT | safetensors, GGUF | Fine-tune con DPO, benchmarks publicos |

La comparativa se limita a parametros y licencia porque no hay benchmarks publicados del modelo. El contexto de 32k de los modelos Mistral es el nominal de la arquitectura base, pero la model card no confirma el contexto efectivo del merge.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma declarada; el rendimiento en castellano no esta garantizado.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad frente a los modelos de origen ni frente a alternativas.
- Al ser un merge de pesos, puede heredar sesgos de sus componentes (CapybaraHermes y KangalKhan-RawEmerald), no documentados en la model card.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas factuales y de razonamiento complejo.
- La longitud de contexto efectiva no esta documentada; conviene validarla antes de usarla en produccion con prompts largos.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los modelos de origen del merge por si imponen condiciones adicionales.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.
- No hay cuantizaciones imatrix ni ponderadas publicadas por el autor de la cuantizacion en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/KangalKhan-PrimordialSapphire-7B-GGUF
- Modelo base (merge original): https://huggingface.co/Yuma42/KangalKhan-PrimordialSapphire-7B
- Modelo de origen 1: https://huggingface.co/argilla/CapybaraHermes-2.5-Mistral-7B
- Modelo de origen 2: https://huggingface.co/Yuma42/KangalKhan-RawEmerald-7B
- Pagina de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#KangalKhan-PrimordialSapphire-7B-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
