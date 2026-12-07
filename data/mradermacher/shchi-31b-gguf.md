# mradermacher/shchi-31b-GGUF

## Resumen

shchi-31b-GGUF es la coleccion de cuantizaciones estaticas en formato GGUF del modelo shchi-31b, publicado originalmente por el usuario qhoenix. La model card del autor original lo etiqueta como un merge de tipo model-soup y decision-model asociado al proyecto reax, lo que sugiere que se ha construido combinando pesos de varios modelos mediante tecnicas de fusion en lugar de un entrenamiento desde cero. Esta version la distribuye mradermacher, un conocido cuantizador de la comunidad que publica versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo cuenta con 30.697.345.596 parametros totales (aproximadamente 31 mil millones), lo que lo situa en la gama de modelos densos de gran tamano. La informacion disponible no detalla la arquitectura interna (si es un transformer denso convencional o si incorpora componentes de mezcla de expertos), ni la longitud de contexto, ni los datos de entrenamiento. La model card se limita a indicar que es un merge estatico y a listar las cuantizaciones generadas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en hardware de consumo mediante cuantizaciones que van desde Q2_K (12 GB) hasta Q8_0 (32,7 GB), con opciones intermedias recomendadas como Q4_K_M (18,8 GB) que equilibran calidad y velocidad. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de documentacion tecnica sobre el modelo base limita la evaluacion rigurosa de sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como merge / model-soup) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Modelo base | qhoenix/shchi-31b |
| Tamano del repo | 211,9 GB |
| Libreria | transformers |
| Etiquetas | merge, model-soup, decision-model, reax, conversational |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base qhoenix/shchi-31b. La model card lo clasifica como un merge de tipo model-soup, lo que implica que sus pesos se han obtenido combinando los parametros de varios modelos preentrenados, probablemente mediante tecnicas de interpolacion de pesos o soup de modelos. La etiqueta decision-model y la referencia al proyecto reax sugieren un proposito orientado a la toma de decisiones o a tareas de razonamiento conversacional, pero no se aportan detalles sobre el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO.

Las cuantizaciones han sido generadas por mradermacher con quantize_version 2 y output_tensor_quantised 1, usando conversion de tipo hf. Se trata de cuantizaciones estaticas; el autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, aunque podrian solicitarse mediante una discusion comunitaria. No se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational de la model card.
- Orientacion a toma de decisiones (decision-model), aunque no se especifica el tipo de tareas concretas.
- Capacidades multilingues limitadas al ingles segun el campo language de la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking mode).
- No se documentan capacidades especificas de codigo o matematicas.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (18,8 GB) permite ejecutar el modelo en una RTX 4090 de 24 GB o en una RTX 3090, usando llama.cpp u Ollama, lo que facilita prototipado sin depender de la nube.
- Experimentacion con merges de modelos: al ser un model-soup, resulta util para investigadores que quieran evaluar como se comporta una fusion de pesos de 31B en tareas conversacionales frente a los modelos originales combinados.
- Generacion de texto en ingles para entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin obligacion de compartir derivados, siempre que se respeten las condiciones de la licencia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion, lo que permite medir el impacto de la compresion en la calidad de salida para un mismo modelo, util para calibrar pipelines de despliegue.
- Chat conversacional de proposito general en ingles: la etiqueta conversational y la naturaleza del merge apuntan a un uso como asistente de texto, aunque sin garantias documentadas sobre contexto largo ni tool calling.
- Servicio de inferencia ligero con llama.cpp server: gracias a los GGUF, se puede levantar un endpoint compatible con la API de OpenAI mediante llama.cpp o herramientas como llama-cpp-python, integrandolo en aplicaciones existentes.
- Fine-tuning posterior sobre los pesos base en safetensors: aunque esta ficha cubre los GGUF, el modelo original qhoenix/shchi-31b esta disponible en safetensors para quien necesite ajustar el modelo con transformers y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~12,0 GB; Q3_K_S ~13,9 GB; Q3_K_M ~15,4 GB; Q3_K_L ~16,7 GB; IQ4_XS ~17,0 GB; Q4_K_S ~17,9 GB; Q4_K_M ~18,8 GB; Q5_K_S ~21,4 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB; Q8_0 ~32,7 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente. Para Q6_K y Q8_0 se recomienda una A100 40 GB, A100 80 GB o H100. Para Q2_K y Q3_K_S podria caber en GPUs de 16 GB como la RTX 4080, aunque con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (cuantizaciones bajas) y en GPUs de 24 GB en general para las cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura es compatible, aunque no se confirma.
- Latencia y throughput estimados: no disponibles. Dependen del hardware, la cuantizacion y la longitud de contexto; no se aportan mediciones en la model card.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria, ya que no se documentan benchmarks ni la arquitectura del modelo base. La siguiente tabla recoge unicamente los datos disponibles del modelo frente a alternativas genericas de tamano similar, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| shchi-31b-GGUF | ~31B | no disponible | Apache 2.0 | GGUF | no disponibles |
| Alternativa densa ~30B (generica) | ~30B | no disponible | variable | safetensors/GGUF | no disponible |
| Alternativa densa ~30B (generica) | ~30B | no disponible | variable | safetensors/GGUF | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con los que contrastar rendimiento, contexto o calidad.

## Limitaciones y advertencias

- Ausencia de documentacion tecnica: no se detalla la arquitectura, el contexto, los datos de entrenamiento ni los benchmarks, lo que impide evaluar rigurosamente el modelo antes de usarlo en produccion.
- Modelo de tipo merge: al ser un model-soup, su comportamiento puede ser menos predecible que el de un modelo entrenado de forma convencional, y puede heredar sesgos o artefactos de los modelos combinados.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de fidelidad; en tareas de decision o conversacion puede generar contenido incorrecto con aparente seguridad.
- Idiomas: la model card solo declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto desconocido: no se indica la longitud de contexto soportada, lo que complica dimensionar el KV cache y planificar conversaciones multi-turno largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los modelos originales fusionados en el merge no impongan restricciones adicionales, ya que la model card no los identifica.
- Cuantizaciones estaticas sin imatrix: el autor indica que las versiones ponderadas no estaban disponibles; las cuantizaciones de baja calidad (Q3_K_M marcada como lower quality) pueden degradar notablemente la salida.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su uso en pipelines que requieran function calling sin validacion previa.
- Repositorio de gran tamano (211,9 GB): requiere planificar el almacenamiento y la descarga por partes si se quieren varias cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/shchi-31b-GGUF
- Modelo base: https://huggingface.co/qhoenix/shchi-31b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#shchi-31b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
