# mradermacher/Atlantic-27B-v0.9-i1-GGUF

## Resumen

Atlantic-27B-v0.9-i1-GGUF es una cuantizacion en formato GGUF del modelo base krummholz-ai/Atlantic-27B-v0.9, publicada por el usuario mradermacher. El modelo original es un transformer multimodal de aproximadamente 26.900 millones de parametros (26.895.998.464 segun los pesos en safetensors), orientado a dominios especializados como pesca, silvicultura y recuperacion de informacion, con etiquetas que lo vinculan al ambito atlantico. Esta version concreta es una reempaquetadura para inferencia local eficiente, no un modelo nuevo.

La relevancia de esta ficha radica en que ofrece el modelo en una amplia gama de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite ejecutarlo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo con VRAM limitada. El autor etiqueta el modelo como "deprecated" (obsoleto), un dato importante para cualquier evaluacion en produccion.

El modelo base esta publicado bajo licencia Apache 2.0 y declara soporte unicamente para ingles. Los archivos mmproj necesarios para la parte de vision se alojan en el repositorio estatico separado, no en este repositorio de cuantizaciones ponderadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje); detalles de capas y atencion no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal, segun las etiquetas de la model card y la indicacion explicita de que se trata de un modelo de vision ("This is a vision model"). No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni estrategia de fusion de modalidades. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se ofrecen variantes ponderadas con fichero imatrix (incluido en el repositorio, de 0,1 GB) para generar cuantizaciones propias, y se distingue entre cuantizaciones estaticas (repositorio separado) y ponderadas (este repositorio). El autor advierte que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y proporciona una guia de calidad relativa por tipo de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Procesamiento multimodal con vision: el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Recuperacion de informacion (retrieval), segun las etiquetas del modelo.
- Especializacion declarada en dominios de pesca (fisheries) y silvicultura (forestry), ademas del ambito atlantico.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Analisis de documentos tecnicos de pesca: el modelo puede procesar informes y extraer datos estructurados sobre capturas, cuotas o especies, aprovechando su especializacion declarada en fisheries y su capacidad de retrieval.
- Gestion forestal asistida: interpretacion de inventarios, planes de ordenacion y documentacion de silvicultura para generar resumenes o responder consultas sobre parcelas y especies.
- Recuperacion aumentada sobre corpus atlanticos: uso del modelo como componente de un pipeline RAG (retrieval-augmented generation) para consultar bases documentales del ambito atlantico, gracias a su etiqueta explicita de retrieval.
- Procesamiento de imagenes en contexto cientifico: al ser un modelo de vision, puede analizar fotografias o diagramas asociados a documentacion medioambiental, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,8 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta, habilitando prototipado local sin infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y la bateria completa de cuantizaciones permiten a investigadores medir el impacto de la cuantizacion en tareas de dominio especifico.
- Chatbot especializado en ingles para consultas medioambientales: con la cuantizacion Q5_K_M (19,4 GB) se obtiene un equilibrio razonable entre calidad y requisitos de memoria para asistentes conversacionales de nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Rangos orientativos: 7,8-10,5 GB para IQ1/IQ2, 12-15 GB para IQ3, 15,7-17,2 GB para Q4, 18,8-19,4 GB para Q5 y 22,2 GB para Q6_K.
- GPU recomendadas: para cuantizaciones Q4-Q6, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A5000, A6000, L40S). Para cuantizaciones IQ2-IQ3, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_S o Q4_K_M; en GPUs de 12 GB solo con cuantizaciones IQ2 o IQ3 bajas, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) por el formato GGUF; tambien es posible usar el modelo base en safetensors con transformers, vLLM o TGI, aunque esta publicacion concreta es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria. La tabla siguiente recoge unicamente los datos verificables de esta publicacion frente a la referencia del modelo base.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| Atlantic-27B-v0.9-i1-GGUF (esta publicacion) | 26,9 mil millones | no disponible | en | apache-2.0 | GGUF |
| Atlantic-27B-v0.9 (modelo base) | 26,9 mil millones | no disponible | en | apache-2.0 | safetensors |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor marca explicitamente el modelo como "deprecated" (obsoleto), lo que desaconseja su adopcion en nuevos proyectos de produccion.
- Soporte unicamente de ingles: no se declaran capacidades en castellano ni en otros idiomas.
- Modelo de nicho (pesca, silvicultura, ambito atlantico): su rendimiento en dominios generales puede ser inferior al de modelos de proposito general del mismo tamano.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tecnicas de mitigacion; al ser un modelo especializado sin benchmarks publicados, la fiabilidad factual no esta cuantificada.
- Las cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan la calidad de forma significativa; el propio autor las describe como "for the desperate" o de calidad baja.
- La parte de vision requiere descargar los ficheros mmproj desde el repositorio estatico separado; este repositorio no los incluye.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una cuantizacion de terceros conviene verificar la procedencia y los terminos del modelo base antes de desplegarlo.
- No hay informacion sobre sesgos, longitud de contexto real ni rendimiento en tareas de codigo o matematicas.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/mradermacher/Atlantic-27B-v0.9-i1-GGUF
- Modelo base: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Atlantic-27B-v0.9-GGUF
- Pagina de descripcion del autor: https://hf.tst.eu/model#Atlantic-27B-v0.9-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
