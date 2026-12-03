# mradermacher/DaisyRose-Qwen3.6-27B-2to1-GGUF

## Resumen

DaisyRose-Qwen3.6-27B-2to1-GGUF es la distribucion en formato GGUF del modelo fusionado DaisyRose-Qwen3.6-27B-2to1, publicada por el cuantizador mradermacher. El modelo original es un merge construido con mergekit a partir de la familia Qwen3.6, con un total de 27.320.697.856 parametros (27,3 mil millones) y orientado a tareas de razonamiento y flujos agenticos. Esta publicacion no es un modelo entrenado desde cero, sino una conversio de pesos a cuantizaciones estaticas GGUF para su uso con llama.cpp y herramientas compatibles.

La relevancia practica de esta ficha reside en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones que van desde 11,3 GB (Q2_K) hasta 29,1 GB (Q8_0), incluyendo ademas un suplemento multimodal mmproj que sugiere soporte de vision. La licencia Apache 2.0 facilita su adopcion comercial, aunque el modelo declara unicamente el idioma ingles.

Al tratarse de una publicacion de cuantizacion, la informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa: la model card del cuantizador se limita a listar los ficheros generados y a remitir al modelo base. Esta ficha documenta con rigor lo que consta y marca explicitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fusionado con mergekit a partir de la familia Qwen3.6; transformer, detalles no publicados) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge generado con mergekit, segun las etiquetas de la model card. No se especifica la tecnica de fusion concreta (SLERP, TIES, DARE, passthrough u otra), ni los modelos de origen que se combinaron, ni la receta de mezcla. La etiqueta "qwen3.8" en los tags sugiere que el merge parte de la familia Qwen3.6/Qwen3.8, pero no hay documentacion que lo confirme. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es la propia cuantizacion: mradermacher ha generado cuantizaciones estaticas (no imatrix) con la herramienta de conversion a GGUF, incluyendo ficheros mmproj que apuntan a un componente multimodal. Existe ademas una variante con cuantizaciones ponderadas/imatrix publicada en el repositorio DaisyRose-Qwen3.6-27B-2to1-i1-GGUF, que suele ofrecer mejor calidad por tamano que las estaticas equivalentes. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" y el pipeline de transformers.
- Razonamiento: las etiquetas "reasoning" y "agentic" indican que el modelo esta orientado a tareas de razonamiento multi-paso.
- Soporte multimodal: la presencia de ficheros mmproj (Q8_0 y f16) indica que el modelo base incluye un componente de vision, aunque no se detalla su alcance.
- Uso en flujos agenticos: la etiqueta "agentic" sugiere capacidad para seguir instrucciones de agente, aunque no se confirma soporte explicito de tool calling o function calling.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede desplegarse en infraestructuras de inferencia compatibles con la API de transformers.
- Multilingue: limitado a ingles segun la model card; el resto de idiomas no esta garantizado.

## Casos de uso

- Razonamiento asistido en local: con la cuantizacion Q4_K_M (17,1 GB) el modelo puede ejecutarse en una GPU de 24 GB para tareas de analisis y resolucion de problemas multi-paso, aprovechando su orientacion a reasoning.
- Prototipado de agentes: la etiqueta agentic permite experimentar con bucles de decision y planificacion en entornos de desarrollo, aunque conviene validar el soporte real de tool calling antes de llevarlo a produccion.
- Procesamiento de documentos con vision: los ficheros mmproj permiten combinar el modelo con un proyector multimodal para tareas de descripcion de imagenes o extraccion de informacion visual, siempre que se valide la calidad del componente visual.
- Despliegue en estaciones de trabajo con llama.cpp: las cuantizaciones Q2_K (11,3 GB) y Q3_K_S (12,4 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o en CPU con memoria suficiente, ideal para pruebas y desarrollo offline.
- Evaluacion comparativa de merges: util para investigadores que quieran medir el efecto de la fusion frente a los modelos Qwen originales en tareas de razonamiento, usando las distintas cuantizaciones como variables controladas.
- Generacion de texto en ingles para herramientas internas: con licencia Apache 2.0, puede integrarse en asistentes de documentacion o resumen para equipos que trabajen en ingles, sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11,3 GB; Q3_K_S ~12,4 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Añadir entre 1 y 4 GB adicionales para KV cache y contexto segun la longitud de secuencia.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40 GB o H100 para Q6_K y Q8_0 con contexto largo; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-Qwen3.6-27B-2to1 (este) | 27,3 B | no disponible | Apache 2.0 | GGUF | Merge con orientacion agentica y reasoning; solo ingles |
| Qwen3.6-27B (familia original) | ~27 B | no disponible | no disponible | safetensors/GGUF | Modelo de referencia del que parte el merge; datos no confirmados |
| DaisyRose-Qwen3.6-27B-2to1-i1-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF (imatrix) | Misma base con cuantizaciones ponderadas, mejor calidad por tamano |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el uso en castellano u otros idiomas no esta garantizado y puede degradar la calidad.
- Al ser un merge sin documentacion de entrenamiento, el riesgo de alucinacion y de comportamiento impredecible es mayor que en modelos con model card completa.
- No se confirma soporte real de tool calling ni de function calling, pese a la etiqueta agentic; conviene validarlo antes de integrarlo en pipelines de agentes.
- La longitud de contexto no esta publicada; planificar el despliegue con contextos conservadores para evitar degradacion.
- Las cuantizaciones Q2_K y Q3_K_S reducen notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, el modelo base no documenta la procedencia de sus datos de entrenamiento, lo que puede afectar a la seguridad juridica en usos comerciales sensibles.
- No hay benchmarks publicados que permitan estimar su rendimiento frente a alternativas; la evaluacion previa a produccion es imprescindible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DaisyRose-Qwen3.6-27B-2to1-GGUF
- Modelo base: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DaisyRose-Qwen3.6-27B-2to1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DaisyRose-Qwen3.6-27B-2to1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
