# mradermacher/hemma-inkling-2-mini-v0.8-GGUF

## Resumen

`mradermacher/hemma-inkling-2-mini-v0.8-GGUF` es la version cuantizada en formato GGUF del modelo base `naiss-se/hemma-inkling-2-mini-v0.8`, un modelo de lenguaje de aproximadamente 26.070 millones de parametros desarrollado en el marco del proyecto sueco NAISS/Hemma. La ficha corresponde a la conversion realizada por mradermacher, no al modelo original, y su proposito es ofrecer pesos listos para inferencia local en llama.cpp y ecosistemas compatibles con GGUF.

El modelo base esta orientado a tareas conversacionales, razonamiento y uso agentico, con soporte declarado para sueco (sv) e ingles (en), y se distribuye bajo licencia Apache 2.0. Los metadatos del repositorio indican que el modelo original emplea tecnicas de fusion (merge) del tipo DARE-TIES, cuantizacion NVFP4 y un componente multimodal (archivos `mmproj`), lo que sugiere un modelo con capacidad de vision.

Su relevancia practica radica en que permite ejecutar un modelo de ~26B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, manteniendo la licencia permisiva Apache 2.0 y el soporte nativo de sueco, un idioma con relativamente poca oferta de modelos abiertos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos del repositorio y las etiquetas de la model card indican que el modelo original se construyo mediante fusion de modelos con la tecnica DARE-TIES, que emplea cuantizacion NVFP4 en el modelo base y que fue desarrollado en el contexto del proyecto NAISS/Hemma (Suecia) con enfasis en el idioma sueco.

La version publicada en este repositorio es una cuantizacion estatica (static quants) generada por mradermacher a partir del modelo base `naiss-se/hemma-inkling-2-mini-v0.8`. La model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. Se incluyen archivos `mmproj` (multi-modal supplement) en Q8_0 y f16, lo que confirma que el modelo base incorpora un componente multimodal, presumiblemente de vision.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento (etiqueta `reasoning` en los metadatos del modelo base).
- Uso agentico (etiqueta `agentic`), orientado a tareas multi-paso.
- Capacidad multimodal mediante los archivos `mmproj` incluidos (se infiere vision, aunque el tipo exacto de modalidad no se detalla).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a sueco e ingles segun los metadatos.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco e ingles, lo que lo hace adecuado para servicios publicos o empresas suecas que necesiten un asistente desplegado en local sin depender de APIs externas.
- Procesamiento de documentos administrativos suecos: con ~26B de parametros y cuantizacion Q4_K_M, puede resumir y clasificar textos legales o administrativos en sueco en entornos con requisitos de soberania de datos.
- Asistentes agenticos en entornos locales: las etiquetas `agentic` y `reasoning` sugieren que el modelo base esta afinado para tareas de varios pasos; la version GGUF permite ejecutarlo en estaciones de trabajo con llama.cpp.
- Analisis de imagenes con texto en sueco: gracias a los archivos `mmproj`, puede emplearse en pipelines de vision-lenguaje (por ejemplo, extraccion de informacion de documentos escaneados) con llama.cpp.
- Prototipado e investigacion academica: al estar bajo Apache 2.0 y en formato GGUF, es adecuado para experimentacion en universidades o laboratorios con GPU de consumo.
- Despliegue en entornos sin conexion: la cuantizacion Q2_K o Q3_K permite ejecutar el modelo en hardware modesto para aplicaciones de generacion de texto en tiempo real con baja latencia.
- Traduccion y generacion bilingue sueco-ingles: el soporte declarado de ambos idiomas permite tareas de traduccion y redaccion bilingue en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB en Q8_0, 14-16 GB en Q4_K_M, 10-12 GB en Q3_K_M y 8-9 GB en Q2_K (estimaciones basadas en el tamano de los archivos GGUF; el repositorio completo ocupa 17,1 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones Q5-Q8; RTX 3090/4080 (16-24 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 (Q6_K, Q8_0), RTX 3090 (Q4_K_M, Q5_K_M) y GPUs de 12-16 GB con cuantizaciones Q3-Q4; en GPUs de 8 GB solo con Q2_K o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede desplegarse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.8 (este) | ~26,07B | no disponible | sv, en | Apache 2.0 | GGUF / transformers |
| Modelos suecos abiertos tipo GPT-SW3 (AI Sweden) | 1,5B-20B segun version | no disponible | sv, en | no disponible en esta ficha | transformers |
| Llama 3.x 8B/70B | 8B / 70B | 8K-128K segun version | multilingue | Llama Community License | GGUF / transformers |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo base no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como todo modelo de ~26B, puede generar contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de idioma: solo sueco e ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `naiss-se/hemma-inkling-2-mini-v0.8` y de los modelos fusionados que lo componen (DARE-TIES), ya que podrian imponer condiciones adicionales.
- La cuantizacion introduce perdida de calidad; las cuantizaciones Q2_K y Q3_K pueden degradar notablemente el rendimiento en tareas de razonamiento.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion; las cuantizaciones estaticas pueden ofrecer peor calidad por bit.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento de estas cuantizaciones.
- El pipeline no esta declarado en los metadatos del Hub, lo que puede complicar la integracion automatica con algunas herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.8-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.8
- Vista general de cuantizaciones: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.8-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
